# -*- coding: utf-8 -*-
"""Rodada 7: áreas de atuação além da Reforma Tributária.

Gera /areas-de-atuacao/ (hub com prioridade por dados) e uma página por área a partir
de _dados/areas.py. Acrescenta "Áreas" ao menu, bloco na home e em /servicos/,
sitemap e llms.txt. Idempotente. Rodar depois de round5 e round6:

  python3 _ferramentas/round5.py . && python3 _ferramentas/round6.py . && python3 _ferramentas/round7.py .
"""

import sys, re, json
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "_dados"))
import round6 as r6  # noqa: E402
from areas import AREAS, F  # noqa: E402

r5 = r6.r5
ROOT, SITE, esc, wa, write = r5.ROOT, r5.SITE, r5.esc, r5.wa, r5.write
HUB = "areas-de-atuacao"
HUB_URL = f"{SITE}/{HUB}/"
OG = f"{SITE}/og-selo.jpg"
ORD = sorted(AREAS, key=lambda a: -a["indice"])
for i, a in enumerate(ORD, 1):
    a["pos"] = i
    a["url"] = f"{HUB_URL}{a['slug']}/"
NICHOS = {n["slug"]: n for n in json.load(open(ROOT / "_dados/nichos_ranking.json", encoding="utf-8"))}

CSS7 = """<style id="r7">
.tri{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px;margin:16px 0 24px}
.tri div{background:#fff;border:1px solid var(--line);border-top:4px solid var(--navy);border-radius:6px;padding:16px 18px}
.tri div:nth-child(2){border-top-color:#132a55}.tri div:nth-child(3){border-top-color:#c89f54}
.tri h3{margin:0 0 6px;font-size:19px;color:var(--navy)}.tri ul{padding-left:18px;margin:6px 0}.tri li{margin:5px 0}
.kpis small{display:block;font-size:12px;color:#4b5563;margin-top:6px}.kpis small a{color:#4b5563}
.ent{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:12px;margin:12px 0}
.ent div{background:#fbf7ec;border:1px solid #ead7a6;border-radius:6px;padding:14px 16px}.ent b{display:block;color:var(--navy);margin-bottom:4px}
.ag{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:14px;margin:18px 0;padding:0;list-style:none}
.ag li{background:#fff;border:1px solid var(--line);border-top:4px solid #c89f54;border-radius:6px;padding:18px 20px}
.ag h3{margin:0 0 6px;font-family:"Playfair Display",Georgia,serif;font-size:22px;line-height:1.3}.ag h3 a{color:var(--navy);text-decoration:none}
.ag .meta{font-size:14px;color:#4b5563;margin:0 0 8px}.ag .dado{font-weight:600;color:#0b1d40}
.fontes{font-size:14px;color:#4b5563}.fontes a{color:#4b5563}
</style>"""


def head7(title, desc, url, ld):
    return r6.head6(title, desc, url, ld).replace(r6.OG, OG).replace("</head>", CSS7 + "</head>", 1)


def kpis(a):
    return '<div class="kpis">' + "".join(
        f'<div><b>{esc(v)}</b><span>{esc(r)}</span><small>Fonte: <a href="{F[f][1]}" target="_blank" rel="noopener">{esc(F[f][0])}</a></small></div>'
        for v, r, f in a["kpis"]
    ) + "</div>"


def fontes(a):
    ks = []
    for _, _, f in a["kpis"]:
        if f not in ks:
            ks.append(f)
    ks += [f for f in a.get("extra_fontes", []) if f not in ks]
    return '<h2>Fontes</h2><ol class="fontes">' + "".join(
        f'<li><a href="{F[k][1]}" target="_blank" rel="noopener">{esc(F[k][0])}</a></li>' for k in ks
    ) + "</ol>"


def lk(u, t):
    return f'<a href="{SITE}{u}">{esc(t)}</a>'


def page_area(a):
    nm, url = a["nome"], a["url"]
    faq = a["faq"]
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebPage", "@id": url, "url": url, "name": a["h1"], "description": a["desc"],
                "inLanguage": "pt-BR", "dateModified": r6.REV,
                "author": [{"@id": x["@id"]} for x in r6.AUTHORS_LD], "publisher": {"@id": f"{SITE}/#org"},
                "isPartOf": {"@type": "CollectionPage", "@id": HUB_URL},
            },
            {
                "@type": "Service", "name": nm, "serviceType": nm, "provider": {"@id": f"{SITE}/#org"},
                "areaServed": "BR", "url": url, "audience": {"@type": "BusinessAudience", "audienceType": "Empresas"},
                "hasOfferCatalog": {"@type": "OfferCatalog", "name": nm, "itemListElement": [
                    {"@type": "Offer", "itemOffered": {"@type": "Service", "name": e, "description": d}} for e, d in a["entregas"]]},
            },
            *r6.AUTHORS_LD, r5.ORG,
            r5.crumbs_ld(("Início", f"{SITE}/"), ("Áreas de atuação", HUB_URL), (nm, url)),
            r5.faq_ld(faq),
        ],
    }
    msg = f"Olá! Quero falar sobre {nm.lower()} para a minha empresa. (página da área)"
    setores = "".join(
        f'<li><a href="{NICHOS[s]["url"]}">{esc(NICHOS[s]["nome"])}<small>{NICHOS[s]["pos"]}º entre os 100 mais afetados pela reforma</small></a></li>'
        for s in a["setores"] if s in NICHOS
    )
    outras = "".join(
        f'<li><a href="{b["url"]}">{esc(b["nome"])}<small>{esc(b["lead"][:90].rsplit(" ", 1)[0])}…</small></a></li>'
        for b in ORD if b is not a
    )
    tri = (
        '<div class="tri">'
        + "".join(
            f"<div><h3>{t}</h3><ul>" + "".join(f"<li>{esc(x)}</li>" for x in a[k]) + "</ul></div>"
            for t, k in (("Jurídico", "juridico"), ("Contábil", "contabil"), ("Administrativo", "adm"))
        )
        + "</div>"
    )
    body = (
        f'<main class="wrap"><nav class="crumbs" aria-label="Trilha"><a href="{SITE}/">Início</a> › <a href="{HUB_URL}">Áreas de atuação</a> › {esc(nm)}</nav>'
        f'<article><p><span class="reg">Área de atuação · {a["pos"]}ª prioridade</span></p><h1>{esc(a["h1"])}</h1>'
        f'<p class="meta">Por Marcos Soléo e Mariana Ehlers Pinto · Atualizado em {r6.REV_BR}</p>'
        f'<p class="lead">{esc(a["lead"])}</p>' + kpis(a)
        + "<h2>O cenário</h2>" + "".join(f"<p>{esc(p)}</p>" for p in a["contexto"])
        + "<h2>Sinais de que é hora de agir</h2><ul>" + "".join(f"<li>{esc(s)}</li>" for s in a["sinais"]) + "</ul>"
        + "<h2>Como trabalhamos: jurídico, contábil e administrativo juntos</h2>"
        "<p>O jurídico, o contábil e o administrativo olham o seu caso ao mesmo tempo. Quando a decisão sai, você já sabe quanto muda no imposto e o que a equipe tem de fazer no dia seguinte.</p>"
        + tri + r5.ad("2386684593")
        + '<section class="ofr"><h2>O que entregamos</h2><div class="ent">'
        + "".join(f"<div><b>{esc(e)}</b>{esc(d)}</div>" for e, d in a["entregas"]) + "</div></section>"
        + f'<section class="cta6"><h2>Quer saber por onde começar em {esc(a["curto"] if a["slug"] == "lgpd-e-compliance" else a["curto"].lower())}?</h2><p>Conte o seu caso em uma triagem rápida pelo WhatsApp. '
        "Você recebe o caminho para a sua empresa e, se fizer sentido, uma proposta com escopo e prazo.</p>"
        f'<a class="btn" href="{wa(msg)}" target="_blank" rel="noopener" data-ev="wa_area">Fale conosco no WhatsApp</a>'
        f' <a class="alt" href="{SITE}/monte-seu-pacote/">Ou monte o seu pacote →</a></section>'
        + r5.faq_html(faq)
        + "<h2>Para ler a seguir</h2><ul>" + "".join(f"<li>{lk(u, t)}</li>" for u, t in a["links"]) + "</ul>"
        + (f'<h2>Setores em que esta área pesa mais</h2><ul class="rel">{setores}</ul>' if setores else "")
        + f'<h2>Outras áreas de atuação</h2><ul class="rel">{outras}</ul>'
        + r5.ad("6022356477") + fontes(a)
        + f'<p><a href="{HUB_URL}">← Todas as áreas de atuação</a> · <a href="{SITE}/servicos/">Serviços</a> · <a href="{SITE}/reforma-tributaria-por-setor/">Reforma Tributária por setor</a></p>'
        "</article></main>"
    )
    return head7(a["title"], a["desc"], url, ld) + body + r6.autores_html() + r5.FOOTER


DORES = [
    ("Pagar menos imposto dentro da lei ou entender a Reforma Tributária", "consultoria-tributaria"),
    ("Evitar ação trabalhista ou cumprir a NR-1", "trabalhista-preventivo"),
    ("Revisar contratos com clientes e fornecedores", "contratos-empresariais"),
    ("Responder a reclamações, acidentes ou pedidos de indenização", "responsabilidade-civil"),
    ("Saber a margem real, o preço certo e o caixa do mês", "contabilidade-consultiva-e-financas"),
    ("Proteger o patrimônio da família e planejar a sucessão", "holding-e-sucessao"),
    ("Organizar a relação entre sócios, entrada, saída ou venda", "societario-e-governanca"),
    ("Abrir, regularizar ou encerrar a empresa; organizar a rotina", "gestao-administrativa-e-processos"),
    ("Negociar com credores ou receber de clientes", "reestruturacao-e-credito"),
    ("Responder a um questionário de LGPD ou de integridade", "lgpd-e-compliance"),
    ("Vender, alugar ou construir imóveis com contrato e imposto certos", "negocios-imobiliarios"),
    ("Arrendar, vender a safra, renegociar o custeio ou passar a fazenda aos filhos", "direito-rural-e-agronegocio"),
    ("Participar de licitação ou rever um contrato com o governo", "licitacoes-e-contratos-publicos"),
    ("Registrar a marca ou proteger um software", "marcas-e-propriedade-intelectual"),
]


def page_hub():
    url = HUB_URL
    by = {a["slug"]: a for a in AREAS}
    title = "Áreas de atuação: consultoria empresarial"
    desc = "Consultoria jurídica, contábil e administrativa para empresas em 14 áreas: tributário, trabalhista, contratos, imobiliário, rural, societário e mais."
    faq = [
        ("O que a Soléo Consultoria Empresarial faz além da Reforma Tributária?", "Atende empresas em catorze áreas: tributário, trabalhista, contratos, responsabilidade civil, negócios imobiliários, atividade rural, licitações, contabilidade consultiva, holding e sucessão, societário, gestão e regularização, reestruturação, LGPD e compliance, e marcas. Todas com o jurídico, o contábil e o administrativo juntos."),
        ("Como foi definida a ordem das áreas?", "Por um índice de 0 a 100 que soma demanda (30%), urgência até 2027 (20%), espaço competitivo nas buscas (15%), aderência à consultoria integrada (20%) e potencial de acompanhamento mensal (15%). Os dados de demanda vêm da Receita Federal, do CNJ, da Serasa, do INPI e da ANPD."),
        ("Preciso contratar todas as áreas?", "Não. O atendimento começa pelo problema mais urgente. Você pode montar um pacote com as áreas e os formatos que fazem sentido para a empresa."),
        ("Como começar?", f"Pelo WhatsApp {r5.WA_TXT}. Em uma triagem rápida, indicamos a área e o primeiro passo."),
    ]
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "CollectionPage", "@id": url, "url": url, "name": "Áreas de atuação da Soléo Consultoria Empresarial",
                "description": desc, "inLanguage": "pt-BR", "dateModified": r6.REV, "publisher": {"@id": f"{SITE}/#org"},
                "mainEntity": {"@type": "ItemList", "numberOfItems": len(ORD), "itemListElement": [
                    {"@type": "ListItem", "position": a["pos"], "url": a["url"], "name": a["nome"]} for a in ORD]},
            },
            r5.ORG,
            r5.crumbs_ld(("Início", f"{SITE}/"), ("Áreas de atuação", url)),
            r5.faq_ld(faq),
        ],
    }
    cards = "".join(
        f'<li><p class="meta">{a["pos"]}ª prioridade · índice {str(a["indice"]).replace(".", ",")}</p><h3><a href="{a["url"]}">{esc(a["nome"])}</a></h3>'
        f'<p class="dado">{esc(a["kpis"][0][0])}: {esc(a["kpis"][0][1])}</p><p>{esc(a["desc"])}</p><a href="{a["url"]}">Ver a área →</a></li>'
        for a in ORD
    )
    dores = "".join(
        f'<tr><td>{esc(d)}</td><td><a href="{by[s]["url"]}">{esc(by[s]["nome"])}</a></td></tr>' for d, s in DORES
    )
    met = "".join(
        f'<tr><td><a href="{a["url"]}">{esc(a["curto"])}</a></td>'
        + "".join(f'<td class="n">{a["nota"][k]}</td>' for k in ("demanda", "urgencia", "espaco", "aderencia", "recorrencia"))
        + f'<td class="n"><b>{str(a["indice"]).replace(".", ",")}</b></td></tr>'
        for a in ORD
    )
    msg = "Olá! Quero entender por qual área começar na minha empresa. (página Áreas de atuação)"
    body = (
        f'<main class="wrap"><nav class="crumbs" aria-label="Trilha"><a href="{SITE}/">Início</a> › Áreas de atuação</nav><article>'
        "<h1>Áreas de atuação: consultoria jurídica, contábil e administrativa para empresas</h1>"
        '<p class="lead">Muita gente chega aqui por causa da Reforma Tributária e descobre que o problema também está no contrato, no sócio ou na folha. A Soléo Consultoria Empresarial atende catorze áreas do direito empresarial, e o jurídico, o contábil e o administrativo olham o mesmo caso juntos.</p>'
        '<div class="kpis">'
        f'<div><b>28,9 mi</b><span>estabelecimentos ativos no Brasil</span><small>Fonte: <a href="{F["rfb"][1]}" target="_blank" rel="noopener">{esc(F["rfb"][0])}</a></small></div>'
        f'<div><b>5,7 mi</b><span>estabelecimentos abertos em 2026</span><small>Fonte: <a href="{F["rfb"][1]}" target="_blank" rel="noopener">Receita Federal</a></small></div>'
        f'<div><b>40,9 mi</b><span>novas ações judiciais em 2025, recorde</span><small>Fonte: <a href="{F["judit"][1]}" target="_blank" rel="noopener">CNJ (resumo Judit)</a></small></div>'
        f'<div><b>2.466</b><span>empresas em recuperação judicial em 2025</span><small>Fonte: <a href="{F["serasa"][1]}" target="_blank" rel="noopener">Serasa Experian</a></small></div>'
        "</div>"
        "<h2>Por onde começar: o seu problema e a área que resolve</h2>"
        f'<div class="rk-wrap"><table class="rk"><thead><tr><th scope="col">Se a sua empresa precisa…</th><th scope="col">Área</th></tr></thead><tbody>{dores}</tbody></table></div>'
        "<h2>As catorze áreas, em ordem de prioridade</h2>"
        f'<ul class="ag">{cards}</ul>'
        + r5.ad("2386684593")
        + "<h2>Por que jurídico, contábil e administrativo juntos</h2>"
        "<p>Uma cláusula de contrato muda o imposto, e a escolha do regime muda o contrato. Se a rotina não acompanha, as duas decisões se perdem na primeira nota errada. Quando cada parte está com um fornecedor diferente, sobra para você fazer a ponte entre eles, e o desencontro sai do seu caixa.</p>"
        '<div class="tri"><div><h3>Jurídico</h3><p>Lê a lei e as decisões dos tribunais, escreve o contrato e o parecer e, se precisar, monta a defesa.</p></div>'
        "<div><h3>Contábil</h3><p>Calcula o efeito de cada decisão no imposto, na margem e no caixa.</p></div>"
        "<div><h3>Administrativo</h3><p>Põe a decisão para funcionar no dia a dia, com prazo, nota e cadastro no lugar certo.</p></div></div>"
        f'<section class="cta6"><h2>Não sabe qual área é a sua?</h2><p>Conte o problema em uma mensagem, com as suas palavras. Respondemos com a área certa e o que fazer primeiro.</p>'
        f'<a class="btn" href="{wa(msg)}" target="_blank" rel="noopener" data-ev="wa_areas">Fale conosco no WhatsApp</a>'
        f' <a class="alt" href="{SITE}/diagnostico-empresarial/">Ou responda ao diagnóstico de 16 perguntas →</a></section>'
        "<h2>Como a prioridade foi calculada</h2>"
        "<p>Cada área recebeu cinco notas de 0 a 10: <b>demanda</b> (empresas atingidas e volume de buscas no Google), <b>urgência</b> (prazo ou norma nova até 2027), "
        "<b>espaço</b> (quanto os resultados de busca ainda não são dominados por grandes marcas), <b>aderência</b> (quanto a área ganha com o atendimento integrado) e "
        "<b>recorrência</b> (potencial de acompanhamento mensal). O índice pondera 30%, 20%, 15%, 20% e 15%.</p>"
        '<div class="rk-wrap"><table class="rk"><thead><tr><th scope="col">Área</th><th class="n" scope="col">Demanda</th><th class="n" scope="col">Urgência</th>'
        f'<th class="n" scope="col">Espaço</th><th class="n" scope="col">Aderência</th><th class="n" scope="col">Recorrência</th><th class="n" scope="col">Índice</th></tr></thead><tbody>{met}</tbody></table></div>'
        + r5.faq_html(faq)
        + r5.ad("6022356477")
        + f'<p><a href="{SITE}/servicos/">Serviços e formatos</a> · <a href="{SITE}/reforma-tributaria-por-setor/">Reforma Tributária por setor</a> · <a href="{SITE}/aulas/">Aulas</a></p>'
        "</article></main>"
    )
    return head7(title, desc, url, ld) + body + r6.autores_html() + r5.FOOTER


def patch_nav():
    alvo = f'<a href="{SITE}/servicos/">Serviços</a>'
    novo = alvo + f'<a href="{HUB_URL}">Áreas</a>'
    k = 0
    for f in ROOT.rglob("*.html"):
        rel = f.relative_to(ROOT).as_posix()
        if rel.startswith(("en/", "es/", "pt-pt/", "_", ".git", "boletim/email/")):
            continue
        t = f.read_text(encoding="utf-8")
        if "</header>" not in t:
            continue
        cab, resto = t.split("</header>", 1)
        resto2 = resto.replace(novo, alvo)  # só no menu do topo
        if alvo in cab and novo not in cab:
            cab = cab.replace(alvo, novo, 1)
        if cab + "</header>" + resto2 != t:
            f.write_text(cab + "</header>" + resto2, encoding="utf-8")
            k += 1
    p = ROOT / "index.html"
    h = p.read_text(encoding="utf-8")
    if f'href="/{HUB}/"' not in h.split("</header>")[0]:
        h = h.replace(
            '<a class="lk" href="/servicos/" data-r5>Serviços</a>\n',
            f'<a class="lk" href="/servicos/" data-r5>Serviços</a>\n          <a class="lk" href="/{HUB}/" data-r7>Áreas</a>\n',
            1,
        )
        p.write_text(h, encoding="utf-8")
    print("menu Áreas:", k)


def bloco_areas(cls):
    li = "".join(f'<li><a href="/{HUB}/{a["slug"]}/">{esc(a["nome"]).replace("NR-1", '<span style="white-space:nowrap">NR-1</span>')}</a></li>' for a in ORD)
    return (
        f'<section class="{cls}" data-r7><div class="wrap"><h2>Áreas de atuação</h2>'
        "<p>Atendemos catorze áreas do direito empresarial. A página de cada uma traz os problemas mais comuns e o que fazer primeiro.</p>"
        f'<ol>{li}</ol><p><a class="more" href="/{HUB}/">Ver todas as áreas e por onde começar →</a></p></div></section>\n      '
    )


AREAS_HOME = [  # ordem e linha de apoio das áreas na página inicial
    ("contratos-empresariais", "Venda, serviço, fornecimento e revisão de cláusulas"),
    ("consultoria-tributaria", "Reforma Tributária, escolha do regime e créditos"),
    ("societario-e-governanca", "Acordo de sócios, entrada e saída, compra e venda de empresa"),
    ("responsabilidade-civil", "Riscos da operação, reclamações de clientes e seguros"),
    ("trabalhista-preventivo", "Contratação, auditoria trabalhista e NR-1"),
    ("gestao-administrativa-e-processos", "Abertura, regularização, encerramento e rotina administrativa"),
    ("lgpd-e-compliance", "Proteção de dados, código de conduta e canal de denúncias"),
    ("contabilidade-consultiva-e-financas", "Preço, margem, caixa e indicadores"),
    ("holding-e-sucessao", "Viabilidade, constituição e plano de sucessão"),
    ("reestruturacao-e-credito", "Diagnóstico de crise, negociação de dívidas e cobrança"),
    ("negocios-imobiliarios", "Venda, locação, distrato e estrutura da carteira"),
    ("direito-rural-e-agronegocio", "Arrendamento, parceria, crédito rural e sucessão"),
    ("licitacoes-e-contratos-publicos", "Habilitação, preço de proposta e reequilíbrio"),
    ("marcas-e-propriedade-intelectual", "Registro de marca, software e confidencialidade"),
]


def bloco_icones():
    nome = {a["slug"]: a["nome"] for a in ORD}
    assert set(nome) == {s for s, _ in AREAS_HOME}, "área nova: incluir em AREAS_HOME"
    li = "".join(
        f'<li><a href="/{HUB}/{s}/"><img src="/img/capas/ico/area-{s}.webp" width="64" height="64" alt="" loading="lazy" decoding="async">'
        f"<span><b>{esc(nome[s])}</b><small>{esc(d)}</small></span></a></li>"
        for s, d in AREAS_HOME
    )
    return (
        '<section class="r7home" id="areas" data-r7><div class="wrap"><h2>Áreas de atuação</h2>'
        "<p>Escolha uma área para ver os problemas mais comuns e o que fazer primeiro.</p>"
        f'<ul class="ar">{li}</ul><p><a class="more" href="/{HUB}/">Não sabe por onde começar? Veja o guia das áreas →</a></p></div></section>\n      '
    )


def patch_home():
    p = ROOT / "index.html"
    h = p.read_text(encoding="utf-8")
    h = re.sub(r'<section class="r7home"[^>]*data-r7>.*?</section>\s*', "", h, flags=re.S)
    h = re.sub(r'<style id="r7-home">.*?</style>', "", h, flags=re.S)
    css = (
        '<style id="r7-home">.r7home{padding:34px 0}'
        ".r7home .more{font-weight:700}</style>"
    )
    h = h.replace("</head>", css + "</head>", 1)
    # logo depois do texto que diz o que é a Soléo Consultoria Empresarial
    if "<!--pn16:areas-->" in h:  # painel do dia: as áreas vêm depois dos problemas
        h = h.replace("<!--pn16:areas-->", "<!--pn16:areas-->" + bloco_icones().rstrip() + "\n      ", 1)
        p.write_text(h, encoding="utf-8")
        print("home: bloco áreas")
        return
    i = h.index("<section", h.index('id="escritorio"'))
    b = r5.PROXIMAS and h.find('<div class="r5bar"', h.index('id="escritorio"'), i)
    i = b if b and b > 0 else i
    h = h[:i] + bloco_icones() + h[i:]
    p.write_text(h, encoding="utf-8")
    print("home: bloco áreas")


def patch_servicos():
    p = ROOT / "servicos/index.html"
    h = p.read_text(encoding="utf-8")
    h = re.sub(r'<section class="r7home" data-r7>.*?</section>\s*', "", h, flags=re.S)
    if '<style id="r7-home">' not in h:
        h = h.replace(
            "</head>",
            '<style id="r7-home">.r7home{padding:10px 0 20px}.r7home .wrap{padding:0}.r7home ol{list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:10px;margin:16px 0}'
            ".r7home li a{display:block;background:#fff;border:1px solid #ead7a6;border-left:4px solid #132a55;border-radius:6px;padding:12px 14px;color:#0b1d40;text-decoration:none;font-weight:600}.r7home .more{font-weight:700}</style></head>",
            1,
        )
    i = h.find('<section class="faq"')
    if i < 0:
        i = h.find("</article>")
    h = h[:i] + bloco_areas("r7home") + h[i:]
    p.write_text(h, encoding="utf-8")
    print("servicos: bloco áreas")


def patch_sitemap():
    p = ROOT / "sitemap.xml"
    s = p.read_text(encoding="utf-8")
    s = re.sub(rf"<url><loc>{re.escape(HUB_URL)}[^<]*</loc>.*?</url>\n?", "", s, flags=re.S)
    bl = [
        f"<url><loc>{u}</loc><lastmod>{r5.HOJE}</lastmod><changefreq>monthly</changefreq><priority>{pr}</priority></url>\n"
        for u, pr in [(HUB_URL, "0.9")] + [(a["url"], "0.8") for a in ORD]
    ]
    p.write_text(s.replace("</urlset>", "".join(bl) + "</urlset>"), encoding="utf-8")
    print("sitemap: +", len(bl))


def patch_llms():
    p = ROOT / "llms.txt"
    t = p.read_text(encoding="utf-8")
    t = re.sub(r"\n## Áreas de atuação.*?(?=\n## |\Z)", "", t, flags=re.S)
    t = t.rstrip("\n") + (
        f"\n\n## Áreas de atuação\n- [Áreas de atuação]({HUB_URL}): consultoria jurídica, contábil e administrativa para empresas em catorze áreas, ordenadas por um índice de demanda, urgência, espaço, aderência e recorrência.\n"
        + "\n".join(f"- [{a['nome']}]({a['url']}): {a['desc']}" for a in ORD)
        + "\n"
    )
    p.write_text(t, encoding="utf-8")
    print("llms ok")


if __name__ == "__main__":
    for a in ORD:
        write(f"{HUB}/{a['slug']}/index.html", page_area(a))
    write(f"{HUB}/index.html", page_hub())
    r6.patch_nav()
    patch_nav()
    patch_home()
    patch_servicos()
    patch_sitemap()
    patch_llms()
    r6.patch_ads()
    print([(a["pos"], a["nome"], a["indice"]) for a in ORD])
