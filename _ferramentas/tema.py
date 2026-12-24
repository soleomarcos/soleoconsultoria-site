# -*- coding: utf-8 -*-
"""Design claro e escuro em todas as páginas. Roda depois de blocos.py e antes de paleta.py.

- Troca cada cor escrita no CSS (páginas e assets) pelo papel dela: fundo, texto ou linha. O valor de cada papel,
  nos dois modos, está só em assets/tema.css. Os outros geradores podem seguir usando as cores da paleta.
- Põe as fontes, a folha tema.css (sempre a última), o script que escolhe o modo antes de a página aparecer
  e o botão de trocar no cabeçalho. Tudo entre marcadores tm15; rodar de novo não muda nada.
- pagina(f) aplica em um arquivo só; indices.py usa na coleta automática.
"""

import hashlib, re, sys
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
sys.path.insert(0, str(Path(__file__).resolve().parent))
import barra  # noqa: E402

BG = {
    "#fff": "--sup",
    "#ffffff": "--sup",
    "#fafafa": "--pag",
    "#f1f5f9": "--sup2",
    "#fbf7ec": "--sup3",
    "#f4ead6": "--sup3",
    "#e9eef8": "--sup2",
    "#e5e7eb": "--lin",
    "#cbd5e1": "--lin2",
    "#ead7a6": "--sup3",
    "#0b1d40": "--az",
    "#132a55": "--az2",
    "#0b1220": "--az3",
    "#e6f4ec": "--vds",
    "#fbe9ec": "--vms",
}
TX = {
    "#0b1d40": "--tf",
    "#132a55": "--tf",
    "#1f2937": "--t",
    "#4b5563": "--t2",
    "#6b7280": "--t2",
    "#86662c": "--to",
    "#6b5122": "--to",
    "#1a7a43": "--tv",
    "#15693a": "--tv",
    "#8a0e22": "--tr",
}
LN = {
    "#cbd5e1": "--lin",
    "#e5e7eb": "--lin",
    "#ead7a6": "--lin",
    "#0b1d40": "--lf",
    "#132a55": "--lf",
    "#6b7280": "--lin2",
    "#fff": "--sup",
    "#fafafa": "--pag",
    "#86662c": "--to",
    "#1a7a43": "--tv",
}
HEX = re.compile(r"#(?:[0-9a-f]{6}|[0-9a-f]{3})\b", re.I)
OURO = re.compile(r"background[^;]*(#c89f54|#d8b371|var\(--(?:gold|g|ou)\))")
FONTE = "https://fonts.googleapis.com/css2?family=Cinzel:wght@600&family=Source+Sans+3:wght@400;500;600;700&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap"
MODO = (
    "<script>(function(){var d=document.documentElement,s;try{s=localStorage.getItem('tema')}catch(e){}"
    "d.dataset.tema=s||(matchMedia('(prefers-color-scheme:dark)').matches?'escuro':'claro')})()</script>"
)


def decl(d, vs, bloco):
    if ":" not in d:
        return d
    p, v = d.split(":", 1)
    q = p.strip().lower()
    if "url(" in v and "data:" in v or q.startswith("--") and q[2:4] != "bl":
        return d
    v = re.sub(r"var\((--[\w-]+)(?:,[^()]*)?\)", lambda m: vs.get(m[1], m[0]), v)
    if q.startswith("background"):
        M = BG
    elif q in (
        "color",
        "fill",
        "stroke",
        "caret-color",
        "-webkit-text-fill-color",
        "text-decoration-color",
    ):
        M = TX
        if q == "color" and OURO.search(bloco):
            return p + ":" + v
    elif q.startswith(("border", "outline", "--bl")):
        M = LN
        v = re.sub(
            r"rgba\((?:0, ?0, ?0|148, ?163, ?184), ?\.?0?\.?\d+\)", "var(--lin)", v
        )
    else:
        M = {}
    return (
        p
        + ":"
        + HEX.sub(lambda m: f"var({M[m[0].lower()]})" if m[0].lower() in M else m[0], v)
    )


def css(t, vs):
    t = re.sub(
        r"\{([^{}]*)\}",
        lambda m: "{"
        + ";".join(decl(d, vs, m[1]) for d in re.split(r";(?![^()]*\))", m[1]))
        + "}",
        t,
    )
    t = re.sub(r"(?<![\w-])Inter,\s*system-ui", '"Source Sans 3",system-ui', t)
    t = re.sub(r"""["']Inter["']""", '"Source Sans 3"', t)
    t = t.replace("font-family:Inter", 'font-family:"Source Sans 3"')
    return re.sub(r"""["']Playfair Display["']""", '"Source Serif 4"', t)


def vars_(t):
    d = {m[1]: m[2] for m in re.finditer(r"(--[\w-]+):\s*(#[0-9a-fA-F]{3,6})\b", t)}
    if re.search(r"--line:\s*rgba\(0,", t):
        d["--line"] = "var(--lin)"
    return d


ASSETS = [f for f in sorted((ROOT / "assets").glob("*.css")) if f.name != "tema.css"]
BASE = {}
for _f in ASSETS:
    BASE.update(vars_(_f.read_text(encoding="utf-8")))


def ver(n):
    return hashlib.md5((ROOT / "assets" / n).read_bytes()).hexdigest()[:8]


def botao(lang):
    return (
        f'<!--tm15--><button type="button" class="tm15" aria-label="{barra.T[lang]["tema"]}"><svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true">'
        '<path fill="currentColor" d="M12 3a9 9 0 1 0 0 18V3z"/><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/></svg></button><!--/tm15-->'
    )


INICIO = {"en": "Home", "es": "Inicio", "pt-pt": "Página inicial"}


def pagina(f):
    o = f.read_text(encoding="utf-8")
    t = re.sub(r"<!--tm15-->.*?<!--/tm15-->", "", o, flags=re.S)
    vs = {**BASE, **vars_(" ".join(re.findall(r"<style.*?</style>", t, re.S)))}
    t = re.sub(
        r"(<style[^>]*>)(.*?)(</style>)",
        lambda m: m[1] + css(m[2], vs) + m[3],
        t,
        flags=re.S,
    )
    t = re.sub(
        r'(?<=\s)style="([^"]*)"',
        lambda m: 'style="' + css("{" + m[1] + "}", vs)[1:-1].replace('"', "'") + '"',
        t,
    )
    t = re.sub(
        r'https://fonts\.googleapis\.com/css2\?family=(?:Inter|Cinzel)[^"]*',
        FONTE.replace("&", "&amp;") if "&amp;family" in t else FONTE,
        t,
    )
    cab = f'<!--tm15-->{MODO}<link rel="stylesheet" href="/assets/tema.css?v={ver("tema.css")}"><script defer src="/assets/tema.js?v={ver("tema.js")}"></script><!--/tm15-->'
    t = t.replace("</head>", cab + "</head>", 1)
    lang = f.relative_to(ROOT).parts[0]
    b = botao(lang if lang in barra.T else "pt")
    # cabeçalho interno e da inicial: depois do menu; EN/ES com menu próprio: antes do botão de abrir
    h = re.search(r'<header class="(hd8|top h12|top)".*?</header>', t, re.S)
    assert h, f"sem cabeçalho: {f}"
    c = h[0]
    c2 = (
        c.replace('<details class="mb12">', b + '<details class="mb12">', 1)
        if h[1] == "top h12"
        else re.sub(
            r"</nav>(?!.*</nav>)", lambda _: "</nav>" + b, c, count=1, flags=re.S
        )
    )
    assert c2 != c, f"sem lugar para o botão: {f}"
    # EN, ES e PT-PT: link da página inicial no topo do menu que abre (h12 já tem; o português usa portal.py)
    if lang in ("en", "es", "pt-pt") and h[1] != "top h12" and f'class="lk" href="/{lang}/"' not in c:
        ini = f"/{lang}/" if h[1] == "hd8" else "#inicio"
        c2 = re.sub(
            r'<nav id="(?:nav8|site-nav)"[^>]*>',
            lambda m: f'{m[0]}<!--tm15--><a class="lk in15" href="{ini}">{INICIO[lang]}</a><!--/tm15-->',
            c2,
            count=1,
        )
    t = t.replace(c, c2, 1)
    if t != o:
        f.write_text(t, encoding="utf-8")


def main():
    for f in ASSETS:
        o = f.read_text(encoding="utf-8")
        t = css(o, BASE)
        if t != o:
            f.write_text(t, encoding="utf-8")
    n = 0
    for f in [*sorted(ROOT.rglob("index.html")), ROOT / "404.html"]:
        if (
            not f.relative_to(ROOT)
            .as_posix()
            .startswith(("_", ".git", "boletim/email/"))
        ):
            pagina(f)
            n += 1
    print(f"tema: claro e escuro em {n} páginas")


if __name__ == "__main__":
    main()
