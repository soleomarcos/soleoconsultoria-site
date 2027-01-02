#!/usr/bin/env python3
"""Round 5: páginas de Serviços (pacotes), Aulas (agenda de aulões) e o guia
de imóveis na reforma tributária. Também liga as páginas na home, no menu das
internas, no índice de artigos, no sitemap e no llms.txt.

Uso: python3 round5.py <repo>

A agenda fica na lista AULAS abaixo. Para anunciar uma aula nova, acrescente
um item e rode o script de novo: a página /aulas/, o JSON-LD de Event, a faixa
da home e o sitemap são refeitos. Aulas com data passada vão para "Aulas
anteriores" sozinhas.

Idempotente: as páginas novas são reescritas; os patches procuram o marcador
`data-r5` antes de aplicar.
"""

import datetime as dt
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(sys.argv[1]).resolve()
SITE = "https://www.soleoconsultoria.com.br"
HOJE = dt.date.today().isoformat()
WA_NUM = "5543991560185"  # WhatsApp comercial
WA_TXT = "(43) 99156-0185"
FONTE_TEMPLATE = ROOT / "artigos/reforma-tributaria-prestadores-de-servicos/index.html"

IMOVEIS_SLUG = "reforma-tributaria-aluguel-venda-imoveis"
IMOVEIS_URL = f"{SITE}/artigos/{IMOVEIS_SLUG}/"

# --------------------------------------------------------------------------
# Agenda de aulas. Horário de Brasília (-03:00).
# --------------------------------------------------------------------------
AULAS = [
    {
        "id": "reforma-no-imovel-2027-01-13",
        "serie": "Reforma Tributária · Imóveis · Ed. 1",
        "titulo": "Impactos da Reforma Tributária nos Imóveis: as decisões até 31 de março",
        "inicio": "2027-01-13T14:00:00-03:00",
        "fim": "2027-01-13T15:30:00-03:00",
        "quando": "Quarta, 13 de janeiro de 2027, das 14h às 15h30 (Brasília)",
        "publico": "Imobiliárias, corretores, administradoras de imóveis, construtoras e os contadores que atendem o setor.",
        "resumo": "O que muda com a CBS e o IBS para quem constrói, vende, aluga ou intermedia imóveis, e as decisões que precisam estar tomadas até 31 de março de 2027.",
        "topicos": [
            "CBS de 10,5% em 2027 e o redutor de 50% e de 70% do setor imobiliário",
            "Simples ou regime regular: a opção de 1 a 31 de março",
            "Corretor pessoa física ou pessoa jurídica e a comissão",
            "Aluguel: contratos antigos, redutor social e NFS-e de locação",
            "Construção e incorporação: estoque, redutor de ajuste e redutor social",
        ],
        "inscricao_txt": "Olá! Quero participar da aula de 13/01 (Reforma Tributária nos Imóveis). Minha dúvida é:",
        # formulário (conta atendimento@) com origem "site" pré-preenchida; o link do Meet vai só aos inscritos
        "inscricao_url": "https://docs.google.com/forms/d/e/1FAIpQLSfiumoYO5OHlGD0aAWOh1fDqBwrH5UEYG4We9uKR_F-scZFxA/viewform?usp=pp_url&entry.391083155=site",
        "botao": "Quero participar da aula",
        "imagem": f"{SITE}/img/capas/aulas.jpg",
    },
    {
        "id": "reforma-no-campo-2027-02-17",
        "serie": "Reforma Tributária · Agro · Ed. 1",
        "titulo": "Impactos da Reforma Tributária no Produtor Rural: as decisões antes de 1º de março",
        "inicio": "2027-02-17T14:00:00-03:00",
        "fim": "2027-02-17T15:30:00-03:00",
        "quando": "Quarta, 17 de fevereiro de 2027, das 14h às 15h30 (Brasília)",
        "publico": "Contadores com clientes rurais, cooperativas, cerealistas, laticínios, frigoríficos e produtores de maior porte.",
        "resumo": "Mesmo quando o produtor não paga CBS e IBS, a nota e o pagamento dele definem o crédito de quem compra. A aula mostra a conta e o que organizar antes da cobrança.",
        "topicos": [
            "Quem é contribuinte: o limite de R$ 3,6 milhões por ano",
            "CNPJ e nota fiscal do produtor em 2027",
            "Crédito de quem compra do produtor, com exemplos de soja e leite",
            "Arrendamento e parceria com CBS e IBS",
        ],
        # sem formulário próprio ainda: a inscrição cai no WhatsApp com três campos. Trocar por inscricao_url quando existir.
        "inscricao_txt": "Olá! Quero participar da aula de 17/02 (Reforma Tributária no Produtor Rural). Meu nome é: | Meu e-mail para receber o link: | Sou (contador, comprador ou produtor):",
        "botao": "Quero participar da aula",
        "imagem": f"{SITE}/img/capas/aulas.jpg",
    },
    {
        "id": "aulao-reforma-tributaria-2026-12-03",
        "serie": "Aulão Reforma Tributária",
        "titulo": "Precificação, split payment e planejamento para 2027",
        "inicio": "2026-12-03T19:30:00-03:00",
        "fim": "2026-12-03T21:00:00-03:00",
        "quando": "Quinta, 3 de dezembro de 2026, 19h30 (Brasília)",
        "publico": "Contadores, financeiro e sócios de empresas de serviços.",
        "resumo": "Como formar preço com CBS e IBS, o efeito do split payment no caixa e o calendário do Simples para 2027.",
        "topicos": [
            "Preço líquido e preço com tributo por fora",
            "Split payment em 2027: facultativo e entre empresas",
            "Prazos do Simples Nacional para 2027",
        ],
        "inscricao_txt": "Olá! Assisti (ou perdi) o aulão de 03/12 e quero receber o material.",
        "botao": "Pedir o material",
        "imagem": f"{SITE}/img/capas/aulas.jpg",
    },
]


def wa(txt):
    return f"https://wa.me/{WA_NUM}?text={quote(txt, safe='')}"


def esc(s):
    return html.escape(s, quote=True)


# --------------------------------------------------------------------------
# Peças comuns (CSS, GA e rodapé vêm do template de artigo já publicado)
# --------------------------------------------------------------------------
TPL = FONTE_TEMPLATE.read_text(encoding="utf-8")
# a rodada 8 troca cabeçalho, rodapé e fontes das páginas internas; aqui voltamos ao molde original
TPL = re.sub(
    r'<link rel="preconnect"[^>]*data-r8>|<link rel="preload"[^>]*data-r8>(?:<noscript>.*?</noscript>)?|<style id="r8">.*?</style>|<script id="r8-js">.*?</script>',
    "",
    TPL,
    flags=re.S,
)
# as rodadas 9 e 10 põem comentários e o convite do grupo nos artigos; o molde fica sem eles
TPL = re.sub(
    r'<section class="cmt9".*?<!--/cmt9-->|<style id="r9">.*?</style>|<script id="r9-js">.*?</script>'
    r'|<aside class="grp10".*?<!--/grp10-->|<style id="r10">.*?</style>',
    "",
    TPL,
    flags=re.S,
)
TPL = re.sub(r"<!--(r11|ix|pt14|bl15|lt15|tm15)-->.*?<!--/\1-->", "", TPL, flags=re.S)
TPL = re.sub(r'<footer class="ft8" data-r8>', "<footer>", TPL)
FAVICONS = re.search(r'(<link rel="icon".*?apple-touch-icon"[^>]*>)', TPL, re.S).group(
    1
)
STYLES = re.search(
    r'(<style>.*?</style>\s*<style id="cards-img">.*?</style>)', TPL, re.S
).group(1)
GA = re.search(
    r'(<meta name="google-adsense-account".*?</script></head>)', TPL, re.S
).group(1)[: -len("</head>")]
ADS_LIB = '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-5838065593754446" crossorigin="anonymous"></script>'
FOOTER = TPL[TPL.index("<footer>") :]

NAV = (
    f'<nav><a href="{SITE}/">Início</a><a href="{SITE}/servicos/">Serviços</a>'
    f'<a href="{SITE}/aulas/">Aulas</a><a href="{SITE}/artigos/">Artigos</a>'
    f'<a href="{SITE}/simulador-cbs-ibs/">Simulador</a>'
    f'<a href="{wa("Olá! Gostaria de agendar um atendimento para a minha empresa.")}" target="_blank" rel="noopener">WhatsApp</a></nav>'
)

EXTRA_CSS = """<style id="r5">
.pk{display:grid;gap:18px;margin:22px 0}.pk article{background:#fff;border:1px solid var(--line);border-top:4px solid var(--gold);border-radius:6px;padding:20px 22px}
.pk article h2,.pk article h3{margin:0 0 6px;font-family:"Playfair Display",Georgia,serif;color:var(--navy);font-size:23px;line-height:1.3}
.pk .who{font-size:14px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:var(--gold-deep);margin:0 0 8px}
.pk ul{padding-left:20px;margin:10px 0 14px}.pk .btn{margin-top:4px}
.pk article.hl{border-top-color:#132a55}.pk article.hl .who{color:#132a55}
.ev{background:#fff;border:1px solid var(--line);border-radius:6px;padding:22px;margin:18px 0;display:grid;grid-template-columns:110px 1fr;gap:20px}
.ev .dt{background:var(--navy);color:#fff;border-radius:6px;text-align:center;padding:14px 6px;align-self:start}
.ev .dt b{display:block;font-size:38px;line-height:1;font-family:"Playfair Display",Georgia,serif}.ev .dt span{display:block;font-size:14px;letter-spacing:.08em;text-transform:uppercase;color:#f4ead6}
.ev h3{margin:0 0 4px;font-family:"Playfair Display",Georgia,serif;color:var(--navy);font-size:23px;line-height:1.3}
.ev .serie{font-size:13px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#132a55;margin:0 0 6px}
.ev .quando{font-weight:600;margin:4px 0}.ev ul{padding-left:20px;margin:8px 0 14px}
.ev.past{border-style:dashed}.ev.past .dt{background:#4b5563}
.tag{display:inline-block;font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;padding:3px 9px;border-radius:999px;background:#e9eef8;color:#0b1d40;margin-left:6px;vertical-align:middle}
@media(max-width:560px){.ev{grid-template-columns:1fr}.ev .dt{display:flex;gap:10px;align-items:baseline;justify-content:center}.ev .dt b{font-size:28px}}
</style>"""


def head(title, desc, url, og_img, og_type, ld, ads=False):
    return (
        '<!doctype html>\n<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f'<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">\n'
        f'<meta name="robots" content="index, follow, max-image-preview:large"><link rel="canonical" href="{url}">\n'
        f"{FAVICONS}\n"
        f'<meta property="og:type" content="{og_type}"><meta property="og:locale" content="pt_BR"><meta property="og:site_name" content="Soléo Consultoria Empresarial">\n'
        f'<meta property="og:url" content="{url}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">\n'
        f'<meta property="og:image" content="{og_img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">\n'
        f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
        f"{ADS_LIB if ads else ''}{STYLES}\n{EXTRA_CSS}\n{GA}</head><body>\n"
        f'<header class="top"><div class="in"><a class="brand" href="{SITE}/">Soléo Consultoria Empresarial</a>{NAV}</div></header>\n'
    )


PERSON = {
    "@type": "Person",
    "name": "Marcos Soléo",
    "jobTitle": "Consultor empresarial",
    "url": f"{SITE}/sobre/",
}
ORG = {
    "@type": "Organization",
    "@id": f"{SITE}/#org",
    "name": "Soléo Consultoria Empresarial",
    "url": f"{SITE}/",
    "logo": {"@type": "ImageObject", "url": f"{SITE}/brasao.png"},
    "sameAs": ["https://www.linkedin.com/company/soleoconsultoria/", "https://www.youtube.com/@soleoconsultoria"],
}


def crumbs_ld(*items):
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": u}
            for i, (n, u) in enumerate(items)
        ],
    }


def faq_link(a):
    """Link em marcação simples, [texto](endereço), nas respostas."""
    return re.sub(r"\[([^\]]+)\]\(((?:/|https?://)[^\s)]+)\)", r'<a href="\2">\1</a>', a)


def faq_ld(faq):
    return {
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", faq_link(a))},
            }
            for q, a in faq
        ],
    }


def faq_html(faq):
    return (
        '<section class="faq"><h2>Perguntas frequentes</h2>'
        + "".join(
            f"<details><summary>{esc(q)}</summary><p>{faq_link(a)}</p></details>" for q, a in faq
        )
        + "</section>"
    )


def card(slug, chip_cls, chip, titulo, leitura):
    return (
        f'<a class="card ci" href="{SITE}/artigos/{slug}/"><img src="/img/capas/{slug}-640.webp" '
        f'srcset="/img/capas/{slug}-640.webp 640w, /img/capas/{slug}.webp 1200w" sizes="(max-width:700px) 100vw, 380px" '
        f'width="1200" height="630" alt="" loading="lazy" decoding="async"><span class="ct"><span class="chip {chip_cls}">{chip}</span>'
        f'<b>{titulo}</b><span class="rtime">{leitura} →</span></span></a>'
    )


def cover(img, alt):
    return (
        f'<figure class="cover"><img src="/img/capas/{img}-640.webp" srcset="/img/capas/{img}-640.webp 640w, /img/capas/{img}.webp 1200w" '
        f'sizes="(max-width:800px) 100vw, 720px" width="1200" height="630" alt="{esc(alt)}" fetchpriority="high" decoding="async"></figure>'
    )


def write(rel, text):
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    print("escrito", rel)


def ad(slot):
    return (
        '<aside class="ad" aria-label="Publicidade"><small>Publicidade</small><ins class="adsbygoogle" style="display:block;text-align:center" '
        f'data-ad-layout="in-article" data-ad-format="fluid" data-ad-client="ca-pub-5838065593754446" data-ad-slot="{slot}"></ins>'
        "<script>(adsbygoogle=window.adsbygoogle||[]).push({});</script></aside>"
    )


# --------------------------------------------------------------------------
# Aulas: datas
# --------------------------------------------------------------------------
MESES = [
    "",
    "jan",
    "fev",
    "mar",
    "abr",
    "mai",
    "jun",
    "jul",
    "ago",
    "set",
    "out",
    "nov",
    "dez",
]
AGORA = dt.datetime.now(dt.timezone(dt.timedelta(hours=-3)))


def parse(s):
    return dt.datetime.fromisoformat(s)


PROXIMAS = sorted(
    [a for a in AULAS if parse(a["fim"]) >= AGORA], key=lambda a: a["inicio"]
)
ANTERIORES = sorted(
    [a for a in AULAS if parse(a["fim"]) < AGORA],
    key=lambda a: a["inicio"],
    reverse=True,
)


def event_ld(a):
    url = f"{SITE}/aulas/#{a['id']}"
    passada = parse(a["fim"]) < AGORA
    ev = {
        "@type": "EducationEvent",
        "@id": url,
        "name": a["titulo"],
        "description": a["resumo"],
        "startDate": a["inicio"],
        "endDate": a["fim"],
        "eventAttendanceMode": "https://schema.org/OnlineEventAttendanceMode",
        "eventStatus": "https://schema.org/EventScheduled",
        "location": {"@type": "VirtualLocation", "url": url},
        "image": [a["imagem"]],
        "inLanguage": "pt-BR",
        "isAccessibleForFree": True,
        "audience": {"@type": "BusinessAudience", "audienceType": a["publico"]},
        "organizer": {"@id": f"{SITE}/#org"},
        "performer": PERSON,
        "url": url,
    }
    if not passada:
        ev["offers"] = {
            "@type": "Offer",
            "price": "0",
            "priceCurrency": "BRL",
            "availability": "https://schema.org/InStock",
            "url": a.get("inscricao_url") or url,
            "validFrom": "2026-12-21T00:00:00-03:00",
        }
    return ev


def insc(a):
    """Link de inscrição: o formulário, quando a aula tem um; senão, o WhatsApp com a mensagem pronta."""
    return a.get("inscricao_url") or wa(a["inscricao_txt"])


def ev_html(a, passada=False):
    d = parse(a["inicio"])
    tops = "".join(f"<li>{esc(t)}</li>" for t in a["topicos"])
    btn = f'<a class="btn" href="{esc(insc(a))}" target="_blank" rel="noopener">{esc(a["botao"])}</a>'
    tag = "" if passada else '<span class="tag">Gratuita · online</span>'
    return (
        f'<article class="ev{" past" if passada else ""}" id="{a["id"]}"><div class="dt"><b>{d.day:02d}</b><span>{MESES[d.month]} {d.year}</span></div>'
        f'<div><p class="serie">{esc(a["serie"])}</p><h3>{esc(a["titulo"])}{tag}</h3>'
        f'<p class="quando">{esc(a["quando"])} · Google Meet{"" if passada else ", com gravação"}</p>'
        f"<p>{esc(a['resumo'])}</p><p><b>Para quem:</b> {esc(a['publico'])}</p><ul>{tops}</ul>{btn}</div></article>"
    )


# Temas propostos para as próximas aulas, escolhidos pela base _dados/temas.csv
# (volume de busca, CPC, dificuldade e prazo legal). Ver _dados/temas_build.py.
TEMAS_PROPOSTOS = [
    ("Simples Nacional: a decisão de 1 a 31 de março de 2027", "Ficar no DAS ou recolher CBS e IBS por fora no segundo semestre: a conta para cada perfil de cliente, com o prazo mais próximo do calendário.", "Simples Nacional 2027"),
    ("Planejamento tributário para 2027 com IBS e CBS", "Regime, preço, contratos, pró-labore e dividendos. Já temos um guia com as oito decisões para revisar antes de março; a aula mostra a conta com números de empresa.", "Planejamento tributário 2027"),
    ("Nota fiscal com IBS e CBS: CST e cClassTrib na prática", "Como escolher os códigos dos itens que mais faturam e evitar nota rejeitada ou cliente sem crédito. Para fiscal e contabilidade.", "Nota fiscal, CST e cClassTrib"),
    ("Split payment e capital de giro", "Hoje o imposto fica uns dias no seu caixa antes de sair. Com o split payment ele sai na hora do pagamento. A aula mostra quanto isso tira do giro e como acertar os prazos antes.", "Split payment e caixa"),
]


def temas_propostos_html():
    itens = "".join(
        f'<article><p class="who">Proposta</p><h3>{esc(t)}</h3><p>{esc(por)}</p>'
        f'<a class="btn" href="{wa(f"Olá! Quero uma aula sobre: {curto}.")}" target="_blank" rel="noopener">Quero esta aula</a></article>'
        for t, por, curto in TEMAS_PROPOSTOS
    )
    return (
        '<h2 id="proximos-temas">Temas propostos para as próximas aulas</h2>'
        '<p>Escolhemos estes temas pelo que empresas e contadores mais procuram no Google e pelos prazos de 2027. Vote no que interessa a você, porque os mais pedidos entram primeiro na agenda.</p>'
        f'<section class="pk" aria-label="Temas propostos">{itens}</section>'
        f'<p>Quer outro tema ou um conjunto de temas só para a sua equipe? <a href="{SITE}/monte-seu-pacote/">Monte o seu pacote de estudos</a>.</p>'
    )


def page_aulas():
    url = f"{SITE}/aulas/"
    title = "Aulas gratuitas sobre a Reforma Tributária: agenda 2027"
    desc = "Agenda de aulas online e gratuitas sobre a Reforma Tributária com Marcos Soléo. Próxima aula: 13/01/2027, 14h, para imobiliárias, construtoras e contadores."
    faq = [
        (
            "As aulas são gratuitas?",
            "Sim. As aulas abertas são online e gratuitas, pelo Google Meet, e ficam gravadas para quem se inscreveu.",
        ),
        (
            "Como me inscrevo?",
            "Pelo botão da aula, que abre o formulário ou o WhatsApp com a mensagem pronta. Envie também a sua dúvida: as dúvidas enviadas na inscrição são analisadas na aula, sem identificar a empresa. O link da sala chega por e-mail a quem se inscreve.",
        ),
        (
            "Recebo a gravação se não puder assistir ao vivo?",
            "Sim. Quem se inscreve recebe o link da gravação depois da aula.",
        ),
        (
            "Vocês fazem a aula para a minha equipe ou para os clientes do meu escritório?",
            f'Sim. A aula pode ser feita para sócios e equipe de uma empresa ou para a carteira de um escritório contábil. Veja os <a href="{SITE}/servicos/">serviços</a>.',
        ),
        (
            "Como fico sabendo das próximas aulas?",
            f'Assine o <a href="{SITE}/boletim/">boletim</a> ou peça pelo WhatsApp {WA_TXT} para entrar na lista de avisos.',
        ),
    ]
    graph = (
        [ORG]
        + [event_ld(a) for a in AULAS]
        + [
            {
                "@type": "CollectionPage",
                "@id": url,
                "url": url,
                "name": title,
                "description": desc,
                "inLanguage": "pt-BR",
                "isPartOf": {
                    "@type": "WebSite",
                    "name": "Soléo Consultoria Empresarial",
                    "url": f"{SITE}/",
                },
                "dateModified": HOJE,
            },
            crumbs_ld(("Início", f"{SITE}/"), ("Aulas", url)),
            faq_ld(faq),
        ]
    )
    ld = {"@context": "https://schema.org", "@graph": graph}
    prox = (
        "".join(ev_html(a) for a in PROXIMAS)
        or "<p>As próximas datas serão publicadas aqui. Assine o boletim para receber o aviso.</p>"
    )
    ant = "".join(ev_html(a, True) for a in ANTERIORES)
    body = (
        f'<main><nav class="crumbs"><a href="{SITE}/">Início</a> › Aulas</nav>'
        f"<h1>Aulas gratuitas sobre a Reforma Tributária</h1>"
        f'<p class="meta">Com <a href="{SITE}/sobre/">Marcos Soléo</a>, consultor empresarial · Agenda atualizada em {dt.date.today():%d/%m/%Y}</p>'
        + cover("aulas", "Agenda de aulas online sobre a Reforma Tributária")
        + '<p class="lead">As aulas são online, gratuitas e ficam gravadas. Cada uma trata de um setor: o que muda no preço e na nota com a CBS e o IBS, o que você precisa decidir e até quando. Envie a sua dúvida na inscrição, e respondemos ao vivo.</p>'
        f"<h2>Próximas aulas</h2>{prox}"
        "<h2>Como funcionam as aulas</h2><ol><li>Você se inscreve pelo botão da aula e envia a sua dúvida.</li>"
        "<li>Antes da aula, recebe por e-mail o link do Google Meet. A aula dura cerca de 1h30.</li>"
        "<li>A aula explica a regra, mostra exemplos com números e responde às dúvidas enviadas, sem identificar a empresa.</li>"
        "<li>Depois da aula, quem quiser marca uma conversa técnica individual de 30 minutos sobre o próprio caso.</li></ol>"
        f'<h2>Aula fechada para a sua empresa ou escritório</h2><p>Também damos a aula só para a sua equipe ou para os clientes do seu escritório contábil, com os exemplos do setor de vocês. Veja os <a href="{SITE}/servicos/#aulas">formatos de aulas e treinamentos</a>.</p>'
        + temas_propostos_html()
        + (f"<h2>Aulas anteriores</h2>{ant}" if ant else "")
        + faq_html(faq)
        + f'<div class="cta"><h2>Quer receber o aviso das próximas aulas?</h2><p>Peça pelo WhatsApp e entre na lista de avisos. Você recebe a data, o tema e o link de inscrição de cada nova aula.</p><a class="btn" href="{wa("Olá! Quero receber o aviso das próximas aulas sobre a Reforma Tributária.")}" target="_blank" rel="noopener">Quero receber os avisos</a></div>'
        + '<section class="rel"><h2>Para estudar antes da aula</h2><div class="cards">'
        + card(
            IMOVEIS_SLUG,
            "preco",
            "Setor",
            "Reforma tributária no aluguel e na venda de imóveis",
            "7 min de leitura",
        )
        + card(
            "aliquota-cbs-ibs-2026-2027",
            "rt",
            "Reforma Tributária",
            "Alíquota da CBS e do IBS em 2026 e 2027",
            "4 min de leitura",
        )
        + card(
            "reforma-tributaria-simples-nacional-o-que-muda",
            "rt",
            "Reforma Tributária",
            "Reforma Tributária no Simples Nacional: o que muda",
            "4 min de leitura",
        )
        + "</div></section></main>"
    )
    write(
        "aulas/index.html",
        head(title, desc, url, f"{SITE}/img/capas/aulas.jpg", "website", ld)
        + body
        + FOOTER,
    )


# --------------------------------------------------------------------------
# Serviços
# --------------------------------------------------------------------------
PACOTES = [
    {
        "id": "atendimento",
        "who": "Para qualquer empresa · porta de entrada",
        "nome": "Primeira conversa: triagem e reunião",
        "desc": "Antes de qualquer contratação, analisamos a sua empresa e dizemos o que é urgente e o que pode esperar.",
        "itens": [
            "Triagem de 5 minutos pelo WhatsApp",
            "Reunião online de 30 minutos sobre o caso",
            "As três prioridades do caso, ditas ao fim da reunião",
        ],
        "obs": "Sem custo e sem compromisso.",
        "wa": "Olá! Gostaria de agendar a triagem para a minha empresa.",
        "btn": "Fale conosco no WhatsApp",
    },
    {
        "id": "imoveis",
        "hl": True,
        "who": "Imobiliárias, corretoras, administradoras e construtoras",
        "nome": "Projeto Reforma Tributária nos Imóveis",
        "desc": "A escolha de março vale para o segundo semestre inteiro. Neste projeto fazemos a conta antes, para você decidir com os números prontos até 31 de março.",
        "itens": [
            "Olhamos receitas, contratos de locação, estoque, custos, notas, regime e quem compra de você, se pessoa física ou empresa",
            "Comparamos Simples e regime regular de CBS e IBS, a opção de 3,65% dos contratos antigos de aluguel e o regime novo, com os redutores social e de ajuste",
            "Escrevemos a cláusula de imposto e de reequilíbrio dos contratos longos",
            "Relatório com a recomendação e o prazo de cada decisão",
            "Reunião de entrega com a empresa e o contador dela",
        ],
        "obs": "Escopo, prazo e valor na proposta, depois de uma conversa técnica de 30 minutos.",
        "wa": "Olá! Quero conversar sobre o Projeto Reforma Tributária nos Imóveis para a minha empresa.",
        "btn": "Fale conosco no WhatsApp",
    },
    {
        "id": "contratos-riscos",
        "who": "Empresas com contratos de clientes, fornecedores ou locação",
        "nome": "Contratos e Riscos",
        "desc": "Lemos os contratos da empresa de uma vez e mostramos quanto ela pode ter de pagar se algo der errado. O escopo é fechado, com começo e fim.",
        "itens": [
            "Levantamento dos contratos ativos, das reclamações, dos acidentes e das apólices",
            "Classificação por risco: o que corrigir antes de 1º de março, quando a CBS começa, e o que pode esperar",
            "Minuta das cláusulas de preço e tributos, multa, garantia, rescisão e limite de indenização",
            "Modelos padrão de contrato e roteiro de resposta a reclamações",
            "Planilha de vencimentos, reajustes e renovação de seguros",
        ],
        "obs": f'Escopo, prazo e valor na proposta. Veja as áreas de <a href="{SITE}/areas-de-atuacao/contratos-empresariais/">contratos</a> e de <a href="{SITE}/areas-de-atuacao/responsabilidade-civil/">responsabilidade civil</a>.',
        "wa": "Olá! Quero conversar sobre o projeto Contratos e Riscos para a minha empresa.",
        "btn": "Falar sobre os meus contratos",
    },
    {
        "id": "escala-5x2",
        "who": "Empresas com empregados, sobretudo as que abrem seis ou sete dias",
        "nome": "Adequação à escala 5x2",
        "desc": "Desde 16 de dezembro de 2026, são até 42 horas por semana e duas folgas pagas. Refazemos os turnos com você e comparamos o custo de cada saída antes de contratar.",
        "itens": [
            "Escala nova, com o rodízio de domingo e os turnos descobertos",
            "Comparação de custos com 42 e com 40 horas por semana",
            "Leitura da convenção coletiva da categoria",
            "Comunicado à equipe, termo aditivo e orientação para a folha",
        ],
        "obs": f'Escopo, prazo e valor na proposta. Veja <a href="{SITE}/servicos/adequacao-escala-5x2/">como funciona o serviço</a>.',
        "wa": "Olá! Quero adequar a minha empresa à escala 5x2.",
        "btn": "Falar sobre a minha escala",
    },
    {
        "id": "equipe-socios",
        "who": "Empresas com empregados, prestadores PJ ou mais de um sócio",
        "nome": "Equipe e Sócios",
        "desc": "Ação trabalhista e conflito entre sócios são os dois conflitos que mais custam ao dono. Este projeto trata dos dois, com escopo fechado, e você pode contratar só a parte de que precisa.",
        "itens": [
            "Na equipe, o passivo por tema (jornada, horas extras, prestador PJ, terceirização), com valor estimado",
            "Ainda na equipe, a NR-1, com inventário de riscos psicossociais e plano de ação",
            "Entre os sócios, contrato social revisado e um acordo que diga como se sai, como se divide o lucro, o que acontece no falecimento e como se vende a quota",
            "Pró-labore e distribuição de lucros, com a conta do imposto",
            "Modelos de contrato, calendário de revisão e reunião de entrega com o contador",
        ],
        "obs": f'Escopo, prazo e valor na proposta. Veja as áreas <a href="{SITE}/areas-de-atuacao/trabalhista-preventivo/">trabalhista</a> e <a href="{SITE}/areas-de-atuacao/societario-e-governanca/">societária</a>.',
        "wa": "Olá! Quero conversar sobre o projeto Equipe e Sócios para a minha empresa.",
        "btn": "Falar sobre equipe e sócios",
    },
    {
        "id": "contadores",
        "who": "Escritórios contábeis",
        "nome": "Retaguarda técnica para escritórios contábeis",
        "desc": "O seu cliente pergunta da reforma e você precisa responder no mesmo dia. Ficamos na retaguarda todo mês para isso. O cliente continua sendo seu, e só aparecemos quando você chamar.",
        "itens": [
            "Canal direto para dúvidas, com prazo de resposta",
            "Nota técnica escrita por caso",
            "Reunião mensal de atualização sobre a legislação",
            "Atendimento conjunto quando o caso pede planejamento, revisão de contrato ou análise de risco",
        ],
        "obs": "Formato e valor na proposta, de acordo com o tamanho da carteira.",
        "wa": "Olá! Sou contador(a) e quero conversar sobre a retaguarda técnica para a minha carteira.",
        "btn": "Falar sobre a minha carteira",
    },
    {
        "id": "aulas",
        "who": "Equipes de empresas e carteiras de escritórios",
        "nome": "Aulas e treinamentos fechados",
        "desc": "Uma aula para o pessoal que vende, emite nota e fecha o caixa entender o que muda no trabalho deles, com exemplos do setor da empresa.",
        "itens": [
            "Aula online ao vivo, com gravação para a equipe",
            "Exemplos com números do setor da empresa",
            "Material de apoio e sessão de perguntas",
            "Formato para escritórios contábeis apresentarem aos próprios clientes",
        ],
        "obs": f'Também há <a href="{SITE}/aulas/">aulas abertas e gratuitas</a>.',
        "wa": "Olá! Quero uma aula sobre a Reforma Tributária para a minha equipe.",
        "btn": "Pedir uma aula para a equipe",
    },
    {
        "id": "pareceres",
        "who": "Decisões pontuais",
        "nome": "Pareceres, contratos e planos de ação",
        "desc": "Você tem uma decisão para tomar e quer a resposta por escrito, com a conta. Pode ser sobre preço, contrato longo, crédito, capital de giro ou regime.",
        "itens": [
            "Revisão de contratos de longo prazo diante da reforma",
            "Formação de preço com CBS e IBS e efeito do split payment no caixa",
            "Comparação de financiamento e capital de giro pelo custo total",
            "Plano de ação com prioridades, responsáveis e prazos",
        ],
        "obs": f'Veja um <a href="{SITE}/exemplo-de-parecer/">exemplo de parecer</a>.',
        "wa": "Olá! Preciso de um parecer sobre uma decisão da minha empresa.",
        "btn": "Descrever o caso",
    },
]


def page_servicos():
    url = f"{SITE}/servicos/"
    title = "Consultoria empresarial: serviços e projetos"
    desc = "Consultoria empresarial 100% online: contratos e riscos, Reforma Tributária, projeto para o setor imobiliário, retaguarda para contadores, aulas e pareceres."
    faq = [
        (
            "Quanto custa?",
            "A triagem e a primeira reunião, de 30 minutos, são sem custo. No parecer e nos demais serviços, o escopo, o prazo e o valor vêm na proposta, depois dessa conversa.",
        ),
        (
            "O atendimento é presencial?",
            "Não. Atendemos online, no Brasil todo e fora dele, em português, inglês e espanhol.",
        ),
        (
            "O trabalho substitui o meu contador?",
            "Não. Trabalhamos em conjunto com ele, e a entrega inclui uma reunião com o contador. Escritório contábil também pode nos contratar como retaguarda para os clientes dele.",
        ),
        (
            "E se eu não tiver contador ou precisar de outro profissional?",
            f'Indicamos um contador parceiro. Se o caso pedir um corretor, um engenheiro ou alguém de outra área, também indicamos. Veja <a href="{SITE}/parceiros/">como trabalhamos com o seu contador</a>.',
        ),
        (
            "Por que a pressa até 31 de março de 2027?",
            f'Porque as empresas do Simples Nacional escolhem de 1 a 31 de março de 2027 se adotam o regime regular de CBS e IBS no segundo semestre. A escolha precisa de conta feita antes do prazo. Veja o <a href="{IMOVEIS_URL}">guia do setor imobiliário</a>.',
        ),
        (
            "Como começo?",
            f"Pela triagem de 5 minutos no WhatsApp {WA_TXT}. Em seguida marcamos a reunião ou a conversa técnica, conforme o caso.",
        ),
    ]
    catalog = {
        "@type": "OfferCatalog",
        "name": "Serviços de consultoria empresarial",
        "itemListElement": [
            {
                "@type": "Offer",
                "itemOffered": {
                    "@type": "Service",
                    "@id": f"{url}#{p['id']}",
                    "name": p["nome"],
                    "description": p["desc"],
                    "serviceType": "Consultoria empresarial",
                    "areaServed": "BR",
                    "audience": {"@type": "BusinessAudience", "audienceType": p["who"]},
                    "provider": {"@id": f"{SITE}/#org"},
                },
            }
            for p in PACOTES
        ],
    }
    org = dict(ORG)
    org.update(
        {
            "@type": "Organization",
            "telephone": "+55-43-99156-0185",
            "email": "atendimento@soleoconsultoria.com.br",
            "address": {"@type": "PostalAddress", "streetAddress": "Rua Piauí, 211, Sala 41, 4º andar, Centro", "addressLocality": "Londrina", "addressRegion": "PR", "postalCode": "86010-420", "addressCountry": "BR"},
            "areaServed": "BR",
            "image": f"{SITE}/og-selo.jpg",
            "hasOfferCatalog": catalog,
            "founder": PERSON,
            "knowsLanguage": ["pt-BR", "en", "es"],
        }
    )
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            org,
            {
                "@type": "WebPage",
                "@id": url,
                "url": url,
                "name": title,
                "description": desc,
                "inLanguage": "pt-BR",
                "about": {"@id": f"{SITE}/#org"},
                "dateModified": HOJE,
            },
            crumbs_ld(("Início", f"{SITE}/"), ("Serviços", url)),
            faq_ld(faq),
        ],
    }
    pk = ""
    for p in PACOTES:
        itens = "".join(f"<li>{esc(i)}</li>" for i in p["itens"])
        pk += (
            f'<article id="{p["id"]}"{" class=\"hl\"" if p.get("hl") else ""}><p class="who">{esc(p["who"])}</p><h2>{esc(p["nome"])}</h2>'
            f'<p>{esc(p["desc"])}</p><ul>{itens}</ul><p class="note">{p["obs"]}</p>'
            f'<a class="btn" href="{wa(p["wa"])}" target="_blank" rel="noopener">{esc(p["btn"])}</a></article>'
        )
    prox = PROXIMAS[0] if PROXIMAS else None
    aviso = (
        f'<div class="cta"><h2>Próxima aula aberta: {parse(prox["inicio"]):%d/%m}, às {parse(prox["inicio"]):%H}h</h2>'
        f'<p>{esc(prox["titulo"])}. Online, gratuita e com gravação. {esc(prox["publico"])}</p>'
        f'<a class="btn" href="{SITE}/aulas/#{prox["id"]}">Ver a aula e se inscrever</a></div>'
        if prox
        else ""
    )
    body = (
        f'<main><nav class="crumbs"><a href="{SITE}/">Início</a> › Serviços</nav>'
        "<h1>Consultoria empresarial: serviços para empresas e escritórios contábeis</h1>"
        f'<p class="meta">Por <a href="{SITE}/sobre/">Marcos Soléo</a>, consultor empresarial · Atendimento 100% online · Atualizado em {dt.date.today():%d/%m/%Y}</p>'
        + cover("servicos-pacotes", "Serviços de consultoria empresarial")
        + '<p class="lead">A Soléo Consultoria Empresarial cuida do contrato, do imposto e da rotina da empresa no mesmo lugar, e você não precisa repetir o caso para cada profissional. E o calendário aperta em março de 2027: a CBS passa a ser cobrada no dia 1º (data em vigor até o julgamento do plenário do STF, ainda sem data), e as empresas do Simples decidem o regime do segundo semestre até o dia 31. Dá para começar pela primeira conversa, que não tem custo, e parar nela, ou seguir até o acompanhamento mensal. Em qualquer serviço trabalhamos junto com o seu contador. Se você não tiver um, indicamos um parceiro.</p>'
        f'<p><b>Não sabe por qual serviço começar?</b> <a href="{SITE}/diagnostico-empresarial/">Responda ao diagnóstico empresarial de 16 perguntas</a> e veja as três prioridades da sua empresa.</p>'
        f'<section class="pk" aria-label="Serviços">{pk}</section>'
        + f'<p><b>Quer combinar temas e formatos?</b> <a href="{SITE}/monte-seu-pacote/">Monte o seu pacote de estudos ou de consultoria</a> e receba uma proposta para o seu caso.</p>'
        + aviso
        + "<h2>Como funciona a contratação</h2><ol><li>Triagem de 5 minutos pelo WhatsApp, para entender o caso.</li>"
        "<li>Reunião ou conversa técnica, com um primeiro achado concreto sobre a empresa.</li>"
        "<li>Proposta por escrito com escopo, prazo e valor, apresentada em reunião.</li>"
        "<li>Execução e entrega com a recomendação e o prazo de cada decisão.</li></ol>"
        + faq_html(faq)
        + f'<div class="cta"><h2>Comece pela triagem de 5 minutos</h2><p>Conte o que a empresa precisa pelo WhatsApp {WA_TXT}. A triagem e a primeira reunião, de 30 minutos, são sem custo e sem compromisso.</p><a class="btn" href="{wa("Olá! Gostaria de agendar um atendimento para a minha empresa.")}" target="_blank" rel="noopener">Fale conosco no WhatsApp</a><p>Se preferir escrever antes, <a href="/pre-atendimento/">conte o caso no pré-atendimento</a>. Nenhuma pergunta é obrigatória.</p></div>'
        + '<section class="rel"><h2>Leia também</h2><div class="cards">'
        + card(
            IMOVEIS_SLUG,
            "preco",
            "Setor",
            "Reforma tributária no aluguel e na venda de imóveis",
            "7 min de leitura",
        )
        + card(
            "consultoria-reforma-tributaria-para-empresas",
            "consult",
            "Consultoria",
            "Consultoria em Reforma Tributária: quando contratar",
            "4 min de leitura",
        )
        + card(
            "contratos-longo-prazo-reforma-tributaria-clausulas",
            "contratos",
            "Contratos",
            "Contratos de longo prazo e Reforma Tributária: o que revisar",
            "4 min de leitura",
        )
        + "</div></section></main>"
    )
    write(
        "servicos/index.html",
        head(title, desc, url, f"{SITE}/img/capas/servicos-pacotes.jpg", "website", ld)
        + body
        + FOOTER,
    )


# --------------------------------------------------------------------------
# Guia: imóveis
# --------------------------------------------------------------------------
def page_imoveis():
    url = IMOVEIS_URL
    title = "Reforma tributária no aluguel e na venda de imóveis em 2027"
    h1 = "Reforma tributária no aluguel, na venda e na construção de imóveis: o que muda em 2027"
    desc = "CBS e IBS no aluguel e na venda de imóveis em 2027: redutores de 70% e 50%, regras para pessoa física, contratos antigos e o prazo do Simples em março."
    faq = [
        (
            "Quanto será o imposto sobre aluguel em 2027?",
            "Para quem é contribuinte, a locação tem redutor de 70% nas alíquotas. Com a CBS de referência de 10,5% fixada pelo Senado para 2027, a carga aproximada fica em torno de 3,15%, antes do redutor social de R$ 600 por mês por imóvel residencial. Contratos assinados antes de 16/1/2025 podem optar por 3,65%.",
        ),
        (
            "Quem aluga imóvel como pessoa física vai pagar CBS e IBS?",
            "Só se passar a ser contribuinte: quando, no ano anterior, teve receita de aluguel acima de R$ 240 mil e mais de 3 imóveis alugados, ou vendeu mais de 3 imóveis no ano. Abaixo disso, a pessoa física segue fora do IBS e da CBS.",
        ),
        (
            "Qual o redutor na venda de imóveis e na corretagem?",
            "Venda, incorporação, loteamento, construção, administração e intermediação de imóveis têm redutor de 50% nas alíquotas (art. 261 da LC 214/2025). Em 2027, isso dá cerca de 5,25%, antes dos redutores social e de ajuste.",
        ),
        (
            "Corretor de imóveis deve sair do Simples?",
            "Depende da conta. O corretor do Simples paga pelo Anexo III, com exemplos de 6% a 7,3% de alíquota efetiva, e o cliente PJ aproveita crédito menor. No regime regular, a carga aproximada é de 5,25% em 2027. A opção para o segundo semestre vai de 1 a 31/03/2027.",
        ),
        (
            "O que a construtora precisa fazer com o estoque?",
            "Documentar o custo de cada imóvel em estoque em 31/12/2026. Esse custo, corrigido pelo IPCA, ou o valor de referência, compõe o redutor de ajuste. Sem custo documentado, a empresa perde redutor.",
        ),
    ]
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Article",
                "@id": f"{url}#article",
                "headline": h1,
                "description": desc,
                "inLanguage": "pt-BR",
                "datePublished": "2026-12-21",
                "dateModified": HOJE,
                "mainEntityOfPage": url,
                "image": f"{SITE}/img/capas/{IMOVEIS_SLUG}.jpg",
                "author": PERSON,
                "publisher": {
                    "@type": "Organization",
                    "@id": f"{SITE}/#org",
                    "url": f"{SITE}/",
                    "name": "Soléo Consultoria Empresarial",
                    "logo": {"@type": "ImageObject", "url": f"{SITE}/brasao.png"},
                },
                "about": [
                    "Reforma tributária",
                    "Locação de imóveis",
                    "Construção civil",
                    "Corretagem de imóveis",
                ],
            },
            crumbs_ld(
                ("Início", f"{SITE}/"), ("Artigos", f"{SITE}/artigos/"), (title, url)
            ),
            faq_ld(faq),
        ],
    }
    prox = PROXIMAS[0] if PROXIMAS and "imovel" in PROXIMAS[0]["id"] else None
    cta_aula = (
        f'<div class="cta"><h2>Aula gratuita em {parse(prox["inicio"]):%d/%m}, às {parse(prox["inicio"]):%H}h: {esc(prox["titulo"])}</h2>'
        "<p>Online, com gravação. Na inscrição, envie a sua dúvida: os casos enviados são analisados na aula, sem identificar a empresa.</p>"
        f'<a class="btn" href="{SITE}/aulas/#{prox["id"]}">Ver a aula e se inscrever</a></div>'
        if prox
        else ""
    )
    body = (
        f'<main><nav class="crumbs"><a href="{SITE}/">Início</a> › <a href="{SITE}/artigos/">Artigos</a> › Setor imobiliário</nav><article>'
        f"<h1>{h1}</h1>"
        f'<p class="meta">Por <a href="{SITE}/sobre/">Marcos Soléo</a>, consultor empresarial · Publicado em 21/12/2026 · Atualizado em {dt.date.today():%d/%m/%Y} · 7 min de leitura</p>'
        + cover(
            IMOVEIS_SLUG,
            "Chave de casa sobre planta de imóvel com percentuais de redutor",
        )
        + '<p class="lead">Em 1º de março de 2027, a CBS substitui o PIS e a Cofins, com alíquota de referência de 10,5% fixada pelo Senado em 9 de dezembro de 2026. O setor imobiliário tem regras próprias: redutor de 50% na venda, construção, incorporação, administração e corretagem, e de 70% no aluguel. A partir dessa data, a carga aproximada fica em torno de 5,25% na venda e de 3,15% no aluguel, antes dos redutores social e de ajuste. Várias decisões têm prazo até 31 de março.</p>'
        '<div class="aviso-data" role="note" style="border-left:4px solid #c89f54;background:#fbf7ec;padding:16px 20px;margin:0 0 26px;border-radius:6px"><p style="margin:0"><b>Atualização de 22/12/2026.</b> A cobrança da CBS, as novas alíquotas do IBS e o Imposto Seletivo passaram de 1º de janeiro para <b>1º de março de 2027</b>, por acordo homologado no STF em 21/12/2026 (ADIs 8.053 e 8.071). O adiamento está em vigor até o julgamento do plenário do STF, ainda sem data marcada. Até o fim de fevereiro continuam o PIS e a Cofins. A NF-e de venda de imóveis (1º/3) e a opção do Simples (1º a 31/3) não mudaram. <a href="https://www.soleoconsultoria.com.br/boletim/2026-12-22-cbs-ibs-adiados-1-marco-2027/">Veja o que muda em janeiro e fevereiro</a>.</p></div>'
        "<h2>As alíquotas do setor imobiliário em 2027</h2>"
        "<p>A partir de 1º de março de 2027, a CBS é cobrada pela alíquota de referência menos 0,1 ponto percentual (10,4%), e o IBS fica em 0,1% como teste. Sobre essa soma (10,5%), o setor imobiliário aplica os redutores do art. 261 da LC 214/2025.</p>"
        "<table><thead><tr><th>Operação</th><th>Redutor</th><th>Carga aproximada em 2027*</th></tr></thead><tbody>"
        "<tr><td>Venda, incorporação, loteamento e construção</td><td>50%</td><td>≈ 5,25%</td></tr>"
        "<tr><td>Administração e intermediação (corretagem)</td><td>50%</td><td>≈ 5,25%</td></tr>"
        "<tr><td>Locação, cessão onerosa e arrendamento</td><td>70%</td><td>≈ 3,15%</td></tr>"
        "<tr><td>Hoje: PIS e Cofins no lucro presumido</td><td>—</td><td>3,65%</td></tr></tbody></table>"
        '<p class="note">*Cálculo da Soléo Consultoria Empresarial para o regime regular: (10,4% + 0,1%) × 50% e × 30%. Não considera o redutor social, o redutor de ajuste nem créditos. Exemplo ilustrativo; o resultado da empresa depende dos números dela.</p>'
        "<h2>Aluguel: o que muda para pessoa física e pessoa jurídica</h2>"
        "<p><b>Pessoa jurídica.</b> A locação tem redutor de 70% e o fato gerador ocorre no pagamento do aluguel. No aluguel residencial há ainda o redutor social de R$ 600 por mês por imóvel (art. 260), que reduz a base de cálculo. A NFS-e de locação passa a ser obrigatória em 1º/3/2027 (Ato Conjunto RFB/CGIBS 27/2026, que adiou a data anterior, de 1º/1/2027).</p>"
        "<p><b>Contratos antigos.</b> Contratos de locação firmados antes de 16/1/2025 podem optar pelo regime de transição de 3,65% sobre a receita (art. 487), sem redutor social e sem crédito. No residencial, a opção vale até o fim do contrato ou até 31/12/2028. Vale comparar as duas contas antes de escolher.</p>"
        "<p><b>Pessoa física.</b> O locador pessoa física só passa a ser contribuinte de IBS e CBS se, no ano anterior, teve receita de aluguel acima de R$ 240 mil <b>e</b> mais de 3 imóveis alugados (art. 251, §1º, I). Também passa a ser contribuinte quem vende mais de 3 imóveis no ano (art. 251, §1º, II). Para quem fica perto desses limites, a comparação com uma holding patrimonial precisa ser refeita com as regras novas.</p>"
        + ad("2386684593")
        + "<h2>Venda, construção e incorporação</h2>"
        "<p>Além do redutor de 50%, duas regras reduzem a base de cálculo na venda:</p><ul>"
        "<li><b>Redutor social:</b> R$ 100 mil por imóvel residencial novo e R$ 30 mil por lote residencial (art. 259).</li>"
        "<li><b>Redutor de ajuste:</b> calculado por imóvel, reduz a base na venda. O estoque existente em 31/12/2026 entra pelo custo corrigido pelo IPCA ou pelo valor de referência (arts. 257 e 258).</li></ul>"
        "<p>Se você não documentou o custo de cada imóvel em estoque, perde redutor. Faça esse levantamento agora, com o contador, enquanto os documentos ainda estão à mão. A NF-e de alienação de imóveis (modelo 77) passa a ser exigida a partir de 1/3/2027.</p>"
        "<h2>Imobiliárias e corretores no Simples: a decisão de março</h2>"
        "<p>A maior parte das imobiliárias e corretoras está no Simples Nacional. Entre 1 e 31 de março de 2027, a empresa do Simples escolhe se apura a CBS e o IBS pelo regime regular no segundo semestre. Dois números entram na conta:</p><ul>"
        "<li>Corretagem no Simples (Anexo III) tem exemplos de alíquota efetiva de 6% a 7,3%, contra cerca de 5,25% no regime regular em 2027.</li>"
        "<li>O cliente pessoa jurídica que compra de quem está no Simples aproveita um crédito menor. Para quem vende a incorporadoras e construtoras, isso pesa no preço.</li></ul>"
        "<p>Corretor pessoa física ou pessoa jurídica, a forma de receber a comissão e o split payment (piloto facultativo entre empresas em 2027) entram na mesma análise. Corretagem não pode ser MEI.</p>"
        + cta_aula
        + "<h2>Checklist até 31 de março de 2027</h2><ol>"
        "<li>Separar a receita por tipo: venda, locação, administração, corretagem e obra.</li>"
        "<li>Listar os contratos de locação e marcar os assinados antes de 16/1/2025.</li>"
        "<li>Documentar o custo de cada imóvel em estoque em 31/12/2026.</li>"
        "<li>Conferir a emissão da NFS-e de locação e preparar a NF-e modelo 77 para março.</li>"
        "<li>Simular Simples e regime regular com o contador e decidir entre 1 e 31/03.</li>"
        "<li>Revisar a cláusula tributária e de reajuste dos contratos longos.</li></ol>"
        + ad("6022356477")
        + faq_html(faq)
        + f'<div class="cta"><h2>Quer fazer essa conta para a sua empresa?</h2><p>O <a href="{SITE}/servicos/#imoveis" style="color:#f4ead6">Projeto Reforma Tributária nos Imóveis</a> faz o levantamento, a simulação e a recomendação de cada decisão, junto com o seu contador. Comece por uma conversa técnica de 30 minutos.</p><a class="btn" href="{wa("Olá! Li o guia de imóveis e quero conversar sobre o meu caso.")}" target="_blank" rel="noopener">Fale conosco no WhatsApp</a></div>'
        + '<section class="rel"><h2>Leia também</h2><div class="cards">'
        + card(
            "reforma-tributaria-simples-nacional-o-que-muda",
            "rt",
            "Reforma Tributária",
            "Reforma Tributária no Simples Nacional: o que muda",
            "4 min de leitura",
        )
        + card(
            "aliquota-cbs-ibs-2026-2027",
            "rt",
            "Reforma Tributária",
            "Alíquota da CBS e do IBS em 2026 e 2027",
            "4 min de leitura",
        )
        + card(
            "contratos-longo-prazo-reforma-tributaria-clausulas",
            "contratos",
            "Contratos",
            "Contratos de longo prazo e Reforma Tributária: o que revisar",
            "4 min de leitura",
        )
        + "</div></section>"
        '<section class="src"><h2>Fontes</h2><ul>'
        '<li><a href="https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm" target="_blank" rel="noopener">Lei Complementar 214/2025, arts. 251 a 261 e 487 (Planalto)</a></li>'
        '<li><a href="https://fenacon.org.br/noticias/senado-aprova-aliquota-de-105-da-cbs-para-2027/" target="_blank" rel="noopener">Senado aprova alíquota de 10,5% da CBS para 2027 (Fenacon, 9/12/2026)</a></li>'
        '<li><a href="https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/setembro/simples-nacional-2027-entenda-os-novos-prazos-e-faca-sua-escolha-com-consciencia-e-tranquilidade" target="_blank" rel="noopener">Simples Nacional 2027: novos prazos (Receita Federal)</a></li>'
        '<li><a href="https://www.migalhas.com.br/depeso/434545/reforma-tributaria-35-contribuinte-do-setor-imobiliario" target="_blank" rel="noopener">Contribuinte do setor imobiliário na reforma tributária (Migalhas)</a></li>'
        "</ul>"
        f'<p class="note">Conteúdo informativo, com base na legislação e nas informações oficiais disponíveis em {dt.date.today():%d/%m/%Y}. Não substitui a análise do caso concreto com o contador e o advogado da empresa. Regras, alíquotas e prazos podem ser alterados por novos atos. <a href="{SITE}/sobre/#politica-editorial">Política editorial</a>.</p></section>'
        "</article></main>"
    )
    write(
        f"artigos/{IMOVEIS_SLUG}/index.html",
        head(
            title,
            desc,
            url,
            f"{SITE}/img/capas/{IMOVEIS_SLUG}.jpg",
            "article",
            ld,
            ads=True,
        )
        + body
        + FOOTER,
    )


# --------------------------------------------------------------------------
# Patches nas páginas existentes
# --------------------------------------------------------------------------
def patch_home():
    p = ROOT / "index.html"
    h = p.read_text(encoding="utf-8")
    if "data-r5" in h:
        h = re.sub(r'<div class="r5bar" data-r5>.*?</div>\s*', "", h, flags=re.S)
        h = re.sub(r'<style id="r5-home">.*?</style>', "", h, flags=re.S)
        h = h.replace(
            '<a class="lk" href="/servicos/" data-r5>Serviços</a>\n          ', ""
        )
        h = h.replace('<a class="lk" href="/aulas/" data-r5>Aulas</a>\n          ', "")
        h = re.sub(
            r' <a class="more" href="/(servicos|aulas)/[^"]*" data-r5>[^<]*</a>', "", h
        )
    # menu: Serviços substitui a âncora Soluções e Indique sai do topo (segue no rodapé e na seção),
    # para o menu não crescer
    h = h.replace('          <a class="lk" href="#solucoes">Soluções</a>\n', "", 1)
    h = h.replace('          <a class="lk" href="#indique">Indique</a>\n', "", 1)
    h = h.replace(
        '<a class="lk" href="#atendimento">Atendimento</a>\n',
        '<a class="lk" href="#atendimento">Atendimento</a>\n          <a class="lk" href="/servicos/" data-r5>Serviços</a>\n          <a class="lk" href="/aulas/" data-r5>Aulas</a>\n',
        1,
    )
    css = (
        '<style id="r5-home">'
        ".fmt .more{display:inline-block;margin-top:8px;padding:10px 0;font-weight:700;color:var(--gold-deep,#86662c)}</style>"
    )
    h = h.replace("</head>", css + "</head>", 1)
    # links nos formatos de Soluções
    h = re.sub(
        r"(<h3>Aulas e treinamentos</h3>\s*<p>.*?</p>)",
        lambda m: m.group(1)
        + ' <a class="more" href="/aulas/" data-r5>Ver agenda de aulas →</a>',
        h,
        count=1,
        flags=re.S,
    )
    h = re.sub(
        r"(<h3>Consultas personalizadas</h3>\s*<p>.*?</p>)",
        lambda m: m.group(1)
        + ' <a class="more" href="/servicos/" data-r5>Ver serviços →</a>',
        h,
        count=1,
        flags=re.S,
    )
    p.write_text(h, encoding="utf-8")
    print("home ok")


def patch_internal_nav():
    """Acrescenta Serviços e Aulas no menu das páginas internas em PT-BR."""
    alvo = f'<nav><a href="{SITE}/">Início</a><a href="{SITE}/artigos/">Artigos</a>'
    novo = f'<nav><a href="{SITE}/">Início</a><a href="{SITE}/servicos/">Serviços</a><a href="{SITE}/aulas/">Aulas</a><a href="{SITE}/artigos/">Artigos</a>'
    n = 0
    for f in ROOT.rglob("index.html"):
        rel = f.relative_to(ROOT).as_posix()
        if rel.startswith(("en/", "es/", "pt-pt/", "_")) or rel == "index.html":
            continue
        t = f.read_text(encoding="utf-8")
        if alvo in t:
            f.write_text(t.replace(alvo, novo), encoding="utf-8")
            n += 1
    print("menus internos:", n)


def patch_artigos_index():
    p = ROOT / "artigos/index.html"
    h = p.read_text(encoding="utf-8")
    if IMOVEIS_SLUG in h:
        return
    c = (
        f'<a class="card ci" href="{IMOVEIS_URL}"><img src="/img/capas/{IMOVEIS_SLUG}-640.webp" srcset="/img/capas/{IMOVEIS_SLUG}-640.webp 640w, '
        f'/img/capas/{IMOVEIS_SLUG}.webp 1200w" sizes="(max-width:700px) 100vw, 380px" width="1200" height="630" alt="" loading="lazy" decoding="async">'
        '<span class="ct"><span class="chip preco">Setor</span><h2>Reforma tributária no aluguel, na venda e na construção de imóveis</h2>'
        '<span class="desc">CBS de 10,5% em 2027, redutor de 50% e de 70%, aluguel por pessoa física, contratos antigos, estoque e a decisão do Simples até 31/03.</span>'
        '<span class="rtime">7 min de leitura →</span></span></a>'
    )
    h = h.replace(
        '<div class="cards" style="margin-top:26px">',
        '<div class="cards" style="margin-top:26px">' + c,
        1,
    )
    p.write_text(h, encoding="utf-8")
    print("índice de artigos ok")


def patch_sitemap():
    p = ROOT / "sitemap.xml"
    s = p.read_text(encoding="utf-8")
    novos = [
        (f"{SITE}/servicos/", "0.9", f"{SITE}/img/capas/servicos-pacotes.jpg"),
        (f"{SITE}/aulas/", "0.9", f"{SITE}/img/capas/aulas.jpg"),
        (IMOVEIS_URL, "0.8", f"{SITE}/img/capas/{IMOVEIS_SLUG}.jpg"),
        (f"{SITE}/monte-seu-pacote/", "0.8", f"{SITE}/img/capas/servicos-pacotes.jpg"),
    ]
    for loc, pr, img in novos:
        if f"<loc>{loc}</loc>" in s:
            s = re.sub(
                rf"(<loc>{re.escape(loc)}</loc>\s*<lastmod>)[^<]*",
                lambda m: m.group(1) + HOJE,
                s,
            )
            continue
        img_ns = "image:image" in s
        bloco = f"<url><loc>{loc}</loc><lastmod>{HOJE}</lastmod><changefreq>weekly</changefreq><priority>{pr}</priority>"
        if img_ns:
            bloco += f"<image:image><image:loc>{img}</image:loc></image:image>"
        bloco += "</url>\n"
        # depois da home em PT-BR
        s = s.replace(f"<loc>{SITE}/artigos/</loc>", "§§", 1)
        i = s.index("§§")
        j = s.rfind("<url>", 0, i)
        s = s[:j] + bloco + s[j:]
        s = s.replace("§§", f"<loc>{SITE}/artigos/</loc>", 1)
    p.write_text(s, encoding="utf-8")
    print("sitemap ok")


def patch_llms():
    p = ROOT / "llms.txt"
    t = p.read_text(encoding="utf-8")
    if "/servicos/" not in t:
        t = t.replace(
            "- [English]",
            f"- [Serviços]({SITE}/servicos/): pacotes de consultoria: primeira conversa sem custo, Projeto Reforma Tributária nos Imóveis (imobiliárias, corretoras, construtoras), projeto Contratos e Riscos (revisão de contratos e de responsabilidade civil), projeto Equipe e Sócios (passivo trabalhista, NR-1, contrato social e acordo de sócios), retaguarda técnica para escritórios contábeis, aulas fechadas, pareceres e contratos.\n"
            f"- [Aulas]({SITE}/aulas/): agenda de aulas online e gratuitas sobre a Reforma Tributária. Próxima: 13/01/2027, 14h, Impactos da Reforma Tributária nos Imóveis: as decisões até 31 de março.\n"
            "- [English]",
            1,
        )
    if "/monte-seu-pacote/" not in t:
        t = t.replace(
            "- [English]",
            f"- [Monte seu pacote]({SITE}/monte-seu-pacote/): o visitante escolhe temas da reforma (split payment, IBS e CBS, planejamento tributário, Simples 2027, imóveis, nota fiscal, preço e contratos, crédito, setor), o formato (material, aula, trilha, parecer, acompanhamento), o perfil e o prazo, e envia o pedido pelo WhatsApp.\n- [English]",
            1,
        )
    if IMOVEIS_SLUG not in t:
        t = t.rstrip("\n") + (
            f"\n- [Reforma tributária no aluguel e na venda de imóveis em 2027]({IMOVEIS_URL}): CBS de 10,5% em 2027, redutor de 50% (venda, construção, corretagem) e de 70% (aluguel), "
            "locador pessoa física, contratos anteriores a 16/1/2025, estoque e redutor de ajuste, decisão do Simples de 1 a 31/03/2027.\n"
        )
    p.write_text(t, encoding="utf-8")
    print("llms ok")


# --------------------------------------------------------------------------
# Monte seu pacote (estudos, materiais e consultoria sob medida)
# --------------------------------------------------------------------------
# Temas do construtor, na ordem da procura no Google (base _dados/temas.csv).
MODULOS = [
    ("split", "Split payment e capital de giro", "60 mil buscas/mês", "Como o imposto sai direto no pagamento e o efeito no caixa."),
    ("ibscbs", "IBS, CBS e as alíquotas de 2027", "36 mil buscas/mês", "O que são, o que substituem, CBS de 10,5% e o IBS de teste."),
    ("cursos", "Visão geral da reforma para a equipe", "8,6 mil buscas/mês", "O calendário de 2026 a 2033 e o que muda em cada área da empresa."),
    ("planej", "Planejamento tributário para 2027", "3,6 mil buscas/mês", "Regime, estrutura e decisões que mudam a carga com IBS e CBS."),
    ("simples", "Simples Nacional: a opção de 1 a 31/03/2027", "Prazo em março", "Simples ou regime regular de IBS e CBS no segundo semestre."),
    ("imoveis", "Imóveis: aluguel, venda e construção", "2,4 mil buscas/mês", "Redutores de 50% e 70%, contratos antigos, estoque e locador PF."),
    ("nf", "Nota fiscal: CST e cClassTrib", "1,6 mil buscas/mês", "Campos novos, códigos e cadastro de produtos e serviços."),
    ("preco", "Preço, margem e contratos", "Decisão comercial", "Preço com tributo por fora, reajuste e cláusula de reequilíbrio."),
    ("credito", "Crédito de CBS e IBS", "Decisão de compras", "O que gera crédito, fornecedores do Simples e saldo credor."),
    ("setor", "Regras do meu setor", "Sob medida", "Serviços, comércio, indústria, transporte, saúde, agro ou combustíveis."),
]
FORMATOS = [
    ("material", "Material de estudo escrito", "Guia escrito com os temas que você escolheu, exemplos e checklist."),
    ("aula", "Aula ao vivo para a equipe", "Online, com gravação e perguntas, no tema e na linguagem do setor."),
    ("trilha", "Trilha de aulas", "Uma aula por tema, em semanas seguidas, com material de apoio."),
    ("parecer", "Parecer sobre o caso", "A resposta por escrito para uma decisão, com a conta e o prazo."),
    ("acomp", "Acompanhamento mensal", "Canal direto, notas técnicas e reunião mensal. Para empresas e escritórios contábeis."),
]


def page_pacote():
    url = f"{SITE}/monte-seu-pacote/"
    title = "Monte seu pacote de estudos sobre a Reforma Tributária"
    desc = "Escolha os temas da reforma tributária, o formato (material, aula, trilha, parecer ou acompanhamento) e o setor. Receba a proposta pelo WhatsApp."
    faq = [
        ("Quanto custa um pacote?", "O valor depende dos temas, do formato e do tamanho da equipe. Ele vem na proposta, depois que você envia o pacote e conversamos sobre o caso."),
        ("Posso escolher só um tema?", "Sim. O pacote pode ter um tema só, num formato só, ou vários temas combinados."),
        ("Os temas servem para qualquer setor?", "Sim. Escolha o seu setor no formulário: os exemplos, os números e as regras específicas vêm dele."),
        ("Escritório contábil pode montar um pacote para os clientes?", "Pode. Escolha o perfil escritório contábil: a aula ou o material pode ser apresentado à sua carteira, e o acompanhamento mensal serve de retaguarda técnica."),
    ]
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            ORG,
            {"@type": "WebPage", "@id": url, "url": url, "name": title, "description": desc, "inLanguage": "pt-BR", "dateModified": HOJE,
             "about": [m[1] for m in MODULOS]},
            crumbs_ld(("Início", f"{SITE}/"), ("Serviços", f"{SITE}/servicos/"), ("Monte seu pacote", url)),
            faq_ld(faq),
        ],
    }
    mods = "".join(
        f'<label class="op"><input type="checkbox" name="tema" value="{esc(t)}" id="t-{k}"><span><b>{esc(t)}</b><small class="bd">{esc(b)}</small><small>{esc(d)}</small></span></label>'
        for k, t, b, d in MODULOS
    )
    fmts = "".join(
        f'<label class="op"><input type="checkbox" name="formato" value="{esc(t)}" id="f-{k}"><span><b>{esc(t)}</b><small>{esc(d)}</small></span></label>'
        for k, t, d in FORMATOS
    )
    css = """<style id="pacote-css">
.pb fieldset{border:1px solid var(--line);border-radius:6px;background:#fff;margin:0 0 18px;padding:16px 18px}
.pb legend{font-family:"Playfair Display",Georgia,serif;font-size:21px;color:var(--navy);padding:0 6px}
.pb .ops{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:10px}
.op{display:flex;gap:10px;align-items:flex-start;border:1px solid var(--line);border-radius:6px;padding:12px;cursor:pointer;min-height:44px}
.op:has(input:checked){border-color:#132a55;background:#fbf7ec}
.op input{width:20px;height:20px;margin-top:3px;flex:none;accent-color:#132a55}
.op b{display:block;color:var(--navy);line-height:1.35}.op small{display:block;font-size:14px;color:var(--muted);line-height:1.45}
.op small.bd{color:#132a55;font-weight:700;font-size:13px}
.pb select{font:inherit;font-size:16px;padding:10px;border:1px solid var(--line);border-radius:6px;background:#fff;min-height:44px;width:100%;max-width:360px}
.pb .row{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));gap:12px}
.pb .row label{font-weight:600;font-size:15px;display:grid;gap:6px}
.pb textarea{font:inherit;font-size:16px;width:100%;min-height:90px;padding:10px;border:1px solid var(--line);border-radius:6px}
.resumo{background:var(--navy);color:#fff;border-radius:6px;padding:20px 22px;margin:18px 0}
.resumo h2{color:#fff;margin-top:0}.resumo pre{white-space:pre-wrap;font:15px/1.6 Inter,system-ui,sans-serif;color:#e5e7eb;margin:0 0 14px}
.resumo .btn2{display:inline-block;margin:6px 0 0 10px;color:#f4ead6;background:none;border:1px solid #f4ead6;border-radius:4px;padding:11px 16px;font:inherit;font-weight:600;cursor:pointer}
</style>"""
    body = (
        f'<main><nav class="crumbs"><a href="{SITE}/">Início</a> › <a href="{SITE}/servicos/">Serviços</a> › Monte seu pacote</nav>'
        "<h1>Monte o seu pacote de estudos sobre a Reforma Tributária</h1>"
        f'<p class="meta">Com <a href="{SITE}/sobre/">Marcos Soléo</a>, consultor empresarial · 100% online</p>'
        '<p class="lead">Marque o que você quer entender, em que formato e qual é o seu setor. O resumo vai pronto para o WhatsApp e nós respondemos com uma proposta. Os temas estão na ordem do que mais se procura no Google sobre a reforma.</p>'
        '<form class="pb" id="pacote" novalidate>'
        f'<fieldset><legend>1. Temas</legend><div class="ops">{mods}</div></fieldset>'
        f'<fieldset><legend>2. Formato</legend><div class="ops">{fmts}</div></fieldset>'
        '<fieldset><legend>3. Sobre você</legend><div class="row">'
        '<label for="perfil">Perfil<select id="perfil"><option value="Empresa">Empresa</option><option value="Escritório contábil">Escritório contábil</option><option value="Pessoa física com imóveis">Pessoa física com imóveis</option><option value="Outro">Outro</option></select></label>'
        '<label for="setor">Setor<select id="setor"><option>Imobiliário e corretagem</option><option>Construção e incorporação</option><option>Serviços</option><option>Comércio</option><option>Indústria</option><option>Transporte</option><option>Saúde</option><option>Agronegócio</option><option>Combustíveis</option><option>Contabilidade</option><option>Outro</option></select></label>'
        '<label for="equipe">Pessoas que vão estudar<select id="equipe"><option>Só eu</option><option>2 a 5</option><option>6 a 20</option><option>Mais de 20</option></select></label>'
        '<label for="prazo">Prazo<select id="prazo"><option>Antes de 31/03/2027</option><option>Neste semestre</option><option>Sem pressa</option></select></label>'
        '</div><label for="obs" style="display:grid;gap:6px;margin-top:12px;font-weight:600;font-size:15px">Conte o seu caso em uma frase (opcional)<textarea id="obs" maxlength="400"></textarea></label></fieldset>'
        '<div class="resumo" aria-live="polite"><h2>Seu pacote</h2><pre id="txt">Escolha ao menos um tema e um formato.</pre>'
        f'<a class="btn" id="enviar" href="{wa("Olá! Quero montar um pacote de estudos sobre a Reforma Tributária.")}" target="_blank" rel="noopener">Enviar meu pacote pelo WhatsApp</a>'
        '<button type="button" class="btn2" id="copiar">Copiar resumo</button></div>'
        "</form>"
        f'<p class="note">Prefere e-mail? Copie o resumo e envie para <a href="mailto:atendimento@soleoconsultoria.com.br">atendimento@soleoconsultoria.com.br</a>. Nada é gravado nesta página: o resumo só sai quando você envia.</p>'
        "<h2>Como funciona</h2><ol><li>Você monta o pacote e envia pelo WhatsApp.</li><li>Conversamos 30 minutos sobre a empresa e a equipe.</li>"
        "<li>Você recebe a proposta por escrito, com conteúdo, datas e valor.</li><li>O material ou a aula é feito com exemplos do seu setor.</li></ol>"
        + faq_html(faq)
        + f'<p>Prefere começar por uma aula aberta? Veja a <a href="{SITE}/aulas/">agenda de aulas gratuitas</a> ou os <a href="{SITE}/servicos/">serviços</a>.</p></main>'
    )
    js = (
        "<script>(function(){var f=document.getElementById('pacote');if(!f)return;var t=document.getElementById('txt'),a=document.getElementById('enviar'),c=document.getElementById('copiar');"
        f"var N='{WA_NUM}';"
        "function g(n){return [].slice.call(f.querySelectorAll('input[name='+n+']:checked')).map(function(i){return i.value})}"
        "function v(id){var e=document.getElementById(id);return e?e.value.trim():''}"
        "function r(){var te=g('tema'),fo=g('formato');var s='Olá! Montei um pacote no site:\\n\\nTemas: '+(te.length?te.join('; '):'(escolher)')+'\\nFormato: '+(fo.length?fo.join('; '):'(escolher)')+'\\nPerfil: '+v('perfil')+' · Setor: '+v('setor')+'\\nPessoas: '+v('equipe')+' · Prazo: '+v('prazo');"
        "if(v('obs'))s+='\\nCaso: '+v('obs');t.textContent=(te.length&&fo.length)?s:'Escolha ao menos um tema e um formato.\\n\\n'+s;a.href='https://wa.me/'+N+'?text='+encodeURIComponent(s);}"
        "f.addEventListener('change',r);f.addEventListener('input',r);f.addEventListener('submit',function(e){e.preventDefault()});"
        "a.addEventListener('click',function(){try{gtag('event','pacote_enviado',{temas:g('tema').length,formatos:g('formato').join('|').slice(0,90),setor:v('setor')})}catch(e){}});"
        "c.addEventListener('click',function(){try{navigator.clipboard.writeText(t.textContent).then(function(){c.textContent='Resumo copiado'})}catch(e){}});r();})();</script>"
    )
    html = head(title, desc, url, f"{SITE}/img/capas/servicos-pacotes.jpg", "website", ld).replace("</head>", css + "</head>", 1) + body + js + FOOTER
    write("monte-seu-pacote/index.html", html)


if __name__ == "__main__":
    page_aulas()
    page_servicos()
    page_imoveis()
    page_pacote()
    patch_home()
    patch_internal_nav()
    patch_artigos_index()
    patch_sitemap()
    patch_llms()
