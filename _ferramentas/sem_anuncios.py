# -*- coding: utf-8 -*-
"""Tira a biblioteca do AdSense das páginas sem conteúdo editorial (erro, formulários, navegação, política, downloads).

A política do Google não aceita anúncios em telas sem conteúdo ou usadas só para navegação
(support.google.com/publisherpolicies/answer/11112688). O round6 põe a biblioteca em todas as páginas;
este passo roda no fim da cadeia, depois de todos os geradores.
Uso: python3 _ferramentas/sem_anuncios.py .
"""
import re, sys
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
PAGINAS = ("404.html", "aulas/index.html", "diagnostico-empresarial/index.html", "mapa-do-site/index.html", "monte-seu-pacote/index.html",
           "parceiros/index.html", "politica-de-privacidade/index.html", "pre-atendimento/index.html")
PASTAS = ("materiais", "temas")
LIB = re.compile(r'<script\b[^>]*pagead2\.googlesyndication\.com/pagead/js/adsbygoogle\.js[^>]*>\s*</script>')


def main():
    alvos = [ROOT / p for p in PAGINAS] + [f for d in PASTAS for f in sorted((ROOT / d).rglob("*.html"))]
    k = 0
    for f in alvos:
        t = f.read_text(encoding="utf-8")
        n = LIB.sub("", t)
        if "adsbygoogle.js" in n or "<ins class=\"adsbygoogle\"" in n:
            sys.exit(f"ainda há anúncio em {f.relative_to(ROOT)}")
        if n != t:
            f.write_text(n, encoding="utf-8")
            k += 1
    print(f"sem anúncios: {len(alvos)} páginas conferidas, {k} alteradas")


if __name__ == "__main__":
    main()
