# -*- coding: utf-8 -*-
"""Negócios em Dados em inglês e espanhol: /en/insights/<slug>/ e /es/estudios/<slug>/, com índice em cada idioma.

Textos em _dados/estudos_en.py e _dados/estudos_es.py ("pt" aponta o artigo original, de onde saem capa, fontes e data).
Artigos escritos direto em inglês ou espanhol, sem original em português: _dados/novos_en/ e _dados/novos_es/.
Liga as três versões por hreflang, põe o aviso de idioma no artigo em português e atualiza sitemap e llms.txt.
Idempotente. Rodar depois do en_empresas e antes da paleta. Uso: python3 _ferramentas/estudos_idiomas.py .
"""
import importlib.util
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parent))
import en_empresas as en  # noqa: E402
# carregado pelo caminho: _dados/estudos.py tem o mesmo nome
_s = importlib.util.spec_from_file_location("gera_estudos", Path(__file__).resolve().parent / "estudos.py")
es_pt = importlib.util.module_from_spec(_s)
_s.loader.exec_module(es_pt)
from estudos_en import EN  # noqa: E402
from estudos_es import ES  # noqa: E402
from chamadas_idiomas import EN_CH, ES_CH, TX_CH, casos, passos  # noqa: E402
from novos_idiomas import ORIG  # noqa: E402

ROOT, SITE, r8, r11, esc = en.ROOT, en.SITE, en.r8, en.r11, en.esc
PT = {a["slug"]: a for a in es_pt.ESTUDOS}
FONTES = json.loads((ROOT / "_dados/fontes_idiomas.json").read_text(encoding="utf-8"))
MES = {"en": "January February March April May June July August September October November December".split(),
       "es": "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()}
RAIZ = {"en": "/en/insights/", "es": "/es/estudios/"}
TX = {
    "en": dict(marca="Soléo Business Consulting", loc="en_US", ini="Home", sec="Business insights", curta="Short answer", bt="Contact us", ficha="About the study", fonte="Source", item="Item",
               nesta="On this page", faq="Common questions", fontes="Sources", leia="Read next", min="min read", por="By Marcos Soléo and Mariana Ehlers Pinto", atual="Updated", conv="Talk to us", todos="See all articles", serv="Our services",
               wa="Hello! I read an article on your website and would like to talk about our company in Brazil.", outro="Este artigo em português", outro2="Este artículo en español",
               nota="General information on Brazilian rules as of the update date. Examples in reais are our own calculations.",
               t="Business Insights: Research and Data on Brazil", d="Economic research, country data and business history explained for companies that sell, hire or invest in Brazil, with sources and practical steps.",
               h="Research and data for companies doing business in Brazil", l="Each article starts with a study or a documented fact, shows the number with its source and ends with a decision you can make.",
               p="Pricing, contracts, credit, staff, succession. We read the original study, say where it applies and where it does not, and rework the numbers for a company in Brazil.",
               c="Would you like to know what one of these studies means for your numbers in Brazil? We work it out with you."),
    "es": dict(marca="Soléo Consultoría Empresarial", loc="es_419", ini="Inicio", sec="Estudios y datos", curta="Respuesta corta", bt="Contáctenos", ficha="Ficha del estudio", fonte="Fuente", item="Concepto",
               nesta="En esta página", faq="Preguntas frecuentes", fontes="Fuentes", leia="Siga leyendo", min="min de lectura", por="Por Marcos Soléo y Mariana Ehlers Pinto", atual="Actualizado el", conv="Hable con nosotros", todos="Ver todos los artículos", serv="Nuestros servicios",
               wa="¡Hola! Leí un artículo en su sitio y quiero hablar sobre nuestra empresa en Brasil.", outro="Este artigo em português", outro2="This article in English",
               nota="Información general sobre las reglas brasileñas en la fecha de actualización. Los ejemplos en reales son cálculos nuestros.",
               t="Estudios y datos para empresas en Brasil", d="Investigación económica, datos de países e historia empresarial explicados para quien vende, contrata o invierte en Brasil, con fuentes y pasos prácticos.",
               h="Estudios y datos para empresas que operan en Brasil", l="Cada artículo parte de un estudio o de un hecho documentado, muestra el número con su fuente y termina en una decisión que usted puede tomar.",
               p="Precio, contratos, crédito, equipo, sucesión. Leemos el estudio original, decimos dónde vale y dónde no, y rehacemos la cuenta para una empresa en Brasil.",
               c="¿Quiere saber qué significa uno de estos estudios en los números de su empresa en Brasil? Hacemos esa cuenta con usted."),
}
SERV = {"en": [(en.HUB, "Foreign companies in Brazil"), (en.LIT, "Consumer litigation defense"), (en.REP, "Legal representative and entry"), (en.CUS, "Import and customs"), (en.TAX, "Tax Reform consulting")],
        "es": [("/es/consultoria-reforma-tributaria-brasil/", "Consultoría en CBS e IBS"), ("/es/simulador-cbs-ibs/", "Simulador CBS e IBS")]}
TROCA_ES = [("Tell us about your case", "Cuéntenos su caso"), ("Five short answers let us prepare the first conversation. It has no cost.", "Con cinco respuestas cortas preparamos la primera conversación. Es gratuita."),
            ("Company and country", "Empresa y país"), ("Company or registration in Brazil?", "¿Tiene empresa o registro en Brasil?"), ("Entity in Brazil", "Empresa en Brasil"),
            ("Open cases in Brazil", "Procesos abiertos en Brasil"), ("Open cases", "Procesos abiertos"), ("What happened, and the next deadline", "Qué ocurrió y cuál es el próximo plazo"), ("Matter and next deadline", "Asunto y próximo plazo"),
            ("None yet", "Ninguno"), ("2 to 20", "2 a 20"), ("21 to 100", "21 a 100"), ("More than 100", "Más de 100"), (">Select<", ">Elija<"), (">Yes<", ">Sí<"), ("Not sure", "No lo sé"),
            ("Send by email", "Enviar por correo"), ("Send by WhatsApp", "Enviar por WhatsApp"), ("The buttons open your own email or WhatsApp with the message ready. This site does not store your answers. Direct email:", "Los botones abren su correo o WhatsApp con el mensaje listo. Este sitio no guarda sus respuestas. Correo directo:"),
            ("Hello! I would like to talk about a case in Brazil.", "¡Hola! Quiero conversar sobre un caso en Brasil."), ("Page: ", "Página: "), ("Case in Brazil: ", "Caso en Brasil: "), ("new inquiry", "nueva consulta"), ("en_intake", "es_intake")]


def es(h):
    for a, b in TROCA_ES:
        assert a in en.FORM + en.JS, a
        h = h.replace(a, b)
    return h


def topo(lang, u):
    if lang == "en":
        return en.header(u)
    nav = [("Inicio", "/es/"), ("Estudios y datos", RAIZ["es"]), ("Reforma tributaria", "/es/consultoria-reforma-tributaria-brasil/"), ("Simulador CBS e IBS", "/es/simulador-cbs-ibs/")]
    lk = "".join(f'<a class="lk{" on" if v == u else ""}" href="{v}"{" aria-current=\"page\"" if v == u else ""}>{t}</a>' for t, v in nav)
    m = TX["es"]["marca"]
    return (f'<header class="hd8"><div class="w8"><a class="brand8" href="/es/"><img src="/brasao-104.webp" alt="Escudo de {m}" width="44" height="44"><span>{m}</span></a>'
            '<div class="right8"><a class="btn8 sm cta8m" href="#contact">Contáctenos</a><button class="tog8" type="button" aria-expanded="false" aria-controls="nav8" aria-label="Abrir menú"><span></span></button>'
            f'<nav id="nav8" aria-label="Menú principal">{lk}<a class="btn8 sm" href="#contact">Contáctenos</a></nav></div></div></header>')


def pe(lang):
    if lang == "en":
        return en.FOOT
    m = TX["es"]["marca"]
    return (f'<footer class="ft8"><div class="w8 g"><div><div class="b8"><img src="/brasao-104.webp" alt="" width="52" height="52" loading="lazy"><b>{m}</b></div>'
            "<p>Atención a empresas en Brasil y en el exterior, 100% en línea, en español, inglés y portugués.</p>"
            f'<p class="legal">{m} es el nombre comercial de 68.804.940 MARCOS ANTONIO GONCALVES SOLEO · CNPJ (registro de empresa en Brasil) 68.804.940/0001-77 · Rua Piauí, 211, Sala 41, 4.º piso, Centro, Londrina, PR, 86010-420, Brasil · © 2026</p></div>'
            f'<div><h3>Contenido</h3><ul><li><a href="{RAIZ["es"]}">Estudios y datos</a></li><li><a href="/es/#reforma">Calendario de la reforma</a></li></ul></div>'
            '<div><h3>Servicios</h3><ul><li><a href="/es/consultoria-reforma-tributaria-brasil/">Consultoría en CBS e IBS</a></li><li><a href="/es/simulador-cbs-ibs/">Simulador CBS e IBS</a></li></ul></div>'
            f'<div><h3>Contacto</h3><ul><li><a href="{en.WA}{quote(TX["es"]["wa"])}" target="_blank" rel="noopener">WhatsApp +55 43 99156-0185</a></li><li><a href="mailto:{en.MAIL}">{en.MAIL}</a></li><li><a href="https://www.linkedin.com/company/soleoconsultoria/" target="_blank" rel="noopener">LinkedIn</a></li><li><a href="https://www.youtube.com/@soleoconsultoria" target="_blank" rel="noopener">YouTube</a></li>'
            '<li><a href="/politica-de-privacidade/" hreflang="pt-BR">Privacidad (en portugués)</a></li><li><a href="/" hreflang="pt-BR" lang="pt-BR">Português</a></li></ul></div></div></footer>')


def data(lang, iso):
    a, m, d = iso.split("-")
    return f"{MES['en'][int(m) - 1]} {int(d)}, {a}" if lang == "en" else f"{int(d)} de {MES['es'][int(m) - 1]} de {a}"


def tabelas(h, item):
    """Tabela dos artigos no formato .tw (vira cartão no celular)."""
    def uma(m):
        cab = [re.sub(r"<[^>]+>", "", c) or item for c in re.findall(r"<th[^>]*>(.*?)</th>", m[0])]
        h = m[0].replace('aria-label="Item"', f'aria-label="{item}"')
        h = re.sub(r"<tr>((?:<td>.*?</td>)+)</tr>", lambda r: "<tr>" + "".join(f'<td data-t="{esc(c)}">{v}</td>' for c, v in zip(cab, re.findall(r"<td>(.*?)</td>", r[1]))) + "</tr>", h)
        return f'<div class="tw">{h}</div>'
    return re.sub(r"<table>.*?</table>", uma, h, flags=re.S)


def cartoes(lang, xs):
    L = TX[lang]
    return '<div class="ests">' + "".join(
        f'<a class="est" href="{RAIZ[lang]}{a["slug"]}/"><img src="/img/capas/{a["pt"]}-640.webp" width="640" height="336" alt="" loading="lazy" decoding="async"><span class="tx"><small>{esc(a["area"])}</small><b>{esc(a["h1"])}</b>'
        f'<span>{esc(a["desc"])}</span><em>{a["min"]} {L["min"]}</em></span></a>' for a in xs) + "</div>"


def pagina(lang, u, p, base, alt):
    """p: title, desc, crumb, eb, h1, lead, meta, capa, col, ld (lista extra), msg."""
    L, url = TX[lang], SITE + u
    trilha = [(L["ini"], f"/{lang}/")] + ([] if u == RAIZ[lang] else [(L["sec"], RAIZ[lang])]) + [(p["crumb"], u)]
    ld = {"@context": "https://schema.org", "@graph": p["ld"] + [
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i, "name": n, "item": SITE + v} for i, (n, v) in enumerate(trilha, 1)]}]}
    toc = "".join(f'<a href="#{i}">{t}</a>' for i, t in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', p["col"]))
    lado = (f'<nav class="tocx" aria-label="{L["nesta"]}"><b>{L["nesta"]}</b>{toc}<hr><a href="{RAIZ[lang]}">{L["todos"]}</a></nav>' if toc else
            f'<nav class="tocx" aria-label="{L["serv"]}"><b>{L["serv"]}</b>' + "".join(f'<a href="{v}">{esc(n)}</a>' for v, n in SERV[lang]) + "</nav>")
    ga = "".join(re.findall(r'<script id="ga-guard">.*?</script>|<script async src="https://www\.googletagmanager[^>]*></script>\s*<script>.*?</script>', base, re.S))
    assert "G-QHY0ERBZ2D" in ga
    ico = "".join(re.findall(r'<link rel="(?:icon|apple-touch-icon)"[^>]*>', base))
    hl = "".join(f'<link rel="alternate" hreflang="{k}" href="{SITE}{v}">' for k, v in alt.items())
    cr = " › ".join(f'<a href="{v}">{esc(n)}</a>' if v != u else esc(n) for n, v in trilha)
    css, js, form, r8js = en.CSS, en.JS, en.FORM, r8.JS.replace("Fechar menu", "Close menu").replace("Abrir menu", "Open menu")
    if lang == "es":
        css, js, form, r8js = css.replace("Soléo Business\\A Consulting", "Soléo Consultoría\\A Empresarial"), es(js), es(form), r8.JS.replace("Fechar menu", "Cerrar menú").replace("Abrir menu", "Abrir menú")
    capa = f'{SITE}/img/capas/{p["capa"]}.jpg'
    t = (f'<!doctype html>\n<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
         f'<title>{esc(p["title"])}</title><meta name="description" content="{esc(p["desc"])}"><meta name="robots" content="index, follow, max-image-preview:large"><link rel="canonical" href="{url}">{hl}{ico}'
         f'<meta property="og:type" content="{"website" if u == RAIZ[lang] else "article"}"><meta property="og:locale" content="{L["loc"]}"><meta property="og:site_name" content="{L["marca"]}"><meta property="og:url" content="{url}"><meta property="og:title" content="{esc(p["title"])}"><meta property="og:description" content="{esc(p["desc"])}"><meta property="og:image" content="{capa}"><meta name="twitter:card" content="summary_large_image">'
         f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
         f'<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="{r8.FONTS}">{r8.CSS}{css}{es_pt.css()}{ga}</head><body class="esti">'
         + topo(lang, u) + f'<section class="hero8"><div class="w8"><div class="txt8"><nav class="crumbs" aria-label="Breadcrumb">{cr}</nav><p class="eb8">{esc(p["eb"])}</p><h1>{esc(p["h1"])}</h1><p class="lead">{p["lead"]}</p>'
         f'<div class="ctas8"><a class="btn8" href="#contact">{L["conv"]}</a><a class="btn8 wa" href="{en.WA}{quote(p["msg"])}" target="_blank" rel="noopener">{r8.WA_ICO}WhatsApp</a></div></div>'
         f'<div class="side8"><img class="cap8" src="/img/capas/{p["capa"]}-640.webp" alt="" width="640" height="336"></div></div></section>'
         f'<main class="m8 wide"><div class="lay"><div class="col">{p["meta"]}{p["col"]}{form}<p class="srcn">{L["nota"]}</p></div>'
         f'<aside>{lado}</aside></div></main>'
         + pe(lang) + r8js + js + "</body></html>\n")
    f = ROOT / u.strip("/") / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(r11.comum(t, lang, ""), encoding="utf-8")


def artigo(lang, a, todos, base, alt):
    L, o = TX[lang], PT[a["pt"]]
    u, pub = f'{RAIZ[lang]}{a["slug"]}/', o.get("data", "2026-12-23")
    rev = o.get("rev", pub)
    n = 0

    def h2(m):
        nonlocal n
        n += 1
        return f'<h2 id="s{n}">{m[1]}</h2>'
    corpo = re.sub(r"<h2>(.*?)</h2>", h2, tabelas(a["html"], L["item"]))
    corpo = corpo.replace("<h2 ", casos(lang, a["h1"], (ES_CH if lang == "es" else EN_CH)[a["pt"]]) + "<h2 ", 1)
    faq = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(r)}</p></details>" for q, r in a["faq"])
    i = 1 if lang == "es" else 0
    src = "".join(f'<li><a href="{v}" target="_blank" rel="noopener">{esc(FONTES[v][i])}</a></li>' for v, _ in o["fontes"])
    ordem = [x for s in o["leia"] for x in todos if x["pt"] == s] + [x for x in todos if x["pt"] not in o["leia"]]
    leia = [x for x in ordem if x is not a][:4]
    ou = {"en": "es", "es": "en"}[lang]
    col = (f'<div class="resp"><p><b>{L["curta"]}:</b> {esc(a["curta"])}</p></div>{corpo}'
           + es_pt.ctam(a["msg"], a["pitch"] + " " + a["chamada"], L["bt"]) + passos(lang)
           + f'<section class="fq"><h2 id="faq">{L["faq"]}</h2>{faq}</section><h2 id="src">{L["fontes"]}</h2><ul class="fts">{src}</ul>'
           + f'<h2 id="next">{L["leia"]}</h2>{cartoes(lang, leia)}'
           + f'<p class="sec"><a href="{alt["pt-BR"]}" hreflang="pt-BR" lang="pt-BR">{L["outro"]}</a> · <a href="{alt[ou]}" hreflang="{ou}" lang="{ou}">{L["outro2"]}</a></p>')
    org = {"@type": "Organization", "@id": SITE + "/#org", "name": L["marca"], "url": SITE + "/", "email": en.MAIL, "logo": SITE + "/og-selo.jpg"}
    ld = [{"@type": "Article", "@id": SITE + u + "#article", "headline": a["h1"], "description": a["desc"], "inLanguage": lang, "datePublished": pub, "dateModified": rev, "image": f'{SITE}/img/capas/{a["pt"]}.jpg',
           "mainEntityOfPage": SITE + u, "author": [{"@type": "Person", "name": "Marcos Soléo", "url": SITE + "/sobre/"}, {"@type": "Person", "name": "Mariana Ehlers Pinto", "url": SITE + "/sobre/"}], "publisher": org,
           "translationOfWork": {"@id": f'{SITE}/artigos/{a["pt"]}/'}, "citation": [v for v, _ in o["fontes"]]},
          {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in a["faq"]]}]
    meta = f'<p class="meti">{L["por"]} · {L["atual"]} {data(lang, rev)} · {a["min"]} {L["min"]}</p>'
    pagina(lang, u, dict(title=a["title"], desc=a["desc"], crumb=a["crumb"], eb=f'{L["sec"]} · {a["area"]}', h1=a["h1"], lead=esc(a["desc"]), meta=meta, capa=a["pt"], col=col, ld=ld, msg=a["msg"]), base, alt)


VEND = {"en": ("Contact us on WhatsApp", "I prefer to write through the form", "Table", "Graph", "Practical guides for foreign companies"),
        "es": ("Contáctenos por WhatsApp", "Prefiero escribir por el formulario", "Tabla", "Gráfico", "Guías prácticas para empresas extranjeras")}


def topico(lang, v, h1):
    """Tópico comercial dos artigos originais, com o desenho e a medição das páginas em português."""
    t, x = TX_CH[lang], VEND[lang]
    p2, p3 = t["p"][1:]
    return (f'<section class="vend"><h2 id="help">{esc(v["h"])}</h2><p>{esc(v["abre"])}</p><ul>' + "".join(f"<li>{esc(i)}</li>" for i in v["faz"])
            + f'</ul><h3>{t["h"]}</h3><ol><li>{esc(v["manda"])}</li><li>{p2}</li><li>{p3}</li></ol>' + (f'<p>{esc(v["prazo"])}</p>' if v.get("prazo") else "")
            + f'<div class="bt"><a class="btn" href="{en.WA}{quote(t["oi"].format(h=h1) + v["msg"])}" target="_blank" rel="noopener" data-ev="wa_topico">{x[0]}</a><a href="#contact">{x[1]}</a></div>'
            f'<p class="peq">{t["n"]}</p></section>')


def referencia(x):
    x = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", esc(x).replace("&lt;", "<").replace("&gt;", ">"))
    return "<li>" + re.sub(r"<(https://[^>]+)>", r'<a href="\1" target="_blank" rel="noopener">\1</a>', x) + "</li>"


def original(lang, a, todos, base):
    """Artigo sem versão em português: capa, fontes, casos e tópico comercial vêm do próprio arquivo."""
    L, u, n, g = TX[lang], f'{RAIZ[lang]}{a["slug"]}/', 0, 0

    def h2(m):
        nonlocal n
        n += 1
        return f'<h2 id="s{n}">{m[1]}</h2>'

    def fig(m):
        nonlocal g
        g += 1
        return f'{m[0]}{VEND[lang][3]} {g} – '
    corpo = re.sub(r"<h2>(.*?)</h2>", h2, tabelas(a["html"], L["item"]))
    corpo = re.sub(r'<figure class="graf"><figcaption><b>', fig, corpo)
    corpo = corpo.replace("<h2 ", casos(lang, a["h1"], a["casos"]) + "<h2 ", 1)
    faq = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(r)}</p></details>" for q, r in a["faq"])
    por = {x["slug"]: x for x in todos}
    leia = [por[s] for s in a["leia"]][:4]
    col = (f'<div class="resp"><p><b>{L["curta"]}:</b> {esc(a["curta"])}</p></div>{corpo}{topico(lang, a["venda"], a["h1"])}'
           + f'<section class="fq"><h2 id="faq">{L["faq"]}</h2>{faq}</section><h2 id="src">{L["fontes"]}</h2><ul class="fts">{"".join(map(referencia, a["refs"]))}</ul>'
           + f'<h2 id="next">{L["leia"]}</h2>{cartoes(lang, leia)}')
    org = {"@type": "Organization", "@id": SITE + "/#org", "name": L["marca"], "url": SITE + "/", "email": en.MAIL, "logo": SITE + "/og-selo.jpg"}
    rev = a.get("rev", a["data"])
    ld = [{"@type": "Article", "@id": SITE + u + "#article", "headline": a["h1"], "description": a["desc"], "inLanguage": lang, "datePublished": a["data"], "dateModified": rev, "image": f'{SITE}/img/capas/{a["slug"]}.jpg',
           "mainEntityOfPage": SITE + u, "author": [{"@type": "Person", "name": "Marcos Soléo", "url": SITE + "/sobre/"}, {"@type": "Person", "name": "Mariana Ehlers Pinto", "url": SITE + "/sobre/"}], "publisher": org,
           "citation": [m for x in a["refs"] for m in re.findall(r"<(https://[^>]+)>", x)]},
          {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in a["faq"]]}]
    meta = f'<p class="meti">{L["por"]} · {L["atual"]} {data(lang, rev)} · {a["min"]} {L["min"]}</p>'
    pagina(lang, u, dict(title=a["title"], desc=a["desc"], crumb=a["crumb"], eb=f'{L["sec"]} · {a["area"]}', h1=a["h1"], lead=esc(a["desc"]), meta=meta, capa=a["slug"], col=col, ld=ld, msg=TX_CH[lang]["oi"].format(h=a["h1"]) + a["venda"]["msg"]), base, {lang: u, "x-default": u})
    return u, rev


def guias(lang, xs):
    """Lista dos artigos originais na página de empresas estrangeiras."""
    f = ROOT / en.HUB.strip("/") / "index.html"
    t = re.sub(r"<!--guias-->.*?<!--/guias-->", "", f.read_text(encoding="utf-8"), flags=re.S)
    m = '<section class="who">'
    if xs:
        assert m in t
        t = t.replace(m, f'<!--guias--><h2 id="guides">{VEND[lang][4]}</h2><ul>' + "".join(f'<li><a href="{RAIZ[lang]}{a["slug"]}/">{esc(a["h1"])}</a></li>' for a in xs) + "</ul><!--/guias-->" + m, 1)
    f.write_text(t, encoding="utf-8")


def main():
    base = (ROOT / "en/foreign-companies-brazil/index.html").read_text(encoding="utf-8")
    mapa = {}
    for lang, xs in (("en", EN), ("es", ES)):
        L = TX[lang]
        for a in xs:
            assert a["pt"] in PT and len(a["title"]) <= 62 and 110 <= len(a["desc"]) <= 165, a["slug"]
            mapa.setdefault(a["pt"], {"pt-BR": f'/artigos/{a["pt"]}/'})[lang] = f'{RAIZ[lang]}{a["slug"]}/'
            a["html"] = es_pt.md(a["corpo"], lang, L["bt"], L["ficha"], L["fonte"])
            a["min"] = max(4, round(len(re.sub(r"<[^>]+>", " ", a["html"] + " ".join(q + " " + r for q, r in a["faq"])).split()) / 200))
        for a in ORIG[lang]:
            assert len(a["title"]) <= 62 and 110 <= len(a["desc"]) <= 165, a["slug"]
            h = es_pt.md(a["corpo"], lang, L["bt"], L["ficha"], L["fonte"])
            a["html"] = h.replace("Tabela ", VEND[lang][2] + " ").replace("Fonte: ", L["fonte"] + ": ")
            a["min"] = max(4, round(len(re.sub(r"<[^>]+>", " ", a["html"] + " ".join(q + " " + r for q, r in a["faq"])).split()) / 200))
    for m in mapa.values():
        m["x-default"] = m["en"]
    urls = {}
    alt = {"pt-BR": "/negocios-em-dados/", "en": RAIZ["en"], "es": RAIZ["es"], "x-default": RAIZ["en"]}
    for lang, xs in (("en", EN), ("es", ES)):
        L = TX[lang]
        for a in xs:
            artigo(lang, a, xs, base, mapa[a["pt"]])
            urls[mapa[a["pt"]][lang]] = PT[a["pt"]].get("rev", PT[a["pt"]].get("data", "2026-12-23"))
        novos = ORIG[lang]
        for a in novos:
            u, d = original(lang, a, novos + xs, base)
            urls[u] = d
        xs = novos + xs
        u = RAIZ[lang]
        urls[u] = max(urls.values())
        ld = [{"@type": "CollectionPage", "@id": SITE + u, "url": SITE + u, "name": L["h"], "description": L["d"], "inLanguage": lang, "dateModified": urls[u],
               "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i, "url": f'{SITE}{u}{a["slug"]}/', "name": a["title"]} for i, a in enumerate(xs, 1)]}}]
        pagina(lang, u, dict(title=L["t"], desc=L["d"], crumb=L["sec"], eb=L["marca"], h1=L["h"], lead=L["l"], meta="", capa=xs[len(novos) + 1]["pt"], col=f'<p>{L["p"]}</p>' + cartoes(lang, xs) + es_pt.ctam(L["wa"], L["c"], L["bt"]), ld=ld, msg=L["wa"]), base, alt)
    guias("en", ORIG["en"])
    # artigos em português: hreflang e link para as traduções
    for s, m in [*mapa.items(), (None, alt)]:
        f = ROOT / m["pt-BR"].strip("/") / "index.html"
        t = re.sub(r"<!--esti-->.*?<!--/esti-->", "", f.read_text(encoding="utf-8"), flags=re.S)
        hl = "".join(f'<link rel="alternate" hreflang="{k}" href="{SITE}{v}">' for k, v in m.items())
        t = re.sub(r'(<link rel="canonical"[^>]*>)', lambda x: x[1] + f"<!--esti-->{hl}<!--/esti-->", t, count=1)
        if s:
            assert '<p class="sec">' in t, s
            t = t.replace('<p class="sec">', f'<!--esti--><p class="idi"><a href="{m["en"]}" hreflang="en" lang="en">Read this article in English</a> · <a href="{m["es"]}" hreflang="es" lang="es">Leer este artículo en español</a></p><!--/esti--><p class="sec">', 1)
        f.write_text(t, encoding="utf-8")
    f = ROOT / "sitemap.xml"
    t = f.read_text(encoding="utf-8")
    for u, d in urls.items():
        t = re.sub(rf"\s*<url>\s*<loc>{re.escape(SITE + u)}</loc>.*?</url>", "", t, flags=re.S)
    t = t.replace("</urlset>", "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{d}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>\n" for u, d in urls.items()) + "</urlset>")
    f.write_text(re.sub(r"</url>(?=<url>)", "</url>\n", t), encoding="utf-8")
    f = ROOT / "llms.txt"
    t = re.sub(r"- \[(Business insights|Estudios y datos)\][^\n]*\n", "", f.read_text(encoding="utf-8"))
    m = "- [Brazil tax reform consulting for companies]"
    assert m in t
    f.write_text(t.replace(m, "".join(f'- [{TX[k]["sec"]}]({SITE}{RAIZ[k]}): {TX[k]["d"]}\n' for k in ("en", "es")) + m, 1), encoding="utf-8")
    print("estudos_idiomas:", len(urls), "páginas")


if __name__ == "__main__":
    main()
