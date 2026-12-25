# -*- coding: utf-8 -*-
"""Rodada 12: resposta curta nos artigos, trilha estruturada nas páginas que não tinham e
LinkedIn da empresa no rodapé das homes. Idempotente. Rodar depois do round11 e antes de `idiomas`.

  python3 _ferramentas/round12.py .
"""
import html, json, re, sys
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
sys.path.insert(0, str(ROOT / "_dados"))
from respostas import RESPOSTAS  # noqa: E402

SITE = "https://www.soleoconsultoria.com.br"
LI = "https://www.linkedin.com/company/soleoconsultoria/"
YT = "https://www.youtube.com/@soleoconsultoria"
n = 0


def grava(f, t, o):
    global n
    if t != o:
        f.write_text(t, encoding="utf-8")
        n += 1


for slug, txt in RESPOSTAS.items():
    f = ROOT / "artigos" / slug / "index.html"
    t = o = f.read_text(encoding="utf-8")
    bloco = f'<div class="resp"><p><b>Resposta curta:</b> {html.escape(txt, quote=False)}</p></div>'
    t = re.sub(r'<div class="resp">.*?</div>', "", t, flags=re.S)
    i = t.index("<h2", t.index("<!--/r11-->", t.index('class="tocm11"')))
    grava(f, t[:i] + bloco + t[i:], o)

# trilha (BreadcrumbList) nas homes de idioma e na política
for rel, nomes in {
    "en": [("Home", "/en/")], "es": [("Inicio", "/es/")], "pt-pt": [("Início", "/pt-pt/")],
    "politica-de-privacidade": [("Início", "/"), ("Política de Privacidade", "/politica-de-privacidade/")],
}.items():
    f = ROOT / rel / "index.html"
    t = o = f.read_text(encoding="utf-8")
    if "BreadcrumbList" not in t:
        ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i, "name": a, "item": SITE + u} for i, (a, u) in enumerate(nomes, 1)]}
        t = t.replace("</head>", f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>', 1)
    grava(f, t, o)

for rel in ("en", "es", "pt-pt"):
    f = ROOT / rel / "index.html"
    t = o = f.read_text(encoding="utf-8")
    if LI not in t[t.rindex("<footer"):]:
        t = re.sub(r'(<li><a href="#" data-wa>WhatsApp [^<]*</a></li>)(</ul></div>)', rf'\1<li><a href="{LI}" target="_blank" rel="noopener">LinkedIn</a></li><li><a href="{YT}" target="_blank" rel="noopener">YouTube</a></li>\2', t)
    grava(f, t, o)
# tempo de leitura dos cards = tempo escrito no próprio artigo
tempo = {}
for f in ROOT.glob("artigos/*/index.html"):
    m = re.search(r"(\d+) min de leitura", f.read_text(encoding="utf-8").split("<main")[0].split("<body")[-1])
    if m:
        tempo[f.parent.name] = m[1]
for f in ROOT.rglob("index.html"):
    if f.relative_to(ROOT).parts[0].startswith(("_", ".")):
        continue
    t = o = f.read_text(encoding="utf-8")
    for s in set(re.findall(r'<a class="(?:card )?[^"]*\bci\b[^"]*" href="[^"]*/artigos/([^/"]+)/"', t)) & set(tempo):
        t = re.sub(rf'(<a class="[^"]*\bci\b[^"]*" href="[^"]*/artigos/{s}/"(?:(?!</a>).)*?)\d+ min de leitura', rf"\g<1>{tempo[s]} min de leitura", t, flags=re.S)
    grava(f, t, o)
print("rodada 12:", n, "páginas atualizadas")
