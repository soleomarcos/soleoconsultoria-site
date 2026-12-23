#!/usr/bin/env python3
"""Artigos do setor rural: nota fiscal e CNPJ do produtor.
Uso: python3 artigos_rurais.py <repo> nota|cnpj   (depois de round5 a round8 e antes do round9; idempotente)
O link entre os dois só aparece quando a outra página já existe: gerar "nota", publicar, gerar "cnpj" e depois "nota" de novo.
Antes de publicar: ajustar PUB/REV e reconferir STF (ADIs 8.053/8.071), Atos Conjuntos RFB/CGIBS 8 e 12/2026 e PLP 342/2026.
"""
import json
import re
import sys
from pathlib import Path

QUAL = sys.argv[2] if len(sys.argv) > 2 else ""  # os módulos importados mexem em sys.argv
sys.path.insert(0, str(Path(__file__).resolve().parent))
import round5 as r5  # noqa: E402
import round6 as r6  # noqa: E402
import round8 as r8  # noqa: E402

ROOT, SITE, esc, wa = r5.ROOT, r5.SITE, r5.esc, r5.wa
CONF = "22/12/2026"  # data da última conferência das normas
A = f'<a href="{SITE}'

PLANALTO = ("https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm", "Lei Complementar 214/2025, arts. 164 a 168 (Planalto)")
DECRETO = ("https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/d13075.htm", "Decreto 13.075/2026, datas do CNPJ e do documento fiscal (Planalto)")
ATO8 = ("https://www.cgibs.gov.br/upload/arquivos/202611/18223257-ato-conjunto-n-8-2026-dispensa-cnpj-pf-2028-e-tac-assinado-1.pdf", "Ato Conjunto RFB/CGIBS 8/2026, dispensa do CNPJ (PDF)")
ATO12 = ("https://www.cgibs.gov.br/upload/arquivos/202612/14071000-ato-conjunto-rfb-cgibs-12-09-12-dou-958751507-0-1.pdf", "Ato Conjunto RFB/CGIBS 12/2026, arts. 13 a 16 (PDF)")
AGU = ("https://www.gov.br/agu/pt-br/comunicacao/noticias/ministro-toffoli-homologa-acordo-e-adia-inicio-da-reforma-tributaria-1", "Início da CBS em 1º de março de 2027 (AGU, 21/12/2026)")
CONTABEIS = ("https://www.contabeis.com.br/noticias/81777/nota-do-produtor-rural-tera-regras-de-transicao-ate-2027-e-2028/", "Regras de transição da nota do produtor (Contábeis, 14/12/2026)")
SINIEF = ("https://blog.umpontodois.com.br/nota-fiscal-produtor-rural/", "Calendário nacional da nota eletrônica do produtor, Ajustes SINIEF 10/2022 e 27/2024 (UmPontoDois, 29/10/2026)")
MISTRELLO = ("https://mistrelloassessoria.com.br/insights/produtor-rural-cnpj-2027-e-ibs-cbs/", "CNPJ do produtor, IR e inscrição estadual (Mistrello)")
CALC = ("https://calculadorarural.com.br/cnpj-produtor-rural", "Dados pedidos na inscrição e regra de matriz e filial (Calculadora Rural)")
CONJUR = ("https://conjur.com.br/2026-dez-18/portaria-define-percentuais-de-credito-presumido-para-cbs-e-ibs-para-produtor-rural/", "Percentuais do crédito presumido em 2027, Portaria Conjunta MF/CGIBS 17/2026 (ConJur, 18/12/2026)")
CNA = ("https://cnabrasil.org.br/publicacoes/nota-fiscal-facil-manual-de-orientacao-ao-produtor-rural", "Manual do aplicativo Nota Fiscal Fácil (CNA)")

AVISO = (
    '<div role="note" style="border-left:4px solid #b3122d;background:#fbf7ec;padding:16px 20px;margin:0 0 26px;border-radius:6px"><p style="margin:0">'
    "<b>Janeiro ou março?</b> A cobrança da CBS passou para 1º de março de 2027, por acordo homologado no STF que ainda depende do plenário. "
    f"Até {CONF}, não encontramos ato que leve também para março {{o}}. Por segurança, trabalhe com 1º de janeiro. "
    f'{A}/artigos/adiamento-reforma-tributaria-cbs-ibs-marco-2027/">Veja o que foi adiado</a>.</p></div>'
)

NOTA = dict(
    slug="nota-fiscal-produtor-rural-2027", pub="2027-01-18", rev="2027-01-18", pub_br="18/01/2027", leitura="6 min",
    title="Nota fiscal do produtor rural em 2027: quem emite",
    h1="Nota fiscal do produtor rural em 2027: quem emite e quem está dispensado",
    desc="Nota fiscal do produtor rural em 2027: quem precisa emitir, quando o comprador emite no lugar, até quando vale a nota mensal e o que conferir no seu estado.",
    alt="Nota fiscal com ramo de soja e selo de 2027", crumb="Nota fiscal do produtor rural",
    llms="quem emite, quem está dispensado até 2028, nota mensal consolidada e crédito do comprador",
    lead="A partir de 1º de janeiro de 2027, a regra geral é que a venda do produtor rural precisa de documento fiscal, mesmo quando ele não paga CBS nem IBS e mesmo sem CNPJ. A principal exceção vai até 31 de dezembro de 2028: em alguns estados, quem emite a nota é o comprador. O que decide é a lei do seu estado, como ela estava em 31 de outubro de 2026.",
    corpo=lambda: (
        AVISO.format(o="a obrigação de emitir nota")
        + "<h2>Quem emite a nota na venda do produtor rural</h2>"
        "<table><thead><tr><th>Situação</th><th>Quem emite</th><th>Até quando</th></tr></thead><tbody>"
        "<tr><td>Produtor contribuinte de CBS e IBS: receita de R$ 3,6 milhões ou mais por ano, ou opção pelo regime regular</td><td>O produtor</td><td>Regra permanente</td></tr>"
        "<tr><td>Produtor não contribuinte, em estado que já o dispensava da nota e exigia a nota de entrada do comprador</td><td>O comprador</td><td>31/12/2028</td></tr>"
        "<tr><td>Produtor não contribuinte, em estado que exigia a nota do produtor e dispensava a do comprador</td><td>O produtor</td><td>31/12/2028, para a dispensa do comprador</td></tr>"
        "<tr><td>Demais vendas do produtor não contribuinte</td><td>O produtor</td><td>Regra geral desde 1º/1/2027</td></tr></tbody></table>"
        '<p class="note">Base: Ato Conjunto RFB/CGIBS 12/2026, arts. 13 e 14. A referência é a legislação estadual em vigor em 31/10/2026.</p>'
        "<h2>Produtor que não paga CBS e IBS também precisa de nota?</h2>"
        "<p>Sim, salvo a dispensa acima. São duas perguntas separadas. A primeira é se o produtor paga os novos tributos. Quem tem receita abaixo de R$ 3,6 milhões por ano, ou produz como integrado, não é contribuinte, a menos que escolha ser. A segunda é se a venda precisa de documento. Precisa, porque é a nota que prova a operação e permite ao comprador usar o crédito.</p>"
        "<p>A receita das empresas de que o produtor participa também pode entrar na soma dos R$ 3,6 milhões. Vale conferir antes de se considerar abaixo do limite.</p>"
        "<h2>Como saber a regra do seu estado</h2><p>Faça estas três perguntas à Secretaria da Fazenda ou ao seu contador:</p><ol>"
        "<li>Em 31 de outubro de 2026, o estado dispensava o produtor de emitir nota na venda dentro do estado?</li>"
        "<li>Nessa mesma venda, o comprador era obrigado a emitir a nota de entrada?</li>"
        "<li>O estado permitia juntar as entregas do mês em uma nota só?</li></ol>"
        "<p>Se as duas primeiras respostas forem sim, o comprador emite a nota até o fim de 2028. Se alguma for não, a dispensa do produtor não se aplica.</p>"
        "<p>O ICMS tem calendário próprio. Pelo Ajuste SINIEF 27/2024, a nota eletrônica substituiu o talão do produtor em duas etapas: 3 de fevereiro de 2025, para vendas a outros estados e para quem passava de R$ 360 mil de receita, e 5 de janeiro de 2026, para os demais. Cada estado pode ter regras próprias, então confirme também esse ponto.</p>"
        + r5.ad("2386684593")
        + "<h2>Uma nota por mês: quando ainda pode</h2>"
        "<p>Leite, hortaliças e grãos entregues várias vezes por semana costumam ser juntados em uma nota. Isso continua possível até 31 de dezembro de 2027, se o estado já permitia em 31 de outubro de 2026. As condições são:</p><ul>"
        "<li>ao menos uma nota por mês, emitida até o quinto dia do mês seguinte;</li>"
        "<li>sem misturar municípios de origem ou de destino na mesma nota;</li>"
        "<li>quando é o comprador quem emite, uma nota para cada produtor.</li></ul>"
        "<p>Repare na data: a nota mensal acaba um ano antes da dispensa do produtor.</p>"
        "<h2>Por que o comprador vai cobrar essa nota</h2>"
        "<p>Cooperativa, cerealista, laticínio ou frigorífico no regime regular pode ter crédito presumido ao comprar de produtor não contribuinte. Para isso, precisa da nota e da comprovação do pagamento. Na soja, por exemplo, o percentual de CBS para 2027 é de 2,59%: uma compra de R$ 1 milhão gera cerca de R$ 25,2 mil de crédito.</p>"
        "<p>Sem o documento, o comprador perde esse valor. É provável que a nota correta passe a pesar na negociação do preço e no prazo de pagamento. "
        f'{A}/artigos/credito-de-cbs-e-ibs-como-funciona/">Entenda como funciona o crédito de CBS e IBS</a>.</p>'
        "<h2>Como emitir a nota fiscal do produtor rural</h2><ol>"
        "<li>Confira se a inscrição estadual de produtor está ativa e com o endereço certo do imóvel.</li>"
        "<li>Escolha o meio: sistema da Secretaria da Fazenda, programa emissor ou o aplicativo gratuito Nota Fiscal Fácil, nos estados que aderiram.</li>"
        "<li>Cadastre os produtos com o código NCM e a unidade de venda corretos.</li>"
        f'<li>Peça ao contador os códigos da operação, inclusive os de CBS e IBS. {A}/artigos/cbs-e-ibs-na-nota-fiscal-campos-cst/">Veja os campos novos da nota</a>.</li>'
        "<li>Guarde o arquivo XML e o comprovante de pagamento de cada venda.</li></ol>"
        "<h2>O que combinar com o comprador antes da próxima entrega</h2><ul>"
        "<li>Quem emite a nota e em que momento.</li>"
        "<li>Como corrigir diferença de peso, umidade ou classificação. O ato permite emitir com valores aproximados e complementar depois.</li>"
        "<li>Qual documento comprova o pagamento, inclusive em adiantamento, troca por insumos e preço a fixar.</li>"
        "<li>Quem responde se a nota sair errada ou fora do prazo.</li></ul>"
        "<p>Esse acerto deve ir para o contrato de fornecimento. Uma decisão que parece só fiscal muda o preço, o caixa e a rotina de quem recebe a carga.</p>"),
    faq=[
        ("Produtor rural sem CNPJ precisa emitir nota fiscal em 2027?",
         "Sim, em regra. A dispensa do CNPJ até 31/12/2028 não dispensa a nota. O produtor continua identificado pelo CPF e pela inscrição estadual. A nota só fica com o comprador nos casos previstos no Ato Conjunto 12/2026."),
        ("O comprador pode emitir a nota no lugar do produtor?",
         "Pode, até 31/12/2028, se o produtor não for contribuinte e se a lei do estado, em 31/10/2026, já dispensava o produtor e exigia a nota de entrada do comprador."),
        ("Posso emitir uma nota só por mês?",
         "Até 31/12/2027, se o estado já permitia em 31/10/2026. A nota sai até o quinto dia do mês seguinte e não pode misturar municípios diferentes."),
        ("Quem emite nota passa a pagar CBS e IBS?",
         "Não. Emitir nota não transforma o produtor em contribuinte. O que define isso é a receita de R$ 3,6 milhões ou mais por ano, somadas as participações em empresas quando a lei manda, ou a opção pelo regime regular."),
        ("O talão de papel ainda vale?",
         "O calendário nacional do ICMS substituiu o talão pela nota eletrônica até 5 de janeiro de 2026. Confirme na Secretaria da Fazenda se o seu estado tem regra própria."),
    ],
    cta_h="A nota do produtor está certa para a sua operação?",
    cta_p="Para produtor de maior porte, cooperativa, cerealista, laticínio ou frigorífico: conte o seu caso pelo WhatsApp. A triagem leva 5 minutos e mostra quem deve emitir, o que muda no contrato e quanto crédito está em jogo.",
    cta_wa="Olá, Soléo! Li o artigo sobre a nota fiscal do produtor rural e quero ver o meu caso.",
    fontes=[ATO12, DECRETO, PLANALTO, AGU, CONJUR, CONTABEIS, SINIEF, CNA],
)

CNPJ = dict(
    slug="cnpj-produtor-rural-2027", pub="2027-01-25", rev="2027-01-25", pub_br="25/01/2027", leitura="6 min",
    title="CNPJ do produtor rural: quem precisa em 2027",
    h1="CNPJ do produtor rural: quem precisa e quem está dispensado até 2028",
    desc="CNPJ do produtor rural em 2027: obrigatório para quem fatura R$ 3,6 milhões ou mais, ou opta pelo regime regular. Veja a dispensa até 2028 e como se inscrever.",
    alt="Celeiro e silo ao lado de um cartão de CNPJ", crumb="CNPJ do produtor rural",
    llms="quem é obrigado, dispensa até 2028, soma das empresas, inscrição e efeitos no IR",
    lead="Em 2027, o CNPJ é obrigatório para o produtor rural pessoa física que é contribuinte de CBS e IBS: quem tem receita de R$ 3,6 milhões ou mais por ano, ou escolheu o regime regular. Os demais estão dispensados até 31 de dezembro de 2028 e continuam usando o CPF. Ter CNPJ não transforma o produtor em empresa nem muda, por si só, o Imposto de Renda.",
    corpo=lambda: (
        AVISO.format(o="a obrigação de ter CNPJ")
        + "<h2>Quem precisa de CNPJ em 2027</h2>"
        "<table><thead><tr><th>Produtor pessoa física</th><th>CNPJ em 2027</th><th>Por quê</th></tr></thead><tbody>"
        "<tr><td>Receita de R$ 3,6 milhões ou mais por ano</td><td><b>Obrigatório</b></td><td>É contribuinte de CBS e IBS</td></tr>"
        "<tr><td>Receita menor, com opção pelo regime regular</td><td><b>Obrigatório</b></td><td>Escolheu ser contribuinte</td></tr>"
        "<tr><td>Receita menor, sem opção</td><td>Dispensado até 31/12/2028</td><td>Ato Conjunto 8/2026, art. 2º</td></tr>"
        "<tr><td>Integrado, sem opção</td><td>Dispensado até 31/12/2028</td><td>A lei não o trata como contribuinte</td></tr></tbody></table>"
        "<h2>Como contar os R$ 3,6 milhões</h2><ul>"
        "<li><b>É receita, não lucro.</b> Conta o valor bruto da atividade rural no ano.</li>"
        "<li><b>Empresas podem entrar na soma.</b> A lei manda considerar a receita das empresas de que o produtor participa.</li>"
        "<li><b>Quem começou no meio do ano</b> usa o limite proporcional aos meses de atividade.</li>"
        "<li><b>O valor é corrigido</b> pelo IPCA uma vez por ano.</li></ul>"
        "<p>Quem passa do limite no meio do ano não muda de regime no mesmo dia:</p>"
        "<table><thead><tr><th>Quanto passou</th><th>Receita no ano</th><th>Quando vira contribuinte</th></tr></thead><tbody>"
        "<tr><td>Até 20%</td><td>Até R$ 4,32 milhões</td><td>1º de janeiro do ano seguinte</td></tr>"
        "<tr><td>Mais de 20%</td><td>Acima de R$ 4,32 milhões</td><td>Segundo mês depois do excesso</td></tr></tbody></table>"
        "<p>Exemplo: um produtor vende R$ 3 milhões em grãos e é sócio de uma empresa que fatura R$ 900 mil. Olhando só a lavoura, ele está abaixo. Se a receita da empresa entrar na soma, são R$ 3,9 milhões e ele passa do limite. Por isso a conta começa pela lista de participações.</p>"
        + r5.ad("2386684593")
        + "<h2>O que muda e o que continua igual com o CNPJ</h2>"
        "<table><thead><tr><th>Assunto</th><th>Com o CNPJ</th></tr></thead><tbody>"
        "<tr><td>Natureza</td><td>Continua pessoa física. O número é só cadastral</td></tr>"
        "<tr><td>Imposto de Renda</td><td>Segue na declaração do CPF, com livro-caixa ou 20% da receita</td></tr>"
        "<tr><td>Inscrição estadual</td><td>Continua necessária</td></tr>"
        "<tr><td>CBS e IBS</td><td>Quem define é a receita ou a opção, não o número</td></tr>"
        "<tr><td>Nota fiscal</td><td>Passa a identificar o contribuinte pelo CNPJ. Quem está dispensado do CNPJ ainda precisa ver a regra da nota</td></tr></tbody></table>"
        + (f'<p>{A}/artigos/{NOTA["slug"]}/">Veja quem emite a nota fiscal do produtor rural em 2027</a>.</p>' if existe(NOTA) else "")
        + "<h2>Como fazer o CNPJ do produtor rural</h2><ol>"
        "<li>Entre no Coletor Nacional do CNPJ, no portal de serviços da Receita Federal, com conta Gov.br prata ou ouro. É gratuito.</li>"
        "<li>Informe o imóvel, a área, a localização e o vínculo: proprietário, arrendatário, parceiro ou outro.</li>"
        "<li>Cadastre cada imóvel. O primeiro fica como matriz e os demais como filiais. Confirme com o contador como tratar áreas separadas.</li>"
        "<li>Verifique na Secretaria da Fazenda se é preciso ligar o CNPJ à inscrição estadual.</li>"
        "<li>Avise compradores, bancos, cooperativas e o sistema de emissão de notas.</li></ol>"
        "<h2>Quem está dispensado deve optar pelo regime regular?</h2>"
        "<p>Depende da conta. A opção pode compensar em dois casos: quando a fazenda compra muitos insumos e máquinas com tributo destacado, que virariam crédito, ou quando os compradores pagam melhor por uma venda que gera crédito maior.</p>"
        "<p>O custo é ter apuração, nota e controles de contribuinte. A escolha vale a partir do primeiro dia do mês seguinte e não pode ser desfeita no mesmo ano. Quem quiser começar em 1º de março precisa decidir até fevereiro.</p>"
        f'<p>Antes de optar, compare os dois cenários com as compras e vendas de um ano inteiro. {A}/artigos/credito-de-cbs-e-ibs-como-funciona/">Veja como o crédito entra nessa conta</a>.</p>'
        "<h2>O que separar antes de decidir</h2><ul>"
        "<li>Receita rural de 2025 e de 2026, por produto e por comprador.</li>"
        "<li>Lista de empresas em que o produtor ou a família tem participação.</li>"
        "<li>Compras de insumos, máquinas e serviços do último ano.</li>"
        "<li>Contratos de arrendamento, parceria e integração. Eles têm regras diferentes.</li>"
        "<li>Matrículas dos imóveis e inscrições estaduais ativas.</li></ul>"
        f'<p>Se a família já pensa em reunir as terras ou as cotas em uma empresa, trate as duas decisões juntas: {A}/areas-de-atuacao/holding-e-sucessao/">holding e sucessão</a> também mudam a soma da receita e o contrato de uso da terra.</p>'),
    faq=[
        ("Produtor rural pessoa física é obrigado a ter CNPJ em 2027?",
         "Só quem é contribuinte de CBS e IBS: receita de R$ 3,6 milhões ou mais por ano, ou opção pelo regime regular. Os demais estão dispensados até 31/12/2028."),
        ("Com o CNPJ, o produtor vira pessoa jurídica?",
         "Não. A inscrição é cadastral. O produtor continua pessoa física e declara a atividade rural no Imposto de Renda do CPF."),
        ("Quem está dispensado pode fazer o CNPJ mesmo assim?",
         "A dispensa retira a obrigação. Antes de se inscrever por conta própria, confira com o contador os reflexos na inscrição estadual, nos cadastros de compradores e no crédito rural."),
        ("Sem CNPJ, preciso emitir nota fiscal?",
         "Em regra, sim. A dispensa do CNPJ não vale para a nota. Em alguns estados, o comprador emite no lugar do produtor até 31/12/2028."),
        ("Tenho duas fazendas. Preciso de dois CNPJs?",
         "Para quem é obrigado, cada imóvel é cadastrado: o primeiro como matriz e os outros como filiais. Áreas separadas só por estrada ou córrego podem ficar no mesmo cadastro. Confirme o seu caso com o contador."),
    ],
    cta_h="Está perto dos R$ 3,6 milhões ou tem empresa na família?",
    cta_p="Conte o seu caso pelo WhatsApp. Em uma triagem de 5 minutos, vemos o que entra na soma, se o CNPJ é obrigatório e se vale comparar o regime regular.",
    cta_wa="Olá, Soléo! Li o artigo sobre o CNPJ do produtor rural e quero ver o meu caso.",
    fontes=[ATO8, DECRETO, PLANALTO, AGU, CONTABEIS, MISTRELLO, CALC],
)


def existe(d):
    return (ROOT / f"artigos/{d['slug']}/index.html").exists()


def page(d, outro):
    url, slug = f"{SITE}/artigos/{d['slug']}/", d["slug"]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "@id": f"{url}#article", "headline": d["h1"], "description": d["desc"], "inLanguage": "pt-BR",
         "datePublished": d["pub"], "dateModified": d["rev"], "mainEntityOfPage": url,
         "image": f"{SITE}/img/capas/{slug}.jpg", "author": r5.PERSON, "publisher": r5.ORG},
        r5.crumbs_ld(("Início", f"{SITE}/"), ("Artigos", f"{SITE}/artigos/"), (d["title"], url)),
        r5.faq_ld(d["faq"])]}
    rel = [r5.card("credito-de-cbs-e-ibs-como-funciona", "credito", "Crédito", "Crédito de CBS e IBS: como funciona", "Ler artigo"),
           r5.card("contratos-longo-prazo-reforma-tributaria-clausulas", "contratos", "Contratos", "Contratos de longo prazo: o que revisar", "Ler artigo"),
           r5.card("adiamento-reforma-tributaria-cbs-ibs-marco-2027", "rt", "Reforma Tributária", "Adiamento da CBS e do IBS: o que já foi decidido", "Ler artigo")]
    if existe(outro):
        rel.insert(0, r5.card(outro["slug"], "preco", "Setor rural", outro["h1"], f"{outro['leitura']} de leitura"))
    body = (
        f'<main><nav class="crumbs"><a href="{SITE}/">Início</a> › <a href="{SITE}/artigos/">Artigos</a> › {d["crumb"]}</nav><article>'
        f'<h1>{d["h1"]}</h1><p class="meta">Por <a href="{SITE}/sobre/">Marcos Soléo</a>, consultor empresarial · Publicado em {d["pub_br"]} · {d["leitura"]} de leitura</p>'
        + r5.cover(slug, d["alt"]) + f'<p class="lead">{d["lead"]}</p>' + d["corpo"]()
        + "<h2>Como a Soléo Consultoria Empresarial ajuda</h2>"
        "<p>Reunimos consultoria jurídica, contábil e administrativa no mesmo atendimento, em conjunto com o contador que já cuida da operação. No setor rural, isso significa analisar em conjunto a nota, o contrato, o crédito e a organização da família.</p>"
        f'<p>Veja também as páginas para {A}/reforma-tributaria-por-setor/produtores-rurais-pj/">produtores rurais</a>, {A}/reforma-tributaria-por-setor/cooperativas-agro/">cooperativas</a>, {A}/reforma-tributaria-por-setor/laticinios/">laticínios</a> e {A}/reforma-tributaria-por-setor/frigorificos/">frigoríficos</a>.</p>'
        + r5.ad("6022356477") + r5.faq_html(d["faq"])
        + f'<div class="cta"><h2>{d["cta_h"]}</h2><p>{d["cta_p"]} A triagem e a primeira reunião, de 50 minutos, são sem custo e sem compromisso. O parecer vem por proposta, depois dessa conversa.</p>'
        "<p><b>É contador?</b> Fale conosco sobre a sua carteira: quais produtores precisam decidir agora e quais documentos pedir.</p>"
        f'<a class="btn" href="{wa(d["cta_wa"])}" target="_blank" rel="noopener">Agendar triagem pelo WhatsApp</a></div>'
        '<div class="cta"><h2>Aula gratuita em 17/02, às 14h: Impactos da Reforma Tributária no Produtor Rural</h2><p>As decisões antes de 1º de março, para contadores com clientes rurais, cooperativas, cerealistas, laticínios e frigoríficos. Online, com gravação. Envie a sua dúvida: os casos enviados podem ser analisados na aula, sem identificar ninguém.</p>'
        f'<a class="btn" href="{wa("Olá, Soléo! Quero participar da aula Impactos da Reforma Tributária no Produtor Rural, em 17/02 às 14h.")}" target="_blank" rel="noopener">Quero participar da aula</a></div>'
        '<section class="rel"><h2>Leia também</h2><div class="cards">' + "".join(rel) + '</div></section><section class="src"><h2>Fontes</h2><ul>'
        + "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for u, t in d["fontes"])
        + f'</ul><p class="note">Conteúdo informativo, com normas conferidas em {CONF}. Não substitui a análise do caso concreto com o contador da operação. Regras e prazos podem mudar por novos atos. <a href="{SITE}/sobre/#politica-editorial">Política editorial</a>.</p></section></article></main>')
    h = r5.head(d["title"], d["desc"], url, f"{SITE}/img/capas/{slug}.jpg", "article", ld, ads=True)
    h = re.sub(r"(<head[^>]*>)", lambda m: m.group(1) + r6.ADS_CSS, h, count=1)
    t = h + body + r5.FOOTER
    if 'class="autores"' not in t:
        i = t.rfind("<footer")
        t = t[:i] + r6.autores_html() + t[i:]
        css = re.search(r'<style id="r6-aut">.*?</style>', r5.FONTE_TEMPLATE.read_text(encoding="utf-8"), re.S).group(0)
        t = t.replace("</head>", css + "</head>", 1)
    r5.write(f"artigos/{slug}/index.html", t)
    r8.patch(ROOT / f"artigos/{slug}/index.html")


def indices(d):
    url, slug = f"{SITE}/artigos/{d['slug']}/", d["slug"]
    p = ROOT / "artigos/index.html"
    h = p.read_text(encoding="utf-8")
    if url not in h:
        c = (f'<a class="card ci" href="{url}"><img src="/img/capas/{slug}-640.webp" srcset="/img/capas/{slug}-640.webp 640w, /img/capas/{slug}.webp 1200w" '
             'sizes="(max-width:700px) 100vw, 380px" width="1200" height="630" alt="" loading="lazy" decoding="async"><span class="ct"><span class="chip preco">Setor rural</span>'
             f'<h2>{d["h1"]}</h2><span class="desc">{d["desc"]}</span><span class="rtime">{d["leitura"]} de leitura →</span></span></a>')
        m = '<div class="cards" style="margin-top:26px">'
        assert m in h
        i = h.index("</a>", h.index(m)) + 4
        h = h[:i] + c + h[i:]

        def ld(mm):
            x = json.loads(mm.group(1))
            for n in x.get("@graph", [x]):
                il = n.get("mainEntity") if isinstance(n, dict) else None
                if isinstance(il, dict) and il.get("@type") == "ItemList":
                    e = il["itemListElement"]
                    e.append({"@type": "ListItem", "position": len(e) + 1, "url": url, "name": d["title"]})
            return '<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + "</script>"
        p.write_text(re.sub(r'<script type="application/ld\+json">(.*?)</script>', ld, h, flags=re.S), encoding="utf-8")
    p = ROOT / "sitemap.xml"
    s = p.read_text(encoding="utf-8")
    if url not in s:
        p.write_text(s.replace("</urlset>", f"<url><loc>{url}</loc><lastmod>{d['rev']}</lastmod><changefreq>monthly</changefreq><priority>0.7</priority><image:image><image:loc>{SITE}/img/capas/{slug}.jpg</image:loc></image:image></url>\n</urlset>"), encoding="utf-8")
    p = ROOT / "llms.txt"
    t = p.read_text(encoding="utf-8")
    if url not in t:
        i = t.index("\n", t.index(r5.IMOVEIS_URL)) + 1
        p.write_text(t[:i] + f"- [{d['h1']}]({url}): {d['llms']}.\n" + t[i:], encoding="utf-8")


if __name__ == "__main__":
    if QUAL not in ("nota", "cnpj"):
        sys.exit(__doc__)
    d, outro = (NOTA, CNPJ) if QUAL == "nota" else (CNPJ, NOTA)
    page(d, outro)
    indices(d)
