#!/usr/bin/env python3
"""Página /servicos/adequacao-escala-5x2/: serviço de adequação da empresa à escala 5x2.
Uso: python3 _ferramentas/servico_5x2.py .   (depois do parceiros e antes do round6; idempotente)
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import round5 as r5  # noqa: E402

ROOT, SITE, esc, wa = r5.ROOT, r5.SITE, r5.esc, r5.wa
URL = f"{SITE}/servicos/adequacao-escala-5x2/"
ART = f"{SITE}/artigos/escala-5x2-o-que-muda-na-empresa/"
NOME = "Adequação à escala 5x2"
TITLE = "Adequação à escala 5x2 para empresas | Soléo Consultoria"
DESC = "Refazemos a escala de trabalho da sua empresa, comparamos o custo de cada saída e preparamos aditivos, avisos e orientações para a folha. Atendimento online."
MSG = "Olá! Quero adequar a minha empresa à escala 5x2."
FONTES = [
    ("Ministério do Trabalho e Emprego, perguntas e respostas sobre o fim da escala 6x1", "https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/fim-da-escala-6-x-1"),
    ("Portaria MTE 2.041/2026, texto compilado", "https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/legislacao/portarias-1/portarias-vigentes-3/Portaria2041de19denovembrode2026compiladaem11.12.26.pdf"),
    ("Emenda Constitucional 141/2026", "https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc/emc141.htm"),
]
ENTREGAS = [
    ("Escala nova", "Turnos e folgas de cada pessoa, com o rodízio de domingo e os dias que ficam sem gente suficiente."),
    ("Comparação de custos", "Quanto custa contratar, usar tempo parcial ou reduzir a equipe em dias fracos, com 42 e com 40 horas."),
    ("Leitura da convenção coletiva", "O que ela permite, o que continua valendo e o que depende de negociação com o sindicato."),
    ("Documentos", "Comunicado à equipe, termo aditivo e, quando o caso pede, minuta para negociar com o sindicato."),
    ("Orientação para a folha", "Divisor da hora, banco de horas e dados do eSocial, em uma lista para o seu contador ou RH."),
]
FAQ = [
    ("Minha empresa já mudou a escala. Ainda faz sentido?",
     "Faz, se ninguém conferiu a convenção coletiva, o divisor da folha e o banco de horas. Nesse caso revisamos o que foi feito e corrigimos só o que estiver errado."),
    ("Vou precisar contratar?",
     "Depende dos dias em que a empresa abre e de quantas pessoas trabalham em cada um. Às vezes basta mudar a equipe dos dias fracos. A comparação de custos mostra isso antes de você abrir a vaga."),
    ("Vocês fazem a folha de pagamento?",
     "Não. A folha e o eSocial continuam com o seu contador ou RH. Entregamos por escrito o que muda e participamos da conversa com eles. Se você não tem contador, indicamos um parceiro."),
    ("Atendem empresa pequena?",
     "Sim. A regra vale para empresa de qualquer tamanho, e o escopo da proposta acompanha o número de empregados e de turnos."),
    ("A minha equipe trabalha em 12x36. Isso muda?",
     "A escala 12x36 continua permitida, com conta própria pela média do mês. Conferimos essa média e a convenção da categoria."),
    ("Quanto custa?",
     "A triagem e a primeira reunião não têm custo. O escopo, o prazo e o valor do trabalho vêm em uma proposta por escrito, depois dessa conversa."),
]


def botao(txt="Fale conosco"):
    return f'<a class="btn" href="{wa(MSG)}" target="_blank" rel="noopener">{txt}</a>'


def pagina():
    from round7 import CSS7  # blocos .ent, os mesmos das áreas de atuação

    ld = {"@context": "https://schema.org", "@graph": [
        r5.ORG,
        {"@type": "WebPage", "@id": URL, "url": URL, "name": TITLE, "description": DESC, "inLanguage": "pt-BR", "about": {"@id": f"{URL}#servico"}, "dateModified": r5.HOJE},
        {"@type": "Service", "@id": f"{URL}#servico", "name": NOME, "serviceType": "Consultoria trabalhista para empresas", "description": DESC, "url": URL,
         "provider": {"@id": f"{SITE}/#org"}, "areaServed": "BR", "audience": {"@type": "BusinessAudience", "audienceType": "Empresas com empregados"},
         "hasOfferCatalog": {"@type": "OfferCatalog", "name": NOME, "itemListElement": [
             {"@type": "Offer", "itemOffered": {"@type": "Service", "name": a, "description": b}} for a, b in ENTREGAS]}},
        r5.crumbs_ld(("Início", f"{SITE}/"), ("Serviços", f"{SITE}/servicos/"), (NOME, URL)),
        r5.faq_ld(FAQ)]}
    ent = "".join(f"<div><b>{esc(a)}</b>{esc(b)}</div>" for a, b in ENTREGAS)
    body = (
        f'<main><nav class="crumbs"><a href="{SITE}/">Início</a> › <a href="{SITE}/servicos/">Serviços</a> › {NOME}</nav>'
        "<h1>Adequação à escala 5x2: refazemos os turnos, a conta e os documentos com você</h1>"
        '<p class="lead">Desde 16 de dezembro de 2026, cada empregado trabalha até 42 horas por semana e tem duas folgas pagas, com o mesmo salário. Reorganizamos a escala da sua empresa e mostramos quanto custa cada saída antes de você contratar.</p>'
        "<p>Quem trabalhava seis dias passou a trabalhar cinco, e a empresa continua abrindo no sábado. Alguém precisa cobrir esse turno. Contratar resolve, mas nem sempre é a saída mais barata, e a convenção coletiva da categoria pode mudar a resposta.</p>"
        "<p>A Soléo Consultoria Empresarial trata a escala, o custo e os documentos no mesmo trabalho, junto com o seu contador.</p>"
        "<h2>Quando vale a pena nos chamar</h2><ul>"
        "<li>A empresa abre seis ou sete dias por semana e a escala ficou com turnos descobertos.</li>"
        "<li>A equipe ainda trabalha em 6x1, ou as folgas foram combinadas sem registro por escrito.</li>"
        "<li>Você pensa em contratar e quer comparar o custo antes.</li>"
        "<li>Ninguém leu a convenção coletiva depois da mudança.</li>"
        "<li>Há banco de horas com saldo anterior a 16 de dezembro.</li></ul>"
        f'<h2>O que você recebe</h2><div class="ent">{ent}</div>'
        "<p>Você pode contratar o trabalho completo ou só a parte que falta.</p>"
        "<h2>Como funciona</h2><ol>"
        "<li><b>Triagem.</b> Cinco minutos pelo WhatsApp, sem custo. Você conta a atividade, os dias em que abre e quantas pessoas trabalham.</li>"
        "<li><b>Primeira reunião.</b> São 50 minutos online, também sem custo. No fim, você sabe o que precisa ser resolvido primeiro.</li>"
        "<li><b>Proposta por escrito.</b> Ela traz o que será feito, o prazo e o valor.</li>"
        "<li><b>Escala e custos.</b> Montamos as opções com os seus números, e você escolhe em reunião.</li>"
        "<li><b>Documentos e entrega.</b> Redigimos os avisos e aditivos e passamos as orientações ao seu contador ou RH.</li></ol>"
        f'<div class="cta"><h2>Quantas pessoas trabalham em cada turno?</h2><p>Envie esse número, os dias em que a empresa abre e a sua atividade. Com isso já começamos a triagem.</p>{botao()}</div>'
        "<h2>O que separar para a reunião</h2><ul>"
        "<li>A escala atual, mesmo que seja uma foto do quadro.</li>"
        "<li>A convenção coletiva ou o nome do sindicato da categoria. Se você não souber, nós localizamos.</li>"
        "<li>A última folha de pagamento e o saldo do banco de horas, se houver.</li></ul>"
        "<h2>As datas que pesam na decisão</h2>"
        "<table><thead><tr><th>Data</th><th>O que acontece</th></tr></thead><tbody>"
        "<tr><td>16/12/2026</td><td>Começaram a valer as 42 horas e as duas folgas pagas por semana</td></tr>"
        "<tr><td>Meados de março de 2027</td><td>Terminam os 90 dias em que a primeira visita do auditor fiscal serve para orientar, e também o prazo para renegociar contrapartidas da norma coletiva</td></tr>"
        "<tr><td>16/12/2027</td><td>O limite cai para 40 horas por semana</td></tr></tbody></table>"
        "<p>A visita de orientação não vale para falta de registro, fraude ou embaraço à fiscalização. E o empregado já pode cobrar na Justiça as folgas devidas desde 16 de dezembro.</p>"
        "<h2>Prefere começar por conta própria?</h2>"
        f'<p>Leia <a href="{ART}">como montar os turnos na escala 5x2 e quanto custa cada opção</a>. O <a href="{SITE}/materiais/jornada-5x2-empresa/">kit da jornada 5x2</a> traz planilha de custo, comunicado e termo aditivo, e a <a href="{SITE}/materiais/planilha-escala-5x2/">planilha de escala</a> aponta folga que falta e dia sem gente. Os dois são gratuitos.</p>'
        + r5.faq_html(FAQ)
        + "<h2>Veja também</h2><ul>"
        f'<li><a href="{SITE}/areas-de-atuacao/trabalhista-preventivo/">Trabalhista preventivo e NR-1</a></li>'
        f'<li><a href="{SITE}/calculadora-custo-funcionario/">Calculadora: quanto custa um funcionário</a></li>'
        f'<li><a href="{SITE}/servicos/#equipe-socios">Projeto Equipe e Sócios</a></li></ul>'
        + "<h2>Fontes</h2><ul>" + "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{esc(t)}</a></li>' for t, u in FONTES)
        + "</ul>"
        + f'<div class="cta"><h2>Feche a escala antes de março</h2><p>Escreva como a sua equipe trabalha hoje. A triagem e a primeira reunião não têm custo.</p>{botao()}</div></main>'
    )
    h = r5.head(TITLE, DESC, URL, f"{SITE}/img/capas/servicos-pacotes.jpg", "website", ld).replace("</head>", CSS7 + "</head>", 1)
    r5.write("servicos/adequacao-escala-5x2/index.html", h + body + r5.FOOTER)


def patch_sitemap():
    p = ROOT / "sitemap.xml"
    s = re.sub(rf"<url><loc>{re.escape(URL)}</loc>.*?</url>\n?", "", p.read_text(encoding="utf-8"), flags=re.S)
    p.write_text(s.replace("</urlset>", f"<url><loc>{URL}</loc><lastmod>{r5.HOJE}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>\n</urlset>"), encoding="utf-8")


def patch_llms():
    p = ROOT / "llms.txt"
    t = re.sub(rf"- \[{NOME}\][^\n]*\n", "", p.read_text(encoding="utf-8"))
    alvo = f"- [Monte seu pacote]({SITE}/monte-seu-pacote/)"
    assert alvo in t
    p.write_text(t.replace(alvo, f"- [{NOME}]({URL}): serviço para empresas com empregados. Escala nova, comparação de custos com 42 e 40 horas, leitura da convenção coletiva, aditivos e orientação para a folha.\n" + alvo, 1), encoding="utf-8")


if __name__ == "__main__":
    pagina()
    patch_sitemap()
    patch_llms()
    print("servico 5x2 ok")
