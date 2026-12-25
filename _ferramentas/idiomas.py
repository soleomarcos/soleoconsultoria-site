#!/usr/bin/env python3
"""Páginas em inglês, espanhol e português de Portugal. Rodar depois do round11: python3 _ferramentas/idiomas.py .

- Aplica as correções de tradução de _dados/idiomas.py e o calendário da reforma nas quatro homes.
- Nas homes EN/ES, "Book a consultation" abre o formulário no idioma (assets/r12.js), e não o Google Forms em português.
  Nas homes PT-PT, os temas marcados vão para o Google Forms com o rótulo que existe no formulário.
- Nas páginas internas EN/ES: cabeçalho com menu e idiomas, menu lateral, "Keep reading" e hreflang.
Idempotente: blocos entre <!--r12--> e <!--/r12--> são refeitos a cada execução.
Página nova em EN ou ES: incluir em PAGINAS (_dados/idiomas.py); o gerador cuida do resto.
"""
import hashlib, html, json, re, sys
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
sys.path.insert(0, str(ROOT / "_dados"))
import barra  # noqa: E402
from capas_icones import capa_de  # noqa: E402
from idiomas import ANOS, EXTERNAS, GUIAS, PAGINAS, TEXTOS, UI  # noqa: E402

SITE = "https://www.soleoconsultoria.com.br"
HOJE = "2026-12-25"
esc = lambda s: html.escape(s, quote=True)
bl = lambda s: "<!--r12-->" + s + "<!--/r12-->"
ver = lambda n: hashlib.md5((ROOT / "assets" / n).read_bytes()).hexdigest()[:8]
ARQ = ["index.html", "pt-pt/index.html"] + [u.strip("/") + "/index.html" for ps in PAGINAS.values() for u, _, _ in ps]
HREF = {"/en/brazil-tax-reform-consulting/": {"en": "/en/brazil-tax-reform-consulting/", "es": "/es/consultoria-reforma-tributaria-brasil/", "x-default": "/en/brazil-tax-reform-consulting/"}}
HREF["/es/consultoria-reforma-tributaria-brasil/"] = HREF["/en/brazil-tax-reform-consulting/"]
PAR = {"/en/brazil-tax-reform-consulting/": ("/", "/es/consultoria-reforma-tributaria-brasil/"), "/es/consultoria-reforma-tributaria-brasil/": ("/", "/en/brazil-tax-reform-consulting/"),
       "/en/cbs-ibs-simulator/": ("/simulador-cbs-ibs/", "/es/simulador-cbs-ibs/"), "/es/simulador-cbs-ibs/": ("/simulador-cbs-ibs/", "/en/cbs-ibs-simulator/")}


def ler(f):
    return (ROOT / f).read_text(encoding="utf-8")


def flex(s):
    return re.compile(r"\s+".join(re.escape(w) for w in s.split(" ")))


def textos(f, t):
    for a, b in TEXTOS.get(f, []):
        t = flex(a).sub(lambda _: b, t)
    return t


def minutos(slug):
    m = re.search(r"<main.*?</main>", ler(f"artigos/{slug}/index.html"), re.S)[0]
    m = re.sub(r"<!--r11-->.*?<!--/r11-->|<(script|style|aside)\b.*?</\1>", "", m, flags=re.S)
    return max(2, round(len(re.sub(r"<[^>]+>", " ", m).split()) / 200))


def itens_temas(t):
    return json.loads(re.search(r"const TEMAS = (\{.*?\});\n", t)[1])


def home(f, t, base):
    a = ANOS[f]
    m = re.search(r"const YEARS=\[\n(.*?)\n\s*\];", t, re.S)
    linhas = m[1].split("\n") if m else []  # a página em português não tem mais o calendário da reforma
    for i, l in enumerate(linhas):
        if l.strip().startswith(("['2026'", "['2027'")):
            cab, corpo = re.match(r"(\s*\['\d+','[^']*',\[)(.*)(\]\],?)$", l).group(1, 2)
            fim = l[len(cab) + len(corpo):]
            its = re.findall(r"'((?:[^'\\]|\\.)*)'", corpo)
            if "'2026'" in cab:
                its[2] = a["opcao"]
            else:
                its = [a["cbs"], a["is"], its[2], a["marco"]]
            linhas[i] = cab + ",".join(f"'{x}'" for x in its) + fim
    if m:
        t = t[:m.start(1)] + "\n".join(linhas) + t[m.end(1):]
    t = re.sub(r"(<p class=\"fonte-cal\">.*?)12/11/2026", r"\g<1>23/12/2026", t, flags=re.S)
    # contato repetido: a segunda linha de WhatsApp tinha o mesmo número
    t = re.sub(r'\s*<div class="row">\s*<small>WhatsApp \((?:alternativo|alternate)\)</small\s*>.*?</div>', "", t, flags=re.S)
    t = re.sub(r'("telephone": )\[\s*"(\+55-43-99156-0185)",\s*"\2"\s*\]', r'\1"\2"', t)
    # tempo de leitura real nos cartões
    def card(x):
        return re.sub(r"\d+( min (?:de leitura|read|de lectura))", lambda y: str(minutos(x[1])) + y[1], x[0])
    t = re.sub(r'<li><a href="[^"]*/artigos/([a-z0-9-]+)/">.*?</li>', card, t, flags=re.S)
    if f == "index.html":
        return t
    lang = f.split("/")[0]
    if lang in UI:
        k = 1 if lang == "en" else 2
        def tit(x):
            g = next((g for g in GUIAS if g[0] == x[1]), None)
            return re.sub(r'<b(?: lang="pt-BR")?>.*?</b>', f"<b>{esc(g[k])}</b>", x[0], flags=re.S) if g else x[0]
        t = re.sub(r'<li><a href="[^"]*/artigos/([a-z0-9-]+)/">.*?</li>', tit, t, flags=re.S)
        t = t.replace("window.open(formUrl(),'_blank','noopener');return}", "window.soleo12&&window.soleo12([...sel.trib,...sel.leg,...sel.fin]);return}")
    else:
        # o pré-atendimento é em português do Brasil: envia o texto da home em português do Brasil
        mapa = {y[0]: x[0] for g in base for x, y in zip(base[g]["itens"], itens_temas(t)[g]["itens"]) if x[0] != y[0]}
        t = re.sub(r"\n      const ROTULO = .*?;(?=\n)", "", t)
        t = t.replace("\n      const FORM = ", "\n      const ROTULO = " + json.dumps(mapa, ensure_ascii=False) + ";\n      const FORM = ", 1)
        t = t.replace("all.push(v)", "all.push(ROTULO[v]||v)")
    return t


FONTES = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Playfair+Display:wght@400;600&display=swap">'


def recursos(t):
    if "fonts.googleapis.com/css2" not in t:
        t = t.replace("</head>", bl(FONTES) + "</head>", 1)
    t = t.replace("</head>", bl(f'<link rel="stylesheet" href="/assets/r12.css?v={ver("r12.css")}">') + "</head>", 1)
    i = t.rindex("</body>")
    return t[:i] + bl(f'<script src="/assets/r12.js?v={ver("r12.js")}" defer></script>') + t[i:]


def cabecalho(lang, u, svgs):
    L, h = UI[lang], f"/{lang}/"
    nav = [(p[0], p[1]) for p in PAGINAS[lang][:1] + EXTERNAS[lang][:1] + PAGINAS[lang][1:]] + [(h + "#solucoes", L["temas"]), (h + "#reforma", L["cal"]), (h + "#guias", L["guias"]), (h + "#contato", L["contato"])]
    pt, ou = PAR.get(u, ("/", "/es/" if lang == "en" else "/en/"))
    alvo = {"pt-BR": pt, "pt-PT": "/pt-pt/", lang: u, ("es" if lang == "en" else "en"): ou}
    lb = re.sub(r'<a href="[^"]*" hreflang="([^"]+)"([^>]*)>', lambda m: f'<a href="{alvo[m[1]]}" hreflang="{m[1]}"' + m[2].replace(' class="on" aria-current="true"', "") + (' class="on" aria-current="true"' if m[1] == lang else "") + ">", svgs)
    lk = "".join(f'<a href="{x}"{" aria-current=\"page\"" if x == u else ""}>{esc(n)}</a>' for x, n in nav)
    return (f'{lb}<header class="top h12"><div class="in"><a class="brand" href="{h}"><img src="/brasao-104.webp" width="44" height="44" alt=""><span>{L["brand"]}</span></a>'
            f'<nav aria-label="{L["menu"]}">{lk}</nav><button type="button" class="bk12" data-in12>{L["reuniao"]}</button>'
            f'<details class="mb12"><summary>{L["menu"]}</summary><div>{lk}</div></details></div></header>')


def slug(s):
    import unicodedata
    s = unicodedata.normalize("NFD", html.unescape(re.sub(r"<[^>]+>", "", s))).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:60]


def interna(u, t, svgs):
    lang = u.split("/")[1]
    L, k = UI[lang], 1 if lang == "en" else 2
    t = re.sub(r'<header class="top">.*?</header>', "", t, count=1, flags=re.S)
    t = re.sub(r"(<body[^>]*>)\s*", lambda m: m[1] + bl(cabecalho(lang, u, svgs)) + "\n", t, count=1)
    if u in HREF and 'hreflang="x-default"' not in t:
        t = re.sub(r'(<link rel="canonical"[^>]*>)', lambda m: m[1] + "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{x}">' for l, x in HREF[u].items()), t, count=1)
    # índice da página
    i, j = t.index("<main"), t.index("</main>")
    m, toc = t[i:j], []
    def h2(x):
        if re.search(r'class="cta"[^>]*>\s*$', m[max(0, x.start() - 60):x.start()]):
            return x[0]
        d = slug(x[1]); toc.append((d, re.sub(r"<[^>]+>", "", x[1])))
        return f'<h2 id="{d}">{x[1]}</h2>'
    m = re.sub(r'<h2(?: id="[^"]*")?>(.*?)</h2>', h2, m, flags=re.S)
    m = re.sub(r"<main[^>]*>(?:<article class=\"a12\">)?", '<main class="g11 l12"><article class="a12">', m, count=1).replace("</article>", "")
    ol = "".join(f'<li><a href="#{d}">{x}</a></li>' for d, x in toc)
    m = m.replace("</h1>", "</h1>" + bl(f'<details class="tocm11"><summary>{L["nesta"]} ({len(toc)} {L["topicos"]})</summary><ol>{ol}</ol></details>'), 1)
    li = lambda xs: "<ul>" + "".join(f'<li><a href="{a}">{esc(b)}</a></li>' for a, b in xs) + "</ul>"
    outras = [p for p in PAGINAS[lang][1:] + EXTERNAS[lang][:1] + PAGINAS[lang][:1] if p[0] != u]
    h = f"/{lang}/"
    guias = [(f"/artigos/{g[0]}/", g[k]) for g in GUIAS]
    img = lambda s, w: f'<img src="/img/capas/{s}-640.webp" {w} alt="" loading="lazy" decoding="async">'
    lat = (f'<aside class="lat11 dir15" aria-label="{barra.T[lang]["nl"]}"><div class="st11">{barra.boletim(lang, "pagina")}<nav class="toc11 fix15" aria-label="{L["nesta"]}"><b>{L["nesta"]}</b><ol>{ol}</ol></nav>'
           f'<div class="ct15"><b>{barra.T[lang]["ct"]}</b><p>{barra.T[lang]["cp"]}</p><button type="button" data-in12>{L["reuniao"]}</button></div></div></aside><aside class="lat11 esq15" aria-label="{L["lateral"]}"><div class="st11">'
           f'<div class="sug11"><b>{L["leia"]}</b><ul>' + "".join(f'<li><a href="{a}" data-c11="lateral"><img src="{capa_de(a)}" width="72" height="54" alt="" loading="lazy" decoding="async"><span>{esc(b)}</span></a></li>' for a, b, _ in outras if a != h)
           + "".join(f'<li><a href="{a}" data-c11="lateral">{img(g[0], "width=\"72\" height=\"54\"")}<span>{esc(b)}</span></a></li>' for (a, b), g in zip(guias[2:5], GUIAS[2:5])) + "</ul></div>"
           f'<nav class="map11" aria-label="{L["mapa"]}"><b>{L["mapa"]}</b>'
           f'<details open><summary>{L["paginas"]}</summary>{li([(a, b) for a, b, _ in PAGINAS[lang] + EXTERNAS[lang]])}</details>'
           f'<details><summary>{L["home"]}</summary>{li([(h + "#solucoes", L["temas"]), (h + "#contratos", L["contratos"]), (h + "#reforma", L["cal"]), (h + "#guias", L["guias"]), (h + "#contato", L["contato"])])}</details>'
           f'<details><summary>{L["artigos"]}</summary>{li(guias + [("/artigos/", L["todos"])])}</details></nav></div></aside>')
    m += "</article>" + bl(lat)
    # continue lendo
    p = outras[0]
    cont = (f'<section class="cont11" aria-labelledby="cont11-t"><div class="in11"><p class="kk11">{L["kk"]}</p><h2 id="cont11-t">{L["cont"]}</h2>'
            f'<a class="prox11" href="{p[0]}" data-c11="proxima"><img src="{capa_de(p[0])}" width="640" height="336" alt="" loading="lazy" decoding="async"><span class="tx11"><b>{esc(p[1])}</b><span>{esc(p[2])}</span><em>{L["abrir"]} →</em></span></a><div class="cards11">'
            + "".join(f'<a href="/artigos/{g[0]}/" data-c11="sugestao">{img(g[0], "width=\"640\" height=\"336\"")}<span class="tx11"><b>{esc(g[k])}</b><em>{L["pt"]} · {minutos(g[0])} {L["min"]}</em></span></a>' for g in (GUIAS[2], GUIAS[7], GUIAS[4])) + "</div></div></section>")
    t = t[:i] + m + "</main>" + bl(cont) + t[j + 7:]
    # o convite final também abre o formulário no idioma
    if "data-in12>" + L["iniciar"] not in t:
        t = re.sub(r'(<(?:section|div) class="cta"[^>]*>.*?)(<a class="btn")', lambda x: x[1] + f'<button type="button" class="btn b12" data-in12>{L["iniciar"]}</button> ' + x[2], t, count=1, flags=re.S)
    return t


def sitemap(mud):
    f = ROOT / "sitemap.xml"
    s = f.read_text(encoding="utf-8")
    for a in mud:
        u = SITE + "/" + a.replace("index.html", "")
        s = re.sub(r"(<loc>" + re.escape(u) + r"</loc>\s*<lastmod>)[\d-]+", r"\g<1>" + HOJE, s)
    f.write_text(s, encoding="utf-8")


def main():
    base = itens_temas(ler("index.html"))
    svgs = re.search(r'<div class="langbar".*?</div>', ler("en/index.html"), re.S)[0]
    mud = []
    for f in ARQ:
        t0 = ler(f)
        t = re.sub(r"<!--r12-->.*?<!--/r12-->", "", t0, flags=re.S)
        t = textos(f, t)
        if f in ANOS:
            t = home(f, t, base)
        elif f.split("/")[0] in UI:
            t = interna("/" + f.replace("index.html", ""), t, textos("en/index.html", svgs))
        if f.split("/")[0] in UI:
            t = recursos(t)
        if t != t0:
            (ROOT / f).write_text(t, encoding="utf-8")
            mud.append(f)
    sitemap(mud)
    print(f"idiomas: {len(mud)} páginas alteradas de {len(ARQ)}")


if __name__ == "__main__":
    main()
