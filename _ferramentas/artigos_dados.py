#!/usr/bin/env python3
"""Artigos das pautas de busca (Ubersuggest, 22/12/2026): holding familiar, registro de marca,
reforma tributária 2027, planejamento tributário 2027 e Pix.
Uso: python3 artigos_dados.py <repo>   (depois de round5 a round8 e antes do round9; idempotente)
Capas: python3 covers_r5.py img/capas <slug>. Reconferir as fontes a cada revisão.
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
PUBLICADO = REVISADO = "2026-12-22"
REV_BR = "22/12/2026"
a = f'<a href="{SITE}'
ADIAMENTO = f'{a}/artigos/adiamento-reforma-tributaria-cbs-ibs-marco-2027/">'

CSS = """<style id="artd">.prox{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px;margin:20px 0}.prox>div{background:#fbf7ec;border:1px solid #ead7a6;border-radius:6px;padding:18px 20px}.prox h3{margin:0 0 6px;font-size:19px}.prox p{margin:0 0 8px}.prox a{display:inline-block;padding:10px 0;font-weight:700}
.resp{background:#fff;border:1px solid var(--line);border-left:4px solid var(--gold);border-radius:6px;padding:16px 20px;margin:18px 0}.resp p{margin:0}
.passos{counter-reset:p;list-style:none;padding:0;margin:18px 0;display:grid;gap:12px}.passos>li{counter-increment:p;position:relative;background:#fff;border:1px solid var(--line);border-radius:6px;padding:14px 18px 14px 60px}.passos>li::before{content:counter(p);position:absolute;left:16px;top:13px;width:30px;height:30px;border-radius:50%;background:#0b1d40;color:#fff;font-weight:700;display:grid;place-items:center;font-size:15px}.passos b{display:block;margin-bottom:2px}</style>"""


def pitch(tema):
    return (
        f"<h2>Como podemos ajudar</h2><p>{tema} Na Soléo Consultoria Empresarial, o jurídico, o contábil e o administrativo olham o caso na mesma conversa, e o seu contador participa.</p>"
        '<div class="prox"><div><h3>Para empresas e famílias empresárias</h3><p>A primeira conversa é sem custo e sem compromisso: triagem de 5 minutos pelo WhatsApp e reunião online de 50 minutos, que termina com as três prioridades do caso. O parecer escrito, com prazos e base legal, é contratado por proposta e sai em até 3 dias úteis.</p>'
        f'{a}/servicos/">Ver os serviços para empresas</a></div>'
        "<div><h3>Para escritórios contábeis</h3><p>Retaguarda técnica mensal, com canal para dúvidas, nota técnica por caso e reunião de atualização. O cliente continua sendo do escritório.</p>"
        f'{a}/servicos/">Conhecer a retaguarda técnica</a></div></div>'
    )


def cta(msg, txt):
    return (
        f'<div class="cta"><p>{txt}</p><a class="btn" href="{wa(msg)}" target="_blank" rel="noopener" data-ev="wa_artigo">'
        "Fale conosco no WhatsApp</a></div>"
    )


def fontes(lst):
    return (
        '<section class="src"><h2>Fontes</h2><ul>'
        + "".join(
            f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>'
            for u, t in lst
        )
        + f'</ul><p class="note">Conteúdo informativo, revisado em {REV_BR}. Não substitui a análise do caso. <a href="{SITE}/sobre/#politica-editorial">Política editorial</a>.</p></section>'
    )


def leia(*cards):
    return (
        '<section class="rel"><h2>Leia também</h2><div class="cards">'
        + "".join(r5.card(*c) for c in cards)
        + "</div></section>"
    )


# ---------------------------------------------------------------- 1. holding familiar
HOLD = dict(
    slug="holding-familiar-o-que-e-como-funciona",
    atual="23/12/2026",
    chip=("consult", "Holding"),
    min=9,
    crumb="Holding familiar",
    title="Holding familiar: o que é, como funciona e quando compensa",
    h1="Holding familiar: o que é, como funciona e quando vale a pena em 2027",
    desc="O que é holding familiar, como funciona a doação de quotas, o que mudou no ITCMD com a LC 227/2026 e nos dividendos, e quando a holding ainda compensa.",
    alt="Casa e prédio dentro de um escudo dourado, com quotas passando para a próxima geração",
    llms="o que é, passo a passo, mudanças de 2026 (ITCMD, dividendos, CBS e IBS na locação) e quando compensa.",
    faq=[
        (
            "O que é holding familiar, em poucas palavras?",
            "É uma empresa criada para ser dona dos bens da família, como imóveis, participações em outras empresas e investimentos. Os pais transferem os bens para a holding, recebem quotas e depois doam as quotas aos herdeiros, em geral com usufruto.",
        ),
        (
            "Holding familiar ainda vale a pena em 2027?",
            "Vale quando o objetivo é organizar a sucessão, a administração dos bens e as regras entre herdeiros. Deixou de ser um atalho para pagar menos ITCMD: a LC 227/2026 manda calcular o imposto sobre o valor de mercado das quotas, com piso no patrimônio líquido ajustado.",
        ),
        (
            "Quanto custa abrir uma holding familiar?",
            "Depende do número de bens, do estado e dos impostos da operação. Entram na conta: registro na junta comercial, ITBI sobre o valor que passar do capital integralizado, ITCMD na doação das quotas, imposto de renda se os bens forem transferidos acima do valor declarado, e a contabilidade mensal da nova empresa.",
        ),
        (
            "Holding familiar protege o patrimônio de dívidas?",
            "Não funciona como blindagem. Se a transferência for feita para fugir de credores, ela pode ser anulada como fraude, e a Justiça pode alcançar os bens da holding pela desconsideração da personalidade jurídica. O que protege de verdade são as cláusulas da doação e manter os bens separados da operação da empresa.",
        ),
        (
            "Qual a diferença entre holding familiar e holding patrimonial?",
            "Os termos são usados quase como sinônimos. Holding patrimonial costuma indicar a empresa que guarda e aluga bens; holding familiar destaca o objetivo de sucessão. Muitas estruturas fazem as duas coisas.",
        ),
    ],
    fontes=[
        (
            "https://www.machadomeyer.com.br/inteligencia-juridica/planejamento-patrimonial-e-sucessorio/itcmd-principais-mudancas-trazidas-pela-lc-227-26",
            "ITCMD: principais mudanças da LC 227/2026 (Machado Meyer)",
        ),
        (
            "https://www.migalhas.com.br/depeso/455825/a-holding-familiar-ainda-vale-a-pena-em-2026",
            "A holding familiar ainda vale a pena em 2026? (Migalhas, 19/5/2026)",
        ),
        (
            "https://legis.senado.leg.br/norma/41758136/publicacao/41762089",
            "Lei 15.270/2025, tributação de lucros e dividendos (Senado)",
        ),
        (
            "https://www.migalhas.com.br/depeso/465622/ibs-e-cbs-os-impactos-na-locacao-por-holding-patrimoniais",
            "IBS e CBS: impactos na locação por holdings patrimoniais (Migalhas)",
        ),
        (
            "https://noticias.iob.com.br/itcmd-na-reforma-tributaria/",
            "ITCMD na reforma tributária (IOB)",
        ),
    ],
)
HOLD["body"] = (
    '<div class="resp"><p><b>Resposta curta:</b> holding familiar é uma empresa que fica com os bens da família. Os pais transferem imóveis e participações para ela, recebem quotas e doam as quotas aos filhos, em geral com usufruto. Serve para organizar a sucessão e a administração. Desde a LC 227/2026, não serve mais para reduzir a base do ITCMD.</p></div>'
    "<h2>O que é holding familiar</h2>"
    "<p>Holding vem do inglês <i>to hold</i>, segurar. É uma empresa, quase sempre limitada, que guarda os bens da família, como imóveis, quotas de outras empresas e aplicações. Em vez de cada imóvel estar no nome de uma pessoa, todos ficam na empresa, e a família passa a ter quotas dela.</p>"
    "<p>A partir daí, a sucessão deixa de ser feita imóvel por imóvel. Os pais doam as quotas aos herdeiros enquanto estão vivos, definem no contrato social quem administra e em quais condições alguém pode vender a sua parte. O que foi doado em vida não entra em inventário.</p>"
    '<h2>Como funciona, passo a passo</h2><ol class="passos">'
    "<li><b>Diagnóstico do patrimônio e dos objetivos</b>Lista de bens, estado de cada um, dívidas, herdeiros, regime de casamento e o que a família quer resolver: sucessão, aluguel, empresa operacional ou tudo junto.</li>"
    "<li><b>Contrato social com regras de família</b>Tipo de sociedade, administração, quórum para vender imóvel, entrada de cônjuges, saída de herdeiro e distribuição de lucros.</li>"
    "<li><b>Transferência dos bens (integralização)</b>Os imóveis entram pelo valor da declaração de imposto de renda ou por valor maior, com efeito no ganho de capital. O ITBI não incide sobre o valor usado para formar o capital, e em 19/10/2026 o STF decidiu que isso vale também para empresa de atividade imobiliária (Tema 1.348). O que exceder o capital integralizado paga imposto (Tema 796), e a operação simulada perde a proteção.</li>"
    "<li><b>Doação das quotas</b>Com reserva de usufruto e cláusulas de inalienabilidade, impenhorabilidade, incomunicabilidade e reversão. É aqui que o ITCMD é pago.</li>"
    "<li><b>Acordo de sócios e governança</b>Regras para decisões, conflitos, prestação de contas e entrada da próxima geração na gestão.</li>"
    "<li><b>Rotina contábil e fiscal</b>A holding é uma empresa: tem contabilidade, declarações e, se aluga imóveis, emite nota e recolhe tributos.</li></ol>"
    + r5.ad("2386684593")
    + "<h2>O que a holding resolve e o que ela não resolve</h2>"
    "<table><thead><tr><th>Objetivo</th><th>A holding ajuda?</th><th>Por quê</th></tr></thead><tbody>"
    "<tr><td>Evitar inventário</td><td>Sim, para as quotas doadas</td><td>O que continuar no nome dos pais vai a inventário.</td></tr>"
    "<tr><td>Evitar conflito entre herdeiros</td><td>Sim</td><td>As regras ficam no contrato social e no acordo de sócios, escritas antes do conflito.</td></tr>"
    "<tr><td>Pagar menos ITCMD</td><td>Não mais pela base contábil</td><td>A LC 227/2026 manda usar o valor de mercado das quotas.</td></tr>"
    "<tr><td>Pagar menos imposto no aluguel</td><td>Depende da conta</td><td>Pessoa física paga até 27,5% de IR. Na holding entram IRPJ, CSLL, CBS e IBS, e os dividendos acima de R$ 50 mil por mês têm retenção.</td></tr>"
    "<tr><td>Proteger de dívidas</td><td>Não como blindagem</td><td>Transferência para fugir de credor pode ser anulada.</td></tr></tbody></table>"
    "<h2>O que mudou em 2026 e o que vale em 2027</h2>"
    "<h3>ITCMD: valor de mercado e alíquota progressiva</h3>"
    "<p>A LC 227/2026, publicada em janeiro, regulamentou o ITCMD depois da Emenda 132. Os pontos que afetam a holding:</p><ul>"
    "<li><b>Alíquota progressiva obrigatória</b> em todos os estados, com teto de 8% fixado pelo Senado.</li>"
    "<li><b>Base de cálculo das quotas:</b> valor de mercado, apurado por método técnico como o fluxo de caixa descontado. O mínimo é o patrimônio líquido com ativos e passivos ajustados a valor de mercado. Acaba a doação pelo valor contábil dos imóveis.</li>"
    "<li><b>Doações sucessivas</b> entre as mesmas pessoas podem ser somadas dentro de um prazo que cada estado vai definir, para aplicar a faixa progressiva sobre o total.</li>"
    "<li><b>Vigência:</b> as leis estaduais publicadas em 2026 só produzem efeitos a partir de 2027. Cada estado tem o seu calendário; vale conferir a lei do estado antes de doar.</li></ul>"
    "<h3>Dividendos: retenção de 10% acima de R$ 50 mil por mês</h3>"
    "<p>Pela Lei 15.270/2025, desde janeiro de 2026 a empresa retém 10% de imposto de renda sobre lucros e dividendos que passam de R$ 50 mil por mês para a mesma pessoa física. Quem recebe mais de R$ 600 mil por ano entra no imposto mínimo, que chega a 10% a partir de R$ 1,2 milhão. Na holding que distribui aluguel aos sócios, a forma e o ritmo da distribuição passam a fazer diferença.</p>"
    "<h3>CBS e IBS no aluguel</h3>"
    f'<p>A holding que aluga imóveis é contribuinte da CBS e do IBS, com redutor de 70% na alíquota (art. 261 da LC 214/2025). A pessoa física só entra se, no ano anterior, tiver receita de aluguel acima de R$ 240 mil e mais de três imóveis alugados. A cobrança da CBS começa em 1º de março de 2027, por acordo homologado no STF que ainda depende do plenário ({ADIAMENTO}veja o adiamento</a>). As contas por tipo de imóvel estão no {a}/artigos/reforma-tributaria-aluguel-venda-imoveis/">guia de aluguel e venda de imóveis</a>.</p>'
    "<h2>Quando vale a pena</h2><ul>"
    "<li>Há imóveis ou participações em empresas que somam um patrimônio relevante para a família.</li>"
    "<li>Há mais de um herdeiro, ou herdeiros com perfis e interesses diferentes.</li>"
    "<li>A família tem empresa operacional e precisa definir quem vai sucedê-la.</li>"
    "<li>Há bens em mais de um estado, o que hoje significa mais de um inventário.</li>"
    "<li>Os aluguéis geram receita que justifica uma empresa com contabilidade própria.</li></ul>"
    "<h2>Quando não vale</h2><ul>"
    "<li>O patrimônio é um imóvel residencial e alguns investimentos: um testamento ou a doação direta costumam bastar.</li>"
    "<li>O único objetivo é escapar de dívidas.</li>"
    "<li>Ninguém na família vai manter a rotina de empresa: contas separadas, atas e contabilidade em dia.</li></ul>"
    "<h2>Erros comuns</h2><ol>"
    "<li>Integralizar imóveis por valor acima do capital e pagar ITBI sobre a diferença.</li>"
    "<li>Doar quotas sem cláusulas de usufruto, inalienabilidade e reversão.</li>"
    "<li>Usar contrato social padrão, sem regras de família.</li>"
    "<li>Misturar a conta da holding com a dos sócios.</li>"
    "<li>Esperar a lei do estado sem fazer a conta do ITCMD antes e depois.</li></ol>"
    + pitch(
        "Antes de abrir qualquer empresa, fazemos a conta com e sem a holding e mostramos as duas para a família."
    )
    + f'<p>Veja também a área de {a}/areas-de-atuacao/holding-e-sucessao/">holding familiar e sucessão patrimonial</a> e o que a reforma muda para {a}/reforma-tributaria-por-setor/holdings/">holdings e participações</a>.</p>'
    + r5.ad("6022356477")
    + cta(
        "Olá! Li o artigo sobre holding familiar e quero entender se faz sentido para a minha família.",
        "Quer saber se a holding faz sentido para o seu patrimônio? Envie uma mensagem com os bens e os herdeiros envolvidos.",
    )
)
HOLD["leia"] = [
    (
        "reforma-tributaria-aluguel-venda-imoveis",
        "preco",
        "Setor",
        "Reforma tributária no aluguel e na venda de imóveis",
        "Ler artigo",
    ),
    (
        "planejamento-tributario-2027-empresas",
        "consult",
        "Tributário",
        "Planejamento tributário para 2027",
        "Ler artigo",
    ),
    (
        "cursos-gratuitos-reforma-tributaria-gestao",
        "tool",
        "Cursos",
        "10 cursos gratuitos para empresários",
        "Ler artigo",
    ),
]

# ---------------------------------------------------------------- 2. registro de marca
MARCA = dict(
    slug="registro-de-marca-no-inpi-passo-a-passo",
    chip=("contratos", "Marcas"),
    min=8,
    crumb="Registro de marca no INPI",
    title="Registro de marca no INPI: passo a passo e prazos",
    atual="24/12/2026",
    h1="Registro de marca no INPI: passo a passo, prazos e erros que custam o nome",
    desc="Como registrar marca no INPI: busca prévia, classe, taxa, pedido no e-Marcas, oposição, exame e certificado, com prazos oficiais e desconto para ME e EPP.",
    alt="Selo de marca registrada sobre um certificado com carimbo",
    llms="busca, classe, taxa, pedido, oposição, exame, certificado, prazos e erros comuns.",
    faq=[
        (
            "Quanto tempo demora o registro de marca no INPI?",
            "O INPI estima cerca de 18 meses para pedidos sem oposição e 22 meses para pedidos com oposição, até a decisão. Depois da concessão, o certificado fica disponível para download.",
        ),
        (
            "Quem pode registrar uma marca?",
            "Pessoas físicas e jurídicas. A pessoa física precisa exercer, de forma lícita, a atividade ligada aos produtos ou serviços da marca. MEI, microempresa e empresa de pequeno porte têm desconto de 50% nas taxas.",
        ),
        (
            "Ter CNPJ ou domínio na internet garante a marca?",
            "Não. O nome empresarial na junta comercial e o domínio protegem outras coisas. O direito de uso exclusivo da marca em todo o país vem do registro no INPI, na classe dos produtos ou serviços.",
        ),
        (
            "O registro vale para sempre?",
            "Vale por 10 anos a partir da concessão e pode ser prorrogado por períodos iguais. A prorrogação é pedida no último ano de vigência. Se a marca ficar 5 anos sem uso, qualquer interessado pode pedir a caducidade.",
        ),
        (
            "E se alguém já usa uma marca parecida?",
            "Quem usa a marca de boa-fé há pelo menos 6 meses antes do pedido de outra pessoa tem direito de precedência. Por isso a busca prévia e o pedido cedo importam tanto.",
        ),
    ],
    fontes=[
        (
            "https://www.gov.br/pt-br/servicos/solicitar-o-registro-de-marca-de-produto-ou-servico",
            "Solicitar o registro de marca (gov.br, INPI)",
        ),
        (
            "https://www.gov.br/inpi/pt-br/plataforma-integrada-de-atendimento/arquivos/documentos/etapas-para-pedido-de-registro-de-marca.pdf",
            "Etapas para pedido de registro de marca (INPI, PDF)",
        ),
        (
            "https://www.gov.br/inpi/pt-br/servicos/marcas/arquivos/guia-basico/Guiabsicodemarcas.pdf",
            "Guia básico de marcas (INPI, PDF)",
        ),
        (
            "https://www.gov.br/pt-br/servicos/apresentar-oposicao-a-pedido-de-registro-de-marca",
            "Apresentar oposição a pedido de marca (gov.br)",
        ),
        (
            "https://www.planalto.gov.br/ccivil_03/leis/l9279.htm",
            "Lei 9.279/1996, Lei da Propriedade Industrial",
        ),
    ],
)
MARCA["body"] = (
    '<div class="resp"><p><b>Resposta curta:</b> faça a busca no INPI, escolha a classe dos produtos ou serviços, pague a taxa (GRU), envie o pedido pelo e-Marcas e acompanhe a Revista da Propriedade Industrial. O INPI estima 18 meses sem oposição e 22 com oposição. O registro vale 10 anos e pode ser prorrogado.</p></div>'
    "<h2>Por que registrar a marca</h2>"
    "<p>Sem registro, a empresa usa o nome mas não é dona dele. Outra pessoa pode registrá-lo primeiro e pedir que você pare de usar, inclusive no site, na fachada e nas redes. O registro no INPI dá o direito de uso exclusivo em todo o país, no ramo dos produtos ou serviços escolhidos.</p>"
    "<p>CNPJ, nome na junta comercial e domínio de internet não substituem o registro. São proteções diferentes, e só a da marca impede o concorrente de vender com o mesmo nome.</p>"
    '<h2>Passo a passo do registro</h2><ol class="passos">'
    "<li><b>Busca prévia</b>Pesquise no BuscaWeb do INPI marcas iguais ou parecidas na mesma classe e em classes próximas. Não é obrigatória, mas é a etapa que mais evita indeferimento.</li>"
    "<li><b>Classe e especificação</b>O INPI usa a Classificação de Nice, com 45 classes: 34 de produtos e 11 de serviços. A lista de itens pode ser pré-aprovada ou de livre preenchimento; a pré-aprovada tem taxa menor.</li>"
    "<li><b>Forma da marca</b>Nominativa (só o nome), figurativa (só o desenho), mista (nome com desenho) ou tridimensional. A mista protege o conjunto; quem quer proteger o nome em qualquer letra registra também a nominativa.</li>"
    "<li><b>Cadastro e taxa</b>Cadastro no e-INPI e emissão da GRU. MEI, ME e EPP têm desconto de 50% em vários serviços. Os valores estão na tabela oficial de retribuições.</li>"
    "<li><b>Pedido no e-Marcas</b>Preenchimento com dados do titular, número da GRU, imagem da marca, se houver, e especificação dos produtos ou serviços.</li>"
    "<li><b>Publicação e oposição</b>O pedido é publicado na Revista da Propriedade Industrial (RPI). Terceiros têm 60 dias para apresentar oposição, e o titular pode responder.</li>"
    "<li><b>Exame de mérito e decisão</b>O INPI verifica se a marca pode ser registrada e se conflita com outras. Pode haver exigência, a ser cumprida no prazo, e cabe recurso de indeferimento em 60 dias.</li>"
    "<li><b>Concessão e certificado</b>Deferido o pedido, o INPI concede o registro automaticamente e emite o certificado, sem cobrar nova taxa. O certificado é baixado pelo BuscaWeb.</li></ol>"
    + r5.ad("2386684593")
    + "<h2>Prazos que você precisa acompanhar</h2>"
    "<table><thead><tr><th>Etapa</th><th>Prazo</th></tr></thead><tbody>"
    "<tr><td>Oposição de terceiros, após a publicação</td><td>60 dias</td></tr>"
    "<tr><td>Decisão, sem oposição (estimativa do INPI)</td><td>cerca de 18 meses</td></tr>"
    "<tr><td>Decisão, com oposição (estimativa do INPI)</td><td>cerca de 22 meses</td></tr>"
    "<tr><td>Recurso contra indeferimento</td><td>60 dias</td></tr>"
    "<tr><td>Vigência do registro</td><td>10 anos, prorrogáveis</td></tr>"
    "<tr><td>Pedido de prorrogação</td><td>no último ano de vigência</td></tr>"
    "<tr><td>Caducidade por falta de uso</td><td>após 5 anos sem uso</td></tr></tbody></table>"
    '<p class="note">Prazos conforme a Lei 9.279/1996 e as páginas do INPI consultadas em '
    + REV_BR
    + ". Os prazos contam da publicação na RPI.</p>"
    "<h2>Erros que fazem perder o nome</h2><ol>"
    "<li><b>Registrar só o logotipo.</b> Se o desenho mudar, a proteção do nome fica fraca.</li>"
    "<li><b>Escolher a classe errada.</b> A marca fica protegida num ramo em que a empresa não atua.</li>"
    '<li><b>Nome descritivo ou genérico.</b> "Contabilidade Rápida" para um escritório contábil tende a ser indeferido.</li>'
    "<li><b>Registrar no nome do sócio, não da empresa,</b> sem contrato de licença. Na saída do sócio, a marca vai junto.</li>"
    "<li><b>Não acompanhar a RPI.</b> Uma exigência sem resposta no prazo arquiva o pedido.</li>"
    "<li><b>Deixar de usar a marca.</b> Depois de 5 anos sem uso, ela pode ser declarada caduca.</li></ol>"
    "<h2>Depois do registro</h2>"
    f'<p>Você pode licenciar a marca, vender, dar em garantia, e ela conta no valor da empresa numa venda. Mas capriche no contrato de licença, de franquia ou de cessão, que em vários casos ainda precisa ser anotado no INPI. Veja a área de {a}/areas-de-atuacao/contratos-empresariais/">contratos empresariais</a>.</p>'
    + pitch(
        "Fazemos a busca, escolhemos a classe, acompanhamos o pedido e, com o registro na mão, cuidamos dos contratos de licença e franquia."
    )
    + f'<p>Veja a área de {a}/areas-de-atuacao/marcas-e-propriedade-intelectual/">marcas e propriedade intelectual</a>.</p>'
    + r5.ad("6022356477")
    + cta(
        "Olá! Li o artigo sobre registro de marca no INPI e quero registrar a marca da minha empresa.",
        "Quer registrar a marca da sua empresa? Envie o nome, o logotipo e o que a empresa vende.",
    )
)
MARCA["leia"] = [
    (
        "contratos-longo-prazo-reforma-tributaria-clausulas",
        "contratos",
        "Contratos",
        "Cláusulas para contratos de longo prazo",
        "Ler artigo",
    ),
    (
        "holding-familiar-o-que-e-como-funciona",
        "consult",
        "Holding",
        "Holding familiar: o que é e como funciona",
        "Ler artigo",
    ),
    (
        "cursos-gratuitos-reforma-tributaria-gestao",
        "tool",
        "Cursos",
        "10 cursos gratuitos para empresários",
        "Ler artigo",
    ),
]

# ---------------------------------------------------------------- 3. reforma 2027
RT27 = dict(
    slug="reforma-tributaria-2027-o-que-muda",
    atual="23/12/2026",
    chip=("consult", "Reforma Tributária"),
    min=7,
    crumb="Reforma tributária 2027",
    title="Reforma tributária 2027: o que muda na empresa, mês a mês",
    h1="Reforma tributária em 2027: o que muda para a sua empresa, mês a mês",
    desc="Reforma tributária em 2027: CBS no lugar de PIS e Cofins em março, IPI zerado, Imposto Seletivo, opção do Simples e split payment. O calendário e o que fazer.",
    alt="Linha do tempo de 2027 com março em destaque",
    llms="calendário de 2027 mês a mês, o que não muda e o que fazer até 28 de fevereiro.",
    faq=[
        (
            "O que muda na reforma tributária em 2027?",
            "A CBS substitui o PIS e a Cofins, o IPI vai a zero (salvo produtos com industrialização incentivada na Zona Franca de Manaus) e começa o Imposto Seletivo. Depois do acordo homologado no STF em 21/12/2026, a data passou de 1º de janeiro para 1º de março de 2027.",
        ),
        (
            "O ICMS e o ISS acabam em 2027?",
            "Não. Em 2027 o ICMS e o ISS continuam como hoje. O IBS fica em 0,1% e substitui os dois aos poucos, de 2029 a 2032. Os dois deixam de existir em 2033.",
        ),
        (
            "Qual é a alíquota da CBS em 2027?",
            "A alíquota de referência fixada pelo Senado é de 10,5%. Em 2027 a CBS é cobrada com 0,1 ponto a menos, 10,4%, porque o IBS fica em 0,1%. Setores com redução pagam 40% ou 70% menos, conforme a lei.",
        ),
        (
            "Empresa do Simples Nacional muda alguma coisa em 2027?",
            "Quem fica no DAS continua pagando como hoje. A novidade é poder recolher CBS e IBS fora do DAS, no regime regular, para que o cliente empresa aproveite o crédito. A janela para o segundo semestre vai de 1º a 31 de março de 2027.",
        ),
    ],
    fontes=[
        ("https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/setembro/simples-nacional-2027-entenda-os-novos-prazos-e-faca-sua-escolha-com-consciencia-e-tranquilidade", "Simples Nacional 2027: novos prazos (Receita Federal)"),
        (
            "https://www.mobills.com.br/noticias/receita-explica-se-o-pix-vai-ser-taxado-em-2027/",
            "Receita explica o split payment e a primeira fase (18/12/2026)",
        ),
        (
            "https://istoedinheiro.com.br/reforma-tributaria-governo-regulamenta-cobranca-da-cbs-e-do-ibs",
            "Governo regulamenta a cobrança da CBS e do IBS (IstoÉ Dinheiro, 30/4/2026)",
        ),
        (
            "https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm",
            "Lei Complementar 214/2025",
        ),
    ],
)
RT27["body"] = (
    '<div class="resp"><p><b>Resposta curta:</b> 2027 é o primeiro ano de cobrança da reforma. Em 1º de março, a CBS substitui o PIS e a Cofins, o IPI vai a zero e começa o Imposto Seletivo. ICMS e ISS continuam. Janeiro e fevereiro seguem com as regras de 2026.</p></div>'
    f"<p>A data de 1º de março vem de acordo homologado no STF em 21/12/2026, que ainda depende de confirmação do plenário. O que está decidido e os cenários possíveis estão no artigo sobre o {ADIAMENTO}adiamento da reforma</a>. Este guia mostra o ano inteiro, do ponto de vista de quem toca a empresa.</p>"
    "<h2>2027, mês a mês</h2>"
    "<table><thead><tr><th>Quando</th><th>O que acontece</th><th>O que a empresa faz</th></tr></thead><tbody>"
    "<tr><td>Janeiro</td><td>Regras de 2026: PIS, Cofins, IPI, ICMS e ISS. CBS e IBS aparecem na nota com 10,4% e 0,1%, sem cobrança.</td><td>Escolher lucro presumido ou real, que se define no primeiro pagamento do ano. O prazo para entrar no Simples em 2027 terminou em 15/10/2026.</td></tr>"
    "<tr><td>Fevereiro</td><td>Último mês com PIS e Cofins.</td><td>Tabela de preço de março pronta, sistema reprogramado, cadastro de produtos revisado.</td></tr>"
    "<tr><td>1º de março</td><td>CBS a 10,4% no lugar de PIS e Cofins. IBS a 0,1%. IPI zero, salvo Zona Franca. Imposto Seletivo começa.</td><td>Emitir nota com CBS e IBS, aplicar o preço novo, registrar os créditos das compras.</td></tr>"
    "<tr><td>1º a 31 de março</td><td>Janela para a empresa do Simples escolher recolher CBS e IBS fora do DAS no segundo semestre.</td><td>Fazer a conta com os clientes que são empresas e pedem crédito.</td></tr>"
    "<tr><td>Março e abril</td><td>PIS e Cofins de fevereiro vencem no mesmo período em que a CBS de março começa a contar.</td><td>Reservar caixa para os dois.</td></tr>"
    "<tr><td>Segundo semestre</td><td>Primeira fase do split payment, opcional, só entre empresas, segundo a Receita.</td><td>Conversar com banco e maquininha; projetar o efeito no capital de giro.</td></tr>"
    "<tr><td>Dezembro</td><td>Fechamento do primeiro ano de CBS.</td><td>Revisar margens, créditos e o regime de 2028.</td></tr></tbody></table>"
    + r5.ad("2386684593")
    + "<h2>O que não muda em 2027</h2><ul>"
    "<li><b>ICMS e ISS</b> continuam com as regras e alíquotas atuais. A troca pelo IBS começa em 2029.</li>"
    "<li><b>DAS do Simples Nacional</b> continua igual para quem não optar pelo regime regular.</li>"
    "<li><b>Imposto de renda e CSLL</b> não são da reforma do consumo. As mudanças de 2026 vieram de outras leis, como a dos dividendos.</li></ul>"
    "<h2>As três mudanças que mais pesam no caixa</h2>"
    '<h3>1. Preço</h3><p>A CBS é cobrada "por fora": o valor aparece separado na nota. O preço de venda precisa ser refeito sem PIS e Cofins e com CBS. O '
    f'{a}/artigos/como-precificar-com-cbs-e-ibs/">método de precificação com CBS e IBS</a> mostra a conta.</p>'
    "<h3>2. Crédito</h3><p>A CBS paga nas compras vira crédito quase sempre, inclusive em itens que hoje não dão crédito de PIS e Cofins. Para isso, o fornecedor precisa destacar o imposto na nota. Veja "
    f'{a}/artigos/credito-de-cbs-e-ibs-como-funciona/">como funciona o crédito</a>.</p>'
    '<h3>3. Contratos</h3><p>Contratos com reajuste em 1º de janeiro ou com preço "com todos os tributos inclusos" precisam de revisão. Há um '
    f'{a}/artigos/contratos-longo-prazo-reforma-tributaria-clausulas/">roteiro de cláusulas para contratos longos</a>.</p>'
    '<h2>O que fazer até 28 de fevereiro</h2><ol class="passos">'
    "<li><b>Cadastro</b>Revisar NCM, NBS e a classificação tributária de cada produto ou serviço no sistema.</li>"
    "<li><b>Preço</b>Montar a tabela de março sem PIS e Cofins e com CBS e IBS.</li>"
    "<li><b>Sistema e nota</b>Pedir ao fornecedor do sistema a confirmação, por escrito, de que a virada está programada para 1º de março.</li>"
    "<li><b>Contratos</b>Listar os contratos com cláusula de tributo e de reajuste e negociar os ajustes.</li>"
    "<li><b>Caixa</b>Projetar março e abril com PIS, Cofins e CBS no mesmo período.</li>"
    f'<li><b>Simples</b>Simular DAS e regime regular antes de a janela abrir. O {a}/simulador-cbs-ibs/">simulador de CBS e IBS</a> ajuda na primeira conta.</li></ol>'
    + f'<p>O que vem depois, de 2028 a 2033, está no {a}/artigos/cronograma-reforma-tributaria-2026-2033/">cronograma da reforma ano a ano</a>. O efeito por atividade está em {a}/reforma-tributaria-por-setor/">reforma tributária por setor</a>.</p>'
    + pitch(
        "Em março mudam o preço, o contrato, o sistema e o caixa, tudo junto. Revisamos os quatro com você antes, para o erro não aparecer na primeira nota."
    )
    + r5.ad("6022356477")
    + cta(
        "Olá! Li o artigo sobre a reforma tributária em 2027 e quero preparar a minha empresa para março.",
        "Quer chegar a 1º de março com preço, contratos e sistema prontos? Envie uma mensagem com a atividade da empresa.",
    )
)
RT27["leia"] = [
    (
        "adiamento-reforma-tributaria-cbs-ibs-marco-2027",
        "consult",
        "Reforma Tributária",
        "Adiamento: CBS e IBS em março de 2027",
        "Ler artigo",
    ),
    (
        "aliquota-cbs-ibs-2026-2027",
        "consult",
        "Reforma Tributária",
        "Alíquota da CBS e do IBS em 2026 e 2027",
        "Ler artigo",
    ),
    (
        "reforma-tributaria-simples-nacional-o-que-muda",
        "consult",
        "Simples",
        "Simples Nacional: o que muda",
        "Ler artigo",
    ),
]

# ---------------------------------------------------------------- 4. planejamento tributário
PLAN = dict(
    slug="planejamento-tributario-2027-empresas",
    atual="28/12/2026",
    chip=("consult", "Tributário"),
    min=8,
    crumb="Planejamento tributário 2027",
    title="Planejamento tributário 2027: o que revisar na empresa",
    h1="Planejamento tributário para 2027: 8 decisões para revisar antes de março",
    desc="Planejamento tributário em 2027: regime, CBS e IBS, crédito, preço, contratos, pró-labore e dividendos. O que revisar na empresa e em que ordem.",
    alt="Prancheta com lista de verificação e calculadora",
    llms="o que é, por que 2027 é diferente, 8 decisões e o calendário das opções.",
    faq=[
        (
            "O que é planejamento tributário?",
            "É escolher, entre os caminhos que a lei permite, o que gera menos imposto para a mesma operação, antes de ela acontecer. Não inclui esconder receita nem montar operação sem propósito real: isso é evasão ou simulação, e o Fisco pode desconsiderar.",
        ),
        (
            "Quando fazer o planejamento tributário de 2027?",
            "Agora. A opção pelo lucro presumido ou real é feita com o primeiro pagamento do ano e vale para o ano inteiro. A CBS começa em 1º de março. O prazo para entrar no Simples Nacional em 2027 já terminou, em 15 de outubro de 2026; quem está no Simples decide de 1º a 31 de março se recolhe CBS e IBS fora do DAS.",
        ),
        (
            "Lucro presumido ainda compensa em 2027?",
            "Depende da margem, da folha e das compras. Para empresas com receita acima de R$ 5 milhões por ano, os percentuais de presunção sobem 20% na parte da receita que passa desse valor, a partir de janeiro para o IRPJ e de março para a CSLL (LC 224/2025, alterada pela LC 239/2026). Em 2026, o aumento foi de 10%. Com a CBS, o crédito nas compras deixa de pesar nessa escolha, porque é o mesmo no presumido e no real.",
        ),
        (
            "Vale mais a pena pró-labore ou dividendos em 2027?",
            "Desde 2026, dividendos acima de R$ 50 mil por mês, pagos pela mesma empresa à mesma pessoa, têm retenção de 10% de imposto de renda, e quem recebe mais de R$ 600 mil por ano entra no imposto mínimo. A divisão entre pró-labore e lucro precisa ser recalculada com essas regras.",
        ),
    ],
    fontes=[
        ("https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/setembro/simples-nacional-2027-entenda-os-novos-prazos-e-faca-sua-escolha-com-consciencia-e-tranquilidade", "Simples Nacional 2027: novos prazos (Receita Federal)"),
        ("https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp239.htm", "Lei Complementar 239/2026, acréscimo do lucro presumido em 2027 (Planalto)"),
        (
            "https://www.contabeis.com.br/noticias/75261/lucro-presumido-tera-aumento-de-10-na-base-do-irpj-e-csll-em-2026/",
            "Lucro presumido terá aumento de 10% na base do IRPJ e da CSLL (Contábeis)",
        ),
        (
            "https://www.gov.br/receitafederal/pt-br/centrais-de-conteudo/publicacoes/perguntas-e-respostas/beneficios-fiscais/perguntas-e-respostas-reducao-de-beneficios-v2.pdf",
            "Perguntas e respostas sobre a redução de benefícios, LC 224/2025 (Receita Federal, PDF)",
        ),
        (
            "https://legis.senado.leg.br/norma/41758136/publicacao/41762089",
            "Lei 15.270/2025, tributação de lucros e dividendos (Senado)",
        ),
        (
            "https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm",
            "Lei Complementar 214/2025",
        ),
    ],
)
PLAN["body"] = (
    '<div class="resp"><p><b>Resposta curta:</b> em 2027 o planejamento tributário precisa ser refeito do zero. Mudam o tributo sobre a venda (CBS no lugar de PIS e Cofins), a tributação dos dividendos e a presunção do lucro presumido acima de R$ 5 milhões. As principais escolhas do ano vencem entre janeiro e abril.</p></div>'
    "<h2>O que é planejamento tributário</h2>"
    "<p>É escolher, antes de a operação acontecer, o caminho legal que gera menos imposto. Entram aí o regime, a forma de pagar os sócios, a estrutura da empresa e até o fornecedor que dá crédito. Esconder receita ou criar operação de fachada é outra coisa, e a Receita pode desconsiderar. Para o planejamento ficar de pé, a operação precisa ter motivo real e estar documentada.</p>"
    "<h2>Por que 2027 é diferente</h2><ul>"
    f"<li><b>CBS no lugar de PIS e Cofins</b> a partir de 1º de março, com crédito amplo nas compras ({ADIAMENTO}entenda a data</a>).</li>"
    "<li><b>Dividendos tributados</b> acima de R$ 50 mil por mês para a mesma pessoa, pela Lei 15.270/2025, desde janeiro de 2026.</li>"
    "<li><b>Lucro presumido mais caro</b> para quem fatura acima de R$ 5 milhões por ano: os percentuais de presunção do IRPJ e da CSLL sobem 20% na parte da receita que passa desse valor, o dobro do aumento de 2026 (LC 224/2025, alterada pela LC 239/2026). <a href=\"/artigos/lucro-presumido-ou-lucro-real-2027/\">Veja a conta e a margem que decide</a>.</li>"
    "<li><b>Simples com nova escolha:</b> recolher CBS e IBS dentro ou fora do DAS.</li></ul>"
    + r5.ad("2386684593")
    + '<h2>8 decisões para revisar</h2><ol class="passos">'
    "<li><b>Regime do imposto de renda</b>Simples, lucro presumido ou lucro real. Com a CBS, o crédito nas compras é o mesmo no presumido e no real, ao contrário do PIS e da Cofins de hoje. A escolha volta a depender da margem, da folha e da nova presunção acima de R$ 5 milhões.</li>"
    "<li><b>Simples: dentro ou fora do DAS</b>Se os clientes são empresas que querem crédito de CBS e IBS, recolher fora do DAS pode manter o contrato. Se vende ao consumidor final, o DAS costuma continuar melhor.</li>"
    "<li><b>Mapa de créditos</b>Listar as compras que vão gerar crédito de CBS e quais fornecedores destacam o imposto na nota.</li>"
    f'<li><b>Preço</b>Refazer o preço sem PIS e Cofins e com CBS por fora, conforme o {a}/artigos/como-precificar-com-cbs-e-ibs/">método de precificação</a>.</li>'
    f'<li><b>Contratos de longo prazo</b>Cláusulas de tributo e de reequilíbrio, conforme o {a}/artigos/contratos-longo-prazo-reforma-tributaria-clausulas/">roteiro de cláusulas</a>.</li>'
    "<li><b>Remuneração dos sócios</b>Pró-labore, distribuição de lucros e o ritmo dos pagamentos, com a retenção de 10% e o imposto mínimo.</li>"
    f'<li><b>Estrutura societária</b>Separar imóveis da operação, rever holding e acordo de sócios. Veja {a}/artigos/holding-familiar-o-que-e-como-funciona/">holding familiar</a>.</li>'
    f'<li><b>Tratamento do setor</b>Verificar se a atividade tem redução de 30%, 60% ou alíquota zero em {a}/reforma-tributaria-por-setor/">reforma tributária por setor</a>.</li></ol>'
    "<h2>Calendário das escolhas de 2027</h2>"
    "<table><thead><tr><th>Prazo</th><th>Decisão</th></tr></thead><tbody>"
    "<tr><td>Encerrado em 15/10/2026</td><td>Entrada no Simples Nacional para 2027. A opção saiu de janeiro e passou para o ano anterior.</td></tr><tr><td>Até 31/12/2026</td><td>Saída do Simples para 2027. Desde a LC 227/2026, o pedido feito em janeiro só vale no ano seguinte. Veja <a href=\"https://www.soleoconsultoria.com.br/artigos/sair-do-simples-nacional-2027-prazo/\">as contas e o roteiro</a>.</td></tr>"
    "<tr><td>Até 28 de fevereiro</td><td>Preço, contratos e sistema prontos para a CBS.</td></tr>"
    "<tr><td>1º a 31 de março</td><td>Empresa do Simples escolhe recolher CBS e IBS fora do DAS no segundo semestre.</td></tr>"
    "<tr><td>Primeiro pagamento do ano</td><td>Lucro presumido ou lucro real: a opção vale para o ano inteiro.</td></tr>"
    "<tr><td>Todo mês</td><td>Distribuição de lucros dentro do limite que evita a retenção, quando fizer sentido.</td></tr></tbody></table>"
    "<h2>Como fazer na prática</h2><ol>"
    "<li>Reunir os números de 2026: receita por atividade, compras, folha, pró-labore, lucros distribuídos e contratos.</li>"
    "<li>Simular pelo menos dois cenários de regime com a CBS e os créditos.</li>"
    "<li>Escolher, documentar o motivo e definir quem acompanha.</li>"
    "<li>Revisar no meio do ano, com a nota fiscal nova e o split payment.</li></ol>"
    + pitch(
        "O contábil traz os números, o jurídico diz o que a lei permite e o administrativo avisa o que a equipe consegue mesmo cumprir."
    )
    + f'<p>Veja a área de {a}/areas-de-atuacao/consultoria-tributaria/">consultoria tributária</a>.</p>'
    + r5.ad("6022356477")
    + cta(
        "Olá! Li o artigo sobre planejamento tributário para 2027 e quero revisar o regime da minha empresa.",
        "Quer fazer o planejamento tributário de 2027 antes das datas de opção? Envie uma mensagem com o regime e o faturamento.",
    )
)
PLAN["leia"] = [
    (
        "reforma-tributaria-2027-o-que-muda",
        "consult",
        "Reforma Tributária",
        "Reforma tributária em 2027, mês a mês",
        "Ler artigo",
    ),
    (
        "credito-de-cbs-e-ibs-como-funciona",
        "consult",
        "Reforma Tributária",
        "Crédito de CBS e IBS: como funciona",
        "Ler artigo",
    ),
    (
        "consultoria-reforma-tributaria-para-empresas",
        "consult",
        "Consultoria",
        "Consultoria em Reforma Tributária",
        "Ler artigo",
    ),
]

# ---------------------------------------------------------------- 5. Pix
PIX = dict(
    slug="pix-reforma-tributaria-2026-taxado",
    chip=("preco", "Pix"),
    min=6,
    crumb="Pix e reforma tributária",
    title="Pix vai ser taxado em 2027? O que é fato e o que é boato",
    h1="Pix e reforma tributária: o Pix vai ser taxado em 2026 ou 2027?",
    desc="Não há imposto sobre o Pix em 2027. Veja o que a Receita classificou como falso, como funciona o split payment e o que muda para a empresa que recebe por Pix.",
    alt="Celular com pagamento instantâneo e moeda dividida em duas partes",
    llms="boato e fato, split payment, calendário e o que a empresa que recebe por Pix deve fazer.",
    faq=[
        (
            "O Pix vai ser taxado em 2027?",
            "Não. A reforma tributária não cria imposto sobre o Pix nem sobre transferências. A Receita Federal classificou como falsa a informação de que o Pix será taxado.",
        ),
        (
            "O que é o split payment?",
            "É a separação automática do imposto no momento do pagamento. Quando uma empresa vende e recebe por meio eletrônico, a parte da CBS e do IBS que já está no preço vai direto para o governo, e a empresa recebe o restante. O valor pago pelo cliente não muda.",
        ),
        (
            "O Pix entre pessoas físicas vai ter imposto?",
            "Não. Transferências entre pessoas, como mandar dinheiro para um familiar, não entram no split payment e não têm CBS nem IBS.",
        ),
        (
            "Quando o split payment começa?",
            "Segundo a Receita Federal, a primeira fase é opcional, só entre empresas, no segundo semestre de 2027. A obrigatoriedade nas operações entre empresas está prevista para 2028, ainda sem data definitiva.",
        ),
    ],
    fontes=[
        (
            "https://www.mobills.com.br/noticias/receita-explica-se-o-pix-vai-ser-taxado-em-2027/",
            "O Pix vai ser taxado em 2027? Receita Federal esclarece (18/12/2026)",
        ),
        (
            "https://www.band.com.br/economia/reforma-tributaria-nao-preve-taxa-ou-imposto-para-o-pix",
            "Reforma tributária não prevê taxa ou imposto para o Pix (Band)",
        ),
        (
            "https://www.contabeis.com.br/noticias/74667/reforma-tributaria-receita-nega-mudancas-no-mei-e-pix/",
            "Receita nega mudanças no MEI e no Pix (Contábeis)",
        ),
        (
            "https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm",
            "Lei Complementar 214/2025",
        ),
    ],
)
PIX["body"] = (
    '<div class="resp"><p><b>Resposta curta:</b> o Pix não vai ser taxado. A reforma tributária não cria imposto sobre transferência. O que existe é o split payment: quando uma empresa vende, a CBS e o IBS que já estão no preço podem ser separados no pagamento e ir direto para o governo. O cliente paga o mesmo valor.</p></div>'
    "<h2>Boato ou fato</h2>"
    "<table><thead><tr><th>O que circula</th><th>O que é verdade</th></tr></thead><tbody>"
    '<tr><td>"O Pix vai ter imposto a partir de 2027"</td><td><b>Falso.</b> Não existe tributo sobre o Pix. A Receita classificou a informação como falsa.</td></tr>'
    '<tr><td>"O governo vai ficar com parte do Pix que eu recebo"</td><td><b>Falso para pessoas.</b> Transferências entre pessoas físicas ficam fora do split payment.</td></tr>'
    '<tr><td>"Empresa que recebe por Pix vai receber menos"</td><td><b>Em parte.</b> Com o split payment, o imposto da venda é separado no pagamento. A empresa não paga mais imposto; ela deixa de ficar com o dinheiro do imposto até o vencimento.</td></tr>'
    '<tr><td>"O split payment começa em janeiro de 2027"</td><td><b>Falso.</b> A primeira fase, opcional e só entre empresas, está prevista para o segundo semestre de 2027.</td></tr>'
    '<tr><td>"MEI vai pagar imposto sobre cada Pix"</td><td><b>Falso.</b> O MEI continua no valor fixo mensal (DAS-MEI).</td></tr></tbody></table>'
    + r5.ad("2386684593")
    + "<h2>Como funciona o split payment</h2>"
    "<p>Hoje a empresa vende, recebe o valor cheio e paga os tributos no mês seguinte. Com o split payment, o banco, a instituição de pagamento ou a maquininha separa a parte da CBS e do IBS no momento em que o dinheiro entra e repassa ao governo. A empresa recebe o valor líquido.</p>"
    "<p>Você paga o mesmo imposto, só que antes. O dinheiro do tributo, que hoje fica algumas semanas no caixa da empresa, sai na hora. Se você usa esse dinheiro para girar, vai sentir.</p>"
    f'<p>Os detalhes e o efeito no caixa estão no artigo sobre {a}/artigos/split-payment-reforma-tributaria-quando-comeca/">split payment: quando começa</a>.</p>'
    "<h2>Calendário</h2>"
    "<table><thead><tr><th>Quando</th><th>O que acontece</th></tr></thead><tbody>"
    "<tr><td>2026</td><td>CBS e IBS em teste, só informados na nota. Nada muda no Pix.</td></tr>"
    f"<tr><td>1º de março de 2027</td><td>A cobrança da CBS começa, por acordo homologado no STF que ainda depende do plenário ({ADIAMENTO}veja o adiamento</a>).</td></tr>"
    "<tr><td>Segundo semestre de 2027</td><td>Primeira fase do split payment: opcional e só entre empresas, segundo a Receita.</td></tr>"
    "<tr><td>2028</td><td>Previsão de obrigatoriedade entre empresas, ainda sem data definitiva.</td></tr></tbody></table>"
    "<h2>Quem é afetado</h2><ul>"
    "<li><b>Pessoa física que manda ou recebe Pix de outra pessoa:</b> nada muda.</li>"
    "<li><b>MEI:</b> continua no DAS-MEI.</li>"
    "<li><b>Empresa que vende para outras empresas:</b> pode entrar na primeira fase, se optar, e na fase obrigatória prevista para 2028.</li>"
    "<li><b>Empresa que vende ao consumidor:</b> a primeira fase não alcança vendas a pessoas físicas nem pagamentos com cartão.</li></ul>"
    "<h2>O que a empresa que recebe por Pix deve fazer</h2><ol>"
    "<li>Separar a conta da empresa da conta pessoal dos sócios. Receita da empresa em conta pessoal continua sendo receita da empresa.</li>"
    "<li>Conciliar os recebimentos por Pix com as notas emitidas.</li>"
    "<li>Perguntar ao banco e à maquininha como vão operar o split payment.</li>"
    "<li>Projetar o caixa sem o dinheiro do imposto, a partir da fase que valer para a empresa.</li></ol>"
    + pitch(
        "Fazemos a projeção do seu caixa com o imposto saindo na hora e conferimos o que o banco e a maquininha vão cobrar para operar assim."
    )
    + f'<p>Veja a área de {a}/areas-de-atuacao/contabilidade-consultiva-e-financas/">contabilidade consultiva e gestão financeira</a>.</p>'
    + r5.ad("6022356477")
    + cta(
        "Olá! Li o artigo sobre Pix e reforma tributária e quero entender o efeito do split payment no caixa da minha empresa.",
        "Quer medir o efeito do split payment no caixa da sua empresa? Envie uma mensagem com a forma de recebimento.",
    )
)
PIX["leia"] = [
    (
        "split-payment-reforma-tributaria-quando-comeca",
        "consult",
        "Reforma Tributária",
        "Split payment: quando começa",
        "Ler artigo",
    ),
    (
        "financiamento-ou-capital-de-giro-custo-total",
        "credito",
        "Crédito",
        "Financiamento ou capital de giro: o custo total",
        "Ler artigo",
    ),
    (
        "reforma-tributaria-2027-o-que-muda",
        "consult",
        "Reforma Tributária",
        "Reforma tributária em 2027, mês a mês",
        "Ler artigo",
    ),
]

ARTIGOS = [HOLD, MARCA, RT27, PLAN, PIX]


def url(x):
    return f"{SITE}/artigos/{x['slug']}/"


def page(x):
    U, slug = url(x), x["slug"]
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Article",
                "@id": f"{U}#article",
                "headline": x["h1"],
                "description": x["desc"],
                "inLanguage": "pt-BR",
                "datePublished": PUBLICADO,
                "dateModified": REVISADO,
                "mainEntityOfPage": U,
                "image": f"{SITE}/img/capas/{slug}.jpg",
                "author": r5.PERSON,
                "publisher": r5.ORG,
            },
            r5.crumbs_ld(
                ("Início", f"{SITE}/"), ("Artigos", f"{SITE}/artigos/"), (x["title"], U)
            ),
            r5.faq_ld(x["faq"]),
        ],
    }
    body = (
        f'<main><nav class="crumbs"><a href="{SITE}/">Início</a> › <a href="{SITE}/artigos/">Artigos</a> › {esc(x["crumb"])}</nav><article>'
        f'<h1>{esc(x["h1"])}</h1><p class="meta">Por <a href="{SITE}/sobre/">Marcos Soléo</a>, consultor empresarial · Publicado em {REV_BR}{" · Atualizado em " + x["atual"] if x.get("atual") else ""} · {x["min"]} min de leitura</p>'
        + r5.cover(slug, x["alt"])
        + f'<p class="lead">{esc(x["desc"])}</p>'
        + x["body"]
        + r5.faq_html(x["faq"])
        + leia(*x["leia"])
        + (fontes(x["fontes"]) if not x.get("refs") else f'<p class="note">Conteúdo informativo, revisado em {x.get("atual") or REV_BR}. Não substitui a análise do caso. <a href="{SITE}/sobre/#politica-editorial">Política editorial</a>.</p>')
        + "</article></main>"
    )
    h = r5.head(
        x["title"],
        x["desc"],
        U,
        f"{SITE}/img/capas/{slug}.jpg",
        "article",
        ld,
        ads=True,
    )
    h = re.sub(r"(<head[^>]*>)", lambda m: m.group(1) + r6.ADS_CSS, h, count=1).replace(
        "</head>", CSS + "</head>", 1
    )
    r5.write(f"artigos/{slug}/index.html", h + body + r5.FOOTER)


def indices(x):
    U, slug = url(x), x["slug"]
    p = ROOT / "artigos/index.html"
    h = p.read_text(encoding="utf-8")
    if U not in h:
        cls, chip = x["chip"]
        c = (
            f'<a class="card ci" href="{U}"><img src="/img/capas/{slug}-640.webp" srcset="/img/capas/{slug}-640.webp 640w, /img/capas/{slug}.webp 1200w" '
            'sizes="(max-width:700px) 100vw, 380px" width="1200" height="630" alt="" loading="lazy" decoding="async">'
            f'<span class="ct"><span class="chip {cls}">{chip}</span>'
            f'<h2>{esc(x["h1"])}</h2><span class="desc">{esc(x["desc"])}</span><span class="rtime">{x["min"]} min de leitura →</span></span></a>'
        )
        m = '<div class="cards" style="margin-top:26px">'
        assert m in h
        i = h.index("</a>", h.index(m)) + 4  # depois do destaque
        h = h[:i] + c + h[i:]

        def ld(mm):
            d = json.loads(mm.group(1))
            for n in d.get("@graph", [d]):
                il = n.get("mainEntity") if isinstance(n, dict) else None
                if isinstance(il, dict) and il.get("@type") == "ItemList":
                    e = il["itemListElement"]
                    e.append(
                        {
                            "@type": "ListItem",
                            "position": len(e) + 1,
                            "url": U,
                            "name": x["title"],
                        }
                    )
            return (
                '<script type="application/ld+json">'
                + json.dumps(d, ensure_ascii=False)
                + "</script>"
            )

        h = re.sub(
            r'<script type="application/ld\+json">(.*?)</script>', ld, h, flags=re.S
        )
        p.write_text(h, encoding="utf-8")
    p = ROOT / "sitemap.xml"
    s = p.read_text(encoding="utf-8")
    if U not in s:
        s = s.replace(
            "</urlset>",
            f"<url><loc>{U}</loc><lastmod>{REVISADO}</lastmod><changefreq>monthly</changefreq><priority>0.7</priority><image:image><image:loc>{SITE}/img/capas/{slug}.jpg</image:loc></image:image></url>\n</urlset>",
        )
        p.write_text(s, encoding="utf-8")
    p = ROOT / "llms.txt"
    t = p.read_text(encoding="utf-8")
    if U not in t:
        linha = f"- [{x['h1']}]({U}): {x['llms']}\n"
        i = t.index("\n", t.index(r5.IMOVEIS_URL)) + 1
        p.write_text(t[:i] + linha + t[i:], encoding="utf-8")


def autores(p):
    t = p.read_text(encoding="utf-8")
    if 'class="autores"' not in t:
        i = t.rfind("<footer")
        t = t[:i] + r6.autores_html() + t[i:]
        css = re.search(
            r'<style id="r6-aut">.*?</style>',
            r5.FONTE_TEMPLATE.read_text(encoding="utf-8"),
            re.S,
        ).group(0)
        p.write_text(t.replace("</head>", css + "</head>", 1), encoding="utf-8")


if __name__ == "__main__":
    for x in reversed(
        ARTIGOS
    ):  # inseridos depois do destaque: o primeiro da lista fica em cima
        page(x)
        indices(x)
        p = ROOT / f"artigos/{x['slug']}/index.html"
        autores(p)
        r8.patch(p)
