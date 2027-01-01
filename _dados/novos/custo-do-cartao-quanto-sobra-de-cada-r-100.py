# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='custo-do-cartao-quanto-sobra-de-cada-r-100',
    data='2027-02-11',
    chip=('credito', 'Cartões'),
    crumb='Custo do cartão',
    title='Taxa de maquininha: quanto sobra de cada R$ 100',
    h1='Custo do cartão: quanto sobra de cada R$ 100 vendidos, conforme a maquininha, o prazo e a bandeira?',
    desc='De R$ 100 no crédito em 12 vezes, sobram R$ 90,56 em dinheiro de hoje. No débito, R$ 98,95. Veja a média do país por prazo e bandeira e compare.',
    alt='Moeda de 100, calendário de 12 vezes e moeda menor com 90,56',
    llms='taxa de maquininha de cartão: levantamento próprio com os dados abertos do Banco Central (2º trimestre de 2026), taxa média de 2,09% no crédito e 1,05% no débito, por parcelas e por bandeira (Visa, Mastercard, Elo, American Express), custo do prazo de recebimento a 15% e 25,12% ao ano, tarifa da PagBank na hora e em 30 dias, teto de intercâmbio da Resolução BCB 246/2022, crédito de IBS e CBS sobre a taxa (LC 214, art. 218) e regra da Austrália.',
    curta='no débito, R$ 98,95, pela taxa média do país. No crédito à vista, R$ 98,09 depois de 30 dias, que valem R$ 96,96 hoje. Em 12 vezes, R$ 97,61 ao longo de um ano, ou R$ 90,56 em dinheiro de hoje. O prazo pesa mais do que a taxa e do que a bandeira. Compare a sua maquininha com essas médias e veja se antecipar custa mais do que o banco.',
    corpo='''
## O recibo diz 2%, o caixa sente 9%
Uma loja vende uma geladeira de R$ 3.000 em doze vezes no cartão. A taxa da maquininha é de 2,4%. O lojista conclui que o cartão ficou com R$ 72 e que recebeu R$ 2.928.

Recebeu, sim, mas R$ 244 por mês, durante um ano. Enquanto isso, pagou a fábrica em 30 dias e usou o limite do banco para cobrir a diferença. Trazidas para hoje, as doze parcelas valem R$ 2.717. O cartão custou R$ 283.

Quanto do seu preço fica pelo caminho? A resposta depende de três coisas, e o lojista costuma olhar só uma.

## Três partes do custo
A **taxa de desconto** é o percentual retido em cada venda. Dentro dela estão a remuneração do banco que emitiu o cartão, chamada intercâmbio, a da bandeira e a da empresa da maquininha, a credenciadora.

O **prazo** é o tempo até o dinheiro entrar. A regra comum é um dia útil no débito, até 30 dias no crédito à vista e uma parcela por mês no parcelado (Cielo, 2026).

A **antecipação** é a venda desse prazo de volta: a credenciadora paga antes e cobra juros. Às vezes ela vem embutida na taxa, com o nome "receber na hora".

## A média do país em 2026
O Banco Central publica as taxas cobradas de todos os lojistas, por bandeira, função e número de parcelas. Baixamos as 201 linhas do segundo trimestre de 2026, que somam mais de R$ 1 trilhão em compras, e calculamos as médias ponderadas pelo valor. Depois descontamos o prazo.

TAB|Quanto sobra de cada R$ 100 vendidos no cartão|elaboração própria, com taxas do Banco Central do Brasil (2026a) e juros de novembro de 2026 (Banco Central do Brasil, 2026b).
| Forma de venda | Taxa média | Sobra, somando as parcelas | Em dinheiro de hoje, com juro de 15% ao ano | Com juro de 25,12% ao ano |
| Débito | 1,05% | R$ 98,95 | R$ 98,95 | R$ 98,95 |
| Crédito à vista | 1,91% | R$ 98,09 | R$ 96,96 | R$ 96,28 |
| Crédito em 3 vezes | 2,22% | R$ 97,78 | R$ 95,54 | R$ 94,21 |
| Crédito em 6 vezes | 2,29% | R$ 97,71 | R$ 93,83 | R$ 91,58 |
| Crédito em 10 vezes | 2,39% | R$ 97,61 | R$ 91,60 | R$ 88,21 |
| Crédito em 12 vezes | 2,39% | R$ 97,61 | R$ 90,56 | R$ 86,63 |

Os 15% ao ano são o juro médio da antecipação de faturas de cartão. Os 25,12%, o do [capital de giro](/artigos/financiamento-ou-capital-de-giro-custo-total/) de até um ano. Use a coluna do dinheiro que você realmente toma.

Entre o crédito à vista e o de doze vezes, a taxa sobe meio ponto. O valor de hoje cai de R$ 96,96 para R$ 90,56. Quem negocia só a taxa discute a parte pequena.

GRAF|Gráfico 1 – O custo total de cada forma de venda|R$ perdidos em cada R$ 100, com juro de 15% ao ano|elaboração própria, com os dados da Tabela 1.
: Débito = 11 | 1,05
: Crédito à vista = 32 | 3,04
: Em 3 vezes = 47 | 4,46
: Em 6 vezes = 65 | 6,17 | *
: Em 10 vezes = 89 | 8,40 | *
: Em 12 vezes = 100 | 9,44 | *

## A bandeira muda pouco, e a internet quase nada
No crédito, a taxa média foi de 2,03% na Visa, 2,10% na Mastercard, 2,37% na Elo e 2,71% na American Express. Para uma loja que vende R$ 50 mil por mês no crédito, trocar tudo de Elo para Visa economizaria R$ 168. Dificilmente compensa perder uma venda por isso.

Nas vendas pela internet, a média foi de 2,13%, contra 2,08% na loja física. Se a sua loja virtual paga muito mais, pergunte o que está embutido, como proteção contra fraude e mensalidade da plataforma.

As taxas caíram. No segundo trimestre de 2023, o crédito custava em média 2,33%, e hoje, 2,09%. No débito, foram de 1,13% para 1,05%. Há um limite oficial por trás: desde abril de 2023, a parte do banco emissor não pode passar de 0,5% no débito e de 0,7% no pré-pago (Mattos Filho, 2022). Para o crédito, essa norma não fixou teto. Se o seu contrato é anterior e nunca foi revisto, a queda pode não ter chegado até você.

AD

## Receber na hora: o preço escondido
Médias misturam redes enormes com o pequeno comércio. A tabela pública de uma credenciadora mostra o outro extremo. Em novembro de 2026, a PagBank cobrava no crédito à vista 3,19% para pagar em 30 dias e 4,99% para pagar na hora (PagBank, 2026).

De R$ 100, o lojista recebe R$ 96,81 em um mês ou R$ 95,01 agora. A diferença de R$ 1,80 por 30 dias equivale a 1,89% ao mês, ou 25,3% ao ano. O juro médio da antecipação era de 15%.

Com R$ 60 mil mensais nessa modalidade, pagar 25% em vez de 15% custa R$ 407 por mês. Se a empresa não precisa do dinheiro naquele dia, o plano de 30 dias deixa R$ 1.080 a mais. Receber na hora só compensa para quem paga mais de 25% ao ano em outro lugar, como no cheque especial.

Faça a mesma divisão com o seu contrato. Pegue o valor líquido nos dois prazos, divida o maior pelo menor e compare com o juro mensal do banco. As demais cobranças estão em [tarifas bancárias da empresa](/artigos/tarifas-bancarias-da-empresa-o-que-pode-ser-cobrado/).

## Três saídas que a lei permite
**Preço diferente por forma de pagamento.** A loja pode cobrar menos no Pix, no dinheiro ou no débito, desde que informe o desconto em local visível (Brasil, 2017, arts. 1º e 2º). Pelos números da Tabela 1, um desconto de até 3% no Pix empata com o crédito à vista, e de até 9% com o de doze vezes.

**Parcelas com juros do cliente.** Nessa modalidade, o emissor financia o comprador e a loja recebe como venda à vista. Ofereça três vezes sem acréscimo e o restante com juros, e a maior parte da perda desaparece.

**Crédito de imposto sobre a taxa.** Empresas do regime regular poderão descontar o IBS e a CBS pagos pela credenciadora sobre a remuneração dela (Brasil, 2025, art. 218). Com R$ 2.000 mensais de taxa e a CBS de 10,4% prevista para março de 2027, o crédito pode chegar perto de R$ 200. Quem recolhe pelo Simples dentro da guia única não tem esse direito. O [split payment](/artigos/split-payment-reforma-tributaria-quando-comeca/) é outro assunto: muda o momento em que o imposto sai da venda e deixa o custo do cartão igual.

O Brasil e a Austrália tomaram caminhos opostos. Lá, o lojista podia acrescentar o custo do cartão ao preço. O banco central decidiu acabar com esse acréscimo em 1º de outubro de 2026 e, em troca, reduziu os limites do intercâmbio. No mesmo estudo, registrou que os pequenos comerciantes pagam as taxas mais altas (Reserve Bank of Australia, 2026). Aqui a diferença de preço continua permitida, e é a loja que precisa usá-la.

## O que as médias não mostram
Os dados do Banco Central não separam o tamanho do lojista. Uma loja de bairro costuma pagar mais do que os 2,09%, como mostra a tabela da PagBank, e eles não dizem quanto. Também ficam de fora o aluguel da máquina e as tarifas fixas. Uma mensalidade de R$ 80 acrescenta 0,8 ponto para quem vende R$ 10 mil por mês, e quase nada para quem vende R$ 200 mil.

Por isso o seu extrato é melhor do que qualquer tabela. Some tudo o que a credenciadora reteve em um mês e divida pela venda no cartão.

## Uma hora com o extrato
Separe as vendas do último mês em débito, crédito à vista e parcelado. Calcule a taxa de cada grupo e ponha ao lado da Tabela 1. Veja se existe antecipação automática ligada, porque muitos planos já vêm com ela.

Peça proposta a duas credenciadoras com o mesmo volume e o mesmo prazo, e leve a melhor para a sua atual. Depois mude o que mais pesa: o número de parcelas sem juros. Reduzir de doze para seis vezes economiza R$ 3,27 em cada R$ 100, mais do que qualquer desconto de taxa que o vendedor da maquininha vá oferecer.
''',
    refs=["BANCO CENTRAL DO BRASIL. **Estatísticas de meios de pagamentos**: taxas de desconto de cartões por trimestre, 2º trim. 2023 e 2º trim. 2026. Brasília, DF, 2026a. Disponível em: <https://dadosabertos.bcb.gov.br/dataset/estatisticas-meios-pagamentos>. Acesso em: 31 dez. 2026.", "BANCO CENTRAL DO BRASIL. **Sistema Gerenciador de Séries Temporais**: taxa média de juros da antecipação de faturas de cartão (série 20721) e do capital de giro com prazo de até 365 dias (série 20722), nov. 2026. Brasília, DF, 2026b. Disponível em: <https://api.bcb.gov.br/dados/serie/bcdata.sgs.20721/dados/ultimos/12?formato=json>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei Complementar nº 214, de 16 de janeiro de 2025**. Institui o IBS, a CBS e o Imposto Seletivo. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei nº 13.455, de 26 de junho de 2017**. Dispõe sobre a diferenciação de preços em função do prazo ou do instrumento de pagamento. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2017/lei/l13455.htm>. Acesso em: 31 dez. 2026.", "CIELO. **Prazo de recebimento da maquininha**. Barueri, atualizado em 7 maio 2026. Disponível em: <https://blog.cielo.com.br/cielo-e-voce/prazo-recebimento-maquininha/>. Acesso em: 31 dez. 2026.", "MATTOS FILHO. **Regras sobre tarifas de intercâmbio e prazos de liquidação**: Resolução BCB nº 246/2022. São Paulo, 2022. Disponível em: <https://www.mattosfilho.com.br/unico/regras-tarifas-intercambio-prazos-liquidacao/>. Acesso em: 31 dez. 2026.", "PAGBANK. **Taxa de maquininha PagBank**: confira os valores. São Paulo, atualizado em 11 nov. 2026. Disponível em: <https://blog.pagbank.com.br/taxa-de-maquininha-pagbank-confira-os-valores-para-debito-credito-e-compras-parceladas>. Acesso em: 31 dez. 2026.", "RESERVE BANK OF AUSTRALIA. **Review of retail payments regulation**: conclusions paper. Sydney, mar. 2026. Disponível em: <https://www.rba.gov.au/payments-and-infrastructure/review-of-retail-payments-regulation/2026-03/index.html>. Acesso em: 31 dez. 2026."],
    pitch='Calculamos o custo real de cada forma de venda no seu extrato, comparamos propostas e revemos parcelas, antecipação e preço.',
    msg='Olá! Li o artigo sobre o custo do cartão e quero saber quanto sobra das minhas vendas.',
    chamada='Você envia o extrato de um mês da maquininha, e recebe o custo por forma de venda e a lista do que negociar.',
    faq=[
        ('Qual é a taxa média de maquininha no Brasil?', 'No segundo trimestre de 2026, 1,05% no débito e 2,09% no crédito, somando todas as bandeiras e prazos, segundo cálculo nosso com os dados abertos do Banco Central. No crédito à vista foi de 1,91%, e acima de seis parcelas, de 2,39%. São médias pelo valor vendido, puxadas para baixo pelas grandes redes. Planos para pequenos negócios costumam ficar acima delas, sobretudo os que pagam na hora, porque essa taxa traz juros dentro. Para comparar com justiça, use sempre a mesma função, o mesmo número de parcelas e o mesmo dia de recebimento.'),
        ('Vale a pena antecipar as vendas do cartão?', 'Compare juros com juros. A antecipação de faturas custava em média 15% ao ano em novembro de 2026, e o capital de giro de até um ano, 25,12%. Se a empresa usaria o segundo, antecipar sai mais barato. Se tem dinheiro parado, esperar rende mais. O problema aparece na antecipação automática de tudo, todos os dias, sem olhar o saldo: ela vira um empréstimo permanente. Peça a taxa mensal por escrito, antecipe só o valor que falta e anote a data. Outras instituições também podem comprar esses recebíveis, então cote fora da credenciadora antes de aceitar.'),
        ('Posso passar a taxa do cartão para o cliente?', 'A lei permite preço diferente conforme o prazo e o instrumento de pagamento, e a cláusula de contrato que proíbe isso é nula. A forma mais simples é anunciar o preço do cartão e dar desconto no Pix ou no dinheiro, com o valor visível antes da compra. O preço maior só no caixa, sem aviso, gera reclamação com razão. Calcule o desconto pelo que você economiza de fato: cerca de 3% em relação ao crédito à vista, pela Tabela 1. Oferecer 10% para fugir de um custo de 3% reduz o lucro em vez de aumentar.'),
        ('Maquininha sem mensalidade é mais barata?', 'Depende da venda. Sem mensalidade, a taxa por operação costuma ser maior. Divida a mensalidade do plano com taxa menor pela diferença entre as duas taxas: se ela é de R$ 90 e a diferença é de 0,6 ponto, o plano pago compensa acima de R$ 15 mil por mês em vendas no cartão. Abaixo disso, fique com o gratuito. Veja também se o plano exige venda mínima, se a taxa promocional tem prazo para acabar e se há multa de saída. Uma taxa menor por doze meses pode subir no décimo terceiro sem que ninguém avise.'),
        ('Como conferir se a credenciadora cobrou o que prometeu?', 'Escolha um dia e compare venda por venda: valor, bandeira, parcelas, taxa aplicada e data do crédito. Três diferenças aparecem com mais frequência: débito lançado como crédito, venda à vista tarifada como parcelada e antecipação cobrada sem pedido. Guarde a proposta comercial e as mensagens do vendedor, porque elas fazem parte do que foi combinado. Achando erro, reclame por escrito com a lista das vendas, peça o estorno e fixe um prazo de resposta. Se não resolver, registre reclamação no Banco Central, que supervisiona as instituições de pagamento, e avalie a troca antes do vencimento do contrato.'),
    ],
    fontes=[],
    leia=['desconto-para-pagamento-a-vista-quanto-dar', 'tarifas-bancarias-da-empresa-o-que-pode-ser-cobrado', 'financiamento-ou-capital-de-giro-custo-total'],
    casos=[
        ('Vendo em 12 vezes e falta dinheiro', 'Calculamos quanto cada parcela sem acréscimo custa e propomos novo limite, com o restante em juros pagos pelo cliente. Testamos o efeito na venda.', 'Olá! Li o artigo sobre o custo do cartão. Vendo em 12 vezes e meu caixa está apertado.'),
        ('A maquininha antecipa tudo sozinha', 'Medimos o juro dentro da taxa e comparamos com o banco. Se for caro, indicamos como desligar e quanto antecipar em cada semana.', 'Olá! Li o artigo sobre o custo do cartão. Minha maquininha antecipa tudo e quero saber o custo.'),
        ('Recebi proposta de outra credenciadora', 'Colocamos as duas propostas no mesmo prazo e no mesmo volume, com mensalidade e multa de saída. Você vê a diferença em reais por mês.', 'Olá! Li o artigo sobre o custo do cartão. Recebi uma proposta e quero comparar com a atual.'),
    ],
    venda={'h': 'Em 12 vezes, sobram R$ 90,56 de cada R$ 100', 'abre': 'A taxa aparece no extrato. O custo do prazo, não, e é ele que leva a maior parte do dinheiro. Com um mês de vendas dá para saber quanto cada forma de pagamento deixa na empresa e o que mudar primeiro. Nós fazemos essa leitura:', 'faz': ['calculamos o custo de cada forma de venda, com taxa, prazo e antecipação;', 'colocamos propostas de credenciadoras na mesma base e preparamos a negociação;', 'revemos parcelas sem acréscimo, desconto no Pix e a informação do preço na loja.'], 'manda': 'Envie primeiro o extrato de um mês da maquininha e a taxa do seu capital de giro. Devolvemos quanto sobra por forma de venda.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre o custo do cartão e quero rever as minhas taxas e prazos.'},
)
TEMA = 'caixa-credito-e-dividas'
OUTROS_TEMAS = ['preco-e-margem']
SUBTEMA = 'banco-e-credito'
AREA = 'contabilidade-consultiva-e-financas'
ANCORA = 'Quanto sobra de cada R$ 100 no cartão'
CONVITE = ('A sua maquininha cobra mais do que a média? Envie o extrato de um mês, e calculamos quanto sobra por forma de venda.', None)
CAPA = ("credito", lambda c: f'{c.coin(300, 330, 150, "100", fs=120)}{c.arrow(480, 330, 660, 330)}{c._cal(690, 160, "VEZES", "12")}{c.coin(1030, 450, 130, "90,56", fs=66)}')
