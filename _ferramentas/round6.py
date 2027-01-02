# -*- coding: utf-8 -*-
"""Rodada 6: os 100 negócios mais afetados pela Reforma Tributária.

Gera a página central /reforma-tributaria-por-setor/ (top 10 em detalhe + lista dos 100)
e uma página por nicho em /reforma-tributaria-por-setor/<slug>/, a partir de:
  _dados/nichos.py               tratamento na LC 214/2025 e notas de impacto por nicho
  _dados/nichos_receita.json     estabelecimentos ativos por CNAE (base CNPJ da Receita)
Também acrescenta "Setores" ao menu, o bloco de autores antes do rodapé em todas as páginas,
o sitemap e o llms.txt. Idempotente.

Uso: python3 _ferramentas/round6.py .
"""

import sys, re, json, math, csv
from pathlib import Path

sys.argv = sys.argv[:2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "_dados"))
import round5 as r5  # noqa: E402  (reaproveita head, CSS, GA, rodapé)
from nichos import NICHOS, REGIMES, GRUPOS  # noqa: E402
from busca_setor import BUSCA, H1, TITULO_TESTE  # noqa: E402  (nome do setor como se digita no Google)
from setores import S  # noqa: E402  (conteúdo próprio de cada setor)
from texto_setor import TEXTO  # noqa: E402  (texto completo dos setores já revisados)
from areas import AREAS  # noqa: E402

ROOT, SITE, esc, wa, write = r5.ROOT, r5.SITE, r5.esc, r5.wa, r5.write
HUB = "reforma-tributaria-por-setor"
HUB_URL = f"{SITE}/{HUB}/"
OG = f"{SITE}/img/capas/{HUB}.jpg"
RELEASE = "dezembro de 2026"
# data da última revisão de conteúdo dos setores: mudar só quando o texto for revisado de verdade
REV, PUB = "2026-12-25", "2026-12-22"
REV_BR = "25/12/2026"
# setores sem texto completo, revisados depois da data geral
REVS = {s: "2026-12-31" for s in ("industria-de-bebidas", "distribuidoras-de-bebidas", "industria-automotiva", "mineracao")}


def rev(n):
    """Data da última revisão do setor: campo rev de texto_setor.py ou a data geral."""
    return TEXTO.get(n["slug"], {}).get("rev", REVS.get(n["slug"], REV))
ALIQ = 0.105  # CBS 10,4% + IBS 0,1% em 2027
UF_NOME = {
    "AC": "Acre",
    "AL": "Alagoas",
    "AP": "Amapá",
    "AM": "Amazonas",
    "BA": "Bahia",
    "CE": "Ceará",
    "DF": "Distrito Federal",
    "ES": "Espírito Santo",
    "GO": "Goiás",
    "MA": "Maranhão",
    "MT": "Mato Grosso",
    "MS": "Mato Grosso do Sul",
    "MG": "Minas Gerais",
    "PA": "Pará",
    "PB": "Paraíba",
    "PR": "Paraná",
    "PE": "Pernambuco",
    "PI": "Piauí",
    "RJ": "Rio de Janeiro",
    "RN": "Rio Grande do Norte",
    "RS": "Rio Grande do Sul",
    "RO": "Rondônia",
    "RR": "Roraima",
    "SC": "Santa Catarina",
    "SP": "São Paulo",
    "SE": "Sergipe",
    "TO": "Tocantins",
}
HOJE_TRIB = {
    "alimentacao": "PIS, Cofins e ICMS (ou ISS, na hospedagem e no turismo)",
    "saude": "PIS, Cofins e ISS (ou ICMS, no comércio de produtos)",
    "educacao": "PIS, Cofins e ISS",
    "profissoes": "PIS, Cofins e ISS",
    "servicos": "PIS, Cofins e ISS",
    "pessoais": "PIS, Cofins e ISS (ou ICMS, na venda de produtos)",
    "tecnologia": "PIS, Cofins e ISS (ou ICMS, em comunicação)",
    "imoveis": "PIS, Cofins e ISS (ou RET, na incorporação)",
    "comercio": "PIS, Cofins e ICMS",
    "industria": "PIS, Cofins, ICMS e IPI",
    "transporte": "PIS, Cofins e ICMS (ou ISS, no transporte municipal e na locação)",
    "agro": "PIS, Cofins e ICMS, com regras próprias para o produtor rural",
    "financeiro": "PIS, Cofins e ISS",
}


SIGLAS = {w.lower(): w for w in ("SaaS", "RH", "TI", "PJ", "CNPJ", "EAD", "EPI", "GLP", "B2B", "ONGs", "TV")}


def low(s):
    """minúsculas sem estragar siglas"""
    return re.sub(r"[\wÀ-ÿ]+", lambda m: SIGLAS.get(m.group(0).lower(), m.group(0).lower()), s)


def br(n):
    return f"{n:,.0f}".replace(",", ".")


def pct(x):
    return f"{x*100:.0f}%".replace(".", ",")


# --------------------------------------------------------------------------
# Dados e índice
# --------------------------------------------------------------------------
REC = json.loads((ROOT / "_dados/nichos_receita.json").read_text(encoding="utf-8"))


def agrega(n):
    t = dict(ativos=0, matrizes=0, simples=0, mei=0, novos_3a=0, uf={})
    for c in n["cnaes"]:
        d = REC.get(c)
        if not d:
            continue
        for k in ("ativos", "matrizes", "simples", "mei", "novos_3a"):
            t[k] += d[k]
        for u, v in d["uf"].items():
            t["uf"][u] = t["uf"].get(u, 0) + v
    t["uf"] = dict(sorted(t["uf"].items(), key=lambda kv: -kv[1]))
    return t


for n in NICHOS:
    if n["slug"] in S:
        n.update(S[n["slug"]]["aj"], muda=S[n["slug"]]["muda"])
    n.update(agrega(n))
    m = max(n["matrizes"], 1)
    n["p_simples"] = n["simples"] / m  # inclui MEI
    n["p_mei"] = n["mei"] / m
    n["p_novos"] = n["novos_3a"] / max(n["ativos"], 1)
    ufs = [u for u in n["uf"] if u in UF_NOME]
    n["top_uf"] = ufs[:3]
    n["p_sp"] = n["uf"].get("SP", 0) / max(n["ativos"], 1)

MAXLOG = math.log10(max(n["ativos"] for n in NICHOS))
for n in NICHOS:
    # exposição: fatia fora do Simples (pagam direto) + Simples (sem MEI) com cliente empresa
    # + MEI com cliente empresa, com peso 0,3 (o MEI segue com valor fixo mensal)
    _s, _m = n["p_simples"], n["p_mei"]
    n["exp"] = 10 * ((1 - _s) + (_s - _m) * n["b2b"] + _m * n["b2b"] * 0.3)
    n["porte"] = 10 * math.log10(max(n["ativos"], 1)) / MAXLOG
    n["indice"] = round(
        10 * (0.4 * n["carga"] + 0.2 * n["exp"] + 0.2 * n["cx"] + 0.2 * n["porte"]), 1
    )

RANK = sorted(
    # conjunto fixo: só quem tem página publicada e conteúdo em setores.py (endereço nunca some do ar)
    [n for n in NICHOS if n["slug"] in S], key=lambda n: (-n["indice"], -n["ativos"])
)
assert len(RANK) == 100
for i, n in enumerate(RANK, 1):
    n["pos"] = i
    n["url"] = f"{HUB_URL}{n['slug']}/"
POR_SLUG = {n["slug"]: n for n in RANK}

# arquivos de dados para o painel e para auditoria
with open(ROOT / "_dados/nichos_ranking.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(
        [
            "posicao",
            "nicho",
            "grupo",
            "regime",
            "cnaes",
            "estabelecimentos_ativos",
            "matrizes",
            "pct_simples",
            "pct_mei",
            "abertos_desde_2024",
            "uf_1",
            "uf_2",
            "uf_3",
            "carga_0a10",
            "exposicao_0a10",
            "complexidade_0a10",
            "porte_0a10",
            "indice",
            "url",
        ]
    )
    for n in RANK:
        w.writerow(
            [
                n["pos"],
                n["nome"],
                GRUPOS[n["grupo"]],
                REGIMES[n["regime"]]["rotulo"],
                " ".join(n["cnaes"]),
                n["ativos"],
                n["matrizes"],
                round(n["p_simples"] * 100, 1),
                round(n["p_mei"] * 100, 1),
                n["novos_3a"],
                *(n["top_uf"] + ["", "", ""])[:3],
                n["carga"],
                round(n["exp"], 1),
                n["cx"],
                round(n["porte"], 1),
                n["indice"],
                n["url"],
            ]
        )
(ROOT / "_dados/nichos_ranking.json").write_text(
    json.dumps(
        [
            {
                k: n[k]
                for k in (
                    "pos",
                    "slug",
                    "nome",
                    "grupo",
                    "regime",
                    "ativos",
                    "matrizes",
                    "p_simples",
                    "p_mei",
                    "novos_3a",
                    "top_uf",
                    "carga",
                    "exp",
                    "cx",
                    "porte",
                    "indice",
                    "url",
                )
            }
            for n in RANK
        ],
        ensure_ascii=False,
        indent=1,
    ),
    encoding="utf-8",
)


# --------------------------------------------------------------------------
# Peças
# --------------------------------------------------------------------------
AREA_NOME = {a["slug"]: a["nome"] for a in AREAS}

CSS = """<style id="r6">
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(132px,1fr));gap:10px;margin:22px 0}
.kpis div{background:#fff;border:1px solid var(--line);border-radius:6px;padding:14px 12px}
.kpis b{display:block;font-family:"Playfair Display",Georgia,serif;font-size:26px;line-height:1.1;color:var(--navy)}
.kpis span{display:block;font-size:14px;color:#4b5563;margin-top:4px;line-height:1.35}
.reg{display:inline-block;font-size:13px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;padding:4px 10px;border-radius:999px;background:#e9eef8;color:#0b1d40}
.cmp td.n,.cmp th.n{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}.ex6{margin:0;min-width:520px}.ex6 .g th{background:#fbf7ec;font-size:14px}.ex6 tfoot th,.ex6 tfoot td{background:#f4ead6;color:#0b1d40}
.lead{font-size:19px;line-height:1.6}
main table.cmp{display:table}.cmp{width:100%;border-collapse:collapse;margin:14px 0 22px;font-size:16px}.cmp th,.cmp td{border:1px solid var(--line);padding:10px 12px;text-align:left;vertical-align:top}.cmp th{background:#f4ead6;color:var(--navy)}
.ofr{background:#fff;border:1px solid var(--line);border-left:4px solid #132a55;border-radius:6px;padding:18px 22px;margin:18px 0}
.ofr ul{padding-left:20px;margin:8px 0}.ofr li{margin:6px 0}
.cta6{background:var(--navy);color:#fff;border-radius:8px;padding:26px 24px;margin:30px 0}
.cta6 h2{color:#fff;margin-top:0}.cta6 p{color:#f4ead6}.cta6 .btn{background:#c89f54;color:#0b1d40;border:0}
.cta6 .alt{color:#fff;margin-left:14px;font-weight:600}
.rel{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:10px;margin:14px 0 26px;padding:0;list-style:none}
.rel a{display:block;background:#fff;border:1px solid var(--line);border-radius:6px;padding:12px 14px;text-decoration:none;color:var(--navy);font-weight:600;line-height:1.35}
.rel a small{display:block;font-weight:400;color:#4b5563;margin-top:4px}
.top10{counter-reset:t;display:grid;gap:16px;margin:20px 0;padding:0;list-style:none}
.top10 li{background:#fff;border:1px solid var(--line);border-top:4px solid #c89f54;border-radius:6px;padding:18px 20px}
.top10 h3{margin:0 0 6px;font-family:"Playfair Display",Georgia,serif;font-size:23px;line-height:1.3}
.top10 h3 a{color:var(--navy);text-decoration:none}.top10 .pos{color:#86662c;margin-right:6px}
.top10 .meta{font-size:15px;color:#4b5563;margin:4px 0 8px}
.rk-wrap{overflow-x:auto;margin:14px 0 26px;-webkit-overflow-scrolling:touch}
.rk{width:100%;border-collapse:collapse;font-size:15px;min-width:640px}.rk th,.rk td{border-bottom:1px solid var(--line);padding:9px 8px;text-align:left}
.rk th{background:#f4ead6;color:var(--navy);position:sticky;top:0}.rk td.n{text-align:right;font-variant-numeric:tabular-nums}.rk th.n{text-align:right}
.rk a{color:var(--navy);font-weight:600}.rk tr.hide{display:none}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.flt{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0}.flt input{flex:1 1 240px;padding:12px 14px;border:1px solid var(--line);border-radius:6px;font-size:16px}
.flt select{padding:12px 10px;border:1px solid var(--line);border-radius:6px;font-size:16px;background:#fff}
.grp{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0 18px;padding:0;list-style:none}.grp a{display:inline-block;padding:8px 12px;border:1px solid var(--line);border-radius:999px;background:#fff;font-size:15px;color:var(--navy);text-decoration:none}
.bar{height:8px;background:#ead7a6;border-radius:4px;overflow:hidden;min-width:60px}.bar i{display:block;height:100%;background:#c89f54}
.autores{border-top:1px solid var(--line);margin:34px auto 0;padding:26px 20px 8px;max-width:1080px}
.autores h2{font-size:15px;letter-spacing:.08em;text-transform:uppercase;color:#4b5563;margin:0 0 14px;font-family:inherit}
.autores .aw{display:flex;flex-wrap:wrap;gap:22px}
.autores .au{display:flex;gap:14px;align-items:center;flex:1 1 300px}
.autores img{width:72px;height:72px;border-radius:50%;object-fit:cover;border:2px solid #c89f54;flex:none}
.autores b{display:block;color:var(--navy,#0b1d40);font-size:17px}.autores span{display:block;font-size:15px;color:#4b5563;line-height:1.4}
@media(max-width:620px){header.top nav{flex-wrap:nowrap!important;overflow-x:auto;white-space:nowrap;-webkit-overflow-scrolling:touch}}
@media(max-width:560px){.lead{font-size:18px}.kpis b{font-size:24px}.cta6 .alt{display:block;margin:12px 0 0}}
.tg{display:inline-block;font-size:12.5px;font-weight:700;line-height:1.3;padding:3px 9px;border-radius:4px;letter-spacing:.01em}
.tg-cheia{background:#fbe9ec;color:#8a0e22}.tg-esp{background:#e9eef8;color:#0b1d40}.tg-red{background:#f4ead6;color:#6b5122}.tg-zero{background:#e6f4ec;color:#15693a}
.lg6{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 6px;padding:0;list-style:none}
.band6{background:#fbf7ec;border:1px solid #ead7a6;border-radius:10px;padding:26px 26px 10px;margin:34px 0}
.band6>h2{margin-top:0}
.band6,.rk-wrap{content-visibility:auto;contain-intrinsic-size:auto 2400px}
.gx{margin:22px 0 18px}.gx h3{font-family:"Playfair Display",Georgia,serif;font-weight:400;font-size:24px;color:#0b1d40;margin:0 0 12px;padding-bottom:8px;border-bottom:2px solid #c89f54;display:flex;align-items:baseline;gap:10px;flex-wrap:wrap}
.gx h3 small{font-family:Inter,system-ui,sans-serif;font-size:13.5px;color:#4b5563}
.cg{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:12px;margin:0;padding:0;list-style:none}
.cg li{display:flex}
.cg a{flex:1;display:flex;flex-direction:column;align-items:flex-start;gap:8px;background:#fff;border:1px solid #ead7a6;border-left:5px solid #cbd5e1;border-radius:6px;padding:14px 16px;text-decoration:none;color:#0b1d40;box-shadow:0 1px 2px rgba(11,29,64,.06);transition:box-shadow .2s,transform .2s}
.cg a:hover,.cg a:focus-visible{box-shadow:0 10px 24px rgba(11,29,64,.14);transform:translateY(-2px)}
.cg b{font-size:16.5px;line-height:1.3}.cg .ps{font-size:13px;font-weight:700;color:#86662c;letter-spacing:.04em}
.cg .tg{margin-top:auto}
.c-cheia a,.top10 li.c-cheia{border-left-color:#8a0e22}.c-esp a,.top10 li.c-esp{border-left-color:#0b1d40}.c-red a,.top10 li.c-red{border-left-color:#c89f54}.c-zero a,.top10 li.c-zero{border-left-color:#1a7a43}
.top10 li{border-top:0!important;border-left:5px solid #8a0e22;box-shadow:0 1px 2px rgba(11,29,64,.06)}
.top10 .meta{display:flex;flex-wrap:wrap;gap:6px 10px;align-items:center}
.rk tbody tr:nth-child(even){background:#fbf7ec}.rk tbody tr:hover{background:#f4ead6}.rk th{font-size:13.5px;line-height:1.3;vertical-align:bottom}
.grp a{border-color:#0b1d40!important;color:#0b1d40!important;font-weight:500}.grp a:hover{background:#0b1d40!important;color:#fff!important}
@media(max-width:560px){.band6{padding:18px 14px 6px;margin:26px -4px}.gx h3{font-size:21px}}
</style>"""


def autores_html(lang="pt"):
    t = {
        "pt": (
            "Quem escreve",
            "Marcos Soléo",
            "Consultor empresarial. Reforma Tributária, planejamento, contratos e preço.",
            "Mariana Ehlers Pinto",
            "Consultora empresarial. Contratos, societário, governança e gestão de risco.",
        ),
        "en": (
            "Written by",
            "Marcos Soléo",
            "Business consultant. Brazil's tax reform, planning, contracts and pricing.",
            "Mariana Ehlers Pinto",
            "Business consultant. Contracts, corporate matters, governance and risk management.",
        ),
        "es": (
            "Quién escribe",
            "Marcos Soléo",
            "Consultor empresarial. Reforma tributaria, planificación, contratos y precios.",
            "Mariana Ehlers Pinto",
            "Consultora empresarial. Contratos, sociedades, gobernanza y gestión de riesgos.",
        ),
    }[lang]
    return (
        f'<section class="autores" aria-label="{t[0]}" data-r6><h2>{t[0]}</h2><div class="aw">'
        f'<div class="au"><img src="/img/autores/marcos-soleo-160.webp" width="72" height="72" alt="{t[1]}" loading="lazy" decoding="async">'
        f"<p><b>{t[1]}</b><span>{t[2]}</span></p></div>"
        f'<div class="au"><img src="/img/autores/mariana-ehlers-160.webp" width="72" height="72" alt="{t[3]}" loading="lazy" decoding="async">'
        f"<p><b>{t[3]}</b><span>{t[4]}</span></p></div></div></section>"
    )


AUTHORS_LD = [
    {
        "@type": "Person",
        "@id": f"{SITE}/sobre/#marcos",
        "name": "Marcos Soléo",
        "jobTitle": "Consultor empresarial",
        "url": f"{SITE}/sobre/",
        "image": f"{SITE}/img/autores/marcos-soleo.jpg",
        "worksFor": {"@id": f"{SITE}/#org"},
    },
    {
        "@type": "Person",
        "@id": f"{SITE}/sobre/#mariana",
        "name": "Mariana Ehlers Pinto",
        "jobTitle": "Consultora empresarial",
        "image": f"{SITE}/img/autores/mariana-ehlers.jpg",
        "worksFor": {"@id": f"{SITE}/#org"},
    },
]

# o rodapé do template já traz o CSS de autores via <style id="r6">; nas páginas antigas o CSS vai junto do bloco
AUTORES_CSS_MIN = (
    re.search(r"(\.autores\{.*?)\n@media", CSS, re.S).group(1)
    + "@media(max-width:620px){header.top nav{flex-wrap:nowrap!important;overflow-x:auto;white-space:nowrap;-webkit-overflow-scrolling:touch}}"
)


def head6(title, desc, url, ld):
    h = r5.head(title, desc, url, OG, "article", ld, ads=True)
    return h.replace("</head>", CSS + "</head>", 1)


def trib_hoje(n):
    return TEXTO.get(n["slug"], {}).get("hoje") or HOJE_TRIB[n["grupo"]]


def depois(n):
    r = n["regime"]
    if r == "seletivo":
        return "CBS e IBS pela alíquota padrão, mais Imposto Seletivo sobre os produtos listados"
    if r == "combustiveis":
        return "CBS e IBS monofásicos no combustível (alíquota fixa por litro) e regra geral no resto"
    return f"CBS e IBS, {REGIMES[r]['rotulo'][0].lower()}{REGIMES[r]['rotulo'][1:]}"


def kpis(n):
    ufs = ", ".join(n["top_uf"])
    return (
        '<div class="kpis">'
        f'<div><b>{n["pos"]}º</b><span>de 100 no Índice de impacto da Soléo Consultoria Empresarial ({str(n["indice"]).replace(".", ",")} de 100)</span></div>'
        f'<div><b>{br(n["ativos"])}</b><span>estabelecimentos ativos no Brasil</span></div>'
        f'<div><b>{pct(n["p_simples"])}</b><span>das empresas no Simples Nacional (MEI: {pct(n["p_mei"])})</span></div>'
        f'<div><b>{br(n["novos_3a"])}</b><span>abertos desde janeiro de 2024</span></div>'
        f"<div><b>{ufs}</b><span>estados com mais estabelecimentos</span></div>"
        "</div>"
    )


def reais(v):
    return ("−" if v < -0.5 else "") + "R$ " + br(abs(round(v)))


def dec(x, c=2):
    return f"{x:.{c}f}".rstrip("0").rstrip(".").replace(".", ",")


def conta(ex):
    """Débitos, créditos e saldo do mês de exemplo, com as alíquotas de 2027."""
    f = lambda v, r: v * ALIQ * (1 - r)  # noqa: E731
    rec, com = sum(v for _, v, _ in ex["itens"]), sum(v for _, v, _ in ex["compras"])
    deb, cre = sum(f(v, r) for _, v, r in ex["itens"]), sum(f(v, r) for _, v, r in ex["compras"])
    fora = ex["fora"][0] if ex.get("fora") else 0  # vendas que hoje já têm PIS e Cofins zerados
    hoje = {"p": (rec - fora) * 0.0365, "r": 0.0925 * (rec - fora - com), None: None}[ex["hoje"]]
    return f, rec, com, deb, cre, deb - cre, hoje


def tabela_conta(n, titulo=""):
    """Tabela da conta do mês. Com título, sai numerada, com subtotais e fonte (textos revisados)."""
    ex = S[n["slug"]]["ex"]
    f, rec, com, deb, cre, saldo, _ = conta(ex)
    lin = lambda r: "".join(  # noqa: E731
        f'<tr><td>{esc(t)}</td><td class="n">{reais(v)}</td><td class="n">{dec(ALIQ * (1 - x) * 100)}%</td><td class="n">{reais(f(v, x))}</td></tr>'
        for t, v, x in r
    )
    sub = lambda t, v, i: f'<tr><th scope="row">{t}</th><th class="n">{reais(v)}</th><th></th><th class="n">{reais(i)}</th></tr>' if titulo else ""  # noqa: E731
    res = ("Imposto a recolher no mês", saldo) if saldo >= 0 else ("Crédito que sobra no mês", -saldo)
    return (
        (f'<p class="lg7" id="tabela-1"><b>Tabela 1 – {esc(titulo)}</b></p>' if titulo else "")
        + '<div class="rk-wrap"><table class="cmp ex6"><thead><tr><th scope="col">Item</th><th class="n" scope="col">Valor sem imposto</th><th class="n" scope="col">Alíquota</th><th class="n" scope="col">CBS + IBS</th></tr></thead><tbody>'
        f'<tr class="g"><th colspan="4" scope="rowgroup">Vendas (débito)</th></tr>{lin(ex["itens"])}{sub("Total do débito", rec, deb)}'
        f'<tr class="g"><th colspan="4" scope="rowgroup">Compras (crédito)</th></tr>{lin(ex["compras"])}{sub("Total do crédito", com, cre)}'
        f'</tbody><tfoot><tr><th scope="row" colspan="3">{res[0]}</th><td class="n"><b>{reais(res[1])}</b></td></tr></tfoot></table></div>'
        + ('<p class="ft7">Fonte: elaboração própria, com valores hipotéticos e alíquotas de Brasil (2025).</p>' if titulo else "")
    )


def hoje_txt(ex):
    hoje = conta(ex)[-1]
    if hoje is None:
        return ""
    reg = "3,65% sobre a receita, no lucro presumido" if ex["hoje"] == "p" else "9,25% com crédito das compras, no lucro real"
    if ex.get("fora"):
        reg += f", sem contar {reais(ex['fora'][0])} de {ex['fora'][1]}, que hoje não pagam essas contribuições na venda"
    return f" Hoje, a mesma empresa paga cerca de <b>{reais(hoje)}</b> de PIS e Cofins ({reg}). ICMS e ISS não entram na comparação, porque só começam a cair em 2029."


def exemplo_html(n):
    ex = S[n["slug"]]["ex"]
    comp = hoje_txt(ex)
    rot = " ".join(t for t, _, _ in ex["compras"]).lower()
    notas = []
    if "aluguel" in rot or "coworking" in rot:
        notas.append("O aluguel só gera crédito quando o locador é contribuinte de CBS e IBS e destaca o imposto (LC 214/2025, arts. 47 e 261).")
    prop = [w for w, rx in (("combustível", r"combustível"), ("seguro", r"\bseguros?\b"), ("taxa de cartão ou de banco", r"cartão|bancos"), ("contador", r"\bcontador\b(?!.*redução de 30%)")) if re.search(rx, rot)]
    if prop:
        itens = prop[0] if len(prop) == 1 else ", ".join(prop[:-1]) + " e " + prop[-1]
        notas.append(f"Para simplificar, {itens} {'entra' if len(prop) == 1 else 'entram'} pela alíquota padrão, mas {'tem regra própria' if len(prop) == 1 else 'têm regras próprias'}: na apuração vale o valor que vier na nota.")
    nota = f'<p>{" ".join(notas)}</p>' if notas else ""
    return (
        "<h2>A conta de um mês, com números</h2>"
        "<p>Empresa hipotética no regime regular, com as alíquotas de 2027 (CBS de 10,4% e IBS de 0,1%). Troque pelos seus valores.</p>"
        + tabela_conta(n)
        + f'<p>{comp} {esc(ex["obs"])}</p>'.replace("<p> ", "<p>")
        + nota
    )


def tabela_propria(t, num=1):
    """Tabela numerada de texto_setor.py ou de artigo: primeira coluna de texto, as outras de valores; total é opcional.
    Sem nenhum número no começo das células, as colunas são de texto e quebram linha."""
    num_ = any(re.match(r"[−-]?(R\$ ?)?\d", v) for r in t["linhas"] for v in r[1:])
    # coluna só de texto, sem célula numérica, fica à esquerda e quebra linha
    txt_ = {i for i in range(1, len(t["cab"])) if any(re.search(r"[A-Za-zÀ-ú]{4}", str(r[i])) for r in t["linhas"]) and not any(re.match(r"[−+-]?[\d.,]+(%| mil)?$", str(r[i])) for r in t["linhas"])}
    cel = lambda r, k, i: f'<{k}{" class=" + chr(34) + "n" + chr(34) if i and num_ and i not in txt_ else ""}{" scope=" + chr(34) + "col" + chr(34) if k == "th" else ""}>{esc(r[i])}</{k}>'  # noqa: E731
    lin = lambda r: "<tr>" + "".join(cel(r, "td", i) for i in range(len(r))) + "</tr>"  # noqa: E731
    tot = t.get("total")
    pe = f'<tfoot><tr><th scope="row">{esc(tot[0])}</th>' + "".join(f'<td class="n"><b>{esc(v)}</b></td>' for v in tot[1:]) + "</tr></tfoot>" if tot else ""
    return (
        f'<p class="lg7" id="tabela-{num}"><b>Tabela {num} – {esc(t["titulo"])}</b></p>'
        '<div class="rk-wrap"><table class="cmp ex6 tp7"><thead><tr>' + "".join(cel(t["cab"], "th", i) for i in range(len(t["cab"])))
        + "</tr></thead><tbody>" + "".join(lin(r) for r in t["linhas"])
        + f'</tbody>{pe}</table></div><p class="ft7">Fonte: {esc(t["fonte"])}</p>'
    )


def md7(p):
    p = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", re.sub(r"\[([^\]]+)\]\((\S+?)\)", r'<a href="\2">\1</a>', esc(p)))
    p = re.sub(r"&lt;(https://\S+?)&gt;", r'<a href="\1" target="_blank" rel="noopener">\1</a>', p)
    return p.replace("R$ ", "R$\u00a0")


def grafico_linhas(g, num=1):
    """Linhas prontas de texto_setor.py ou de artigo, com valor nos pontos rotulados.
    rot = como ler x e y no texto alternativo; um ponto pode trazer (dx, dy, âncora) do rótulo."""
    W, H, L, T, B = 440, 300, g.get("esq", 50), 22, 250  # esq: margem do eixo y, maior para número longo
    bx = str if g.get("anos") else lambda v: br(v) if v == int(v) else str(v).replace(".", ",")  # ano sem ponto de milhar; decimal com vírgula
    ex, ey = g["eixo_x"], g["eixo_y"]
    X = lambda v: round(L + 12 + (v - ex[0]) / (ex[-1] - ex[0]) * (W - L - 44), 1)  # noqa: E731
    Y = lambda v: round(B - (v - ey[0]) / (ey[-1] - ey[0]) * (B - T), 1)  # noqa: E731
    s = "".join(f'<path class="g" d="M{L} {Y(v)}H{W - 8}"/><text x="{L - 7}" y="{Y(v) + 4}" text-anchor="end">{br(v)}</text>' for v in ey)
    s += "".join(f'<text x="{X(v)}" y="{B + 20}" text-anchor="middle">{bx(v)}</text>' for v in ex)
    ax, ay = g.get("alt", ("preço", "imposto"))
    rx, ry = g.get("rot", (ax + " de R$ {}", ay + " de R$ {}"))
    alt = []
    for nome, cl, reta, pts in g["linhas"]:
        s += f'<path class="{cl}" d="M' + "L".join(f"{X(a)} {Y(b)}" for a, b in reta) + '"/>'
        for a, b, *d in pts:
            dx, dy, anc = d[0] if d else (-9, -9 if cl == "l" else 20, "end")
            bola = f'<circle cx="{X(a)}" cy="{Y(b)}" r="5"><title>{esc(nome)}: {rx.format(bx(a))}, {ry.format(br(b))}</title></circle>' if cl == "l" else ""
            s += f'{bola}<text class="{"v" if cl == "l" else ""}" x="{round(X(a) + dx, 1)}" y="{round(Y(b) + dy, 1)}" text-anchor="{anc}">{br(b)}</text>'
        alt.append(f"{nome}: " + "; ".join(f"{rx.format(bx(a))}, {ry.format(br(b))}" for a, b, *_ in pts))
    leg = "".join(f'<span class="k7 {cl}">{esc(nome)}</span>' for nome, cl, _, _ in g["linhas"])
    return (f'<figure class="gf7" id="grafico-{num}"><figcaption><b>Gráfico {num} – {esc(g["titulo"])}</b><span>{esc(g["sub"])}</span><span class="kg7">{leg}</span></figcaption>'
            f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(g["titulo"])}. {esc(". ".join(alt))}">{s}<text x="{(L + W) / 2}" y="{H - 6}" text-anchor="middle">{esc(g["x"])}</text></svg>'
            f'<p class="ft7">Fonte: {esc(g.get("fonte", "elaboração própria, com as premissas da Tabela 1."))}</p></figure>')


def grafico_html(n):
    """Saldo do mês conforme o custo de uma compra, calculado com a mesma conta da tabela."""
    g, ex = TEXTO[n["slug"]]["grafico"], S[n["slug"]]["ex"]
    if "linhas" in g:
        return grafico_linhas(g)
    base = conta(ex)[5]
    _, c0, red = ex["compras"][g["compra"]]
    val = lambda c: base + (c0 - c) * ALIQ * (1 - red)  # noqa: E731
    W, H, L, T, B = 440, 300, 50, 14, 250
    ys = [val(g["de"]), val(g["ate"])] + ([g["ref"][1]] if g.get("ref") else [])
    lo, hi = min(ys) // 1000 * 1000, -(-max(ys) // 1000) * 1000
    X = lambda c: round(L + 12 + (c - g["de"]) / (g["ate"] - g["de"]) * (W - L - 34), 1)  # noqa: E731
    Y = lambda v: round(B - (v - lo) / (hi - lo) * (B - T), 1)  # noqa: E731
    s = "".join(f'<path class="g" d="M{L} {Y(v)}H{W - 8}"/><text x="{L - 7}" y="{Y(v) + 4}" text-anchor="end">{br(v)}</text>' for v in range(int(lo), int(hi) + 1, 1000))
    s += "".join(f'<text x="{X(c)}" y="{B + 20}" text-anchor="middle">{br(c)}</text>' for c in range(g["de"], g["ate"] + 1, g["passo"]))
    if g.get("ref"):
        s += f'<path class="r" d="M{L} {Y(g["ref"][1])}H{W - 8}"/><text x="{W - 10}" y="{Y(g["ref"][1]) - 7}" text-anchor="end">{esc(g["ref"][0])}: {br(g["ref"][1])}</text>'
    s += f'<path class="l" d="M{X(g["de"])} {Y(val(g["de"]))}L{X(g["ate"])} {Y(val(g["ate"]))}"/>'
    for c in g["pontos"]:
        d = (-8, 18, "end") if g.get("ref") and abs(val(c) - g["ref"][1]) < (hi - lo) * .05 else (8, -8, "start")
        s += f'<circle cx="{X(c)}" cy="{Y(val(c))}" r="5"><title>Custo de R$ {br(c)}: imposto de R$ {br(val(c))}</title></circle><text class="v" x="{X(c) + d[0]}" y="{Y(val(c)) + d[1]}" text-anchor="{d[2]}">{br(val(c))}</text>'
    alt = "; ".join(f"custo de R$ {br(c)}, imposto de R$ {br(val(c))}" for c in g["pontos"])
    return (f'<figure class="gf7" id="grafico-1"><figcaption><b>Gráfico 1 – {esc(g["titulo"])}</b><span>CBS e IBS a recolher no mês (R$)</span></figcaption>'
            f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(g["titulo"])}: {alt}">{s}<text x="{(L + W) / 2}" y="{H - 6}" text-anchor="middle">{esc(g["x"])}</text></svg>'
            '<p class="ft7">Fonte: elaboração própria, com os dados da Tabela 1.</p></figure>')


CSS7 = """<style id="tx7">.lg7{margin:22px 0 0;text-align:left!important}.lg7+.rk-wrap{margin:8px 0 6px;content-visibility:visible}
main p.ft7{font:14px/1.5 "Source Sans 3",system-ui,sans-serif!important;color:var(--t2);margin:4px 0 24px;text-align:left!important}
.gf7{margin:22px 0}.gf7 figcaption b{display:block;text-align:left}.gf7 figcaption span{display:block;font-size:14.5px;color:var(--t2);margin-top:3px}
.gf7 svg{display:block;width:100%;max-width:620px;height:auto;margin:10px 0 4px}.gf7 text{font:13px "Source Sans 3",system-ui,sans-serif;fill:var(--t2)}.gf7 .v{font-weight:700;fill:var(--tf)}
.gf7 path{fill:none}.gf7 .g{stroke:var(--lin);stroke-width:1}.gf7 .r{stroke:var(--to);stroke-width:2;stroke-dasharray:6 4}.gf7 .l{stroke:var(--tf);stroke-width:2.5}.gf7 circle{fill:var(--tf);stroke:var(--sup);stroke-width:2}
.kg7{display:flex!important;flex-wrap:wrap;gap:4px 18px}.k7{display:inline-flex!important;align-items:center;gap:7px}.k7::before{content:"";width:24px;border-top:3px solid var(--tf)}.k7.r::before{border-top:2px dashed var(--to)}
@media(max-width:620px){main table.tp7{min-width:0!important;font-size:15px}main .tp7 th,main .tp7 td{padding:9px 8px;min-width:0}}main .tp7 thead th{white-space:normal!important}
.rf7{padding-left:20px;font-size:15px}.rf7 li{margin:8px 0;text-align:left;overflow-wrap:anywhere}</style>"""


def texto_html(n):
    """Partes do texto revisado, na ordem de texto_setor.py; o próximo passo vem depois da conclusão."""
    x = TEXTO[n["slug"]]
    saldo = reais(abs(conta(S[n["slug"]]["ex"])[5])).replace("R$", "").strip("\u00a0 ")
    propria = isinstance(x["tabela"], dict)
    if saldo not in (str(x["tabela"]["linhas"]) if propria else x["resumo"]):
        sys.exit(f"texto_setor.py {n['slug']}: o {'texto da tabela' if propria else 'resumo'} não traz o saldo da conta ({saldo})")
    peca = {"{tabela}": lambda: tabela_propria(x["tabela"]) if propria else tabela_conta(n, x["tabela"]), "{grafico}": lambda: grafico_html(n)}
    return (
        "".join(f"<h2>{esc(h)}</h2>" + "".join(peca[p]() if p in peca else f"<p>{md7(p)}</p>" for p in ps) for h, ps in x["partes"])
        + passo_html(n)
        + '<h2>Fontes consultadas</h2><ul class="rf7">' + "".join(f"<li>{md7(r)}</li>" for r in x["refs"]) + "</ul>"
        + "<h2>O que você paga hoje e o que muda até 2033</h2><p class=\"lg7\"><b>Tabela 2 – Tributos sobre a venda, antes e durante a transição</b></p>"
    )


def conta_sim(n):
    """Totais do exemplo do setor para o simulador: vendas, alíquota média, compras, alíquota média das compras (sem imposto, em %)."""
    f, rec, com, deb, cre, saldo, hoje = conta(S[n["slug"]]["ex"])
    return [rec, round(deb / rec * 100, 6), com, round(cre / com * 100, 6) if com else 0, low(n["nome"])]


def passo_html(n):
    """Único próximo passo no meio da página: a mesma conta, com os valores da empresa do leitor."""
    return (
        '<p class="px18"><b>E com os números da sua empresa?</b> O simulador abre com os valores deste exemplo. Troque pelos seus e veja o imposto do mês. '
        f'<a class="btn" href="{SITE}/simulador-cbs-ibs/#conta-{n["slug"]}" data-c11="setor-conta">Refazer a conta com meus valores</a></p>'
    )


def patch_simulador():
    """O endereço /simulador-cbs-ibs/#conta-<setor> preenche o simulador com o exemplo da página do setor."""
    p = ROOT / "simulador-cbs-ibs/index.html"
    t = re.sub(r"<!--sc18-->.*?<!--/sc18-->", "", p.read_text(encoding="utf-8"), flags=re.S)
    dados = json.dumps({f"conta-{n['slug']}": conta_sim(n) for n in RANK}, ensure_ascii=False, separators=(",", ":"))
    js = (
        "<!--sc18--><script>(function(){var D=" + dados + ";"
        "function ab(){var k=location.hash.slice(1),v=D.hasOwnProperty(k)&&D[k],g=function(i){return document.getElementById(i)},f=document.querySelector('form.sim');if(!v||!f)return;"
        "var q=v[1]/10.5,r={1:'0',0.7:'30',0.4:'60'}[Math.round(q*1e4)/1e4],c=r===undefined;"
        "g('rg').value='reg';g('sc').value=c?'custom':'2027';g('rd').value=c?'0':r;"
        "g('cbs').value=c?+(10.4*q).toFixed(6):10.4;g('ibs').value=c?+(.1*q).toFixed(6):.1;"
        "g('rev').value=v[0];g('pur').value=v[2];g('pr').value=+v[3].toFixed(6);g('pc').value='';"
        "g('rev').dispatchEvent(new Event('input'));"
        "var a=g('av18')||document.createElement('p');a.id='av18';a.className='note';a.textContent='Valores do exemplo do setor: '+v[4]+'. '+(c?'As alíquotas são a média das vendas do exemplo. ':'')+'Troque pelos da sua empresa. ';"
        "var l=document.createElement('a');l.href='/reforma-tributaria-por-setor/'+k.slice(6)+'/';l.textContent='Voltar à página do setor';a.appendChild(l);"
        "f.parentNode.insertBefore(a,f);a.scrollIntoView({block:'center'})}"
        "ab();addEventListener('hashchange',ab)})()</script><!--/sc18-->"
    )
    i = t.index("</script>", t.index("$('rs').addEventListener")) + len("</script>")
    p.write_text(t[:i] + js + t[i:], encoding="utf-8")


def faq_n(n):
    ex = S[n["slug"]]
    return [(p, esc(r)) for p, r in ex["faq"]] + [
        (
            "Quantas empresas do setor existem no Brasil?",
            f"São {br(n['ativos'])} estabelecimentos ativos na base CNPJ da Receita Federal ({RELEASE}), na atividade principal CNAE {', '.join(n['cnaes'][:6])}. "
            f"No Simples Nacional estão {pct(n['p_simples'])} das empresas, já contando os MEI, que são {pct(n['p_mei'])}. "
            f"{UF_NOME[n['top_uf'][0]]}, {UF_NOME[n['top_uf'][1]]} e {UF_NOME[n['top_uf'][2]]} concentram o maior número.",
        )
    ]


def relacionados(n):
    mesmo = [x for x in RANK if x["grupo"] == n["grupo"] and x is not n]
    mesmo.sort(key=lambda x: abs(x["pos"] - n["pos"]))
    viz = [
        x
        for x in RANK
        if x is not n and x not in mesmo[:4] and abs(x["pos"] - n["pos"]) <= 3
    ]
    sel = mesmo[:4] + viz[:2]
    return "".join(
        f'<li><a href="{x["url"]}">{esc(x["nome"])}<small>{x["pos"]}º no índice · {esc(REGIMES[x["regime"]]["rotulo"])}</small></a></li>'
        for x in sel
    )


ARTIGOS_REL = {
    "imoveis": (
        "reforma-tributaria-aluguel-venda-imoveis",
        "Guia: reforma tributária no aluguel, na venda e na construção de imóveis",
    ),
    "combustiveis": (
        "reforma-tributaria-postos-de-combustiveis",
        "Guia: reforma tributária nos postos de combustíveis",
    ),
}


# assuntos fora da reforma que mais têm busca no Google, ligados só aos setores em que fazem sentido
FAMILIA = {"holdings", "locacao-de-imoveis-proprios", "compra-e-venda-de-imoveis-e-loteadoras", "incorporadoras"}
MARCA = {
    "restaurantes", "bares", "lanchonetes", "padarias", "industria-de-bebidas", "industria-de-alimentos", "clinicas-de-estetica", "academias",
    "cursos-livres-e-treinamentos", "cursos-de-idiomas", "marketing-e-publicidade", "saloes-de-beleza", "pet-shops", "software-e-saas", "lojas-de-roupas",
    "lojas-de-calcados", "moveis-e-decoracao", "cosmeticos-e-perfumaria", "joalherias-e-oticas", "e-commerce", "confeccoes", "industria-de-moveis",
    "industria-quimica-e-cosmeticos", "industria-textil", "industria-de-calcados", "produtoras-audiovisuais",
}
SEM_EQUIPE = {"holdings", "locacao-de-imoveis-proprios", "representantes-comerciais", "factoring-e-securitizadoras", "coworking-e-escritorios", "energia-eletrica-e-gas"}


def leitura(n):
    links = []
    if n["regime"] in ARTIGOS_REL:
        s, t = ARTIGOS_REL[n["regime"]]
        links.append((f"{SITE}/artigos/{s}/", t))
    if n["grupo"] in (
        "servicos",
        "profissoes",
        "pessoais",
        "tecnologia",
        "saude",
        "educacao",
    ):
        links.append(
            (
                f"{SITE}/artigos/reforma-tributaria-prestadores-de-servicos/",
                "Guia: reforma tributária para prestadores de serviços",
            )
        )
    if n["p_simples"] >= 0.4:
        links.append(
            (
                f"{SITE}/artigos/reforma-tributaria-simples-nacional-o-que-muda/",
                "Simples Nacional na reforma: o que muda e a decisão de março",
            )
        )
    links.append(
        (
            f"{SITE}/artigos/split-payment-reforma-tributaria-quando-comeca/",
            "Split payment: quando começa e o que muda no caixa",
        )
    )
    links.append(
        (
            f"{SITE}/artigos/como-precificar-com-cbs-e-ibs/",
            "Como precificar com CBS e IBS",
        )
    )
    links.append((f"{SITE}/simulador-cbs-ibs/", "Simulador de CBS e IBS"))
    extra = []
    if n["slug"] == "comercio-de-veiculos-usados":
        extra.append(("impostos-revenda-de-veiculos-usados", "Impostos na revenda de usados: Simples ou lucro presumido"))
    if n["regime"] == "agro" or n["slug"] in FAMILIA:
        extra.append(("holding-familiar-o-que-e-como-funciona", "Holding familiar: o que é e quando compensa"))
    if n["slug"] in MARCA:
        extra.append(("registro-de-marca-no-inpi-passo-a-passo", "Registro de marca no INPI, passo a passo"))
    if n["slug"] in SEM_EQUIPE:
        extra.append(("planejamento-tributario-2027-empresas", "Planejamento tributário para 2027: o que revisar"))
    else:
        extra.append(("escala-5x2-o-que-muda-na-empresa", "Escala 5x2: turnos, custo e o que conferir até março"))
    extra.append(("reforma-tributaria-2027-o-que-muda", "Reforma tributária em 2027, mês a mês"))
    return "".join(f'<li><a href="{u}">{esc(t)}</a></li>' for u, t in links[:5] + [(f"{SITE}/artigos/{s}/", x) for s, x in extra[:2]])


def page_nicho(n):
    nm = n["nome"]
    url = n["url"]
    reg = REGIMES[n["regime"]]
    q = BUSCA[n["slug"]]
    title = next(
        c
        for c in (
            f"Reforma Tributária para {q}: o que muda em 2027",
            f"Reforma Tributária para {q}: o que muda",
            f"Reforma Tributária para {q} em 2027",
            f"Reforma Tributária para {q}",
        )
        if len(c) <= 62
    )
    title = TITULO_TESTE.get(n["slug"], title)
    fim = f"{n['pos']}º entre os 100 mais afetados."
    Q, regra = q[0].upper() + q[1:], reg["rotulo"].lower()
    desc = next(d for d in (
        f"{Q} na Reforma Tributária: {regra}. Veja uma conta de exemplo, os créditos, a opção do Simples e o que fazer até março. {fim}",
        f"{Q} na Reforma Tributária: {regra}. Veja a conta de exemplo, os créditos e o que fazer até março. {fim}",
        f"{Q} na Reforma Tributária: {regra}. Conta de exemplo, créditos e Simples. {fim}",
        f"{Q}: {regra}. Conta de exemplo, créditos e Simples. {fim}",
        f"{Q} na Reforma Tributária: conta de exemplo, créditos, Simples e o que fazer até março. {fim}",
    ) if len(d) <= 158)

    faq = faq_n(n)
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Article",
                "headline": f"Reforma Tributária para {nm}: o que muda em 2027",
                "description": desc,
                "inLanguage": "pt-BR",
                "datePublished": PUB,
                "dateModified": rev(n),
                "mainEntityOfPage": url,
                "image": OG,
                "author": [{"@id": a["@id"]} for a in AUTHORS_LD],
                "publisher": {"@id": f"{SITE}/#org"},
                "about": {
                    "@type": "Thing",
                    "name": f"Reforma Tributária no setor de {low(nm)}",
                },
                "isPartOf": {"@type": "CollectionPage", "@id": HUB_URL},
            },
            *AUTHORS_LD,
            r5.ORG,
            {
                "@type": "Service",
                "name": f"Consultoria em Reforma Tributária para {low(nm)}",
                "serviceType": "Consultoria em Reforma Tributária",
                "provider": {"@id": f"{SITE}/#org"},
                "areaServed": "BR",
                "url": url,
                "audience": {"@type": "BusinessAudience", "audienceType": nm},
            },
            r5.crumbs_ld(
                ("Início", f"{SITE}/"),
                ("Reforma Tributária por setor", HUB_URL),
                (nm, url),
            ),
            r5.faq_ld(faq),
        ],
    }
    msg = f"Olá! Tenho um negócio de {low(nm)} e quero entender o impacto da Reforma Tributária. (página do setor, {n['pos']}º)"
    prox = r5.PROXIMAS[0] if r5.PROXIMAS else None
    aula = ""
    if prox:
        d = r5.parse(prox["inicio"])
        aula = f' <a class="alt" href="{SITE}/aulas/#{prox["id"]}">Ou venha à aula gratuita de {d:%d/%m} →</a>'
    ex, tx = S[n["slug"]], TEXTO.get(n["slug"])
    simples = (
        f"<p><b>Está no Simples?</b> {pct(n['p_simples'])} das empresas do setor estão. A escolha entre manter tudo no DAS ou recolher CBS e IBS por fora no segundo semestre é feita de 1º a 31 de março de 2027. "
        f'<a href="{SITE}/artigos/reforma-tributaria-simples-nacional-o-que-muda/">Veja quando cada opção compensa</a>.</p>'
        if n["p_simples"] >= 0.4 else ""
    )
    body = (
        f'<main class="wrap"><nav class="crumbs" aria-label="Trilha"><a href="{SITE}/">Início</a> › <a href="{HUB_URL}">Reforma Tributária por setor</a> › {esc(nm)}</nav>'
        f'<article><p><span class="reg">{esc(reg["rotulo"])}</span></p>'
        f"<h1>Reforma Tributária para {esc(H1.get(n["slug"]) or (low(nm) if nm[0].isupper() and not nm.isupper() else nm)).replace("e-commerce", '<span style="white-space:nowrap">e-commerce</span>')}: o que muda em 2027</h1>"
        f'<p class="meta">Por Marcos Soléo e Mariana Ehlers Pinto · Atualizado em {"/".join(reversed(rev(n).split("-")))}</p>'
        f'<p class="lead">{md7(tx["resumo"]) if tx else esc(n["muda"])}</p>'
        + kpis(n)
        + (texto_html(n) if tx else "<h2>As regras que decidem o seu imposto</h2>"
        + "".join(f"<h3>{esc(a)}</h3><p>{esc(b)}</p>" for a, b in ex["regras"]))
        + f'<table class="cmp"><thead><tr><th scope="col">Hoje</th><th scope="col">Na transição, de 2027 a 2033</th></tr></thead>'
        f"<tbody><tr><td>{esc(trib_hoje(n))}</td><td>{esc(depois(n))}</td></tr></tbody></table>"
        f'<p class="note"><b>Base legal:</b> {esc(reg["artigos"])}, com as mudanças da LC 227/2026 e da LC 242/2026.</p>'
        + ((f"<p>{hoje_txt(ex['ex']).strip()}</p>" if hoje_txt(ex["ex"]) else "") if tx else exemplo_html(n) + passo_html(n))
        + simples
        + f'<p><b>Datas.</b> {"" if (tx or {}).get("hoje") else "PIS e Cofins valem até o fim de fevereiro. "}A CBS começa em 1º de março de 2027, por acordo homologado no STF que ainda vai ao plenário. ICMS e ISS caem de 2029 a 2032 e acabam em 2033. <a href="{SITE}/artigos/cronograma-reforma-tributaria-2026-2033/">Cronograma completo</a>.</p>'
        + r5.ad("2386684593")
        + f"<h2>{esc((tx or {}).get('alem_h', 'Além do imposto: o que mais tira dinheiro do setor'))}</h2>"
        + "".join(
            f'<h3>{esc(a)}</h3><p>{esc(b)} <a href="{SITE}/areas-de-atuacao/{c}/">Ver {esc(AREA_NOME[c])}</a>.</p>'
            for a, b, c in ex["alem"]
        )
        + f'<section class="cta6"><h2>{esc(n["dor"])}</h2><p>Conte o seu caso em uma triagem rápida pelo WhatsApp. '
        f"Você recebe o caminho para a sua empresa e, se fizer sentido, uma proposta com escopo e prazo.</p>"
        f'<a class="btn" href="{wa(msg)}" target="_blank" rel="noopener" data-ev="wa_setor">Fale conosco no WhatsApp</a>{aula}</section>'
        + r5.faq_html(faq)
        + r5.ad("6022356477")
        + f"<h2>Para ler a seguir</h2><ul>{leitura(n)}</ul>"
        + f'<h2>Setores parecidos</h2><ul class="rel">{relacionados(n)}</ul>'
        + f'<p><a href="{HUB_URL}">← Ver os 100 negócios mais afetados</a> · <a href="{SITE}/servicos/">Serviços</a> · <a href="{SITE}/monte-seu-pacote/">Monte seu pacote</a></p>'
        "</article></main>"
    )
    return head6(title, desc, url, ld).replace("</head>", CSS7 + "</head>" if tx else "</head>", 1) + body + autores_html() + r5.FOOTER


CAT = {
    "geral": "cheia", "seletivo": "cheia",
    "red30": "red", "red60": "red", "red60parcial": "red", "transp40": "red", "agro": "red",
    "zero": "zero",
    "red40": "esp", "imoveis": "esp", "financeiro": "esp", "saude_planos": "esp", "combustiveis": "esp",
}
CAT_NOME = {"cheia": "Carga cheia", "esp": "Regime específico", "red": "Redução de alíquota", "zero": "Alíquota zero em parte"}


def tag(n):
    c = CAT.get(n["regime"], "cheia")
    return f'<span class="tg tg-{c}">{esc(REGIMES[n["regime"]]["rotulo"])}</span>'


def row(n):
    return (
        f'<tr data-g="{n["grupo"]}" data-t="{esc((n["nome"] + " " + GRUPOS[n["grupo"]]).lower())}"><td class="n">{n["pos"]}</td>'
        f'<td><a href="{n["url"]}">{esc(n["nome"])}</a></td><td>{tag(n)}</td>'
        f'<td class="n">{br(n["ativos"])}</td><td class="n">{pct(n["p_simples"])}</td><td class="n">{pct(n["p_mei"])}</td>'
        f'<td class="n">{str(n["indice"]).replace(".", ",")}</td></tr>'
    )


def top_item(n):
    return (
        f'<li class="c-{CAT.get(n["regime"], "cheia")}"><h3><span class="pos">{n["pos"]}º</span><a href="{n["url"]}">{esc(n["nome"])}</a></h3>'
        f'<p class="meta">{tag(n)} <span>Índice {str(n["indice"]).replace(".", ",")}</span> · '
        f'<span>{br(n["ativos"])} estabelecimentos ativos</span> · <span>{pct(n["p_simples"])} das empresas no Simples (inclui MEI)</span></p>'
        f'<div class="bar" aria-hidden="true"><i style="width:{n["indice"]:.0f}%"></i></div>'
        f'<p>{esc(n["muda"])}</p><p><a href="{n["url"]}">O que muda e o que fazer em {esc(low(n["nome"]))} →</a></p></li>'
    )


CSV_PUB = "indice-soleo-100-setores.csv"


def ix(n):
    return str(n["indice"]).replace(".", ",")


def ncat(c):
    return sum(1 for n in RANK if CAT.get(n["regime"], "cheia") == c)


def page_hub():
    url = HUB_URL
    title = "100 negócios mais afetados pela Reforma Tributária"
    desc = "Ranking dos 100 negócios mais afetados pela Reforma Tributária, com dados da Receita Federal: tratamento na LC 214, empresas ativas e o que fazer."
    tot = sum(n["ativos"] for n in RANK)
    faq = [
        (
            "Quais são os negócios mais afetados pela Reforma Tributária?",
            "Pelo Índice de impacto da Soléo Consultoria Empresarial, os dez primeiros são "
            + ", ".join(low(n["nome"]) for n in RANK[:10])
            + ". A lista completa, com os 100, está nesta página.",
        ),
        (
            "Como o ranking foi feito?",
            "Cada negócio recebe uma nota de 0 a 100 que soma quatro critérios: variação da carga (40%), exposição das empresas (20%, calculada com a parcela no Simples e a de clientes empresas), "
            "complexidade da transição (20%) e porte do setor (20%, pelo número de estabelecimentos ativos na Receita Federal).",
        ),
        (
            "De onde vêm os números de empresas?",
            f"Da base CNPJ aberta da Receita Federal, edição de {RELEASE}. Contamos os estabelecimentos ativos pela atividade principal (CNAE) e cruzamos com o cadastro do Simples Nacional e do MEI.",
        ),
        (
            "O meu negócio não está na lista. E agora?",
            f"Fale conosco pelo WhatsApp {r5.WA_TXT}. A análise vale para qualquer atividade, e a lista cresce com os pedidos que recebemos.",
        ),
    ]
    itens = [
        {"@type": "ListItem", "position": n["pos"], "url": n["url"], "name": n["nome"]}
        for n in RANK
    ]
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "CollectionPage",
                "@id": url,
                "url": url,
                "name": "Os 100 negócios mais afetados pela Reforma Tributária",
                "description": desc,
                "inLanguage": "pt-BR",
                "dateModified": REV,
                "image": OG,
                "author": [{"@id": a["@id"]} for a in AUTHORS_LD],
                "publisher": {"@id": f"{SITE}/#org"},
                "mainEntity": {
                    "@type": "ItemList",
                    "numberOfItems": len(itens),
                    "itemListOrder": "https://schema.org/ItemListOrderDescending",
                    "itemListElement": itens,
                },
            },
            {
                "@type": "Dataset",
                "name": "Índice de impacto da Reforma Tributária por setor",
                "description": "100 negócios com tratamento na LC 214/2025, estabelecimentos ativos, Simples, MEI e índice de impacto.",
                "creator": {"@id": f"{SITE}/#org"},
                "license": "https://creativecommons.org/licenses/by/4.0/",
                "isBasedOn": "https://dados.gov.br/dados/conjuntos-dados/cadastro-nacional-da-pessoa-juridica---cnpj",
                "distribution": {"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": f"{HUB_URL}{CSV_PUB}"},
                "dateModified": REV,
                "temporalCoverage": "2026-12",
                "spatialCoverage": "BR",
                "url": url,
            },
            *AUTHORS_LD,
            r5.ORG,
            r5.crumbs_ld(("Início", f"{SITE}/"), ("Reforma Tributária por setor", url)),
            r5.faq_ld(faq),
        ],
    }
    grupos = [(g, GRUPOS[g]) for g in GRUPOS if any(n["grupo"] == g for n in RANK)]
    opts = "".join(f'<option value="{g}">{esc(t)}</option>' for g, t in grupos)
    chips = "".join(f'<li><a href="#g-{g}">{esc(t)}</a></li>' for g, t in grupos)
    legenda = '<ul class="lg6" aria-label="Legenda do tratamento na LC 214">' + "".join(
        f'<li><span class="tg tg-{c}">{t}</span></li>' for c, t in CAT_NOME.items()
    ) + "</ul>"
    por_grupo = legenda + "".join(
        f'<section class="gx" aria-labelledby="g-{g}"><h3 id="g-{g}">{esc(t)} <small>{sum(1 for n in RANK if n["grupo"] == g)} negócios</small></h3><ul class="cg">'
        + "".join(
            f'<li class="c-{CAT.get(n["regime"], "cheia")}"><a href="{n["url"]}"><span class="ps">{n["pos"]}º</span><b>{esc(n["nome"])}</b>{tag(n)}</a></li>'
            for n in RANK
            if n["grupo"] == g
        )
        + "</ul></section>"
        for g, t in grupos
    )
    body = (
        f'<main class="wrap"><nav class="crumbs" aria-label="Trilha"><a href="{SITE}/">Início</a> › Reforma Tributária por setor</nav>'
        "<h1>Os 100 negócios mais afetados pela Reforma Tributária</h1>"
        f'<p class="meta">Por Marcos Soléo e Mariana Ehlers Pinto · Atualizado em {REV_BR}</p>'
        f'<p class="lead">Os negócios mais afetados pela Reforma Tributária são {esc(low(RANK[0]["nome"]))} (índice {ix(RANK[0])} de 100), {esc(low(RANK[1]["nome"]))} ({ix(RANK[1])}) e {esc(low(RANK[2]["nome"]))} ({ix(RANK[2])}). '
        f"O ranking cruza o tratamento de cada setor na LC 214/2025 com {br(tot)} estabelecimentos ativos da base CNPJ da Receita Federal, de {RELEASE}.</p>"
        f"<p>Depois deles vêm {', '.join(esc(low(n['nome'])) + ' (' + ix(n) + ')' for n in RANK[3:9])} e {esc(low(RANK[9]['nome']))} ({ix(RANK[9])}). "
        f"Dos 100, {ncat('cheia')} pagam a alíquota padrão, {ncat('esp')} têm regime específico, {ncat('red')} têm redução de alíquota e {ncat('zero')} vendem itens com alíquota zero. "
        f'<a href="#metodo">Método</a> · <a href="{HUB_URL}{CSV_PUB}" download>Baixar a tabela em CSV</a> · <a href="#citar">Como citar</a></p>'
        f'<ul class="grp" aria-label="Grupos de setores">{chips}</ul>'
        '<h2>Top 10 em detalhe</h2><ol class="top10" data-mais="3" data-nome="setores">'
        + "".join(top_item(n) for n in RANK[:10])
        + "</ol>"
        + r5.ad("2386684593")
        + '<h2 id="lista">A lista completa dos 100</h2>'
        '<div class="flt"><label class="sr" for="q">Buscar setor</label><input id="q" type="search" placeholder="Busque o seu setor (ex.: clínica, transporte, padaria)" autocomplete="off">'
        f'<label class="sr" for="g">Grupo</label><select id="g"><option value="">Todos os grupos</option>{opts}</select></div>'
        '<div class="rk-wrap"><table class="rk" id="rk"><thead><tr><th class="n" scope="col">#</th><th scope="col">Negócio</th><th scope="col">Tratamento na LC 214</th>'
        '<th class="n" scope="col">Estab. ativos</th><th class="n" scope="col">% das empresas no Simples (inclui MEI)</th><th class="n" scope="col">% MEI</th><th class="n" scope="col">Índice</th></tr></thead><tbody>'
        + "".join(row(n) for n in RANK)
        + '</tbody></table></div><p class="note" id="vazio" hidden>Nenhum setor com esse nome. <a href="'
        + wa(
            "Olá! Meu setor não está na lista dos 100. Quero entender o impacto da Reforma Tributária."
        )
        + '" target="_blank" rel="noopener">Conte o seu pelo WhatsApp</a>.</p>'
        '<div class="band6"><h2>Os 100 por grupo</h2>'
        + por_grupo
        + "</div>"
        + '<h2 id="metodo">Como o índice de impacto é calculado</h2>'
        "<p>Cada negócio recebe uma nota de 0 a 100, pela soma ponderada de quatro critérios de 0 a 10:</p><ul>"
        "<li><b>Variação da carga (40%).</b> Tratamento do setor na LC 214/2025 (alíquota padrão, reduções de 30%, 40%, 60% ou 100%, alíquota zero, regimes específicos e Imposto Seletivo) e peso dos insumos que geram crédito na estrutura de custos típica.</li>"
        "<li><b>Exposição das empresas (20%).</b> Parcela fora do Simples Nacional, que sente a mudança diretamente, somada à parcela do Simples que vende para empresas e sofre pressão pelo crédito (o MEI, que segue com valor fixo mensal, conta com peso menor). As parcelas no Simples e no MEI vêm da Receita Federal.</li>"
        "<li><b>Complexidade da transição (20%).</b> Regime específico, várias alíquotas no mesmo caixa, contratos longos, estoque e split payment.</li>"
        "<li><b>Porte do setor (20%).</b> Logaritmo do número de estabelecimentos ativos com a atividade principal do setor.</li></ul>"
        f"<p>Os números de empresas vêm da base CNPJ aberta da Receita Federal ({RELEASE}): estabelecimentos com situação cadastral ativa, pela CNAE principal, cruzados com o cadastro do Simples Nacional e do MEI. "
        "Cada CNAE conta em um só setor. Variação da carga e complexidade são notas atribuídas pela Soléo Consultoria Empresarial com base na lei, e o índice é um retrato comparativo, não um cálculo de imposto. "
        'Para a conta da sua empresa, use o <a href="'
        + SITE
        + '/simulador-cbs-ibs/">simulador</a> ou fale conosco.</p>'
        '<h2 id="citar">Como citar e reutilizar</h2>'
        f"<p>A tabela é livre para uso com crédito (licença CC BY 4.0). Citação sugerida: <b>Soléo Consultoria Empresarial. Índice de impacto da Reforma Tributária: 100 setores. Dezembro de 2026. {HUB_URL}</b></p>"
        f'<p><a href="{HUB_URL}{CSV_PUB}" download>Baixar os 100 setores em CSV</a>, com posição, tratamento, CNAEs, estabelecimentos ativos, Simples, MEI e as quatro notas. Fonte primária: <a href="https://dados.gov.br/dados/conjuntos-dados/cadastro-nacional-da-pessoa-juridica---cnpj" rel="noopener" target="_blank">base CNPJ aberta da Receita Federal</a>.</p>'
        + '<section class="cta6"><h2>O seu setor está na lista. E a sua empresa?</h2><p>Envie o seu caso pelo WhatsApp: em uma triagem rápida você recebe o caminho para 2027 e, se fizer sentido, uma proposta com escopo e prazo.</p>'
        f'<a class="btn" href="{wa("Olá! Vi a lista dos 100 negócios mais afetados pela Reforma Tributária e quero entender o impacto na minha empresa.")}" target="_blank" rel="noopener" data-ev="wa_setores">Fale conosco no WhatsApp</a>'
        f' <a class="alt" href="{SITE}/servicos/">Ver serviços →</a></section>'
        + r5.faq_html(faq)
        + r5.ad("6022356477")
        + "</main>"
    )
    js = (
        "<script>(function(){var q=document.getElementById('q'),g=document.getElementById('g'),rs=[].slice.call(document.querySelectorAll('#rk tbody tr')),v=document.getElementById('vazio');"
        "function n(s){return s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase()}"
        "function f(){var t=n(q.value.trim()),gg=g.value,k=0;rs.forEach(function(r){var ok=(!t||n(r.dataset.t).indexOf(t)>-1)&&(!gg||r.dataset.g===gg);r.classList.toggle('hide',!ok);if(ok)k++});v.hidden=k>0}"
        "q.addEventListener('input',f);g.addEventListener('change',f)})();</script>"
    )
    return head6(title, desc, url, ld) + body + js + autores_html() + r5.FOOTER


# --------------------------------------------------------------------------
# Patches no site
# --------------------------------------------------------------------------
def patch_nav():
    """'Setores' no menu das páginas internas (PT-BR) e na home."""
    alvo = f'<a href="{SITE}/servicos/">Serviços</a><a href="{SITE}/aulas/">Aulas</a>'
    novo = f'<a href="{SITE}/servicos/">Serviços</a><a href="{HUB_URL}">Setores</a><a href="{SITE}/aulas/">Aulas</a>'
    k = 0
    for f in ROOT.rglob("*.html"):
        rel = f.relative_to(ROOT).as_posix()
        if rel.startswith(("en/", "es/", "pt-pt/", "_", ".git")):
            continue
        t = f.read_text(encoding="utf-8")
        if alvo in t and novo not in t:
            f.write_text(t.replace(alvo, novo), encoding="utf-8")
            k += 1
    p = ROOT / "index.html"
    h = p.read_text(encoding="utf-8")
    if f'href="/{HUB}/"' not in h.split("</header>")[0]:
        h = h.replace(
            '<a class="lk" href="/aulas/" data-r5>Aulas</a>\n',
            f'<a class="lk" href="/aulas/" data-r5>Aulas</a>\n          <a class="lk" href="/{HUB}/" data-r6>Setores</a>\n',
            1,
        )
        p.write_text(h, encoding="utf-8")
    print("menu Setores:", k)


def patch_home_section():
    """Bloco na home com o top 5 e link para a lista dos 100 (antes de Artigos/conteúdo)."""
    p = ROOT / "index.html"
    h = p.read_text(encoding="utf-8")
    h = re.sub(r'<section class="r6home" data-r6>.*?</section>\s*', "", h, flags=re.S)
    if "<!--pn16:topo-->" in h:  # painel do dia: os setores são a primeira seção
        p.write_text(re.sub(r'<style id="r6-home">.*?</style>', "", h, flags=re.S), encoding="utf-8")
        return
    li = "".join(
        f'<li><a href="/{HUB}/{n["slug"]}/"><b>{n["pos"]}º</b> {esc(n["nome"])}</a></li>'
        for n in RANK[:6]
    )
    sec = (
        '<section class="r6home" data-r6><div class="wrap"><h2>Os 100 negócios mais afetados pela Reforma Tributária</h2>'
        f"<p>Ranking com dados da Receita Federal e o tratamento de cada setor na LC 214/2025. Veja onde o seu negócio está.</p><ol>{li}</ol>"
        f'<p><a class="more" href="/{HUB}/">Ver a lista dos 100 →</a></p></div></section>\n      '
    )
    css = (
        '<style id="r6-home">.r6home{background:#fbf7ec;border-top:1px solid #ead7a6;border-bottom:1px solid #ead7a6;padding:34px 0}'
        ".r6home ol{list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:10px;margin:16px 0}"
        ".r6home li a{display:block;background:#fff;border:1px solid #ead7a6;border-radius:6px;padding:12px 14px;color:#0b1d40;text-decoration:none;font-weight:600}"
        ".r6home li b{color:#86662c;margin-right:4px}.r6home .more{font-weight:700}</style>"
    )
    h = re.sub(r'<style id="r6-home">.*?</style>', "", h, flags=re.S)
    h = h.replace("</head>", css + "</head>", 1)
    # depois de Para quem é, antes do calendário da Reforma
    m = re.search(r'<section[^>]*id="reforma"', h)
    if m:
        h = h[: m.start()] + sec + h[m.start() :]
    else:
        h = h.replace("<footer>", sec + "<footer>", 1)
    p.write_text(h, encoding="utf-8")
    print("home: bloco setores", bool(m))


def patch_autores():
    """Bloco de autores com foto antes do rodapé em todas as páginas do site."""
    k = 0
    for f in ROOT.rglob("*.html"):
        rel = f.relative_to(ROOT).as_posix()
        if (
            rel.startswith(("_", ".git", "boletim/email/"))
            or rel == "404.html"
            or rel.startswith(HUB + "/")
            or rel in ("index.html", "en/index.html", "es/index.html", "pt-pt/index.html")  # já apresentam a equipe em #sobre
        ):
            continue
        t = f.read_text(encoding="utf-8")
        if "<footer" not in t:
            continue
        t = re.sub(
            r'<section class="autores"[^>]*data-r6>.*?</section>', "", t, flags=re.S
        )
        t = re.sub(r'<style id="r6-aut">.*?</style>', "", t, flags=re.S)
        lang = (
            "en" if rel.startswith("en/") else "es" if rel.startswith("es/") else "pt"
        )
        i = t.rfind("<footer")
        t = t[:i] + autores_html(lang) + t[i:]
        if '<style id="r6">' not in t:
            # logo depois de <head>, para não quebrar quem lê o fim do <head> (round5 lê o GA ali)
            t = re.sub(
                r"(<head[^>]*>)",
                lambda m: m.group(1) + f'<style id="r6-aut">{AUTORES_CSS_MIN}</style>',
                t,
                count=1,
            )
        f.write_text(t, encoding="utf-8")
        k += 1
    print("autores em", k, "páginas")


def patch_sitemap():
    p = ROOT / "sitemap.xml"
    s = p.read_text(encoding="utf-8")
    s = re.sub(
        rf"<url><loc>{re.escape(HUB_URL)}[^<]*</loc>.*?</url>\n?", "", s, flags=re.S
    )
    img_ns = "image:image" in s
    blocos = []
    for loc, pr, dt in [(HUB_URL, "0.9", REV)] + [(n["url"], "0.7", rev(n)) for n in RANK]:
        b = f"<url><loc>{loc}</loc><lastmod>{dt}</lastmod><changefreq>monthly</changefreq><priority>{pr}</priority>"
        if img_ns:
            b += f"<image:image><image:loc>{OG}</image:loc></image:image>"
        blocos.append(b + "</url>\n")
    s = s.replace("</urlset>", "".join(blocos) + "</urlset>")
    p.write_text(s, encoding="utf-8")
    print("sitemap: +", len(blocos))


def patch_llms():
    p = ROOT / "llms.txt"
    t = p.read_text(encoding="utf-8")
    t = re.sub(r"\n## Reforma Tributária por setor.*?(?=\n## |\Z)", "", t, flags=re.S)
    linhas = [
        f"- [{n['pos']}º {n['nome']}]({n['url']}): {REGIMES[n['regime']]['rotulo']}; {br(n['ativos'])} estabelecimentos ativos; {pct(n['p_simples'])} no Simples."
        for n in RANK
    ]
    t = t.rstrip("\n") + (
        f"\n\n## Reforma Tributária por setor\n- [Os 100 negócios mais afetados pela Reforma Tributária]({HUB_URL}): ranking pelo Índice de impacto da Soléo Consultoria Empresarial "
        f"(carga 40%, exposição 20%, complexidade 20%, porte 20%), com dados da base CNPJ da Receita Federal ({RELEASE}).\n"
        + "\n".join(linhas)
        + "\n"
    )
    p.write_text(t, encoding="utf-8")
    print("llms ok")


def patch_perf_homes():
    """Desempenho e acessibilidade das 4 homes (Lighthouse): fonte sem bloquear a renderização,
    reveal sem esmaecer o texto (contraste), imagens em WebP no tamanho de exibição."""
    font_re = re.compile(
        r'<link\s+rel="stylesheet"\s+href="(https://fonts\.googleapis\.com/css2[^"]+)"\s*/?>',
        re.S,
    )
    for rel in ("index.html", "en/index.html", "es/index.html", "pt-pt/index.html"):
        p = ROOT / rel
        h = p.read_text(encoding="utf-8")
        # idempotente: a <noscript> já contém o mesmo <link rel="stylesheet">; repetir aninhava blocos
        h = re.sub(
            r'(<link rel="preload" as="style" href="(https://fonts\.googleapis\.com/css2[^"]+)"[^>]*>)(?:<noscript>.*?</noscript>)+(?:</noscript>)*',
            lambda m: m.group(1) + f'<noscript><link rel="stylesheet" href="{m.group(2)}"></noscript>',
            h,
            flags=re.S,
        )
        if 'rel="preload" as="style" href="https://fonts.googleapis' not in h:
          h = font_re.sub(
            lambda m: f'<link rel="preload" as="style" href="{m.group(1)}" onload="this.onload=null;this.rel=\'stylesheet\'">'
            f'<noscript><link rel="stylesheet" href="{m.group(1)}"></noscript>',
            h,
        )
        h = re.sub(
            r'src="/?selo-soleo\.png"',
            'src="/selo-soleo.webp" srcset="/selo-soleo-360.webp 360w, /selo-soleo.webp 600w" sizes="(max-width:900px) 360px, 600px"',
            h,
        )
        h = re.sub(r'<img src="/?brasao\.png"', '<img src="/brasao-104.webp"', h)
        # selo do hero fica oculto até 980px: no celular, a <picture> entrega 1 pixel em vez de 77 KB
        if "<picture data-r6>" not in h:
            h = re.sub(
                r'(<img class="crest"[^>]*>)',
                lambda m: '<picture data-r6><source media="(max-width:980px)" '
                'srcset="data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7">'
                + m.group(1)
                + "</picture>",
                h,
                count=1,
            )
        h = re.sub(r'<style id="r6-perf">.*?</style>', "", h, flags=re.S)
        h = h.replace(
            "</head>", '<style id="r6-perf">.rv{opacity:1!important}</style></head>', 1
        )
        p.write_text(h, encoding="utf-8")
    print("homes: desempenho ok")


ADS_CSS = ('<style id="r6-ads">ins.adsbygoogle[data-ad-status="unfilled"]{display:none!important}'
           '.ad:has(ins[data-ad-status="unfilled"]){display:none}</style>')
SLOT_EXTRA = {  # páginas de conteúdo sem bloco manual: um bloco no fim do conteúdo
    "glossario-reforma-tributaria/index.html", "simulador-cbs-ibs/index.html", "en/cbs-ibs-simulator/index.html",
    "es/simulador-cbs-ibs/index.html", "artigos/index.html", "boletim/index.html", "exemplo-de-parecer/index.html",
}


def patch_ads():
    """AdSense em todas as páginas de conteúdo: script da conta no <head> (anúncios automáticos e revisão do site),
    bloco manual nas páginas de conteúdo que não tinham, e bloco vazio some quando não há anúncio."""
    k = 0
    for f in ROOT.rglob("*.html"):
        rel = f.relative_to(ROOT).as_posix()
        if rel.startswith(("_", ".git", "boletim/email/")) or rel == "404.html":
            continue
        t = f.read_text(encoding="utf-8")
        if "google-adsense-account" not in t:
            continue
        if "adsbygoogle.js" not in t:
            t = re.sub(r"(<meta name=\"google-adsense-account\"[^>]*>)", lambda m: m.group(1) + r5.ADS_LIB, t, count=1)
        # uma única carga da biblioteca por página (boletim.py e round5 também a inserem)
        lib_re = re.compile(r'<script async src="https://pagead2\.googlesyndication\.com/pagead/js/adsbygoogle\.js[^"]*"[^>]*></script>')
        libs = list(lib_re.finditer(t))
        for m in reversed(libs[1:]):
            t = t[: m.start()] + t[m.end() :]
        t = re.sub(r'<style id="r6-ads">.*?</style>', "", t, flags=re.S)
        t = re.sub(r"(<head[^>]*>)", lambda m: m.group(1) + ADS_CSS, t, count=1)
        if rel in SLOT_EXTRA and "data-ad-slot" not in t:
            i = t.find('<section class="autores"')
            if i < 0:
                i = t.rfind("<footer")
            t = t[:i] + '<div class="wrap">' + r5.ad("6022356477") + "</div>" + t[i:]
        f.write_text(t, encoding="utf-8")
        k += 1
    print("adsense em", k, "páginas")


if __name__ == "__main__":
    for n in RANK:
        write(f"{HUB}/{n['slug']}/index.html", page_nicho(n))
    write(f"{HUB}/index.html", page_hub())
    # cópia pública da tabela, com BOM para abrir com acentos no Excel
    (ROOT / HUB / CSV_PUB).write_text("\ufeff" + (ROOT / "_dados/nichos_ranking.csv").read_text(encoding="utf-8"), encoding="utf-8")
    patch_nav()
    patch_home_section()
    patch_autores()
    patch_sitemap()
    patch_llms()
    patch_perf_homes()
    patch_ads()
    patch_simulador()
    print("top 10:", [(n["pos"], n["nome"], n["indice"]) for n in RANK[:10]])
