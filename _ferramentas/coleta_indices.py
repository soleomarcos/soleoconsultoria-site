# -*- coding: utf-8 -*-
"""Coleta os índices econômicos e os leilões públicos e grava dados/indices.json e dados/leiloes.json.

Roda sozinho no GitHub Actions (.github/workflows/indices.yml). Só usa a biblioteca padrão e openpyxl (ANP).
Cada fonte é independente: se uma falhar, o último valor bom continua no arquivo, com a data dele, e o
nome do índice entra em "falhas". Nenhum número é estimado aqui.

  python3 _ferramentas/coleta_indices.py .
"""
import csv
import datetime as dt
import io
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "_dados"))
from agenda_info import IBGE_AGENDA  # noqa: E402
from indices_info import INFO  # noqa: E402

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
BRT = dt.timezone(dt.timedelta(hours=-3))
AGORA = dt.datetime.now(BRT)
HOJE = AGORA.date()
UA = {"User-Agent": "Mozilla/5.0 (compatible; coleta-indices/1.0)", "Accept": "*/*"}


PRAZO = [None]  # hora-limite da coleta inteira (main define); depois dela, fica no ar o número anterior de cada fonte


def baixa(url, tentativas=3, espera=30):
    """espera vale para o arquivo inteiro: o tempo do urlopen conta só cada leitura, e um site lento prenderia a coleta."""
    for i in range(tentativas):
        fim = time.monotonic() + espera
        if PRAZO[0]:
            fim = min(fim, PRAZO[0])
        try:
            if fim - time.monotonic() < 1:
                raise TimeoutError("prazo da coleta esgotado")
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=fim - time.monotonic()) as r:
                partes = []
                while parte := r.read1(1 << 16):
                    partes.append(parte)
                    if time.monotonic() > fim:
                        raise TimeoutError(f"mais de {espera} s: {url[:60]}")
                if r.length:
                    raise ConnectionError("arquivo incompleto")
                return b"".join(partes)
        except Exception as e:
            if getattr(e, "code", 0) == 304 or i == tentativas - 1 or (PRAZO[0] and time.monotonic() + 5 > PRAZO[0]):
                raise
            time.sleep(3 * (i + 1))


def js(url, **k):
    try:
        return json.loads(baixa(url, **k))
    except ValueError:  # às vezes o Banco Central devolve uma página de aviso no lugar dos dados
        time.sleep(5)
        return json.loads(baixa(url, **k))


def uma_vez(f):
    """Baixa o arquivo uma vez só, dê certo ou errado: soja, boi e milho não repetem a espera de uma Conab fora do ar."""
    @lru_cache(None)
    def g():
        try:
            return f(), None
        except Exception as e:
            return None, e

    def h():
        r, e = g()
        if e:
            raise e
        return r
    return h


# ---------- Banco Central (SGS) ----------
def sgs(cod, dias):
    for extra in range(3):
        ini = (HOJE - dt.timedelta(days=dias + extra)).strftime("%d/%m/%Y")
        try:
            d = js(f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{cod}/dados?formato=json&dataInicial={ini}&dataFinal={HOJE:%d/%m/%Y}")
            break
        except urllib.error.HTTPError as e:
            # o Banco Central às vezes responde 304, sem dados, para um endereço exato; com um dia a mais, responde certo
            if e.code != 304 or extra == 2:
                raise
    s = [(dt.datetime.strptime(x["data"], "%d/%m/%Y").date().isoformat(), float(x["valor"])) for x in d if x["valor"] not in ("", None)]
    if not s:
        raise ValueError(f"série {cod} vazia")
    return s


def acumula12(s):
    """Acumulado em 12 meses a partir das variações mensais."""
    out = []
    for i in range(11, len(s)):
        p = 1.0
        for _, v in s[i - 11:i + 1]:
            p *= 1 + v / 100
        out.append((s[i][0], round((p - 1) * 100, 2)))
    return out


def muda(s):
    """Só os pontos em que a taxa mudou, mais o primeiro e o último (Selic)."""
    return [x for i, x in enumerate(s) if i in (0, len(s) - 1) or x[1] != s[i - 1][1]]


# ---------- montagem ----------
def variacao(s, modo):
    if len(s) < 2 or modo is None:
        return None
    a, b = s[-2][1], s[-1][1]
    if modo == "pp":
        return round(b - a, 2)
    return round((b / a - 1) * 100, 2) if a else None


def item(serie, modo="pct", periodo="", mes=None):
    return {"valor": serie[-1][1], "data": serie[-1][0], "variacao": variacao(serie, modo), "variacao_tipo": modo, "variacao_periodo": periodo,
            **({"no_mes": mes} if mes is not None else {}), "serie": [list(x) for x in serie]}


def mensal12(cod, dias=1150):
    m = sgs(cod, dias)
    return item(acumula12(m)[-25:], "pp", "sobre o mês anterior", mes=m[-1][1])


def imoveis():
    """IVG-R do Banco Central: variação em 12 meses, calculada do índice."""
    s = sgs(21340, 1550)
    d = [(s[i][0], round((s[i][1] / s[i - 12][1] - 1) * 100, 2)) for i in range(12, len(s))]
    return item(d[-25:], "pp", "sobre o mês anterior", mes=round((s[-1][1] / s[-2][1] - 1) * 100, 2))


def selic():
    s = sgs(432, 900)
    s = [x for x in s if x[0] <= HOJE.isoformat()]
    m = muda(s)
    ant = next((v for _, v in reversed(s) if v != s[-1][1]), None)
    r = item(m, None)
    r["variacao"], r["variacao_tipo"], r["variacao_periodo"] = (round(s[-1][1] - ant, 2), "pp", "na última mudança") if ant is not None else (None, "pp", "")
    return r


@uma_vez
def _anp():
    import openpyxl
    u = "https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/precos-revenda-e-de-distribuicao-combustiveis/shlp/semanal/semanal-brasil-desde-2013.xlsx"
    wb = openpyxl.load_workbook(io.BytesIO(baixa(u, espera=75, tentativas=2)), read_only=True, data_only=True)
    L = [list(r) for r in wb.worksheets[0].iter_rows(values_only=True)]
    h = next(i for i, r in enumerate(L) if any(str(c).strip().upper() == "PRODUTO" for c in r))
    return [str(c or "").strip().upper() for c in L[h]], L[h + 1:]


def anp(prod):
    """Levantamento semanal da ANP: preço médio de revenda no Brasil."""
    cab, L = _anp()
    ip, idt, iv = cab.index("PRODUTO"), cab.index("DATA FINAL"), next(i for i, c in enumerate(cab) if c.startswith("PREÇO MÉDIO REVENDA") or c.startswith("PRECO MEDIO REVENDA"))
    s = sorted((r[idt].date().isoformat() if hasattr(r[idt], "date") else str(r[idt])[:10], round(float(r[iv]), 2)) for r in L if r[ip] and str(r[ip]).strip().upper() == prod and isinstance(r[iv], (int, float)))
    return item(s[-53:], "pct", "na semana")


@uma_vez
def _conab():
    t = baixa("https://portaldeinformacoes.conab.gov.br/downloads/arquivos/PrecosSemanalUF.txt", espera=75, tentativas=2).decode("latin-1")
    return [[c.strip() for c in r] for r in csv.reader(io.StringIO(t), delimiter=";")]


def conab(produto, classe, uf, fator):
    """Preço semanal recebido pelo produtor, por estado. A Conab publica por quilo; o fator converte em saca (60) ou arroba (15)."""
    L = _conab()
    c = {n: i for i, n in enumerate(L[0])}
    s = {}
    for r in L[1:]:
        if len(r) == len(L[0]) and r[c["uf"]] == uf and r[c["produto"]] == produto and r[c["classificao_produto"]] == classe and "RECEBIDO" in r[c["dsc_nivel_comercializacao"]]:
            d = dt.datetime.strptime(r[c["data_inicial_final_semana"]][-10:], "%d-%m-%Y").date()
            s[d.isoformat()] = round(float(r[c["valor_produto_kg"]].replace(",", ".")) * fator, 2)
    return item(sorted(s.items())[-53:], "pct", "na semana")


def ipea(cod, dias=400):
    d = js(f"https://www.ipeadata.gov.br/api/odata4/ValoresSerie(SERCODIGO='{cod}')", espera=40, tentativas=2)["value"]
    lim = (HOJE - dt.timedelta(days=dias)).isoformat()
    s = [(x["VALDATA"][:10], round(x["VALVALOR"], 2)) for x in d if x["VALVALOR"] is not None and x["VALDATA"][:10] >= lim]
    return item(sorted(s), "pct", "no dia")


def brent():
    """Brent da EIA: pelo Ipeadata e, se ele não responder (o servidor do GitHub fica sem resposta), pelo FRED."""
    try:
        return ipea("EIA366_PBRENT366")
    except Exception as e:
        print("Ipeadata sem resposta, usando o FRED:", type(e).__name__)
    ini = HOJE - dt.timedelta(days=400)
    t = baixa(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id=DCOILBRENTEU&cosd={ini}").decode()
    s = [(a, float(v)) for a, v in list(csv.reader(io.StringIO(t)))[1:] if v not in ("", ".")]
    if not s:
        raise ValueError("FRED sem dados do Brent")
    return item(s, "pct", "no dia")


COLETA = {
    "selic": selic,
    "cdi": lambda: item(muda(sgs(4389, 500)), None),
    "giro": lambda: item(sgs(20722, 1150)[-25:], "pp", "sobre o mês anterior"),
    "ipca": lambda: mensal12(433),
    "inpc": lambda: mensal12(188),
    "igpm": lambda: mensal12(189),
    "incc": lambda: mensal12(192),
    "dolar": lambda: item(sgs(1, 370), "pct", "no dia"),
    "euro": lambda: item(sgs(21619, 370), "pct", "no dia"),
    "desemprego": lambda: item(sgs(24369, 1150)[-25:], "pp", "sobre o trimestre móvel anterior"),
    "imoveis": imoveis,
    "inadimplencia": lambda: item(sgs(21086, 1150)[-25:], "pp", "sobre o mês anterior"),
    "soja": lambda: conab("SOJA", "EM GRÃOS", "PR", 60),
    "boi": lambda: conab("BOI", "GORDO", "SP", 15),
    "milho": lambda: conab("MILHO", "EM GRÃOS", "PR", 60),
    "gasolina": lambda: anp("GASOLINA COMUM"),
    "etanol": lambda: anp("ETANOL HIDRATADO"),
    "diesel": lambda: anp("OLEO DIESEL S10"),
    "gas": lambda: anp("GLP"),
    "petroleo": brent,
}


def focus():
    """Boletim Focus: mediana das expectativas do mercado para o fim deste ano e do próximo."""
    base = "https://olinda.bcb.gov.br/olinda/servico/Expectativas/versao/v1/odata/ExpectativasMercadoAnuais?"
    out = []
    for ind, nome, un in (("Selic", "Selic", "% ao ano"), ("IPCA", "IPCA", "%"), ("Câmbio", "Dólar", "R$"), ("PIB Total", "PIB", "%")):
        q = urllib.parse.urlencode({"$filter": f"Indicador eq '{ind}' and baseCalculo eq 0 and Data ge '{HOJE - dt.timedelta(days=21)}'", "$orderby": "Data desc", "$top": "40", "$format": "json",
                                    "$select": "Data,DataReferencia,Mediana"}, quote_via=urllib.parse.quote)
        v = js(base + q)["value"]
        ult = max(x["Data"] for x in v)
        por = {x["DataReferencia"]: round(x["Mediana"], 2) for x in v if x["Data"] == ult}
        out.append({"nome": nome, "unidade": un, "data": ult, "anos": {str(a): por[str(a)] for a in range(HOJE.year, HOJE.year + 3) if str(a) in por}})
    return out


FIPE = [("Fiat Strada Volcano 1.3 automática", "cars/brands/21/models/9724/years/32000-5"), ("Volkswagen Polo Track 1.0", "cars/brands/59/models/10176/years/32000-5"),
        ("Chevrolet Onix Pro 1.0", "cars/brands/23/models/12025/years/32000-5"), ("Hyundai HB20 Comfort Plus 1.0", "cars/brands/26/models/10861/years/32000-5"),
        ("Toyota Hilux SRX Plus diesel", "cars/brands/56/models/10926/years/32000-3"), ("Honda CG 160 Fan", "motorcycles/brands/80/models/8071/years/32000-5")]


def fipe(velho):
    """Preço médio da FIPE (zero quilômetro). Só consulta quando sai um mês de referência novo; o histórico fica no próprio arquivo."""
    b = "https://fipe.parallelum.com.br/api/v2/"
    refs = js(b + "references")[:3]
    if velho.get("mes") == refs[0]["month"]:
        return velho
    antes = {v["nome"]: dict(v["serie"]) for v in velho.get("veiculos", [])}
    out = []
    for nome, cam in FIPE:
        s = antes.get(nome, {})
        for r in reversed(refs):
            if r["month"] not in s:
                p = js(f"{b}{cam}?reference={r['code']}")["price"]
                s[r["month"]] = float(re.sub(r"[^\d,]", "", p).replace(",", "."))
        out.append({"nome": nome, "serie": list(s.items())[-13:]})
    return {"mes": refs[0]["month"], "veiculos": out}


def agenda():
    """Próximas divulgações do IBGE (API de calendário): [{d, h, k (título), ref}]. O horário vem em UTC."""
    j = js(f"https://servicodados.ibge.gov.br/api/v3/calendario/?qtd=100&de={HOJE:%m-%d-%Y}&ate={HOJE + dt.timedelta(days=100):%m-%d-%Y}")
    out = []
    for x in j["items"]:
        if x["titulo"] not in IBGE_AGENDA:
            continue
        q = dt.datetime.strptime(x["data_divulgacao"], "%d/%m/%Y %H:%M:%S") - dt.timedelta(hours=3)
        out.append({"d": q.date().isoformat(), "h": q.hour, "k": x["titulo"], "ref": f"{x['ano_referencia_inicio']}-{x['mes_referencia_inicio']:02d}" if x["mes_referencia_inicio"] else ""})
    if not out:
        raise ValueError("calendário do IBGE vazio")
    return sorted(out, key=lambda x: (x["d"], x["k"]))


def leiloes():
    """Leilões com proposta aberta no Portal Nacional de Contratações Públicas (modalidades 1 e 13)."""
    out, fim = [], (HOJE + dt.timedelta(days=60)).strftime("%Y%m%d")
    for mod in (1, 13):
        for pag in range(1, 21):
            d = js(f"https://pncp.gov.br/api/consulta/v1/contratacoes/proposta?dataFinal={fim}&codigoModalidadeContratacao={mod}&pagina={pag}&tamanhoPagina=50", espera=60)
            for x in d.get("data", []):
                o, u = x["orgaoEntidade"], x.get("unidadeOrgao") or {}
                out.append({"titulo": re.sub(r"\s+", " ", x.get("objetoCompra") or "").strip(), "orgao": o["razaoSocial"].strip(), "uf": u.get("ufSigla"), "cidade": u.get("municipioNome"),
                            "fim": (x.get("dataEncerramentoProposta") or "")[:16], "valor": x.get("valorTotalEstimado"), "esfera": o.get("esferaId"),
                            "url": f"https://pncp.gov.br/app/editais/{o['cnpj']}/{x['anoCompra']}/{x['sequencialCompra']}"})
            if pag >= d.get("totalPaginas", 1):
                break
    return out


def main():
    PRAZO[0] = time.monotonic() + 8 * 60  # o GitHub encerra a rotina aos 15 minutos
    f = ROOT / "dados/indices.json"
    f.parent.mkdir(exist_ok=True)
    velho = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {"indices": {}}
    novo, falhas = {}, {}

    def tenta(x):
        t = time.monotonic()
        try:
            return x[0], x[1](), None
        except Exception as e:
            return x[0], None, f"{type(e).__name__}: {str(e)[:120]}"
        finally:
            if time.monotonic() - t > 20:
                print(f"demorou {time.monotonic() - t:.0f} s: {x[0]}", flush=True)

    with ThreadPoolExecutor(4) as p:  # _anp e _conab primeiro: um só download de cada arquivo
        list(p.map(tenta, [("anp", _anp), ("conab", _conab)]))
        for k, v, e in p.map(tenta, COLETA.items()):
            if e:
                falhas[k] = e
                v = velho["indices"].get(k)
            elif v and v["data"] < velho["indices"].get(k, v)["data"]:  # fonte de reserva mais atrasada: fica o número mais novo
                v = velho["indices"][k]
            if v:
                novo[k] = {**v, "fonte": INFO[k][6][0]}
    try:
        fp = fipe(velho.get("fipe", {}))
    except Exception as e:
        falhas["fipe"], fp = f"{type(e).__name__}: {str(e)[:120]}", velho.get("fipe", {})
    try:
        exp = focus()
    except Exception as e:
        falhas["focus"], exp = f"{type(e).__name__}: {str(e)[:120]}", velho.get("expectativas", [])
    try:
        ag = agenda()
    except Exception as e:
        falhas["agenda"], ag = f"{type(e).__name__}: {str(e)[:120]}", velho.get("agenda", [])
    f.write_text(json.dumps({"atualizado": AGORA.isoformat(timespec="minutes"), "indices": novo, "expectativas": exp, "fipe": fp, "agenda": ag, "falhas": sorted(falhas)}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    try:
        L = leiloes()
        (ROOT / "dados/leiloes.json").write_text(json.dumps({"atualizado": AGORA.isoformat(timespec="minutes"), "leiloes": L}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print("leilões:", len(L))
    except Exception as e:
        falhas["leiloes"] = f"{type(e).__name__}: {str(e)[:120]}"
    for k, v in novo.items():
        print(f"{k:11} {v['valor']:>10} {v['data']} var {v['variacao']} {v['variacao_tipo']} ({len(v['serie'])} pontos)")
    for k, v in falhas.items():
        print("FALHA", k, v)
    if len(falhas) > len(COLETA) // 2:
        sys.exit("mais da metade das fontes falhou")


if __name__ == "__main__":
    main()
