# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='preco-personalizado-cobrar-diferente-de-cada-cliente',
    data='2027-02-18',
    chip=('preco', 'Números'),
    crumb='Preço personalizado',
    title='Preço personalizado: é legal cobrar diferente por cliente?',
    h1='Preço personalizado: quando a lei aceita, quando o cliente recusa e quanto a empresa ganha',
    desc='Nenhuma lei brasileira proíbe o preço personalizado, mas há três limites. Em um teste real, corrigir o preço único rendeu 55%, e personalizar, mais 19%.',
    alt='Três etiquetas de preço diferentes para o mesmo produto',
    llms='preço personalizado no Brasil: sem proibição geral; limites do CDC (arts. 6º, II e III, 30, 39, V e X), da Lei 10.962/2004 (art. 5º) e da LGPD (arts. 6º, IX, 9º e 20); caso Decolar; Dubé e Misra (ZipRecruiter: 55% com preço único ótimo, mais 19% com preço personalizado, excedente do consumidor cai 23%); pesquisa holandesa com mais de 80% de rejeição; conta de cupom por grupo; PL 494/2021 e PL 1309/2026; regra de Nova York de 2025.',
    curta='é legal, desde que a diferença tenha um critério que você possa mostrar, o preço anunciado valha para quem o viu e os dados do cliente sejam usados com transparência. O cliente aceita bem o desconto com regra conhecida e rejeita o preço que muda por causa do perfil dele. Antes de personalizar, teste o preço único: foi dele que veio a maior parte do ganho no estudo mais conhecido.',
    corpo='''
## Dois clientes, a mesma cadeira, dois preços
A loja virtual vende uma cadeira por R$ 100. O sistema de marketing propõe uma mudança: quem entra pela primeira vez vê R$ 85, e quem já comprou três vezes continua vendo R$ 100.

A proposta parece simples até o cliente antigo comparar a tela com a de um colega. Ele pergunta por que paga mais justamente por ser fiel, e o atendente não tem resposta escrita.

Duas dúvidas decidem o caso. A lei permite cobrar valores diferentes pelo mesmo produto? E o ganho compensa a reação de quem descobre? Elas interessam a quem vende pela internet, usa programa de pontos ou negocia preço no balcão, porque os três já praticam alguma forma de preço diferente.

## Três práticas que recebem o mesmo nome
**Preço por grupo** é o desconto com regra aberta: estudante, compra acima de dez unidades, primeira compra. Qualquer pessoa que cumpra a condição recebe.

**Preço dinâmico** muda com o momento, como a diária de hotel no feriado. Todos que compram naquela hora veem o mesmo valor.

**Preço personalizado** muda com a pessoa. O sistema usa histórico, aparelho, localização ou perfil para estimar quanto ela aceita pagar e mostra um valor só para ela.

A diferença entre os três está no que o cliente consegue saber. No primeiro, ele conhece a regra. No último, em geral nem sabe que existe uma. É dessa falta de informação que nascem quase todos os problemas jurídicos descritos a seguir.

## O que a lei limita, mesmo sem proibir
Não encontramos lei brasileira que proíba, de modo geral, cobrar preços diferentes. Um estudo de 2026 sobre o tema chega à mesma leitura: a prática é lícita em si e se torna abusiva quando é escondida, quando explora a fragilidade do consumidor ou quando discrimina um grupo protegido (Eduardo, 2026).

Os limites vêm de três leis, e cada uma responde a uma pergunta diferente.

TAB|O que conferir antes de mostrar preços diferentes|elaboração própria, com base na Lei 8.078/1990, na Lei 10.962/2004 e na Lei 13.709/2018.
| Pergunta | Regra | Efeito para a loja |
| O cliente foi informado do preço com clareza? | CDC, arts. 6º, III, e 31 | O critério do desconto aparece na oferta |
| O preço anunciado foi respeitado? | CDC, art. 30; Lei 10.962, art. 5º | Com dois preços para o mesmo produto nos sistemas da loja, vale o menor |
| O valor subiu sem motivo para aquela pessoa? | CDC, art. 39, V e X | Aumento por perfil pede causa que se possa provar |
| O dado pessoal serviu para prejudicar? | LGPD, arts. 6º, IX, e 20 | O cliente pode pedir revisão e explicação |

O Código de Defesa do Consumidor também assegura a igualdade nas contratações (Brasil, 1990, art. 6º, II). Lemos a regra como exigência de tratar igualmente quem está na mesma situação, o que admite o desconto por volume e dificulta a diferença sem explicação. Essa é uma interpretação nossa, porque a lei não define o termo.

O caso brasileiro mais conhecido é o da Decolar. Simulações feitas em São Paulo e em Buenos Aires mostraram diária até 29% mais cara para quem consultava do Brasil. A multa, de R$ 7,5 milhões em 2018, foi reduzida para R$ 2,5 milhões em 2022 (Eduardo, 2026, p. 6-8).

## O teste que mediu o ganho
Jean-Pierre Dubé e Sanjog Misra testaram preços em uma empresa americana de anúncios de emprego, a ZipRecruiter. Ela cobrava US$ 99 por mês de todos. No primeiro experimento, 7.867 clientes em potencial receberam, por sorteio, preços diferentes (Dubé; Misra, 2017, p. 16).

O resultado surpreende pela ordem. Trocar os US$ 99 pelo melhor **preço único** aumentaria o lucro em 55%. Personalizar acrescentaria 19% sobre esse novo patamar (Dubé; Misra, 2023). Ou seja, a maior parte do ganho veio de descobrir que o preço antigo era baixo, tarefa que dispensa dados pessoais.

GRAF|Gráfico 1 – Lucro por cliente conforme a política de preço|Índice, com o preço antigo igual a 100|elaboração própria, com os percentuais de Dubé e Misra (2023).
: Preço antigo, US$ 99 = 100 | 100
: Melhor preço único = 155 | 155 | *
: Preço personalizado = 184 | 184

Para o conjunto dos clientes, o benefício medido pelos autores caiu 23% em relação ao melhor preço único, embora mais de 60% deles pagassem menos. Os que pagavam mais perdiam mais do que os outros ganhavam. O estudo trata de empresas comprando um serviço mensal nos Estados Unidos, e por isso os percentuais não servem de previsão para uma loja brasileira.

AD

## A conta da cadeira com cupom
Faça agora a conta da loja do começo, com números de exemplo. A cadeira custa R$ 60. De mil interessados, 400 pagam R$ 100. Outros 200 só comprariam por R$ 85.

Com preço único de R$ 100, são 400 vendas com margem de R$ 40: **R$ 16.000**. Baixar para R$ 85 traz 600 vendas com margem de R$ 25: R$ 15.000. O preço menor para todos piora o resultado, porque os 400 primeiros também recebem o desconto.

Com cupom só para o segundo grupo, a loja soma os R$ 16.000 a 200 vendas com margem de R$ 25: **R$ 21.000**, ou 31% a mais.

Esse ganho de R$ 5.000 tem dois inimigos. O primeiro é o vazamento: cada cliente que pagaria R$ 100 e usa o cupom tira R$ 15 da margem. Se 120 dos 400 fizerem isso, o ganho cai para R$ 3.200. O segundo é a perda de confiança. Cada cliente que descobre a diferença e vai embora leva R$ 40, e 125 saídas, ou 31% dos que pagam o preço cheio, zeram tudo.

## O que o cliente tolera
Duas pesquisas com amostra representativa da população holandesa, feitas em 2016 com cerca de 1.200 pessoas cada, mediram essa reação. Mais de 80% consideraram a diferença de preço por perfil na internet inaceitável ou injusta em algum grau. Já o desconto do cartão de fidelidade do supermercado e o de estudante tiveram saldo positivo (Poort; Zuiderveen Borgesius, 2019).

A distância entre as duas respostas indica o caminho. O público aceita a regra que conhece e da qual pode participar. Rejeita a que foi aplicada sem aviso.

Outros países transformaram isso em obrigação. Desde novembro de 2025, o estado de Nova York exige um aviso ao lado do preço definido por algoritmo com dados pessoais, com multa de até mil dólares por violação (Jones Day, 2025). A União Europeia também manda informar o preço personalizado (Ferreira, 2020). No Brasil, o Projeto de Lei 494/2021 quer proibir a precificação dinâmica, e o PL 1309/2026, que trata de transparência e de limites em bens essenciais, foi juntado a ele em maio de 2026 (Câmara dos Deputados, 2026). Nenhum dos dois é lei, e por isso o que escrevemos aqui pode mudar.

## Antes de ligar a função no sistema
Comece pelo preço único. Alterne valores por período, iguais para todos, e veja qual deixa mais margem. A conta de [quanto 1% de preço muda o lucro](/artigos/preco-ou-volume-1-por-cento-lucro-operacional/) ajuda a escolher os valores do teste.

Se ainda houver um grupo que só compra por menos, crie desconto com regra escrita: quem tem direito, até quando e como comprova. Anuncie como desconto sobre o preço cheio, e não como acréscimo para os demais, porque [a alta pesa mais do que a baixa](/artigos/aversao-a-perda-aumento-de-preco-cliente/) na cabeça do cliente.

Use dado pessoal apenas se a política de privacidade disser isso e se alguém souber explicar o valor a quem perguntar. Um caso de [vazamento ou uso indevido de dados](/artigos/vazamento-de-dados-o-que-fazer-lgpd/) custa mais do que os 19% do estudo. Se a explicação não couber em duas frases que você diria ao cliente, a diferença de preço ainda não está pronta para ir ao ar.
''',
    refs=["BRASIL. **Lei nº 8.078, de 11 de setembro de 1990**. Código de Defesa do Consumidor. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm>. Acesso em: 1 jan. 2027.", "BRASIL. **Lei nº 10.962, de 11 de outubro de 2004**. Dispõe sobre a oferta e as formas de afixação de preços de produtos e serviços para o consumidor. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2004/lei/l10.962.htm>. Acesso em: 1 jan. 2027.", "BRASIL. **Lei nº 13.709, de 14 de agosto de 2018**. Lei Geral de Proteção de Dados Pessoais. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>. Acesso em: 1 jan. 2027.", "CÂMARA DOS DEPUTADOS. **Projeto de Lei nº 1.309, de 2026**: tramitação, apensado ao Projeto de Lei nº 494, de 2021. Brasília, DF, 2026. Disponível em: <https://www.camara.leg.br/propostas-legislativas/2611053>. Acesso em: 1 jan. 2027.", "DUBÉ, J.-P.; MISRA, S. **Scalable price targeting**. Cambridge, MA: National Bureau of Economic Research, 2017. (Working Paper n. 23775). Disponível em: <https://www.nber.org/papers/w23775.pdf>. Acesso em: 1 jan. 2027.", "DUBÉ, J.-P.; MISRA, S. Personalized pricing and consumer welfare. **Journal of Political Economy**, v. 131, n. 1, p. 131-189, 2023. Resumo. Disponível em: <https://ideas.repec.org/a/ucp/jpolec/doi10.1086-720793.html>. Acesso em: 1 jan. 2027.", "EDUARDO, G. D. Precificação personalizada por algoritmos e discriminação do consumidor digital. **Revista Jurídica Profissional**, São Paulo, v. 5, n. 2, e2632, 2026. Disponível em: <https://periodicos.fgv.br/rjp/article/download/99532/91905/238149>. Acesso em: 1 jan. 2027.", "FERREIRA, A. **The Modernization Directive**: how personalized prices will be applied and the consumer's right to know when they are paying more. Lisboa: Garrigues, 2020. Disponível em: <https://www.garrigues.com/en_GB/garrigues-digital/modernization-directive-how-personalized-prices-will-be-applied-and-consumers>. Acesso em: 1 jan. 2027.", "JONES DAY. **New York's novel algorithmic pricing disclosure law takes effect**. Nova York, 2025. Disponível em: <https://www.jonesday.com/en/insights/2025/11/new-yorks-novel-algorithmic-pricing-disclosure-law-takes-effect>. Acesso em: 1 jan. 2027.", "POORT, J.; ZUIDERVEEN BORGESIUS, F. Does everyone have a price? Understanding people's attitude towards online and offline price discrimination. **Internet Policy Review**, v. 8, n. 1, 2019. Disponível em: <https://policyreview.info/articles/analysis/does-everyone-have-price-understanding-peoples-attitude-towards-online-and-offline>. Acesso em: 1 jan. 2027."],
    pitch='Revemos a sua política de preços e descontos, calculamos o ganho de cada grupo e escrevemos a regra que o cliente e o fiscal conseguem entender.',
    msg='Olá! Li o artigo sobre preço personalizado e quero rever a política de descontos da minha empresa.',
    chamada='Você envia a tabela de preços e as regras de desconto, e recebe a conta por grupo e o texto da oferta revisado.',
    faq=[
        ('Posso cobrar mais barato de cliente novo?', 'Pode, desde que a condição esteja clara na oferta. Desconto de primeira compra é uma regra aberta: quem nunca comprou recebe, e todos sabem disso. Informe o preço cheio, o percentual, o prazo e como a loja verifica que é a primeira compra. O risco está em outro lugar, na reação de quem compra há anos e não recebe nada. Por isso, calcule também um benefício para o cliente antigo, como frete, prazo ou pontos, com custo definido. Registre a regra por escrito e treine o atendimento para explicá-la, porque a pergunta vai aparecer no primeiro mês.'),
        ('Preço diferente no site e na loja física é permitido?', 'São canais com custos diferentes, e a lei não manda igualar os preços. O cuidado é com a informação. Se o anúncio não disser que o valor vale só para o site, o consumidor pode exigir o cumprimento na loja, porque a oferta com preço definido obriga quem a faz (Brasil, 1990, art. 30). E, se dois sistemas de preço do mesmo estabelecimento mostrarem valores diferentes para o mesmo produto, ele paga o menor (Brasil, 2004, art. 5º). Escreva “preço válido para compras no site”, com a data, e oriente a equipe sobre o que fazer quando o cliente mostrar a tela no balcão.'),
        ('Posso dar desconto em troca do CPF do cliente?', 'O desconto em si não é proibido, mas o CPF é dado pessoal. A loja precisa dizer para que ele será usado, por quanto tempo fica guardado e com quem é compartilhado (Brasil, 2018, art. 9º). Peça só o necessário: se a finalidade é identificar o participante do programa, não recolha também estado de saúde ou renda. Quem recusar deve conseguir comprar pelo preço normal anunciado, e esse preço não pode ser inflado para forçar o cadastro. Em farmácia e em clínica, o histórico de compra revela informação de saúde, que tem proteção maior, e a análise deve vir antes do programa.'),
        ('E entre empresas, posso negociar um preço para cada cliente?', 'Na venda entre empresas, o preço negociado é a regra, e volume, prazo e risco de crédito justificam valores distintos. Os limites são outros. O contrato pode ter cláusula que promete ao comprador a melhor condição da carteira, e descumpri-la gera cobrança. Fornecedor com grande participação no mercado também precisa de cuidado, porque tratar clientes iguais de modo diferente pode ser questionado como infração à concorrência. Guarde o motivo de cada desconto: quantidade, antecipação do pagamento, contrato mais longo. Esse registro serve à negociação seguinte e evita que dois vendedores ofereçam condições incompatíveis ao mesmo grupo econômico.'),
        ('O cliente pode exigir que eu explique o preço que viu?', 'Se o valor foi definido só por programa, com base em dados pessoais, e afeta os interesses dele, sim. A LGPD dá direito à revisão da decisão e a informações claras sobre critérios e procedimentos, preservado o segredo comercial (Brasil, 2018, art. 20). Não é preciso abrir a fórmula. É preciso dizer que dados entraram e como pesaram. Prepare uma resposta padrão antes de ligar a função, com o nome de quem responde e o prazo interno. Se o sistema contratado não informa por que mostrou aquele valor, peça ao fornecedor por escrito, porque quem atende o consumidor é a sua empresa.'),
    ],
    fontes=[],
    leia=['aversao-a-perda-aumento-de-preco-cliente', 'preco-ou-volume-1-por-cento-lucro-operacional', 'como-precificar-com-cbs-e-ibs'],
    casos=[
        ('Meu sistema oferece preço por perfil', 'Conferimos que dados a ferramenta usa, o que a política de privacidade informa e se cada diferença tem critério que se possa explicar ao cliente.', 'Olá! Li o artigo sobre preço personalizado. Meu sistema muda o preço conforme o perfil e quero conferir os riscos.'),
        ('Cada vendedor dá um desconto', 'Levantamos os descontos dos últimos meses, medimos a margem de cada um e criamos uma tabela com limites por volume, prazo e tipo de cliente.', 'Olá! Li o artigo sobre preço personalizado. Meus vendedores dão descontos diferentes e quero criar uma regra.'),
        ('Um cliente reclamou que pagou mais', 'Analisamos o anúncio, o pedido e o motivo da diferença, e preparamos a resposta: explicar, devolver a diferença ou corrigir a oferta para todos.', 'Olá! Li o artigo sobre preço personalizado. Um cliente descobriu que pagou mais do que outro e preciso responder.'),
    ],
    venda={'h': 'O cupom rendia R$ 5.000, e 125 saídas zeravam o ganho', 'abre': 'O desconto mal desenhado chega a quem já pagaria o preço cheio, e a diferença sem explicação afasta o cliente antigo. As duas perdas aparecem na conta antes de aparecerem no caixa, desde que alguém a faça. O nosso trabalho entrega:', 'faz': ['cálculo da margem com preço único e com desconto por grupo, com o limite de vazamento;', 'regra de descontos por escrito, com critério, prazo e forma de comprovar;', 'revisão do anúncio, da política de privacidade e da resposta ao cliente que questionar.'], 'manda': 'Envie primeiro a tabela de preços e as regras de desconto em uso. Devolvemos os pontos que precisam de correção e a conta que falta.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre preço personalizado e quero calcular o efeito dos descontos por grupo.'},
)
TEMA = 'economia-e-comportamento'
OUTROS_TEMAS = ['clientes-e-responsabilidade', 'preco-e-margem']
SUBTEMA = 'como-o-cliente-decide'
AREA = 'responsabilidade-civil'
ANCORA = 'Preço personalizado: limites e conta'
CONVITE = ('O desconto da sua empresa chega a quem precisa dele? Envie a regra em uso, e calculamos a margem de cada grupo.', None)
CAPA = ("preco", lambda c: f'{c.coin(300, 330, 120, "R$ 85", fs=54)}{c.coin(600, 330, 150, "R$ 100", fill="url(#cream)", fs=62)}{c.coin(910, 330, 120, "R$ 92", fs=54)}')
