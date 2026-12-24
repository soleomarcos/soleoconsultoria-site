# -*- coding: utf-8 -*-
"""Lê os editais com proposta aberta no Portal Nacional de Contratações Públicas (pregão e concorrência eletrônicos).

Uso: python3 _ferramentas/coleta_licitacoes.py .   (GitHub Actions, uma vez por dia; leva cerca de 30 minutos)
Saída: dados/licitacoes.json (totais por setor e estado) e dados/licitacoes/<setor>.json (até POR_UF editais por estado,
os de maior valor estimado). O portal recusa (HTTP 429) quem faz mais de uns 8 pedidos por minuto,
por isso a leitura é lenta de propósito. Se ele falhar em mais de 10% das páginas, nada é gravado e fica no ar a coleta anterior.
"""
import datetime as dt
import json
import sys
import threading
import time
import urllib.error
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
sys.path[:0] = [str(Path(__file__).resolve().parent), str(ROOT / "_dados")]
from coleta_indices import AGORA, HOJE, js  # noqa: E402
from licitacoes_setores import OUTROS, SETORES, setor  # noqa: E402

POR_UF, DIAS, MINUTOS = 8, 30, 50
MODALIDADES = (6, 4)  # pregão eletrônico, concorrência eletrônica
URL = "https://pncp.gov.br/api/consulta/v1/contratacoes/proposta?dataFinal={}&codigoModalidadeContratacao={}&pagina={}&tamanhoPagina=50"


class Ritmo:
    """Fila única de acessos: intervalo entre os pedidos e pausa geral quando o portal recusa."""

    def __init__(self, intervalo=6.0):
        self.trava, self.intervalo, self.livre, self.recusas = threading.Lock(), intervalo, 0.0, Counter()

    def espera(self):
        with self.trava:
            vez = max(time.monotonic(), self.livre)
            self.livre = vez + self.intervalo
        time.sleep(max(0, vez - time.monotonic()))

    def recusou(self, motivo, pausa):
        with self.trava:
            self.recusas[motivo] += 1
            self.livre = max(self.livre, time.monotonic() + pausa)
            self.intervalo = min(9.0, self.intervalo + (.5 if pausa > 5 else 0))


def baixa_tudo():
    fim = (HOJE + dt.timedelta(days=DIAS)).strftime("%Y%m%d")
    ritmo, limite = Ritmo(), time.monotonic() + MINUTOS * 60

    def pag(a):
        for i in range(12):
            if time.monotonic() > limite:
                break
            ritmo.espera()
            try:
                return js(URL.format(fim, *a), espera=60, tentativas=1)
            except urllib.error.HTTPError as e:
                pedida = e.headers.get("Retry-After") or ""
                if not ritmo.recusas[f"HTTP {e.code}"]:
                    print(f"HTTP {e.code} em {a}, Retry-After: {pedida or 'não informado'}", flush=True)
                ritmo.recusou(f"HTTP {e.code}", min(int(pedida), 120) if pedida.isdigit() else min(20 * (i + 1), 60))
            except Exception as e:
                ritmo.recusou(type(e).__name__, 3)
        print("falhou", a, flush=True)
        return None

    ini = [pag((m, 1)) for m in MODALIDADES]
    if None in ini:
        sys.exit(f"PNCP sem resposta: {dict(ritmo.recusas)}")
    fila = [(m, p) for m, d in zip(MODALIDADES, ini) for p in range(2, d["totalPaginas"] + 1)]
    with ThreadPoolExecutor(2) as ex:
        r = list(ex.map(pag, fila))
    print(f"{len(r) - r.count(None)} de {len(r)} páginas lidas; recusas: {dict(ritmo.recusas)}")
    if r.count(None) > .1 * len(r):
        sys.exit(f"{r.count(None)} de {len(r)} páginas falharam")
    return [x for d in ini + r if d for x in d["data"]]


def grava(bruto):
    from indices import frase, nomeia, orgao
    lim = (AGORA + dt.timedelta(days=2)).strftime("%Y-%m-%dT%H:%M")
    unicos = {x["numeroControlePNCP"]: x for x in bruto if x.get("situacaoCompraId") == 1 and (x.get("dataEncerramentoProposta") or "") > lim and (x.get("objetoCompra") or "").strip()}
    grupos, ufs, cada = Counter(), Counter(), defaultdict(lambda: defaultdict(list))
    for x in unicos.values():
        o, u, k = x["orgaoEntidade"], x.get("unidadeOrgao") or {}, setor(x["objetoCompra"])
        uf, v, cid = u.get("ufSigla") or "", x.get("valorTotalEstimado") or 0, u.get("municipioNome") or ""
        grupos[k] += 1
        ufs[uf] += 1
        cada[k][uf].append((-v, x["dataEncerramentoProposta"][:16], {
            "t": x["objetoCompra"], "o": o["razaoSocial"].strip(), "c": cid, "u": uf, "f": x["dataEncerramentoProposta"][:16], "v": round(v) if v >= 100 else 0,
            "l": f"{o['cnpj']}/{x['anoCompra']}/{x['sequencialCompra']}"}))
    pasta = ROOT / "dados/licitacoes"
    pasta.mkdir(parents=True, exist_ok=True)
    n = 0
    for k, *_ in SETORES + [OUTROS]:
        L = [y[2] for uf in cada[k].values() for y in sorted(uf, key=lambda y: y[:2])[:POR_UF]]
        for y in L:
            y["t"] = frase(" ".join(y["t"].split()), y["c"], 170)
            y["o"] = nomeia(orgao(y["o"]), y["c"])
        L.sort(key=lambda y: (y["f"], y["l"]))
        n += len(L)
        (pasta / f"{k}.json").write_text(json.dumps(L, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (ROOT / "dados/licitacoes.json").write_text(json.dumps({"atualizado": AGORA.isoformat(timespec="minutes"), "total": len(unicos), "setores": dict(grupos.most_common()),
                                                            "ufs": {k: v for k, v in sorted(ufs.items()) if k}}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"licitações: {len(unicos)} abertas, {n} na página")


if __name__ == "__main__":
    grava(baixa_tudo())
