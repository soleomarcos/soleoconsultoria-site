#!/usr/bin/env python3
"""Artigo "10 cursos gratuitos para empresários".
Uso: python3 cursos_gratuitos.py <repo>   (depois de round5 a round8 e antes do round9; idempotente)
Para trocar um curso, edite CURSOS e rode de novo. Conferir as páginas oficiais a cada revisão.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import round5 as r5  # noqa: E402
import round6 as r6  # noqa: E402
import round8 as r8  # noqa: E402

ROOT, SITE, esc, wa = r5.ROOT, r5.SITE, r5.esc, r5.wa
SLUG = "cursos-gratuitos-reforma-tributaria-gestao"
URL = f"{SITE}/artigos/{SLUG}/"
PUBLICADO, REVISADO = "2026-12-22", "2026-12-23"
REV_BR = "23/12/2026"
TITLE = "Curso gratuito de reforma tributária e gestão: 10 opções"
H1 = "10 cursos gratuitos para empresários: reforma tributária, caixa e gestão"
DESC = "Curso gratuito de reforma tributária, preço, caixa, crédito, compliance e sucessão: 10 opções online do Sebrae, Enap, Receita Federal e Fundação Bradesco."
LOJA = "https://loja.sebrae.com.br/"

# nome, instituição, horas, url, o que ensina, para quem, bom saber, decisão
CURSOS = [
    ("Up Digital Tributação", "Sebrae", 12, "https://cadastro.sebraeingresse.com.br/uptributacao",
     "Três encontros ao vivo e duas mentorias individuais, ao longo de cerca de 15 dias. Trata do novo modelo de IBS e CBS, dos documentos fiscais e dos efeitos em preço, caixa e planejamento.",
     "Donos de pequenos negócios que querem tirar dúvidas da própria empresa.",
     "Funciona por turmas, com vagas limitadas. Confirme a data da próxima na página de inscrição.",
     "Quais dúvidas da minha empresa precisam de resposta primeiro?"),
    ("Reforma Tributária", "Sebrae", 3, LOJA + "reforma-tributaria-1-372000123006",
     "O que são CBS, IBS e Imposto Seletivo, quais tributos saem, o que muda na nota fiscal e como preparar finanças e preços.",
     "MEI, microempresas e empresas de pequeno porte que precisam de uma visão rápida.",
     "É online e não depende de turma. Serve de preparo para o Up Digital.",
     "O que a reforma muda no meu tipo de empresa?"),
    ("Reforma Tributária do Consumo", "Enap, Escola Virtual de Governo", 20, "https://www.escolavirtual.gov.br/curso/1425",
     "Seis módulos: introdução, visão geral, mudança nos tributos, gestão do IBS, transição e o projeto IBS Ceará.",
     "Foi feito para agentes públicos e é aberto a qualquer cidadão. Útil para o financeiro e para quem quer entender a lógica do sistema.",
     "Emite certificado de 20 horas. O prazo para concluir é de 30 dias a partir do início.",
     "Como o novo sistema funciona até 2033?"),
    ("Curso Reforma Tributária do Consumo", "Receita Federal e Conselho Federal de Contabilidade", 58,
     "https://www.youtube.com/watch?v=94Y7E74L96g&list=PLw2ZKoI7RG_csmR4mhKQ840wwG_QEL4gn",
     "São 18 módulos técnicos, transmitidos de maio a setembro de 2026 e gravados. Cobrem obrigações acessórias, apuração assistida, Simples Nacional (módulo 8), bens imóveis (13), agronegócio (14) e combustíveis (16).",
     "Contadores, equipe fiscal e empresários que querem ver só o módulo do seu setor.",
     "As aulas estão no YouTube do CFC. O certificado foi oferecido a quem se inscreveu no curso.",
     "Quais regras específicas valem para o meu setor?"),
    ("Como definir preço de venda", "Sebrae", 6, LOJA + "como-definir-o-preco-de-venda-1-371440103446",
     "Diferença entre custo e despesa, margem de contribuição, ponto de equilíbrio e posicionamento de preço.",
     "Quem define preço por comparação com o concorrente ou sem cálculo.",
     "Faça com a planilha de custos da empresa aberta. A troca de tributos em 2027 muda essa conta.",
     "Qual margem sobra em cada produto ou serviço?"),
    ("Como controlar o fluxo de caixa", "Sebrae", 10, LOJA + "como-controlar-o-fluxo-de-caixa-1-2151",
     "Organização de entradas e saídas, ferramentas de controle e projeção de cenários.",
     "Empresas que vendem a prazo ou que não projetam os próximos meses.",
     "É a base para medir o efeito do split payment, que separa o tributo no momento do pagamento.",
     "Quanto caixa a empresa precisa para os próximos 90 dias?"),
    ("Análise de Balanços", "Fundação Bradesco, Escola Virtual", 10, "https://www.ev.org.br/cursos/Analise-de-Balan%C3%A7os",
     "Capital de giro, EBITDA, indicadores de desempenho, ciclo financeiro e demonstração do fluxo de caixa.",
     "Sócios que recebem o balanço do contador e querem usá-lo para decidir.",
     "Nível avançado. Emite certificado digital com nota mínima de 70% e dá 60 dias para concluir.",
     "O lucro do balanço está virando dinheiro?"),
    ("Planejamento financeiro para acesso ao crédito", "Sebrae", 10, LOJA + "planejamento-financeiro-para-acesso-ao-credito-1-372000113579",
     "Diagnóstico da situação econômica, leitura de indicadores e avaliação da viabilidade do crédito, com casos reais.",
     "Quem pensa em financiar equipamento, estoque ou capital de giro.",
     "Faça antes de pedir proposta ao banco.",
     "Preciso mesmo do empréstimo, e de quanto?"),
    ("Compliance sob medida", "Sebrae", 18, LOJA + "compliance-sob-medida-1-372000075892",
     "Mapeamento de riscos, controles internos, registros contábeis, prevenção de fraudes e tratamento de desvios.",
     "Micro e pequenas empresas que fornecem para grandes empresas.",
     "Ajuda a responder aos questionários de integridade enviados por clientes maiores.",
     "Minha empresa passa na avaliação de um cliente grande?"),
    ("Sucessão empresarial", "Sebrae", 3, LOJA + "sucess-o-empresarial-1-372000019260",
     "Contexto das empresas familiares, alternativas de sucessão, governança e administração estratégica.",
     "Empresas familiares, inclusive as que concentram imóveis e participações.",
     "Vale fazer em família, antes de discutir holding ou acordo de sócios.",
     "Quem assume a empresa, e com quais regras?"),
]
TOTAL = sum(c[2] for c in CURSOS)

FAQ = [
    ("Qual é o melhor curso gratuito de reforma tributária para pequenas empresas?",
     "Para começar, o curso Reforma Tributária, do Sebrae, dá a visão geral em 3 horas. Para tratar da própria empresa, o Up Digital Tributação, também do Sebrae, inclui duas mentorias individuais."),
    ("Quais desses cursos dão certificado?",
     "A Enap emite certificado de 20 horas, e a Fundação Bradesco emite certificado digital com nota mínima de 70%. As páginas dos cursos do Sebrae que consultamos não informam a emissão. No curso da Receita Federal com o CFC, o certificado foi oferecido a quem se inscreveu."),
    ("Existe curso gratuito sobre a reforma para o setor imobiliário?",
     f'Sim. O módulo 13 do curso da Receita Federal com o CFC trata de bens imóveis. A Soléo Consultoria Empresarial também dá uma <a href="{SITE}/aulas/">aula gratuita sobre o tema em 13/01/2027</a>, às 14h.'),
    ("Os cursos já consideram o início da CBS em março de 2027?",
     f'Aulas gravadas antes de 21/12/2026 podem citar 1º de janeiro. A cobrança passou para 1º de março de 2027, por acordo homologado no STF que ainda depende do plenário. Veja a <a href="{SITE}/boletim/2026-12-22-cbs-ibs-adiados-1-marco-2027/">edição do boletim sobre o adiamento</a>.'),
]

CSS = """<style id="cursos">.cur{list-style:none;padding:0;margin:18px 0;display:grid;gap:18px}
.cur>li{background:#fff;border:1px solid var(--line);border-left:4px solid var(--gold);border-radius:6px;padding:20px 22px}
.cur h3{margin:0 0 4px;font-family:"Playfair Display",Georgia,serif;font-weight:600;font-size:22px;line-height:1.3}
.cur .inst{margin:0 0 10px;font-size:15px;font-weight:600;color:var(--gold-deep)}.cur p{margin:0 0 8px}
.prox{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px;margin:20px 0}.prox>div{background:#fbf7ec;border:1px solid #ead7a6;border-radius:6px;padding:18px 20px}.prox h3{margin:0 0 6px;font-size:19px}.prox p{margin:0 0 8px}.prox a{display:inline-block;padding:10px 0;font-weight:700}
.cur .ir{display:inline-block;padding:10px 0;font-weight:700}</style>"""


def horas(n):
    return f"{n} horas"


def item(i, c):
    nome, inst, h, url, ensina, quem, saber, _ = c
    pre = "cerca de " if i == 1 else ""
    return (f'<li id="curso-{i}"><h3>{i}. {esc(nome)}</h3><p class="inst">{esc(inst)} · {pre}{horas(h)}</p>'
            f"<p>{esc(ensina)}</p><p><b>Para quem:</b> {esc(quem)}</p><p><b>Bom saber:</b> {esc(saber)}</p>"
            f'<a class="ir" href="{esc(url)}" target="_blank" rel="noopener">Acessar o curso {esc(nome.removeprefix("Curso "))}</a></li>')


def lista(a, b):
    return f'<ol class="cur" start="{a}">' + "".join(item(i, CURSOS[i - 1]) for i in range(a, b + 1)) + "</ol>"


def page():
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "@id": f"{URL}#article", "headline": H1, "description": DESC, "inLanguage": "pt-BR",
         "datePublished": PUBLICADO, "dateModified": REVISADO, "mainEntityOfPage": URL,
         "image": f"{SITE}/img/capas/{SLUG}.jpg", "author": r5.PERSON, "publisher": r5.ORG},
        {"@type": "ItemList", "name": H1, "numberOfItems": len(CURSOS), "itemListElement": [
            {"@type": "ListItem", "position": i, "name": f"{c[0]} ({c[1]})", "url": f"{URL}#curso-{i}"} for i, c in enumerate(CURSOS, 1)]},
        r5.crumbs_ld(("Início", f"{SITE}/"), ("Artigos", f"{SITE}/artigos/"), (TITLE, URL)),
        r5.faq_ld(FAQ)]}
    linhas = "".join(
        f'<tr><td><a href="#curso-{i}">{i}. {esc(c[0])}</a></td><td>{esc(c[1])}</td><td>{c[2]}h</td><td>{esc(c[7])}</td></tr>'
        for i, c in enumerate(CURSOS, 1))
    a = f'<a href="{SITE}'
    body = (
        f'<main><nav class="crumbs"><a href="{SITE}/">Início</a> › <a href="{SITE}/artigos/">Artigos</a> › Cursos gratuitos</nav><article>'
        f'<h1>{H1}</h1><p class="meta">Por <a href="{SITE}/sobre/">Marcos Soléo</a>, consultor empresarial · Publicado em {REV_BR} · 7 min de leitura</p>'
        + r5.cover(SLUG, "Capelo de formatura sobre livros, com selo de 10 cursos gratuitos")
        + f'<p class="lead">Dá para fazer um bom curso gratuito de reforma tributária sem sair da empresa. Reunimos 10 opções online do Sebrae, da Enap, da Receita Federal com o CFC e da Fundação Bradesco. São cerca de {TOTAL} horas no total, mas ninguém precisa fazer tudo: escolha pela decisão que a empresa tem pela frente e, depois, leve as dúvidas para quem possa olhar o seu caso.</p>'
        "<h2>Os 10 cursos e a decisão que cada um ajuda a tomar</h2>"
        f"<table><thead><tr><th>Curso</th><th>Instituição</th><th>Carga</th><th>Pergunta que ajuda a responder</th></tr></thead><tbody>{linhas}</tbody></table>"
        f'<p class="note">Gratuidade e carga horária conforme as páginas das instituições e os comunicados oficiais consultados até {REV_BR}. Turmas e condições podem mudar.</p>'
        '<div role="note" style="border-left:4px solid #c89f54;background:#fbf7ec;padding:16px 20px;margin:0 0 26px;border-radius:6px"><p style="margin:0"><b>Atenção às datas nas aulas gravadas.</b> A cobrança da CBS passou de 1º de janeiro para <b>1º de março de 2027</b>, por acordo homologado no STF em 21/12/2026, ainda sujeito ao plenário. Cursos gravados antes disso podem citar a data antiga. '
        f'{a}/boletim/2026-12-22-cbs-ibs-adiados-1-marco-2027/">Veja o que mudou</a>.</p></div>'
        "<h2>Cursos gratuitos de reforma tributária</h2><p>Comece por aqui se a empresa ainda não calculou o efeito da CBS e do IBS.</p>" + lista(1, 4)
        + r5.ad("2386684593")
        + f'<h2>Cursos de preço, caixa e crédito</h2><p>A reforma mexe na margem e no prazo do dinheiro. Estes quatro cursos dão a base para fazer a conta, que você pode começar no {a}/simulador-cbs-ibs/">simulador de CBS e IBS</a>.</p>' + lista(5, 8)
        + "<h2>Cursos de compliance e sucessão</h2><p>São temas que costumam ficar para depois e pesam quando chega um cliente grande ou quando um sócio se afasta.</p>" + lista(9, 10)
        + "<h2>Por onde começar, conforme o seu perfil</h2>"
        "<table><thead><tr><th>Perfil</th><th>Sequência sugerida</th><th>Motivo</th></tr></thead><tbody>"
        "<tr><td>Imobiliária ou corretor no Simples</td><td>2, módulos 8 e 13 do curso 4, depois 1</td><td>A opção pelo regime regular no segundo semestre vai de 1º a 31 de março de 2027.</td></tr>"
        "<tr><td>Construtora ou incorporadora</td><td>Módulo 13 do curso 4, depois 5 e 7</td><td>Custo documentado, preço e capital de giro definem a margem da obra.</td></tr>"
        "<tr><td>Prestador de serviços</td><td>2, 5 e 6</td><td>Com poucas compras que geram crédito, o preço precisa ser revisto.</td></tr>"
        "<tr><td>Escritório contábil</td><td>4 e 3</td><td>Conteúdo técnico e módulos por setor para orientar a carteira.</td></tr>"
        "<tr><td>Empresa familiar</td><td>10, 7 e 9</td><td>Regras de sucessão, leitura do balanço e controles internos.</td></tr></tbody></table>"
        "<h2>Como transformar o curso em decisão</h2><ol>"
        "<li>Escolha um curso e anote, antes de começar, a pergunta que ele precisa responder.</li>"
        "<li>Assista com os números da empresa: faturamento por atividade, compras, folha e contratos.</li>"
        "<li>Leve ao contador as dúvidas que apareceram e peça a simulação com os dados reais.</li>"
        "<li>Registre a decisão, o responsável e o prazo.</li></ol>"
        "<h2>O que o curso não faz pela sua empresa</h2>"
        "<p>O curso explica a regra geral. Já a escolha entre Simples e regime regular, a cláusula de um contrato longo ou a sucessão dependem dos seus números e dos seus documentos. E uma decisão puxa a outra, porque o que você muda no imposto mexe no contrato, no preço e no trabalho de quem emite a nota.</p>"
        f'<p>Essa parte é o nosso trabalho. Na Soléo Consultoria Empresarial, olhamos o jurídico, o contábil e o administrativo do caso na mesma conversa, junto com o seu contador.</p>'
        '<div class="prox"><div><h3>Para empresas</h3><p>A primeira conversa é sem custo e sem compromisso: triagem de 5 minutos pelo WhatsApp e reunião online de 50 minutos, que termina com as três prioridades do caso. O parecer escrito, com prazos e base legal, é contratado por proposta e sai em até 3 dias úteis.</p>'
        f'{a}/servicos/">Ver os serviços para empresas</a></div>'
        '<div><h3>Para escritórios contábeis</h3><p>Retaguarda técnica mensal, com canal para dúvidas, nota técnica por caso e reunião de atualização. O cliente continua sendo do escritório.</p>'
        f'{a}/servicos/">Conhecer a retaguarda técnica</a></div></div>'
        f'<p>Depois da primeira decisão, o acompanhamento pode seguir nas outras <a href="{SITE}/areas-de-atuacao/">áreas de atuação</a>, como {a}/areas-de-atuacao/contratos-empresariais/">contratos</a>, {a}/areas-de-atuacao/lgpd-e-compliance/">compliance</a> e {a}/areas-de-atuacao/holding-e-sucessao/">holding e sucessão</a>.</p>'
        + r5.ad("6022356477") + r5.faq_html(FAQ)
        + f'<div class="cta"><h2>Fez o curso? Traga as dúvidas para o seu caso</h2><p>Comece pela triagem de 5 minutos no WhatsApp. A primeira reunião de 50 minutos também é sem custo.</p><a class="btn" href="{wa("Olá! Li o artigo dos cursos gratuitos e quero fazer a triagem da minha empresa.")}" target="_blank" rel="noopener">Agendar a triagem pelo WhatsApp</a></div>'
        + '<section class="rel"><h2>Leia também</h2><div class="cards">'
        + r5.card("cbs-e-ibs-o-que-sao-e-diferencas", "rt", "Reforma Tributária", "CBS e IBS: o que são, diferenças e o que substituem", "Ler artigo")
        + r5.card("como-precificar-com-cbs-e-ibs", "preco", "Preço", "Como precificar com CBS e IBS", "Ler artigo")
        + r5.card("reforma-tributaria-aluguel-venda-imoveis", "preco", "Setor", "Reforma tributária no aluguel e na venda de imóveis", "Ler artigo")
        + '</div></section><section class="src"><h2>Fontes</h2><ul>'
        + "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for u, t in [
            ("https://agenciasebrae.com.br/economia-e-politica/curso-gratuito-ajuda-pequenos-negocios-a-se-preparar-para-as-mudancas-da-reforma-tributaria/", "Up Digital Tributação (Agência Sebrae, 26/8/2026)"),
            (LOJA + "cursos/cursos-online", "Cursos online gratuitos (Loja Sebrae)"),
            ("https://comsefaz.org.br/novo/curso-gratuito-sobre-reforma-tributaria-do-consumo-esta-disponivel-comsefaz-sefaz-ce-fnp-e-enap-celebram-parceria-em-lancamento/", "Curso Reforma Tributária do Consumo na Enap (Comsefaz, 10/12/2025)"),
            ("https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/maio/curso-reforma-tributaria-do-consumo-inscricoes-abertas-no-sistema-de-inscricoes-do-conselho-federal-de-contabilidade-cfc/cronograma.pdf", "Cronograma dos 18 módulos (Receita Federal e CFC, PDF)"),
            ("https://crcmg.org.br/noticias/ultimo-modulo-do-curso-sobre-a-reforma-tributaria-acontece-na-proxima-semana/", "Gravações e materiais do curso (CRCMG)"),
            ("https://www.ev.org.br/cursos/Analise-de-Balan%C3%A7os", "Análise de Balanços (Fundação Bradesco)")])
        + f'</ul><p class="note">Conteúdo informativo, revisado em {REV_BR}. <a href="{SITE}/sobre/#politica-editorial">Política editorial</a>.</p></section></article></main>')
    h = r5.head(TITLE, DESC, URL, f"{SITE}/img/capas/{SLUG}.jpg", "article", ld, ads=True)
    h = re.sub(r"(<head[^>]*>)", lambda m: m.group(1) + r6.ADS_CSS, h, count=1).replace("</head>", CSS + "</head>", 1)
    r5.write(f"artigos/{SLUG}/index.html", h + body + r5.FOOTER)


def indices():
    p = ROOT / "artigos/index.html"
    h = p.read_text(encoding="utf-8")
    if URL not in h:
        c = (f'<a class="card ci" href="{URL}"><img src="/img/capas/{SLUG}-640.webp" srcset="/img/capas/{SLUG}-640.webp 640w, /img/capas/{SLUG}.webp 1200w" '
             'sizes="(max-width:700px) 100vw, 380px" width="1200" height="630" alt="" loading="lazy" decoding="async"><span class="ct"><span class="chip tool">Cursos</span>'
             f'<h2>{H1}</h2><span class="desc">{DESC}</span><span class="rtime">7 min de leitura →</span></span></a>')
        m = '<div class="cards" style="margin-top:26px">'
        assert m in h
        i = h.index("</a>", h.index(m)) + 4  # segundo card: o destaque continua no guia de imóveis
        h = h[:i] + c + h[i:]

        def ld(mm):
            d = json.loads(mm.group(1))
            for n in d.get("@graph", [d]):
                il = n.get("mainEntity") if isinstance(n, dict) else None
                if isinstance(il, dict) and il.get("@type") == "ItemList":
                    e = il["itemListElement"]
                    e.append({"@type": "ListItem", "position": len(e) + 1, "url": URL, "name": TITLE})
            return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + "</script>"
        h = re.sub(r'<script type="application/ld\+json">(.*?)</script>', ld, h, flags=re.S)
        p.write_text(h, encoding="utf-8")
    p = ROOT / "sitemap.xml"
    s = p.read_text(encoding="utf-8")
    if URL not in s:
        s = s.replace("</urlset>", f"<url><loc>{URL}</loc><lastmod>{REVISADO}</lastmod><changefreq>monthly</changefreq><priority>0.7</priority><image:image><image:loc>{SITE}/img/capas/{SLUG}.jpg</image:loc></image:image></url>\n</urlset>")
        p.write_text(s, encoding="utf-8")
    p = ROOT / "llms.txt"
    t = p.read_text(encoding="utf-8")
    if URL not in t:
        linha = f"- [{H1}]({URL}): lista comentada com carga horária, público e sequência por perfil.\n"
        i = t.index("\n", t.index(r5.IMOVEIS_URL)) + 1
        p.write_text(t[:i] + linha + t[i:], encoding="utf-8")


if __name__ == "__main__":
    page()
    indices()
    p = ROOT / f"artigos/{SLUG}/index.html"
    t = p.read_text(encoding="utf-8")
    if 'class="autores"' not in t:
        i = t.rfind("<footer")
        t = t[:i] + r6.autores_html() + t[i:]
        # mesmo CSS do bloco de autores já publicado nos outros artigos
        css = re.search(r'<style id="r6-aut">.*?</style>', r5.FONTE_TEMPLATE.read_text(encoding="utf-8"), re.S).group(0)
        p.write_text(t.replace("</head>", css + "</head>", 1), encoding="utf-8")
    r8.patch(p)
