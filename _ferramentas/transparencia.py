# -*- coding: utf-8 -*-
"""Autoria e uso de IA nas publicações: artigos, setores, áreas, boletim e estudos em inglês e espanhol.

- Assinatura do fim da página: "Escrito e revisado por" (Marcos e Mariana). As edições do boletim saem sem
  revisão prévia dos dois e mantêm "Quem escreve".
- Linha pequena sobre ferramentas de IA no fim da lista de fontes; sem lista de fontes, no fim da assinatura.
- Página nova dessas pastas recebe tudo sozinha. Idempotente. Roda depois do portal e antes do blocos.

Uso: python3 _ferramentas/transparencia.py .
"""
import re, sys
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
IA = {
    "pt": "Ferramentas de inteligência artificial foram utilizadas na elaboração e na revisão deste conteúdo.",
    "en": "Artificial intelligence tools were used in drafting and reviewing this content.",
    "es": "Se utilizaron herramientas de inteligencia artificial en la elaboración y la revisión de este contenido.",
}
AUTORIA = {
    "pt": "Escrito e revisado por",
    "en": "Written and reviewed by Marcos Soléo and Mariana Ehlers Pinto.",
    "es": "Escrito y revisado por Marcos Soléo y Mariana Ehlers Pinto.",
}
PASTAS = (("artigos", "pt"), ("reforma-tributaria-por-setor", "pt"), ("areas-de-atuacao", "pt"), ("boletim", "pt"),
          ("en/insights", "en"), ("es/estudios", "es"))
FONTES = re.compile(r"<h2[^>]*>(?:Fontes|Referências|Sources|Fuentes)[^<]*</h2>\s*<(ul|ol)\b.*?</\1>", re.S)
ASSINA = re.compile(r'(<section class="autores" aria-label=")[^"]*("[^>]*><h2>)[^<]*(</h2>.*?)(</section>)', re.S)


def aplica(t, lang, boletim):
    t = re.sub(r"<!--ia17-->.*?<!--/ia17-->", "", t, flags=re.S)
    assina = ASSINA.search(t)
    if assina and not boletim:
        t = ASSINA.sub(lambda m: m[1] + AUTORIA[lang] + m[2] + AUTORIA[lang] + m[3] + m[4], t, count=1)
    # nas páginas sem o bloco de assinatura (inglês e espanhol), a autoria vai na mesma linha
    txt = IA[lang] if assina else f"{AUTORIA[lang]} {IA[lang]}"
    linha = f'<!--ia17--><p class="ia17">{txt}</p><!--/ia17-->'
    fontes = list(FONTES.finditer(t))
    if fontes:
        i = fontes[-1].end()
    elif assina:
        i = ASSINA.search(t).start(4)
    else:
        return None
    return t[:i] + linha + t[i:]


def main():
    n = k = 0
    for pasta, lang in PASTAS:
        for f in sorted((ROOT / pasta).glob("*/index.html")):
            o = f.read_text(encoding="utf-8")
            t = aplica(o, lang, pasta == "boletim")
            if t is None:
                sys.exit(f"sem fontes e sem assinatura: {f.relative_to(ROOT)}")
            n += 1
            if t != o:
                f.write_text(t, encoding="utf-8")
                k += 1
    print(f"transparência: {n} publicações, {k} alteradas")


if __name__ == "__main__":
    main()
