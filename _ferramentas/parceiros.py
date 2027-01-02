#!/usr/bin/env python3
"""Página /parceiros/: o contador do cliente e os profissionais parceiros.
Uso: python3 _ferramentas/parceiros.py .   (depois do diagnostico e antes do round6; idempotente)
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import round5 as r5  # noqa: E402

ROOT, SITE, esc, wa = r5.ROOT, r5.SITE, r5.esc, r5.wa
URL = f"{SITE}/parceiros/"
ART = f"{SITE}/artigos/contador-ou-advogado-tributarista-qual-a-diferenca/"
TITLE = "Consultoria empresarial junto com o seu contador"
DESC = "Você não precisa trocar de contador. A Soléo Consultoria Empresarial trabalha com quem já cuida da sua empresa e indica parceiros quando falta alguém."
MSG = "Olá! Li a página sobre o trabalho com o contador e quero falar sobre a minha empresa."
MSG_CONT = "Olá! Sou contador e quero falar sobre a minha carteira de clientes."
FAQ = [
    ("Preciso trocar de contador?", "Não. Trabalhamos com quem já atende a sua empresa."),
    ("Vocês também fazem a contabilidade?", "Não. Impostos do mês, folha e declarações ficam com o seu contador. Se você não tem um, indicamos."),
    ("E se o meu contador não concordar com o parecer?", "Conversamos com ele. O parecer mostra as normas e as contas usadas, e a discussão parte do que está escrito."),
    ("Minha empresa fica em outro estado. Tem problema?", "Nenhum. O atendimento é online, em todo o Brasil e no exterior."),
]


def botao(msg, txt):
    return f'<a class="btn" href="{wa(msg)}" target="_blank" rel="noopener">{txt}</a>'


def pagina():
    ld = {"@context": "https://schema.org", "@graph": [
        r5.ORG,
        {"@type": "WebPage", "@id": URL, "url": URL, "name": TITLE, "description": DESC, "inLanguage": "pt-BR", "about": {"@id": f"{SITE}/#org"}, "dateModified": r5.HOJE},
        r5.crumbs_ld(("Início", f"{SITE}/"), ("Serviços", f"{SITE}/servicos/"), ("Seu contador e parceiros", URL)),
        r5.faq_ld(FAQ)]}
    body = (
        f'<main><nav class="crumbs"><a href="{SITE}/">Início</a> › <a href="{SITE}/servicos/">Serviços</a> › Seu contador e parceiros</nav>'
        "<h1>Você mantém o seu contador, e nós trabalhamos com ele</h1>"
        '<p class="lead">“Vou ter que trocar de contador?” Não. Ele já conhece os seus números e sabe como a empresa chegou até aqui. Recomeçar com outro profissional custaria tempo e informação.</p>'
        "<p>Por isso a Soléo Consultoria Empresarial trabalha com o contador que você já tem. Ele segue com a contabilidade, e nós cuidamos do que está ligado a ela, como um contrato que vai vencer, a saída de um sócio ou a dúvida sobre qual regime de imposto escolher.</p>"
        f'<div class="cta"><p>A triagem é feita pelo WhatsApp e leva cerca de 5 minutos. A primeira reunião, de 30 minutos, também não tem custo.</p>{botao(MSG, "Fale conosco")}</div>'
        "<h2>Como isso funciona no dia a dia</h2>"
        "<p>Primeiro, queremos entender o que está acontecendo. Você conta o problema, diz se já tem contador e sai da reunião com as três prioridades da sua empresa.</p>"
        "<p>Se fizer sentido continuar, enviamos uma proposta por escrito, com o que será feito, o prazo e o valor.</p>"
        f'<p>No fim, você recebe um <a href="{SITE}/exemplo-de-parecer/">parecer</a> que diz o que fazer, quem faz e até quando. O seu contador pode participar da reunião de entrega, já que boa parte das medidas passa pela contabilidade.</p>'
        "<h2>E quando falta alguém?</h2>"
        "<p>Se a sua empresa está sem contador, indicamos um parceiro. Fazemos o mesmo quando o caso pede alguém de outra área, como um corretor ou um engenheiro. A forma de contratação varia conforme o caso e é combinada com você antes.</p>"
        "<h2>Quem vai atender a sua empresa</h2>"
        f'<p>Quem atende pela consultoria são <a href="{SITE}/sobre/">Marcos Soléo e Mariana Ehlers Pinto</a>.</p>'
        "<p>Marcos dirige a Soléo Consultoria Empresarial e cuida de planejamento, contratos e Reforma Tributária. Fez pós-graduação em Direito Empresarial na Fundação Getulio Vargas (FGV) e trabalha com empresas desde 2018.</p>"
        "<p>Mariana é formada em Direito pela Universidade Estadual de Londrina (UEL) e trabalha na Soléo Consultoria Empresarial com contratos, sociedades, governança e rotina fiscal. Também conduz a execução das medidas do parecer.</p>"
        '<h2 id="contadores">Você é contador?</h2>'
        "<p>O cliente é seu e continua sendo. Entramos quando você chama, nos bastidores ou ao seu lado na reunião.</p>"
        "<p>Podemos responder por escrito às dúvidas dos seus clientes, participar de um planejamento ou revisar um contrato. Uma vez por mês, conversamos sobre o que mudou na legislação.</p>"
        f'<p>{botao(MSG_CONT, "Falar sobre a minha carteira")} <a href="{SITE}/para-contadores/">Veja a área para escritórios de contabilidade</a></p>'
        + r5.faq_html(FAQ)
        + f'<p>Ainda em dúvida sobre quem chamar? Veja <a href="{ART}">o que o contador resolve e o que fica com o advogado tributarista</a>.</p>'
        f'<div class="cta"><h2>Conte o que está acontecendo</h2><p>Não precisa preparar nada. Escreva com as suas palavras qual é o problema e se você já tem contador.</p>{botao(MSG, "Fale conosco")}</div></main>'
    )
    r5.write("parceiros/index.html", r5.head(TITLE, DESC, URL, f"{SITE}/img/capas/servicos-pacotes.jpg", "website", ld) + body + r5.FOOTER)


def patch_sitemap():
    p = ROOT / "sitemap.xml"
    s = re.sub(rf"<url><loc>{re.escape(URL)}</loc>.*?</url>\n?", "", p.read_text(encoding="utf-8"), flags=re.S)
    p.write_text(s.replace("</urlset>", f"<url><loc>{URL}</loc><lastmod>{r5.HOJE}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>\n</urlset>"), encoding="utf-8")


def patch_llms():
    p = ROOT / "llms.txt"
    t = re.sub(r"- \[Seu contador e parceiros\][^\n]*\n", "", p.read_text(encoding="utf-8"))
    alvo = f"- [Monte seu pacote]({SITE}/monte-seu-pacote/)"
    assert alvo in t
    p.write_text(t.replace(alvo, f"- [Seu contador e parceiros]({URL}): a empresa mantém o contador que já tem. A consultoria trabalha com ele e indica contadores e profissionais de outras áreas quando o caso pede.\n" + alvo, 1), encoding="utf-8")


if __name__ == "__main__":
    pagina()
    patch_sitemap()
    patch_llms()
    print("parceiros ok")
