#!/usr/bin/env python3
"""Convites para os materiais dentro de artigos e ferramentas (bloco .baixar). Uso: depois do round13. Idempotente."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from round13 import CSS, posicao  # noqa: E402
from materiais import POR, ROOT, esc  # noqa: E402

# página: (âncora do título que vem depois do convite, material)
ONDE = {
    "artigos/cliente-nao-pagou-como-cobrar-notificacao-extrajudicial": ("protesto-por-que-funciona", "roteiro-de-cobranca"),
    "artigos/financiamento-ou-capital-de-giro-custo-total": ("alternativas-que-costumam-ser-comparadas", "planilha-fluxo-de-caixa-13-semanas"),
    "artigos/reforma-tributaria-simples-nacional-o-que-muda": ("checklist-para-o-simples", "simples-dentro-ou-fora-do-das"),
    "artigos/contratos-longo-prazo-reforma-tributaria-clausulas": ("dados-para-preparar-o-aditivo", "modelos-de-contrato-comentados"),
    "artigos/pro-labore-o-que-e-como-calcular": ("erros-que-aparecem-na-fiscalizacao", "planilha-fluxo-de-caixa-13-semanas"),
    "artigos/escala-5x2-o-que-muda-na-empresa": ("empresa-pequena-tem-prazo-maior", "jornada-5x2-empresa"),
    "calculadora-custo-funcionario": ("vale-mais-contratar-um-prestador", "jornada-5x2-empresa"),
}


def main():
    for pag, (anc, slug) in ONDE.items():
        p = ROOT / pag / "index.html"
        t = re.sub(r"<!--mat-->.*?<!--/mat-->", "", p.read_text(encoding="utf-8"), flags=re.S)
        i = posicao(t, f'<h2 id="{anc}"')
        assert i >= 0, (pag, anc)
        m = POR[slug]
        b = (f'<!--mat--><div class="baixar"><p><b>{esc(m["nome"])}</b><small>{esc(m["curto"])}</small></p>'
             f'<a href="/materiais/{slug}/" data-ev="material" aria-label="Ver o material: {esc(m["nome"])}">Ver o material</a></div><!--/mat-->')
        t = t[:i] + b + t[i:]
        if "/assets/r13.css" not in t:
            t = t.replace("</head>", CSS + "</head>", 1)
        p.write_text(t, encoding="utf-8")
    print(len(ONDE), "convites de material")


if __name__ == "__main__":
    main()
