# -*- coding: utf-8 -*-
"""Rodada 10: convite para o grupo de WhatsApp.

Lê _dados/grupo_whatsapp.json. "imoveis" (grupo Reforma Tributária · Imóveis) entra em /aulas/,
no guia de imóveis e nos setores imobiliários; "geral" (comunidade, onde o boletim é postado)
entra no índice e nas edições do boletim e nos demais artigos. Fica logo antes dos comentários
(ou dos autores, onde não há comentários). Link vazio: o bloco some. O e-mail do boletim usa
"geral", em boletim.py. Idempotente. Rodar depois do round9.
"""

import html, json, re, sys
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
CFG = json.loads((ROOT / "_dados/grupo_whatsapp.json").read_text(encoding="utf-8"))
esc = html.escape
CSS = """<style id="r10">.grp10{max-width:1160px;margin:0 auto;padding:6px 24px 26px}.grp10 .in10{max-width:820px;display:flex;gap:18px;align-items:center;flex-wrap:wrap;background:#132a55;color:#fff;border-radius:8px;padding:20px 22px}
.grp10 .tx10{flex:1 1 320px}.grp10 h2{margin:0 0 6px;font-family:"Playfair Display",Georgia,serif;font-weight:400;font-size:24px;line-height:1.25;color:#fff}.grp10 p{margin:0;line-height:1.55;color:#e9eef8}
.grp10 a{display:inline-block;background:#fff;color:#132a55;font-weight:700;text-decoration:none;border-radius:6px;padding:13px 20px;min-height:44px;box-sizing:border-box}.grp10 a:hover{background:#e9eef8}</style>"""
BLOCO_RE = re.compile(r'<aside class="grp10".*?</aside><!--/grp10-->', re.S)


IMOVEIS = {"aulas", "reforma-tributaria-aluguel-venda-imoveis", "administradoras-de-imoveis-e-condominios",
           "compra-e-venda-de-imoveis-e-loteadoras", "construtoras", "imobiliarias-e-corretores",
           "incorporadoras", "locacao-de-imoveis-proprios"}


def bloco(G):
    return (f'<aside class="grp10" aria-label="Grupo no WhatsApp" data-r10><div class="in10"><div class="tx10"><h2>{esc(G["titulo"])}</h2>'
            f'<p>{esc(G["texto"])}</p></div><a href="{esc(G["link"])}" target="_blank" rel="noopener" data-ev="wa_grupo">{esc(G["botao"])}</a></div></aside><!--/grp10-->')


def alvos():
    yield ROOT / "aulas/index.html"
    yield ROOT / "boletim/index.html"
    for sec in ("artigos", "boletim"):
        yield from sorted((ROOT / sec).glob("*/index.html"))
    for s in IMOVEIS:
        yield ROOT / "reforma-tributaria-por-setor" / s / "index.html"


def convite(p):
    g = CFG.get("imoveis" if p.parent.name in IMOVEIS else "geral") or {}
    return g if g.get("link", "").strip() else None


def patch(p, G):
    t = p.read_text(encoding="utf-8")
    t = BLOCO_RE.sub("", t)
    t = re.sub(r'<style id="r10">.*?</style>', "", t, flags=re.S)
    if G:
        for marca in ('<section class="cmt9"', '<section class="autores"', "<footer"):
            if marca in t:
                i = t.index(marca)
                t = t[:i] + bloco(G) + t[i:]
                t = t.replace("</head>", CSS + "</head>", 1)
                break
    p.write_text(t, encoding="utf-8")


if __name__ == "__main__":
    n = 0
    for p in alvos():
        if p.exists():
            g = convite(p)
            patch(p, g)
            n += bool(g)
    print(f"round10: convite do WhatsApp em {n} páginas")
