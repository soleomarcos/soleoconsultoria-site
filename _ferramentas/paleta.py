# -*- coding: utf-8 -*-
"""Paleta única do site. Fonte de verdade das cores: toda página, em todos os idiomas, usa só PALETA.

- MAPA troca cada tom parecido (ou fora do padrão) pela cor oficial.
- aplica em todo .html e .css publicado. Idempotente. Roda por último, antes do qa_estatico.
- qa_estatico.py reprova qualquer página ou CSS com cor fora de PALETA.
- Ficam de fora as bandeiras (SVG) e as máscaras em preto.

Uso: python3 _ferramentas/paleta.py .            aplica no site
     python3 _ferramentas/paleta.py . --fontes   aplica também nos geradores (migração)
"""
import re
import sys
from pathlib import Path

PALETA = {
    # marca
    "#0b1d40": "azul Soléo Consultoria Empresarial: títulos, cabeçalho, botões escuros, links fortes",
    "#132a55": "azul médio: faixas e segundo plano do azul",
    "#0b1220": "azul noite: barra de idiomas e rodapé",
    "#c89f54": "dourado: botão principal, filetes e bordas de destaque",
    "#d8b371": "dourado claro: texto e links sobre azul",
    "#86662c": "dourado escuro: rótulos e links sobre fundo claro",
    "#6b5122": "dourado tinta: texto sobre fundo dourado claro",
    "#f4ead6": "areia: fundo de destaque e cabeçalho de tabela",
    "#fbf7ec": "creme: fundo de faixa",
    "#ead7a6": "linha dourada: borda sobre creme",
    # neutros
    "#ffffff": "branco", "#fff": "branco",
    "#fafafa": "papel: fundo das páginas",
    "#f1f5f9": "névoa: fundo neutro",
    "#e5e7eb": "linha",
    "#cbd5e1": "linha forte e texto secundário sobre azul",
    "#94a3b8": "detalhe sobre azul noite",
    "#6b7280": "borda de campo de formulário",
    "#4b5563": "texto secundário",
    "#1f2937": "texto",
    "#e9eef8": "azul claro: fundo das páginas, etiquetas e fundo informativo",
    # sinais (só para estado, nunca como enfeite)
    "#1a7a43": "verde WhatsApp e confirmação",
    "#15693a": "verde escuro: texto de confirmação",
    "#e6f4ec": "verde claro: fundo de confirmação",
    "#8a0e22": "vermelho: erro e carga cheia",
    "#fbe9ec": "vermelho claro: fundo de alerta",
    "#1d5fd1": "contorno de foco do teclado",
    # modos claro e escuro: papéis definidos em assets/tema.css; não usar direto nas páginas
    "#070d18": "tema", "#0a1a38": "tema", "#0c1526": "tema", "#142138": "tema", "#17305c": "tema", "#17342a": "tema",
    "#1b2b48": "tema", "#1c2739": "tema", "#26293a": "tema", "#2c3d5c": "tema", "#3a1f2b": "tema", "#45526a": "tema",
    "#5d7299": "tema", "#6e5222": "tema", "#76839a": "tema", "#79c79a": "tema", "#7f8ea8": "tema", "#8fa0bd": "tema",
    "#a4b1c7": "tema", "#c2cbd9": "tema", "#d3dcea": "tema", "#d5ddea": "tema", "#d9ebe0": "tema", "#dcbb7f": "tema",
    "#dde4ee": "tema", "#e7ebf2": "tema", "#eef2f9": "tema", "#efe8d6": "tema", "#f0a3af": "tema", "#f3dde1": "tema",
    "#f5f7fa": "tema",
    "#101a2d": "tema",
}

MAPA = {}
for oficial, trocas in {
    "#0b1d40": "0a1838 0a1733 0a1b33 0f3b3d 6b2740 3d3480",
    "#132a55": "13295a 1c3769 1c3a78 0f5e5a",
    "#0b1220": "08122a",
    "#c89f54": "d9a21b c9a24a d4a73c f59e0b",
    "#d8b371": "d8b26c e3c078 e6c17a e2c48a e8d3a6",
    "#6b5122": "5b4a26",
    "#f4ead6": "efe9dc",
    "#ead7a6": "ead9b4 e2d7bd e6dcc3 d9cfbd",
    "#fbf7ec": "fcfaf5 fff8e6 fff7ed eef7f5",
    "#e5e7eb": "dfe3ea e1e5ec eceef2",
    "#cbd5e1": "d1d5db cdd3de c3c8d2 d6dbe4 d9dce3 9ca3af d7deee dbe3f0",
    "#f1f5f9": "f3f5f9 eef1f6 e9edf5",
    "#6b7280": "8b93a1 5b6a88 b9c0cd",
    "#1f2937": "374151",
    "#e9eef8": "e6ecf7 e6ebf5 dcf1ec e6f4f1 f6e1e8 ebe8fb",
    "#1a7a43": "1f8f4e 23a35a 3fbf74",
    "#15693a": "14532d 1d5e40 136035",
    "#e6f4ec": "e3f3e8 dff1e6 dcfce7",
    "#8a0e22": "b3122d 7f1d1d",
    "#fbe9ec": "fee2e2",
}.items():
    for c in trocas.split():
        MAPA["#" + c] = oficial

# o vermelho e o verde-azulado eram enfeite em botões e bordas: viram azul e dourado
TROCAS = [
    ("background:#b3122d;color:#fff", "background:#c89f54;color:#0b1d40"),
    ("border-top:4px solid #b3122d", "border-top:4px solid #c89f54"),
    (".tri div:nth-child(3){border-top-color:#b3122d", ".tri div:nth-child(3){border-top-color:#c89f54"),
    (".top10 .pos{color:#b3122d", ".top10 .pos{color:#86662c"),
    (".r6home li b{color:#b3122d", ".r6home li b{color:#86662c"),
    ("display:block;height:100%;background:#b3122d", "display:block;height:100%;background:#c89f54"),
    ("border-left:4px solid #b3122d", "border-left:4px solid #c89f54"),
    ("rgba(28,58,120,", "rgba(19,42,85,"), ("rgba(10,27,51,", "rgba(11,29,64,"), ("rgba(31,143,78,", "rgba(26,122,67,"),
]
HEX = re.compile(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}(?=[;\s\"'},)!])")
SVG = re.compile(r"<svg\b.*?</svg>", re.S)
FORA = ("_", ".git")


def aplica(t):
    for a, b in TROCAS:
        t = t.replace(a, b)
    guarda = []
    def g(m):
        guarda.append(m.group(0))
        return f"\x00{len(guarda) - 1}\x00"
    t = SVG.sub(g, t)
    t = HEX.sub(lambda m: MAPA.get(m.group(0).lower(), m.group(0)), t)
    return re.sub("\x00(\\d+)\x00", lambda m: guarda[int(m.group(1))], t)


def fora_da_paleta(t):
    """Cores fora do padrão em um HTML ou CSS (para o QA)."""
    t = SVG.sub("", t)
    t = re.sub(r"mask-image:[^;}]+|&#\d+;|href=\"[^\"]*\"", "", t)
    return sorted({c.lower() for c in HEX.findall(t)} - set(PALETA))


def arquivos(root):
    for p in sorted(list(root.rglob("*.html")) + list(root.rglob("*.css"))):
        if not p.relative_to(root).as_posix().startswith(FORA):
            yield p


if __name__ == "__main__":
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    alvo = list(arquivos(root))
    if "--fontes" in sys.argv:
        alvo += [p for p in (root / "_ferramentas").glob("*.py") if p.name not in ("paleta.py", "covers.py")]
        alvo += list((root / "_dados").glob("*.py"))
    k = 0
    for p in alvo:
        t = p.read_text(encoding="utf-8")
        n = aplica(t)
        if n != t:
            p.write_text(n, encoding="utf-8")
            k += 1
    print("paleta: ajustados", k, "arquivos")
