# -*- coding: utf-8 -*-
"""QA sem navegador: links e âncoras internas, ids repetidos, JSON-LD, título, descrição, canonical, h1, sitemap.
Uso: python3 _ferramentas/qa_estatico.py .   (sai com erro se achar problema)"""
import html, json, re, sys
from pathlib import Path
from urllib.parse import unquote
sys.path.insert(0, str(Path(__file__).resolve().parent))
from jsonld import confere as jsonld, corpo  # noqa: E402
R = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
S = "https://www.soleoconsultoria.com.br"
pg = {f: f.read_text(encoding="utf-8") for f in [*R.rglob("index.html"), R / "404.html"] if not re.match(r"_|\.git|boletim/email", f.relative_to(R).as_posix())}
limpo = {f: re.sub(r"<(script|style)\b.*?</\1>", "", t, flags=re.S) for f, t in pg.items()}
ids = {f: re.findall(r'\bid="([^"]+)"', t) for f, t in limpo.items()}
err, tit, des = [], {}, {}
for f, t in pg.items():
    rel = f.relative_to(R).as_posix()
    e = lambda m: err.append(f"{rel}: {m}")
    for x in {i for i in ids[f] if ids[f].count(i) > 1}:
        e(f"id repetido {x}")
    for h in set(re.findall(r'\b(?:href|src|action)="([^"]+)"', limpo[f])):
        h = html.unescape(h)
        if h.startswith(S): h = h[len(S):] or "/"
        if re.match(r"(https?:|mailto:|tel:|data:|//|javascript:)", h): continue
        u, _, a = h.partition("#"); u = unquote(u.split("?")[0])
        alvo = f if not u else (R / u.lstrip("/") if u.startswith("/") else f.parent / u)
        if u and (u.endswith("/") or alvo.is_dir()): alvo = alvo / "index.html"
        if not alvo.exists(): e(f"link quebrado {h}")
        elif a and alvo.resolve() in ids and unquote(a) not in ids[alvo.resolve()] and not re.search(rf"['\"]{re.escape(a)}['\"]", pg[alvo.resolve()]): e(f"âncora inexistente {h}")
    for x in jsonld(t, corpo(limpo[f]), R): e(x)
    if len(re.findall(r"<h1\b", limpo[f])) != 1: e("h1 != 1")
    if "noindex" in t.split("</head>")[0]: continue
    T = html.unescape(re.search(r"<title>(.*?)</title>", t, re.S)[1]).strip(); D = html.unescape((re.search(r'<meta name="description" content="([^"]*)"', t) or [0, ""])[1])
    tit.setdefault(T, []).append(rel); des.setdefault(D, []).append(rel)
    if len(T) > 70: e(f"title com {len(T)}")
    if not 70 <= len(D) <= 170: e(f"description com {len(D)}")
    c = re.search(r'rel="canonical" href="([^"]+)"', t)
    if not c or c[1] != f"{S}/{rel[:-10]}": e("canonical")
    if rel.startswith(("temas/", "problemas-da-empresa", "mapa-do-site")) and "—" in re.sub(r"<[^>]+>", "", re.search(r"<!--r11-->.*", limpo[f], re.S)[0] if "<!--r11-->" in limpo[f] else ""): e("travessão em bloco r11")
for d in (tit, des):
    err += [f"repetido em {v}: {k[:60]}" for k, v in d.items() if len(v) > 1]
sm = re.findall(r"<loc>(https://www[^<]+?)</loc>\s*<lastmod>", (R / "sitemap.xml").read_text())
locs = {f"{S}/{f.relative_to(R).as_posix()[:-10]}" for f in pg if f.name == "index.html" and "noindex" not in pg[f].split("</head>")[0]}
err += [f"sitemap sem {x}" for x in locs - set(sm)] + [f"sitemap a mais {x}" for x in set(sm) - locs] + (["sitemap com URL repetida"] if len(sm) != len(set(sm)) else [])
sys.path.insert(0, str(R / "_ferramentas"))
from paleta import arquivos, fora_da_paleta  # noqa: E402
err += [f"{f.relative_to(R)}: cor fora da paleta {', '.join(c)}" for f in arquivos(R) if (c := fora_da_paleta(f.read_text(encoding="utf-8")))]
for f in pg:  # miniatura sem imagem (rótulo de texto) não passa
    if 'class="ph11' in Path(f).read_text(encoding="utf-8"):
        err.append(f"{f}: miniatura sem imagem")
for l in ("", "en/", "es/", "pt-pt/"):  # ordem das seções nas páginas iniciais
    h = (R / l / "index.html").read_text(encoding="utf-8")
    ordem = ("escritorio", "areas", "economia", "identifica", "sobre", "contato") if l else ("escritorio", "setor", "economia", "resolver", "identifica", "areas", "pergunta", "sobre", "contato")  # o painel do dia só existe em português
    pos = [h.find(f'id="{i}"') for i in ordem]
    if -1 in pos or pos != sorted(pos): err.append(f"{l}index.html: ordem das seções {pos}")
for f in sorted((R / "boletim/email").glob("*.html")):  # e-mails do boletim: só o JSON-LD
    err += [f"{f.relative_to(R)}: {x}" for x in jsonld(f.read_text(encoding="utf-8"), None, R)]
print(len(pg), "páginas;", len(err), "achados"); print("\n".join(err)); sys.exit(bool(err))
