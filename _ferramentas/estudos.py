#!/usr/bin/env python3
"""Negócios em Dados: artigos de pesquisas e dados (_dados/estudos.py), página da seção e Decisões e Economia.

Gera /artigos/<slug>/ de cada estudo, /negocios-em-dados/ (com critérios editoriais) e /decisoes-e-economia/
(decisões das edições do boletim que afetam custo, preço, crédito ou folha; nada é digitado à mão).
Uso: python3 _ferramentas/estudos.py .   (depois de artigos_empresa e antes do round13; idempotente)
Capas: python3 _ferramentas/covers_r5.py img/capas <slug>. Fotos: _dados/fotos_estudos.py + img/estudos/.
"""
import hashlib
import html
import importlib.util
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
# carregado pelo caminho: _dados/artigos_empresa.py tem o mesmo nome
_s = importlib.util.spec_from_file_location("gera_artigos_empresa", Path(__file__).resolve().parent / "artigos_empresa.py")
ae = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ae)

ad = ae.ad
sys.path.insert(0, str(ad.ROOT / "_dados"))
from areas import AREAS  # noqa: E402
from estudos import ESTUDOS  # noqa: E402
from fotos_estudos import FOTOS  # noqa: E402

ROOT, SITE, r5, r8 = ad.ROOT, ad.SITE, ae.r5, ae.r8
esc = lambda s: html.escape(s, quote=False)
SEC, DEC = f"{SITE}/negocios-em-dados/", f"{SITE}/decisoes-e-economia/"
NOME = "Negócios em Dados"
AREA = {a["slug"]: a["nome"] for a in AREAS}


def css():
    v = hashlib.sha1((ROOT / "assets/estudos.css").read_bytes()).hexdigest()[:8]
    return f'<link rel="stylesheet" href="/assets/estudos.css?v={v}">'


def graf(cab, linhas, t=lambda s: s):
    _, tit, sub, fonte = cab.split("|")
    dados = []
    for x in linhas:
        nome, resto = x[1:].rsplit(" = ", 1)
        v = [c.strip() for c in resto.split("|")]
        dados.append((nome.strip(), float(v[0]), v[1], len(v) > 2))
    mx = max(d[1] for d in dados)
    li = "".join(f'<li{" class=\"on\"" if o else ""}><span class="rt">{esc(n)}</span><span class="br"><i style="width:{max(v / mx * 100, .6):.1f}%"></i></span><b>{esc(r)}</b></li>' for n, v, r, o in dados)
    return f'<figure class="graf"><figcaption><b>{esc(tit)}</b><span>{esc(sub)}</span></figcaption><ul>{li}</ul><p class="ft">Fonte: {esc(fonte)}</p></figure>'


def ficha(linhas, tit="Ficha do estudo"):
    dl = "".join("<div><dt>{}</dt><dd>{}</dd></div>".format(*map(esc, (c.strip() for c in x[1:].split(" = ", 1)))) for x in linhas)
    return f'<aside class="ficha" aria-label="{tit}"><b>{tit}</b><dl>{dl}</dl></aside>'


def foto(k, lang="pt"):
    f = FOTOS.get(k)
    if not f or not (ROOT / f"img/estudos/{k}.webp").exists():
        return ""
    alt, leg, cred = f[lang]
    return (f'<figure class="foto"><img src="/img/estudos/{k}.webp" width="{f["w"]}" height="{f["h"]}" alt="{html.escape(alt)}" loading="lazy" decoding="async">'
            f'<figcaption>{esc(leg)} <small>{esc(cred)} <a href="{f["url"]}" target="_blank" rel="noopener">Wikimedia Commons</a></small></figcaption></figure>')


def ctam(msg, txt, bt="Fale conosco"):
    return f'<div class="ctam"><p>{esc(txt)}</p><a href="{ad.wa(msg)}" target="_blank" rel="noopener" data-ev="wa_meio">{bt}</a></div>'


def md(t, lang="pt", bt="Fale conosco", tf="Ficha do estudo", fonte="Fonte"):
    """Troca os blocos próprios por marcas, passa o resto pelo conversor dos artigos e devolve os blocos."""
    lin, out, blocos, i = t.strip().split("\n"), [], [], 0
    while i < len(lin):
        x = lin[i]
        if re.match(r"(GRAF\||FICHA$|FOTO\||CTAM\|)", x):
            j = i + 1
            while j < len(lin) and lin[j].startswith(": "):
                j += 1
            b = (graf(x, lin[i + 1:j]) if x.startswith("GRAF") else ficha(lin[i + 1:j], tf) if x == "FICHA" else foto(x.split("|")[1], lang) if x.startswith("FOTO") else ctam(*x.split("|")[1:], bt))
            blocos.append(b.replace("Fonte: ", fonte + ": ", 1))
            out += ["", f"@@{len(blocos) - 1}@@", ""]
            i = j
        else:
            out.append(x); i += 1
    h = ae.md("\n".join(out))
    h = re.sub(r"\[([^\]]+)\]\((https://[^)]+)\)", r'<a href="\2" target="_blank" rel="noopener">\1</a>', h)
    return re.sub(r"<p>@@(\d+)@@</p>", lambda m: blocos[int(m[1])], h)


def pagina(rel, titulo, desc, u, capa, ld, body):
    h = r5.head(titulo, desc, u, f"{SITE}/img/capas/{capa}.jpg", "website", ld).replace("</head>", css() + "</head>", 1)
    r5.write(rel, h + body + r5.FOOTER)
    r8.patch(ROOT / rel)
    p = ROOT / "sitemap.xml"
    s = re.sub(rf"<url><loc>{re.escape(u)}</loc>.*?</url>\n?", "", p.read_text(encoding="utf-8"), flags=re.S)
    p.write_text(s.replace("</urlset>", f"<url><loc>{u}</loc><lastmod>{r5.HOJE}</lastmod><changefreq>daily</changefreq><priority>0.8</priority></url>\n</urlset>"), encoding="utf-8")


def ld_pag(nome, desc, u, itens):
    return {"@context": "https://schema.org", "@graph": [r5.ORG, {
        "@type": "CollectionPage", "@id": u, "url": u, "name": nome, "description": desc, "inLanguage": "pt-BR", "about": {"@id": f"{SITE}/#org"}, "dateModified": r5.HOJE,
        "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": x, "name": n} for i, (x, n) in enumerate(itens)]}},
        r5.crumbs_ld(("Início", f"{SITE}/"), (nome, u))]}


def secao():
    desc = "Pesquisas de universidades, dados de países e história econômica explicados para quem administra empresa, com fontes, contas em reais e decisões práticas."
    cards = "".join(
        f'<a class="est" href="{ad.url(a)}"><img src="/img/capas/{a["slug"]}-640.webp" width="640" height="336" alt="" loading="lazy" decoding="async">'
        f'<span class="tx"><small>{esc(AREA[a["area"]])}</small><b>{esc(a["h1"])}</b><span>{esc(a["desc"])}</span><em>{a["min"]} min de leitura</em></span></a>' for a in ESTUDOS)
    msg = "Olá! Li um estudo no site e quero saber como ele se aplica à minha empresa."
    body = (f'<main><nav class="crumbs"><a href="{SITE}/">Início</a> › {NOME}</nav><h1>{NOME}: o que as pesquisas dizem a quem administra empresa</h1>'
            '<p class="lead">Cada artigo parte de um estudo ou de um fato documentado, mostra o número com a fonte e termina em uma decisão que você pode tomar na sua empresa.</p>'
            '<p>Preço, contrato, sucessão, equipe, crédito. Muita decisão nessas áreas é tomada por costume, embora alguém já tenha medido o resultado. Lemos o estudo original, dizemos onde ele vale e onde não vale e refazemos a conta em reais.</p>'
            f'<div class="ests">{cards}</div>'
            + ctam(msg, "Leu um estudo e quer saber quanto ele representa nos números da sua empresa? Fazemos essa conta com você.")
            + f'<h2>Decisões da Justiça que afetam a economia</h2><p>Reunimos em uma só página as decisões que mudam custo, preço, crédito ou folha, com o efeito para a empresa e a fonte. <a href="{DEC}">Ver decisões e economia</a>.</p>'
            '<h2 id="criterios">Como escolhemos e revisamos</h2><ul>'
            "<li>O dado sai do estudo original ou do órgão que o produziu. Quando usamos um resumo, a fonte diz isso.</li>"
            "<li>Todo estudo traz uma ficha com autores, amostra, período e limite. Se ele não prova causa, está escrito.</li>"
            "<li>Os exemplos em reais são cálculos nossos e aparecem identificados.</li>"
            "<li>A parte jurídica considera a lei brasileira em vigor na data da revisão.</li>"
            f"<li>Erro apontado é corrigido na página, com data. Escreva para atendimento@soleoconsultoria.com.br. Veja também a <a href=\"{SITE}/sobre/#politica-editorial\">política editorial</a>.</li></ul>"
            + ad.cta(msg, "Conte qual decisão está em aberto na sua empresa. A primeira conversa é gratuita.") + "</main>")
    pagina("negocios-em-dados/index.html", f"{NOME}: pesquisas e estudos para empresas", desc, SEC, ESTUDOS[1]["slug"], ld_pag(NOME, desc, SEC, [(ad.url(a), a["title"]) for a in ESTUDOS]), body)


# efeito econômico de cada decisão, pelas palavras do próprio registro do boletim
EFEITOS = [("Tributos e preço", r"cbs|ibs|icms|\biss\b|tribut|imposto|pis|cofins|receita federal|carf|al[ií]quota"),
           ("Folha e equipe", r"trabalh|emprega|jornada|sal[aá]rio|dispensa|tst|trt|folha|fgts|inss|escala|refei[cç][aã]o"),
           ("Crédito e cobrança", r"cr[eé]dito|banc|fal[eê]ncia|recupera[cç][aã]o|penhora|execu|garantia|juros|recorrer|custas"),
           ("Contratos e mercado", r"")]
CORTES = r"\b(STF|STJ|TST|TRF|TJ|TRT|TSE|TCU|Carf|CARF|Justiça|JF|Cade|CADE)"


def decisoes():
    itens = []
    for f in sorted((ROOT / "_boletim/edicoes").glob("*.json"), reverse=True):
        d = json.loads(f.read_text(encoding="utf-8"))
        for n in d.get("noticias", []):
            if n.get("editoria") == "tribunais" or re.match(CORTES, n.get("tribunal", "")):
                itens.append((d, n))
    vistos, un = set(), []
    for d, n in itens:
        if n["fonte"] not in vistos:
            vistos.add(n["fonte"]); un.append((d, n))
    un = un[:60]
    desc = "Decisões recentes do STF, STJ, TST e outros tribunais que mudam custo, preço, crédito ou folha das empresas, com o efeito prático e a fonte de cada uma."
    br = lambda s: "/".join(reversed(s[:10].split("-")))
    blocos = ""
    grupos = {g: [] for g, _ in EFEITOS}
    for d, n in un:
        t = (n.get("tema", "") + " " + n["titulo"] + " " + n.get("tribunal", "")).lower()
        grupos[next(g for g, r in EFEITOS if re.search(r, t))].append((d, n))
    for g, xs in grupos.items():
        if xs:
            blocos += f"<h2>{g}</h2>" + "".join(
                f'<article class="dec"><p class="mt"><b>{esc(n.get("tribunal") or "Tribunais")}</b> {br(n.get("data") or d["data"])}</p><h3>{esc(n["titulo"])}</h3><p>{esc(n["resumo"])}</p>'
                f'<p class="ef"><b>O que muda para a empresa</b> {esc(n["impacto"])}</p><p class="fn"><a href="{n["fonte"]}" target="_blank" rel="noopener">{esc(n["fonte_nome"])}</a> · <a href="{SITE}/boletim/{d["slug"]}/">edição de {br(d["data"])}</a></p></article>' for d, n in xs)
    msg = "Olá! Vi uma decisão no site e quero saber se ela afeta a minha empresa."
    body = (f'<main><nav class="crumbs"><a href="{SITE}/">Início</a> › Decisões e economia</nav><h1>Decisões da Justiça que afetam o custo da sua empresa</h1>'
            '<p class="lead">Uma decisão muda o preço, a folha ou o crédito antes de virar notícia de economia. Aqui estão as mais recentes, separadas pelo efeito que têm na empresa.</p>'
            '<p>A página é atualizada a cada edição do boletim. Liminar e decisão de primeira instância podem mudar, e muitas valem só para quem entrou com a ação. Quando é o caso, o texto avisa.</p>'
            + ctam(msg, "Quer saber se uma destas decisões vale para o seu caso? Envie a decisão e conte o que a sua empresa faz.") + blocos
            + f'<h2>Receba as próximas</h2><p>O <a href="{SITE}/boletim/">Boletim Empresarial Diário</a> sai de segunda a sábado. Os estudos que explicam o efeito da Justiça na economia estão em <a href="{SEC}">{NOME}</a>.</p>'
            + ad.cta(msg, "Uma decisão pode reduzir ou aumentar o seu custo. A primeira conversa é gratuita.") + "</main>")
    pagina("decisoes-e-economia/index.html", "Decisões judiciais e economia: efeito nas empresas", desc, DEC, "tempo-para-cobrar-contrato-na-justica-por-estado", ld_pag("Decisões e economia", desc, DEC, [(f'{SITE}/boletim/{d["slug"]}/', n["titulo"]) for d, n in un[:20]]), body)
    return len(un)


def link_artigos():
    """Chamada da seção no alto de /artigos/ (refeita a cada rodada)."""
    p = ROOT / "artigos/index.html"
    h = re.sub(r"<!--est-->.*?<!--/est-->", "", p.read_text(encoding="utf-8"), flags=re.S)
    m = '<div class="cards" style="margin-top:26px">'
    assert m in h
    h = h.replace(m, f'<!--est--><p>Prefere começar por um estudo? Veja <a href="{SEC}">{NOME}</a>, com pesquisas aplicadas à empresa, e <a href="{DEC}">Decisões e economia</a>, com o efeito das decisões da Justiça no custo da empresa.</p><!--/est-->' + m, 1)
    p.write_text(h, encoding="utf-8")


def llms():
    p = ROOT / "llms.txt"
    t = re.sub(r"- \[(Negócios em Dados|Decisões e economia)\][^\n]*\n", "", p.read_text(encoding="utf-8"))
    i = t.index(f"- [Monte seu pacote]({SITE}/monte-seu-pacote/)")
    p.write_text(t[:i] + f"- [{NOME}]({SEC}): pesquisas acadêmicas, dados internacionais e história econômica aplicados à empresa brasileira, com ficha de cada estudo.\n- [Decisões e economia]({DEC}): decisões judiciais recentes por efeito em tributos, folha, crédito e contratos.\n" + t[i:], encoding="utf-8")


def monta(a):
    x = dict(a)
    corpo = md(a["corpo"])
    x["body"] = (f'<div class="resp"><p><b>Resposta curta:</b> {esc(a["curta"])}</p></div>' + corpo
                 + f'<p class="sec">Este artigo faz parte de <a href="{SEC}">{NOME}</a>, com estudos e dados para decisões de empresa. Área: <a href="{SITE}/areas-de-atuacao/{a["area"]}/">{esc(AREA[a["area"]])}</a>.</p>'
                 + ad.pitch(esc(a["pitch"])) + ad.cta(a["msg"], esc(a["chamada"])))
    n = len(re.sub(r"<[^>]+>", " ", corpo + " ".join(q + " " + r for q, r in a["faq"])).split())
    x["min"] = a["min"] = max(4, round(n / 200))
    x["leia"] = [ae.cartao(s) for s in a["leia"]]
    return x


if __name__ == "__main__":
    ae.POR.update({a["slug"]: a for a in ESTUDOS})
    ad.CSS += css()
    ad.CSS += f'<link rel="stylesheet" href="/assets/r13.css?v={hashlib.sha1((ROOT / "assets/r13.css").read_bytes()).hexdigest()[:8]}">'
    for a in reversed(ESTUDOS):
        ad.PUBLICADO = a.get("data", "2026-12-23")
        ad.REVISADO = a.get("rev", ad.PUBLICADO)
        ad.REV_BR = "/".join(reversed(ad.REVISADO.split("-")))
        x = monta(a)
        assert len(x["title"]) <= 62 and 110 <= len(x["desc"]) <= 165, (x["slug"], len(x["title"]), len(x["desc"]))
        ad.page(x)
        ad.indices(x)
        p = ROOT / f"artigos/{x['slug']}/index.html"
        ad.autores(p)
        r8.patch(p)
    secao()
    n = decisoes()
    link_artigos()
    llms()
    print(len(ESTUDOS), "estudos,", n, "decisões")
