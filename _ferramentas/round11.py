# -*- coding: utf-8 -*-
"""Rodada 11: permanência do leitor. É o ÚLTIMO script da sequência.

- Botão flutuante do WhatsApp com balão (todas as páginas, 4 idiomas).
- Convite do boletim (pop-up), só depois de engajamento. Texto e regras em assets/r11.js.
- Menu lateral em artigos, boletins, setores e áreas: índice da página, sugestões, temas,
  mapa do site e busca. No celular o índice vira um menu recolhido no topo do texto.
- "Continue lendo" no fim da leitura: próximo item da trilha do tema, três sugestões,
  perguntas ligadas e etiquetas.
- /problemas-da-empresa/, /temas/ e /temas/<tema>/, /mapa-do-site/ (com busca) e 404.html.
- Os 84 problemas (_dados/problemas.py) entram nas páginas das áreas.
- Filtro por tema em /artigos/, blocos na home, sitemap.xml, llms.txt e assets/busca.json.

Dados: _dados/temas_site.py e _dados/problemas.py. Idempotente: remove os próprios blocos
(marcados com r11) e refaz. Página nova entra sozinha; para dar tema a ela, acrescente em
temas_site.py. Rodar depois do round10.
"""

import hashlib, html, importlib.util, json, re, sys, unicodedata
from pathlib import Path
from urllib.parse import quote

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "_dados"))
import round7 as r7  # noqa: E402
import round8 as r8  # noqa: E402
from areas import AREAS  # noqa: E402
import barra  # noqa: E402
from capas_icones import capa_de  # noqa: E402
from problemas import LEIS, PROBLEMAS  # noqa: E402
from temas_site import PRINCIPAL, REFORMA, SETOR_PADRAO, SETOR_TEMA, TEMAS  # noqa: E402

# _ferramentas/chamadas.py tem o mesmo nome do arquivo de textos em _dados: carrega pelo caminho
_m = importlib.util.spec_from_file_location("chamadas_html", HERE / "chamadas.py")
chamadas = importlib.util.module_from_spec(_m)
_m.loader.exec_module(chamadas)

r5, r6 = r7.r5, r7.r6
ROOT, SITE, HOJE, esc = Path(r5.ROOT).resolve(), r5.SITE, r5.HOJE, html.escape
NICHOS = json.loads((ROOT / "_dados/nichos_ranking.json").read_text(encoding="utf-8"))
SETOR = {n["slug"]: n for n in NICHOS}
TEMA = {t["slug"]: t for t in TEMAS}
AREA = {a["slug"]: a for a in AREAS}
PROB = {p[0]: (s, p) for s, ps in PROBLEMAS.items() for p in ps}
GRUPOS = {"industria": "Indústria", "alimentacao": "Alimentação e bebidas", "imoveis": "Imóveis e construção", "servicos": "Serviços para empresas", "profissoes": "Profissões regulamentadas",
          "comercio": "Comércio", "saude": "Saúde", "tecnologia": "Tecnologia e comunicação", "educacao": "Educação", "financeiro": "Financeiro e seguros", "transporte": "Transporte e logística", "pessoais": "Serviços pessoais e lazer", "agro": "Agro"}
PROB_GRUPO = {  # dúvidas que mais aparecem em cada grupo de setores
    "industria": ["fornecedor-falhou", "tributos-atrasados", "nota-com-cbs-e-ibs", "controle-de-ponto"], "alimentacao": ["ponto-comercial", "alvara-e-licencas", "controle-de-ponto", "formar-preco"],
    "imoveis": ["comprador-desistiu", "corretagem-sem-pagamento", "inquilino-nao-paga", "defeito-depois-da-entrega"], "servicos": ["contratar-pj", "cliente-nao-paga", "reajuste-por-causa-da-cbs", "acao-trabalhista"],
    "profissoes": ["simples-ou-lucro-presumido", "socio-quer-sair", "pro-labore-ou-lucro", "cliente-nao-paga"], "comercio": ["reclamacao-de-produto", "arrependimento-de-compra", "vende-e-nao-sobra", "ponto-comercial"],
    "saude": ["vazamento-de-dados", "limitar-indenizacao", "contratar-pj", "socio-quer-sair"], "tecnologia": ["dono-do-software", "vazamento-de-dados", "contratar-pj", "receber-investidor"],
    "educacao": ["rescindir-antes-do-prazo", "imagens-e-ia", "cameras-na-empresa", "contratar-pj"], "financeiro": ["vazamento-de-dados", "lista-de-contatos", "limitar-indenizacao", "seguradora-negou"],
    "transporte": ["acidente-com-veiculo", "seguradora-negou", "controle-de-ponto", "contratar-pj"], "pessoais": ["contratar-pj", "reclamacao-de-produto", "avaliacao-negativa", "ponto-comercial"],
    "agro": ["safra-frustrada", "arrendamento-ou-parceria", "cpr-sem-entrega", "sucessao-na-fazenda"]}
FERRAMENTAS = [("/materiais/", "Materiais para baixar"), ("/diagnostico-empresarial/", "Diagnóstico empresarial"), ("/simulador-cbs-ibs/", "Simulador de CBS e IBS"), ("/glossario-reforma-tributaria/", "Glossário da reforma"), ("/monte-seu-pacote/", "Monte seu pacote"), ("/exemplo-de-parecer/", "Exemplo de parecer")]
WA_NUM = "https://wa.me/5543991560185?text="
WA_SVG = r8.WA_ICO.replace('class="ico8"', 'width="30" height="30"')


def ler(p):
    return p.read_text(encoding="utf-8")


def ascii_(s):
    return unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode().lower()


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", ascii_(html.unescape(re.sub(r"<[^>]+>", "", s)))).strip("-")[:60].strip("-")


def txt(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


# ---------- limpeza dos próprios blocos ----------
def limpa(t):
    # o bloco de notícias entra dentro do menu lateral: sai antes, senão o fim do menu antigo sobra na página
    t = re.sub(r"<!--r11--><!--nt-->.*?<!--/nt--><!--/r11-->", "", t, flags=re.S)
    t = re.sub(r'(?<=</article>)<div class="sug11">.*?</div></aside><!--/r11-->', "", re.sub(r'(</article>)\s*(?=<div class="sug11">)', r"\1", t), flags=re.S)
    t = re.sub(r"<!--r11-->.*?<!--/r11-->", "", t, flags=re.S)
    return re.sub(r' data-r11m="[^"]*"', "", t)


def bl(s):
    return f"<!--r11-->{s}<!--/r11-->"


# ---------- catálogo ----------
class Pg:
    pass


def tipo_de(u):
    p = u.strip("/").split("/")
    if len(p) == 2:
        return {"artigos": "artigo", "boletim": "boletim", "areas-de-atuacao": "area", "reforma-tributaria-por-setor": "setor", "temas": "tema"}.get(p[0], "pagina")
    return "pagina"


def catalogo():
    out = {}
    for f in sorted(ROOT.rglob("index.html")):
        rel = f.relative_to(ROOT).as_posix()
        if rel.startswith(("_", ".git", "boletim/email/")):
            continue
        u = "/" + rel[:-10]
        t = ler(f)
        g = Pg()
        g.url, g.f, g.lang = u, f, u.split("/")[1] if u.split("/")[1] in ("en", "es", "pt-pt") else "pt"
        g.titulo = re.sub(r"\s*\|\s*Soléo.*$", "", txt(re.search(r"<title>(.*?)</title>", t, re.S)[1]))
        g.desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', t)[1]) if '<meta name="description"' in t else ""
        g.noindex = bool(re.search(r'<meta name="robots" content="[^"]*noindex', t))
        g.tipo = tipo_de(u)
        c = re.search(r'/img/capas/([\w-]+)\.jpg', t.split("</head>")[0])
        g.capa = f"/img/capas/{c[1]}-640.webp" if c and g.tipo == "artigo" and (ROOT / f"img/capas/{c[1]}-640.webp").exists() else capa_de(u)
        m = re.search(r"(\d+) min de leitura", t.split("<main")[0])
        if m:
            g.min = int(m[1])
        else:
            corpo = limpa(t[t.find("<main"):t.find("</main>")])
            g.min = max(2, round(len(txt(re.sub(r"<(script|style|aside)\b.*?</\1>", "", corpo, flags=re.S)).split()) / 200))
        g.temas = []
        if g.lang == "pt":
            for tm in TEMAS:
                if u in tm["trilha"] or u in tm["mais"]:
                    g.temas.append(tm["slug"])
            if g.tipo == "setor":
                n = SETOR[u.strip("/").split("/")[1]]
                g.setor = n
                g.titulo = n["nome"]
                for s in [SETOR_TEMA.get(n["regime"])] + SETOR_PADRAO + [REFORMA]:
                    if s and s not in g.temas:
                        g.temas.append(s)
            if not g.temas and g.tipo in ("artigo", "boletim", "area"):
                g.temas = [REFORMA]
            if u in PRINCIPAL:
                g.temas = [PRINCIPAL[u]] + [x for x in g.temas if x != PRINCIPAL[u]]
        if g.tipo == "area":
            g.titulo = AREA[u.strip("/").split("/")[1]]["nome"]
        out[u] = g
    return out


def proximo(g, C):
    t = TEMA[g.temas[0]]["trilha"]
    if g.url in t:
        i = t.index(g.url)
        if i + 1 < len(t):
            return C[t[i + 1]]
        ordem = [x["slug"] for x in TEMAS]  # fim da trilha: começa a de outro tema da página ou a seguinte
        cand = g.temas[1:] + ordem[(ordem.index(g.temas[0]) + 1) % len(ordem):] + ordem
        for s in cand:
            for u in TEMA[s]["trilha"]:
                if u != g.url and u not in t:
                    return C[u]
    return next(C[u] for u in t if u != g.url)


def sugestoes(g, C, fora, n):
    notas = []
    for k in C.values():
        if k.lang != "pt" or k.url == g.url or k.url in fora or not k.temas or k.noindex:
            continue
        com = [x for x in g.temas if x in k.temas]
        if not com:
            continue
        s = 3 * (k.temas[0] == g.temas[0]) + 2 * (g.temas[0] in k.temas) + len(com)
        s += {"artigo": 2, "area": 1, "pagina": .5, "boletim": 0, "setor": -3}.get(k.tipo, 0)
        if g.tipo == "setor" and k.tipo == "setor":
            s += 7 if k.setor["grupo"] == g.setor["grupo"] else -6
        notas.append((-s, hashlib.md5((g.url + k.url).encode()).hexdigest(), k))
    notas.sort(key=lambda x: x[:2])
    out, cont = [], {}
    lim = {"setor": 2, "boletim": 1, "area": 2, "pagina": 1}
    for _, _, k in notas:
        if cont.get(k.tipo, 0) >= lim.get(k.tipo, 9):
            continue
        cont[k.tipo] = cont.get(k.tipo, 0) + 1
        out.append(k)
        if len(out) == n:
            break
    return out


ROT = {"artigo": "Artigo", "area": "Área de atuação", "setor": "Setor", "boletim": "Boletim", "pagina": "Ferramenta", "tema": "Tema"}


def etiquetas(g, n=9):
    return "".join(f'<a href="/temas/{s}/">{esc(TEMA[s]["curto"])}</a>' for s in g.temas[:n])


def perguntas(g):
    if g.tipo == "setor":
        ids = PROB_GRUPO[g.setor["grupo"]]
    elif g.tipo == "area":
        a = g.url.strip("/").split("/")[1]
        ids = [i for s in g.temas for i in TEMA[s]["problemas"] if PROB[i][0] != a]
    else:
        ids = [i for s in g.temas for i in TEMA[s]["problemas"]]
    return list(dict.fromkeys(ids))[:4]


def plink(i):
    a, p = PROB[i]
    return f"/areas-de-atuacao/{a}/#{i}", p


def continuar(g, C):
    px = proximo(g, C)
    cards = sugestoes(g, C, {px.url}, 3)
    img = lambda k, c: f'<img src="{k.capa}" width="640" height="336" alt="" loading="lazy" decoding="async">' if k.capa else f'<span class="ph11 {c}">{esc(ROT[k.tipo])}</span>'
    t = TEMA[g.temas[0]]
    h = (f'<section class="cont11" aria-labelledby="cont11-t"><div class="in11"><p class="kk11">Próxima leitura · {esc(t["curto"])}</p><h2 id="cont11-t">Continue lendo</h2>'
         f'<a class="prox11" href="{px.url}" data-c11="proxima">{img(px, "g")}<span class="tx11"><b>{esc(px.titulo)}</b><span>{esc(px.desc)}</span><em>{esc(ROT[px.tipo])} · {px.min} min de leitura →</em></span></a>'
         '<div class="cards11">' + "".join(f'<a href="{k.url}" data-c11="sugestao">{img(k, "p")}<span class="tx11"><b>{esc(k.titulo)}</b><em>{esc(ROT[k.tipo])} · {k.min} min</em></span></a>' for k in cards) + "</div>")
    ps = perguntas(g)
    if ps:
        h += '<h3>Dúvidas que costumam vir depois</h3><ul class="duv11">'
        for i in ps:
            u, p = plink(i)
            h += f'<li><a href="{u}" data-c11="duvida">{esc(p[1])}</a></li>'
        h += "</ul>"
    h += f'<p class="tags11"><span>Temas desta página:</span> {etiquetas(g)}<a class="td11" href="/temas/">Todos os temas</a></p></div></section>'
    return bl(h)


# ---------- menu lateral ----------
def mapa_lateral(C):
    def li(xs):
        return "<ul>" + "".join(f'<li><a href="{u}">{esc(t)}</a></li>' for u, t in xs) + "</ul>"
    ed = sorted((k for k in C.values() if k.tipo == "boletim"), key=lambda k: k.url, reverse=True)[:4]
    s = [("Artigos por tema", [(f'/temas/{t["slug"]}/', t["curto"]) for t in TEMAS] + [("/artigos/", "Todos os artigos")]),
         ("Problemas da empresa", [("/problemas-da-empresa/", "Ver as 84 respostas")] + [(f"/problemas-da-empresa/#{a}", AREA[a]["curto"]) for a in PROBLEMAS]),
         ("Áreas de atuação", [(f'/areas-de-atuacao/{a["slug"]}/', a["nome"]) for a in r7.ORD]),
         ("Setores", [(f'/reforma-tributaria-por-setor/{n["slug"]}/', n["nome"]) for n in NICHOS[:8]] + [("/reforma-tributaria-por-setor/", "Ver os 100 setores")]),
         ("Ferramentas gratuitas", FERRAMENTAS),
         ("Boletim e aulas", [("/boletim/", "Boletim diário"), ("/aulas/", "Aulas gratuitas")] + [(k.url, k.titulo) for k in ed])]
    return "".join(f"<details><summary>{esc(t)}</summary>{li(x)}</details>" for t, x in s) + '<a class="td11" href="/mapa-do-site/">Mapa completo do site</a>'


def indice(t, area):
    """Garante id nos h2 do texto e devolve (html, [(id, título, nível)])."""
    i, j = t.index("<main"), t.index("</main>")
    m, itens = t[i:j], []
    usados = set(re.findall(r'\bid="([^"]+)"', t))
    fora = [(x.start(), x.end()) for x in re.finditer(r'<(div|section) class="(?:cta|cta6)".*?</\1>', m, re.S)]

    def f(x):
        if any(a <= x.start() < b for a, b in fora):
            return x[0]
        ti = txt(x[3])
        if ti in ("Fontes",) or not ti:
            return x[0]
        at, idm = x[2], re.search(r'\bid="([^"]+)"', x[2])
        if idm:
            k = idm[1]
        elif x[1] == "3":
            return x[0]
        else:
            k = b = slug(x[3])
            n = 2
            while k in usados:
                k, n = f"{b}-{n}", n + 1
            usados.add(k)
            at += f' id="{k}"'
        itens.append((k, ti, x[1]))
        return f"<h{x[1]}{at}>{x[3]}</h{x[1]}>"

    m = re.sub(r"<h([23])((?:\s[^>]*)?)>(.*?)</h\1>" if area else r"<h(2)((?:\s[^>]*)?)>(.*?)</h2>", f, m, flags=re.S)
    return t[:i] + m + t[j:], itens


def setor_de(g):
    m = re.fullmatch(r"/reforma-tributaria-por-setor/([^/]+)/", g.url)
    if not m:
        return None
    nm = SETOR[m[1]]["nome"]
    return m[1], nm if nm.split()[0].isupper() else nm[0].lower() + nm[1:]


def lateral(g, C, itens):
    toc = "".join(f'<li{" class=\"s11\"" if n == "3" else ""}><a href="#{k}">{esc(x)}</a></li>' for k, x, n in itens)
    sug = sugestoes(g, C, {proximo(g, C).url}, 8)[3:] or sugestoes(g, C, set(), 5)
    sug = ([proximo(g, C)] + sug)[:5]
    th = lambda k: f'<img src="{k.capa}" width="72" height="54" alt="" loading="lazy" decoding="async">' if k.capa else f'<span class="ph11 t">{esc(ROT[k.tipo].split()[0])}</span>'
    lat = (
        '<aside class="lat11 dir15" aria-label="Boletim, busca e notícias"><div class="st11">' + barra.boletim("pt", "artigo", setor_de(g)) +
        '<form class="bus11" action="/mapa-do-site/" method="get" role="search"><label for="q11">Buscar no site</label><div><input id="q11" type="search" name="q" placeholder="Ex.: sócio, multa, nota fiscal" autocomplete="off"><button type="submit" aria-label="Buscar">Buscar</button></div></form>'
        f'{barra.NOTICIAS}<div class="tags11">{etiquetas(g, 4)}</div>{barra.contato("pt")}</div></aside>'
        '<aside class="lat11 esq15" aria-label="Índices, sugestões e mapa do site"><div class="st11">'
        '<div class="sug11"><b>Leia também</b><ul>' + "".join(f'<li><a href="{k.url}" data-c11="lateral">{th(k)}<span>{esc(k.titulo)}</span></a></li>' for k in sug) + "</ul></div>"
        f'<nav class="map11" aria-label="Mapa do site"><b>Explore o site</b>{MAPA}</nav>'
        f'<nav class="toc11 fix15" aria-label="Nesta página"><b>Nesta página</b><ol>{toc}</ol></nav></div></aside>')
    mob = f'<details class="tocm11"><summary>Nesta página ({len(itens)} tópicos)</summary><ol>{toc}</ol></details>'
    return bl(lat), bl(mob)


# ---------- WhatsApp e arquivos comuns ----------
LING = {"pt": ("Fale diretamente conosco", "Abrir conversa no WhatsApp com a Soléo Consultoria Empresarial", "Fechar aviso", "Olá! Estou no site{x} e quero falar sobre a minha empresa."),
        "en": ("Talk to us directly", "Open a WhatsApp chat with us", "Close message", "Hello! I am on your website{x} and would like to talk about my company."),
        "es": ("Hable directamente con nosotros", "Abrir chat de WhatsApp con Soléo Consultoría Empresarial", "Cerrar aviso", "¡Hola! Estoy en el sitio{x} y quiero hablar sobre mi empresa."),
        "pt-pt": ("Fale diretamente connosco", "Abrir conversa no WhatsApp com a Soléo Consultoria Empresarial", "Fechar aviso", "Olá! Estou no site{x} e quero falar sobre a minha empresa.")}


def whats(lang, titulo):
    b, a, f, m = LING[lang]
    x = f' (página "{titulo}")' if lang == "pt" and titulo else ""
    return (f'<div class="wa11"><p class="bal11"><a href="{WA_NUM}{quote(m.format(x=x))}" target="_blank" rel="noopener">{b}</a><button type="button" aria-label="{f}">×</button></p>'
            f'<a class="bt11" href="{WA_NUM}{quote(m.format(x=x))}" target="_blank" rel="noopener" aria-label="{a}">{WA_SVG}</a></div>')


def versao(nome):
    return hashlib.md5((ROOT / "assets" / nome).read_bytes()).hexdigest()[:8]


def comum(t, lang, titulo):
    t = t.replace("</head>", bl(f'<link rel="stylesheet" href="/assets/r11.css?v={versao("r11.css")}">') + "</head>", 1)
    i = t.rindex("</body>")
    return t[:i] + bl(whats(lang, titulo) + f'<script src="/assets/r11.js?v={versao("r11.js")}" defer></script>') + t[i:]


# ---------- problemas nas páginas das áreas ----------
def base_html(b):
    return "; ".join(f'<a href="{LEIS[k][1]}" target="_blank" rel="noopener">{esc(LEIS[k][0])}</a>{", " + esc(d) if d else ""}' for k, d in b)


TEMA_AREA = {"lgpd-e-compliance": "LGPD e compliance", "consultoria-tributaria": "tributos", "societario-e-governanca": "sociedades", "trabalhista-preventivo": "relações de trabalho",
             "contabilidade-consultiva-e-financas": "contabilidade e finanças", "negocios-imobiliarios": "negócios imobiliários", "direito-rural-e-agronegocio": "negócios rurais", "marcas-e-propriedade-intelectual": "marcas e software",
             "reestruturacao-e-credito": "dívidas e crédito"}


def problemas_area(s):
    a = AREA[s]
    h = f'<section class="prb11"><h2 id="problemas">Problemas mais comuns em {TEMA_AREA.get(s) or esc(a["curto"].lower())} e como resolver</h2>'
    for i, q, r, d, ps, b in PROBLEMAS[s]:
        h += (f'<article><h3 id="{i}">{esc(q)}</h3><p class="rs11">{esc(r)}</p><p>{esc(d)}</p><p class="qf11">O que fazer agora</p><ol>' + "".join(f"<li>{esc(x)}</li>" for x in ps)
              + f'</ol><p class="bl11">Base legal: {base_html(b)}.</p></article>')
    return bl(h + '<p><a href="/problemas-da-empresa/">Ver os 84 problemas, em todas as áreas →</a></p></section>')


# ---------- páginas novas ----------
def cta(msg, titulo="Quer resolver isso com quem faz a conta e o contrato juntos?"):
    aula = ""
    if r5.PROXIMAS:
        a = r5.PROXIMAS[0]
        d = r5.parse(a["inicio"])
        aula = f' Se preferir começar aprendendo, a próxima aula gratuita é em {d:%d/%m}, às {d:%H}h: <a href="/aulas/">{esc(a["titulo"])}</a>.'
    return (f'<section class="cta6"><h2>{esc(titulo)}</h2><p>Conte o caso em uma triagem rápida pelo WhatsApp. O jurídico, o contábil e o administrativo olham juntos e dizem por onde começar.{aula}</p>'
            f'<a class="btn" href="{r5.wa(msg)}" target="_blank" rel="noopener">Fale conosco no WhatsApp</a> <a class="alt" href="{SITE}/diagnostico-empresarial/">Ou responda ao diagnóstico gratuito →</a></section>')


def monta(caminho, title, desc, h1, lead, corpo, crumbs, ld_extra, data):
    url = f"{SITE}{caminho}"
    autoria = f'<p class="meta">Por Marcos Soléo e Mariana Ehlers Pinto · Atualizado em {data[8:]}/{data[5:7]}/{data[:4]}</p>' if caminho.startswith("/temas/") else ""
    trilha = "".join(f'<a href="{SITE}{u}">{esc(n)}</a> › ' for n, u in crumbs)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": url, "url": url, "name": h1, "description": desc, "inLanguage": "pt-BR", "dateModified": data, "publisher": {"@id": f"{SITE}/#org"}, **ld_extra},
        r5.ORG, r5.crumbs_ld(*[(n, SITE + u) for n, u in crumbs], (h1, url))]}
    return (r7.head7(title, desc, url, ld)
            + f'<main class="wrap"><nav class="crumbs" aria-label="Trilha">{trilha}{esc(h1)}</nav><article><h1>{esc(h1)}</h1>{autoria}<p class="lead">{esc(lead)}</p>'
            + corpo + "</article></main>" + r6.autores_html() + r5.FOOTER)


DATAS = dict(re.findall(r"<loc>([^<]+)</loc>\s*<lastmod>([\d-]+)", ler(ROOT / "sitemap.xml")))
NOVAS = {}


def grava(caminho, pri, **k):
    """Só troca a data quando o conteúdo muda de fato."""
    f = ROOT / caminho.strip("/") / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    antes = ler(f) if f.exists() else ""
    for data in (DATAS.get(SITE + caminho, HOJE), HOJE):
        f.write_text(monta(caminho, data=data, **k), encoding="utf-8")
        r8.patch(f)
        t = ler(f)
        t = t.replace(' m8">', ' m8 wide">', 1) if caminho in ("/problemas-da-empresa/", "/mapa-do-site/", "/temas/") else t
        t = comum(t, "pt", k["h1"])
        nu = lambda s: re.sub(r"\s+", " ", re.sub(r"\?v=\w+", "", re.search(r"<main.*?</main>", s, re.S)[0])) if s else ""
        if nu(antes) == nu(t) or data == HOJE:
            f.write_text(t, encoding="utf-8")
            break
    NOVAS[caminho] = (data, pri, k["title"], k["desc"])


def lista_ld(us):
    return {"mainEntity": {"@type": "ItemList", "numberOfItems": len(us), "itemListElement": [{"@type": "ListItem", "position": i, "url": SITE + u, "name": n} for i, (u, n) in enumerate(us, 1)]}}


def pg_problemas():
    n = len(PROB)
    chips = '<button type="button" class="on" data-f="">Todas as áreas</button>' + "".join(f'<button type="button" data-f="{s}">{esc(AREA[s]["curto"])}</button>' for s in PROBLEMAS)
    c = (f'<div class="flt11" data-lista="#prob11"><label for="fq11">Descreva o problema com uma palavra</label><input id="fq11" type="search" placeholder="Ex.: sócio, multa, demissão, banco, marca" autocomplete="off"><div class="ch11" role="group" aria-label="Filtrar por área">{chips}</div><p class="ct11" role="status">{n} respostas</p></div><div id="prob11" class="pl11">')
    for s, ps in PROBLEMAS.items():
        c += f'<section data-g="{s}"><h2 id="{s}">{esc(AREA[s]["nome"])}</h2><div class="gr11">'
        for i, q, r, *_ in ps:
            c += f'<article data-i><h3><a href="/areas-de-atuacao/{s}/#{i}">{esc(q)}</a></h3><p>{esc(r)}</p><a class="mais11" href="/areas-de-atuacao/{s}/#{i}" aria-label="Passo a passo: {esc(q)}">Ver passo a passo e base legal →</a></article>'
        c += f'</div><p class="ar11"><a href="/areas-de-atuacao/{s}/">Conhecer a área {esc(AREA[s]["nome"])} →</a></p></section>'
    c += '</div><p class="vz11" hidden>Nenhuma resposta com esse termo. Tente uma palavra mais simples ou <a href="' + r5.wa("Olá! Não achei a minha dúvida na central de problemas do site.") + '" target="_blank" rel="noopener">envie a pergunta pelo WhatsApp</a>.</p>'
    c += cta("Olá! Li a central de problemas da empresa e quero falar sobre o meu caso.", "O seu problema não está na lista?")
    grava("/problemas-da-empresa/", "0.9", title="Problemas da empresa: 84 dúvidas respondidas",
          desc="Sócio que quer sair, cliente que não paga, justa causa, dívida com banco, marca copiada: 84 problemas de empresa com resposta direta e passo a passo.",
          h1="Problemas da empresa: respostas diretas para 84 situações", lead="Escolha a área ou digite uma palavra. A resposta vem em duas linhas, e o link leva ao passo a passo, com prazo e base legal.",
          corpo=c, crumbs=[("Início", "/")], ld_extra=lista_ld([(plink(i)[0], PROB[i][1][1]) for i in PROB]))


def item(k, n=None):
    im = f'<img src="{k.capa}" width="640" height="336" alt="" loading="lazy" decoding="async">' if k.capa else f'<span class="ph11 p">{esc(ROT[k.tipo])}</span>'
    return f'<li><a href="{k.url}">{im}<span class="tx11">{f"<i>{n}</i>" if n else ""}<b>{esc(k.titulo)}</b><span>{esc(k.desc)}</span><em>{k.min} min de leitura →</em></span></a></li>'


def pg_temas(C):
    cards = ""
    for t in TEMAS:
        n = len({*t["trilha"], *t["mais"]}) + len(t["problemas"])
        m = sum(C[u].min for u in t["trilha"])
        cards += f'<li><a href="/temas/{t["slug"]}/"><b>{esc(t["nome"])}</b><span>{esc(t["desc"])}</span><em>{n} conteúdos · trilha de {m} min →</em></a></li>'
    c = f'<ul class="tm11">{cards}</ul><h2>Prefere começar pelo problema?</h2><p>A <a href="/problemas-da-empresa/">central de problemas da empresa</a> tem 84 respostas diretas. Se você quer saber o que resolver primeiro, faça o <a href="/diagnostico-empresarial/">diagnóstico de 16 perguntas</a>.</p>' + cta("Olá! Estou lendo os temas do site e quero falar sobre a minha empresa.")
    grava("/temas/", "0.8", title="Temas para empresários: 13 trilhas de leitura", desc="Treze trilhas de leitura para empresários: Reforma Tributária, contratos, sócios, equipe, caixa, marca, imóveis, preço e gestão, na ordem certa.",
          h1="Temas: escolha por onde começar", lead="Escolha o assunto que está tirando o seu sono e leia de cima para baixo. Em cada tema estão os artigos, as respostas rápidas, as ferramentas e os setores ligados a ele.", corpo=c, crumbs=[("Início", "/")],
          ld_extra=lista_ld([(f'/temas/{t["slug"]}/', t["nome"]) for t in TEMAS]))
    for x, t in enumerate(TEMAS):
        tr = [C[u] for u in t["trilha"]]
        mais = [C[u] for u in t["mais"]]
        # páginas que a trilha não lista, mas cujo tema principal é este (entram sozinhas)
        novos = [k for k in C.values() if k.lang == "pt" and k.tipo in ("artigo", "boletim") and k.temas and k.temas[0] == t["slug"] and k not in tr and k not in mais]
        novos = sorted((k for k in novos if k.tipo == "artigo"), key=lambda k: k.url) + sorted((k for k in novos if k.tipo == "boletim"), key=lambda k: k.url, reverse=True)[:4]
        ch = chamadas.saudada(chamadas.TEMAS_CH[t["slug"]], t["nome"])
        c = "".join(f"<p>{esc(p)}</p>" for p in t["intro"]) + chamadas.bloco(ch)
        c += f'<h2>Leia nesta ordem</h2><p>{len(tr)} leituras, cerca de {sum(k.min for k in tr)} minutos no total.</p><ol class="tr11">' + "".join(item(k, n) for n, k in enumerate(tr, 1)) + "</ol>"
        c += '<h2>Respostas rápidas sobre o tema</h2><div class="gr11">'
        for i in t["problemas"]:
            u, p = plink(i)
            c += f'<article><h3><a href="{u}">{esc(p[1])}</a></h3><p>{esc(p[2])}</p><a class="mais11" href="{u}" aria-label="Passo a passo: {esc(p[1])}">Ver passo a passo →</a></article>'
        c += "</div>"
        if mais or novos:
            c += '<h2>Aprofunde</h2><ul class="tr11 sm">' + "".join(item(k) for k in mais + novos) + "</ul>"
        c += chamadas.topico(ch)
        prox = TEMAS[(x + 1) % len(TEMAS)]
        c += '<h2>Outros temas</h2><p class="tags11">' + "".join(f'<a href="/temas/{o["slug"]}/">{esc(o["curto"])}</a>' for o in TEMAS if o is not t) + f'</p><p><a href="/temas/{prox["slug"]}/">Próximo tema: {esc(prox["nome"])} →</a></p>'
        grava(f'/temas/{t["slug"]}/', "0.7", title=t["title"], desc=t["desc"], h1=t["nome"], lead=t["desc"], corpo=c, crumbs=[("Início", "/"), ("Temas", "/temas/")],
              ld_extra=lista_ld([(k.url, k.titulo) for k in tr]))


def pg_mapa(C):
    pt = [k for k in C.values() if k.lang == "pt" and not k.noindex]
    ul = lambda xs: "<ul>" + "".join(f'<li><a href="{u}">{esc(t)}</a></li>' for u, t in xs) + "</ul>"
    sec = [("Comece por aqui", [("/", "Início"), ("/problemas-da-empresa/", "Problemas da empresa"), ("/temas/", "Temas"), ("/diagnostico-empresarial/", "Diagnóstico empresarial"), ("/servicos/", "Serviços"), ("/pre-atendimento/", "Pré-atendimento"), ("/servicos/adequacao-escala-5x2/", "Adequação à escala 5x2"), ("/indices-economicos/", "Índices econômicos"), ("/oportunidades/", "Oportunidades e leilões"), ("/licitacoes-abertas/", "Licitações abertas"), ("/parceiros/", "Seu contador e parceiros"), ("/para-contadores/", "Para contadores"), ("/para-contadores/servicos/", "Serviços para contadores"), ("/aulas/", "Aulas gratuitas"), ("/boletim/", "Boletim diário"), ("/monte-seu-pacote/", "Monte seu pacote"), ("/sobre/", "Sobre")]),
           ("Temas", [(f'/temas/{t["slug"]}/', t["nome"]) for t in TEMAS]),
           ("Áreas de atuação", [("/areas-de-atuacao/", "Todas as áreas")] + [(f'/areas-de-atuacao/{a["slug"]}/', a["nome"]) for a in r7.ORD]),
           ("Artigos", [("/artigos/", "Todos os artigos")] + sorted(((k.url, k.titulo) for k in pt if k.tipo == "artigo"), key=lambda x: ascii_(x[1]))),
           ("Ferramentas e referência", FERRAMENTAS[1:3] + [FERRAMENTAS[4], ("/politica-de-privacidade/", "Política de privacidade")]),
           ("Boletim: edições", [(k.url, k.titulo) for k in sorted((k for k in pt if k.tipo == "boletim"), key=lambda k: k.url, reverse=True)]),
           ("Outros idiomas", [("/en/", "English"), ("/es/", "Español"), ("/pt-pt/", "Português (Portugal)")])]
    c = ('<div class="bs11"><form role="search" action="/mapa-do-site/" method="get"><label for="bq11">O que você procura?</label><div><input id="bq11" type="search" name="q" placeholder="Ex.: sócio, multa, nota fiscal, restaurante" autocomplete="off"><button type="submit">Buscar</button></div></form><p class="ct11" role="status"></p><ol id="res11"></ol></div>'
         '<div class="mp11">' + "".join(f"<section><h2>{esc(t)}</h2>{ul(x)}</section>" for t, x in sec) + "</div>"
         '<h2>Setores</h2><p><a href="/reforma-tributaria-por-setor/">Ver o ranking dos 100 setores mais afetados pela reforma →</a></p><div class="mp11">'
         + "".join(f"<section><h3>{esc(nm)}</h3>" + ul(sorted(((f'/reforma-tributaria-por-setor/{n["slug"]}/', n["nome"]) for n in NICHOS if n["grupo"] == g), key=lambda x: ascii_(x[1]))) + "</section>" for g, nm in GRUPOS.items()) + "</div>")
    grava("/mapa-do-site/", "0.5", title="Mapa do site e busca | Soléo Consultoria Empresarial", desc="Encontre qualquer página da Soléo Consultoria Empresarial: busca por palavra, temas, áreas de atuação, artigos, setores, ferramentas e boletim.",
          h1="Mapa do site", lead="Busque por palavra ou navegue por seção. São mais de 170 páginas e 84 respostas rápidas.", corpo=c, crumbs=[("Início", "/")], ld_extra={})


def pg_404():
    f = ROOT / "404.html"
    f.write_text(monta("/404.html", "Página não encontrada | Soléo Consultoria Empresarial", "O endereço acessado não existe neste site.", "Página não encontrada",
                       "O endereço mudou ou foi digitado com erro. Busque pelo assunto ou siga por um dos caminhos abaixo.",
                       '<form class="bus11 g" role="search" action="/mapa-do-site/" method="get"><label for="q404">Buscar no site</label><div><input id="q404" type="search" name="q" placeholder="Ex.: sócio, multa, nota fiscal"><button type="submit">Buscar</button></div></form>'
                       '<h2>Páginas mais procuradas</h2><ul class="tm11 esq11">'
                       + "".join(f'<li><a href="{u}"><b>{t}</b><span>{d}</span></a></li>' for u, t, d in [
                           ("/problemas-da-empresa/", "Problemas da empresa", "84 respostas diretas, com passo a passo."), ("/temas/", "Temas", "Trilhas de leitura por assunto."), ("/reforma-tributaria-por-setor/", "Seu setor na reforma", "Os 100 negócios mais afetados."),
                           ("/simulador-cbs-ibs/", "Simulador de CBS e IBS", "Teste preço e crédito com os seus números."), ("/aulas/", "Aulas gratuitas", "Agenda e inscrição."), ("/servicos/", "Serviços", "Como a consultoria funciona.")])
                       + "</ul>", [("Início", "/")], {}, HOJE), encoding="utf-8")
    r8.patch(f)
    t = ler(f)
    t = re.sub(r'<script type="application/ld\+json">.*?</script>', "", t, flags=re.S)
    t = re.sub(r'<link rel="canonical"[^>]*>', "", t)
    t = re.sub(r'<meta name="robots"[^>]*>', '<meta name="robots" content="noindex">', t, count=1)
    f.write_text(comum(t, "pt", ""), encoding="utf-8")


# ---------- home, /artigos/, sitemap, llms, busca ----------
def home(t):
    ids = ["cliente-nao-paga", "socio-quer-sair", "contratar-pj", "tributos-atrasados", "vende-e-nao-sobra", "usam-minha-marca"]
    h = ('<section class="hm11"><div class="wrap"><h2>Qual é o problema da sua empresa?</h2><p>Respostas diretas para 84 situações, com passo a passo e base legal.</p>'
         '<form class="bus11 g" role="search" action="/mapa-do-site/" method="get"><label for="qh11">Buscar no site</label><div><input id="qh11" type="search" name="q" placeholder="Ex.: sócio, multa, nota fiscal, restaurante"><button type="submit">Buscar</button></div></form><ul class="duv11">'
         + "".join(f'<li><a href="{plink(i)[0]}">{esc(PROB[i][1][1])}</a></li>' for i in ids)
         + '</ul><p class="tags11">' + "".join(f'<a href="/temas/{x["slug"]}/">{esc(x["curto"])}</a>' for x in TEMAS)
         + '</p><p><a class="more" href="/problemas-da-empresa/">Ver os 84 problemas →</a></p></div></section>')
    # menu da home igual ao das páginas internas (mantém os marcadores dos outros scripts)
    mk = {"/servicos/": " data-r5", "/aulas/": " data-r5", "/areas-de-atuacao/": " data-r7", "/reforma-tributaria-por-setor/": " data-r6", "/boletim/": " data-nl-nav"}
    nav = "".join(f'          <a class="lk" href="{u}"{mk.get(u, "")}>{n}</a>\n' for n, u in r8.NAV)
    t = re.sub(r'(<nav id="site-nav">\n)(?:\s*<a class="lk"[^>]*>[^<]*</a>\n)+', lambda m: m[1] + nav, t, count=1)
    return t.replace('<section class="alt" id="guias"', bl(h) + '<section class="alt" id="guias"', 1)


def artigos_index(t, C):
    def f(m):
        k = C.get(m[2])
        return f'{m[1]} data-r11m="{" ".join(k.temas)}"{m[3]}' if k else m[0]
    t = re.sub(rf'(<a class="card ci" href="{re.escape(SITE)}(/artigos/[\w-]+/)")(>)', f, t)
    tem = [x for x in TEMAS if any(k.tipo == "artigo" and x["slug"] in k.temas for k in C.values())]
    ch = '<button type="button" class="on" data-f="">Todos</button>' + "".join(f'<button type="button" data-f="{x["slug"]}">{esc(x["curto"])}</button>' for x in tem)
    b = f'<div class="flt11 art" data-lista=".idx .cards"><label for="fa11">Filtrar os artigos</label><input id="fa11" type="search" placeholder="Ex.: preço, Simples, holding" autocomplete="off"><div class="ch11" role="group" aria-label="Filtrar por tema">{ch}</div><p class="ct11" role="status"></p></div>'
    return re.sub(r'(<main class="idx[^>]*>)', lambda m: m[1] + bl(b), t, count=1)


def sitemap():
    f = ROOT / "sitemap.xml"
    s = ler(f)
    for u, (d, pri, *_) in NOVAS.items():
        s = re.sub(rf"<url><loc>{re.escape(SITE + u)}</loc>.*?</url>\n?", "", s, flags=re.S)
        s = s.replace("</urlset>", f"<url><loc>{SITE}{u}</loc><lastmod>{d}</lastmod><changefreq>weekly</changefreq><priority>{pri}</priority></url>\n</urlset>")
    f.write_text(s, encoding="utf-8")
    f = ROOT / "llms.txt"
    s = re.sub(r"\n## Temas e problemas da empresa\n.*?(?=\n## )", "", ler(f), flags=re.S)
    b = "\n## Temas e problemas da empresa\n" + "".join(f"- [{t.split(' | ')[0]}]({SITE}{u}): {d}\n" for u, (_, _, t, d) in NOVAS.items())
    s = s.replace("\n## Artigos\n", b + "\n## Artigos\n", 1)
    f.write_text(s.replace("- WhatsApp (alternativo): (43) 99156-0185\n", ""), encoding="utf-8")


def busca(C):
    out = []
    for k in C.values():
        if k.lang == "pt" and not k.noindex and k.url != "/mapa-do-site/":
            out.append([k.url, k.titulo, k.desc, ROT.get(k.tipo) if k.tipo != "pagina" else "Página", " ".join(TEMA[s]["curto"] for s in k.temas[:3])])
    for i, (s, p) in PROB.items():
        out.append([plink(i)[0], p[1], p[2], "Resposta rápida", AREA[s]["curto"] + " " + p[3]])
    (ROOT / "assets/busca.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")


if __name__ == "__main__":
    # 1. limpa e injeta os problemas nas áreas (contam no tempo de leitura)
    for f in ROOT.rglob("index.html"):
        rel = f.relative_to(ROOT).as_posix()
        if rel.startswith(("_", ".git", "boletim/email/")):
            continue
        t = o = ler(f)
        t = limpa(t)
        m = re.fullmatch(r"areas-de-atuacao/([\w-]+)/index\.html", rel)
        if m:
            t = t.replace('<section class="ofr">', problemas_area(m[1]) + '<section class="ofr">', 1)
        if rel.startswith("artigos/") and rel.count("/") == 2:  # "Leia também" antigo sai: o bloco novo cobre
            t = re.sub(r'<section class="rel"><h2>.*?</section>', "", t, flags=re.S)
        if t != o:
            f.write_text(t, encoding="utf-8")
    # 2. páginas novas
    C = catalogo()
    MAPA = mapa_lateral(C)
    pg_problemas()
    pg_temas(C)
    pg_mapa(C)
    pg_404()
    # 3. blocos nas páginas que já existem
    lat = 0
    for g in C.values():
        if g.url in NOVAS or g.noindex and g.url != "/":
            continue
        t = ler(g.f)
        if g.tipo in ("artigo", "boletim", "area", "setor"):
            t, itens = indice(t, g.tipo == "area")
            a, m = lateral(g, C, itens)
            t = re.sub(r"(<main[^>]*>\s*<article>)", lambda x: x[1] + m, t, count=1)
            t = t.replace("</main>", a + "</main>" + continuar(g, C), 1)
            t = re.sub(r"<main class=\"([^\"]*)\"", lambda x: f'<main class="{x[1].replace(" g11", "")} g11"', t, count=1)
            lat += 1
        if g.url == "/":
            t = home(t)
        if g.url == "/artigos/":
            t = artigos_index(t, C)
        t = comum(t, g.lang, "" if g.url == "/" else g.titulo)
        g.f.write_text(t, encoding="utf-8")
    sitemap()
    busca(catalogo())
    print(f"round11: {lat} páginas com menu lateral, {len(NOVAS)} páginas novas, {len(C)} no catálogo")
