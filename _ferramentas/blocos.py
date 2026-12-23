# -*- coding: utf-8 -*-
"""Liga o padrão único de bloco (assets/blocos.css) em todas as páginas, sempre como última folha de estilo.

Roda depois do portal e antes da paleta. Regras de uso no alto do próprio blocos.css.
"""
import hashlib, re, sys
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
v = hashlib.md5((ROOT / "assets/blocos.css").read_bytes()).hexdigest()[:8]
TAG = f'<!--bl15--><link rel="stylesheet" href="/assets/blocos.css?v={v}"><!--/bl15-->'
n = 0
for f in sorted(ROOT.rglob("*.html")):
    rel = f.relative_to(ROOT).as_posix()
    if rel.startswith(("_", ".git", "boletim/email/")):
        continue
    t = o = f.read_text(encoding="utf-8")
    if "</head>" not in t or 'name="viewport"' not in t:
        continue
    t = re.sub(r"<!--bl15-->.*?<!--/bl15-->", "", t, flags=re.S).replace("</head>", TAG + "</head>", 1)
    n += 1
    if t != o:
        f.write_text(t, encoding="utf-8")
print(f"blocos: padrão único em {n} páginas")
