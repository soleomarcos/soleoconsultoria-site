# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='estoque-parado-quanto-custa-por-mes-liquidar-ou-esperar',
    data='2027-02-19',
    chip=('preco', 'Estoque'),
    crumb='Estoque parado',
    title='Estoque parado: quanto custa por mês, liquidar ou esperar',
    h1='Estoque parado: quanto ele custa por mês e como decidir entre liquidar e esperar?',
    desc='Um lote de R$ 60 mil custa R$ 1.131 por mês só de juro. Veja a tabela do menor preço que vale aceitar hoje, conforme a chance de vender mais caro depois.',
    alt='Pilhas de caixas paradas, calendário de seis meses e moeda com desconto',
    llms='estoque parado: custo mensal (juro de 1,885% ao mês), decisão entre liquidar e esperar pelo valor de hoje da venda futura, tabela de preço mínimo por prazo e probabilidade, chance de corte de 82%, perda de estoque no Lucro Real (Decreto 9.580, art. 303), estorno de crédito do IBS e da CBS (LC 214, art. 47, § 6º), redução ao valor de venda (NBC TG 1002, item 13.1), Castellano e Glock (2021).',
    curta='compare o que oferecem hoje com o que a venda futura vale hoje, e esqueça o que você pagou. Leve o preço esperado, multiplique pela chance de vender e desconte o juro e as despesas dos meses de espera. Para um lote que talvez saia por R$ 60 mil em seis meses, com 70% de chance, aceitar R$ 45 mil agora é melhor. Esperar só ganha quando a chance passa de 82%.',
    corpo='''
## A oferta de R$ 45 mil
Um distribuidor de material elétrico tem um lote de luminárias que custou R$ 60 mil e não gira há sete meses. Um comprador de saldos oferece R$ 45 mil à vista. O dono recusa, porque "é prejuízo de R$ 15 mil".

O prejuízo já aconteceu. Os R$ 60 mil saíram da conta há sete meses, e nenhuma decisão de hoje os traz de volta. O que ainda pode mudar é o que entra daqui em diante. Por isso o **custo de compra**, que serve para apurar o lucro, não ajuda a escolher entre vender e esperar. Ajudam outros três números: quanto o lote pode render depois, qual é a chance de isso acontecer e quanto custa aguardar.

## O que sai da conta a cada mês de espera
O maior custo é o do dinheiro. Se a empresa usa capital de giro a 25,12% ao ano, média de novembro de 2026 (Banco Central do Brasil, 2026), cada mês custa 1,885% do valor parado. No lote de R$ 60 mil, são R$ 1.131 por mês. Em sete meses, perto de R$ 8.400.

Depois vêm os gastos que acabariam com a venda do lote: seguro, aluguel de depósito externo, perda e avaria. No exemplo, R$ 400 por mês, o que leva o total a R$ 1.531.

O aluguel do próprio galpão fica de fora. Ele será pago com ou sem as luminárias, a menos que o espaço liberado seja usado ou devolvido. A distinção tem efeito medido: Castellano e Glock (2021) refizeram a conta do lote de compra com custos reais de armazéns industriais e mostraram que incluir despesas fixas na taxa de estocagem leva a decisões piores. Corrigida a taxa, o tamanho ideal do lote ficou de 9,1% a 31,6% maior. São indústrias de outros países, com custos diferentes dos seus. O princípio é o mesmo: só entra na conta o que muda com a decisão.

## A conta das duas opções
O dono acredita que em seis meses venderá o lote pelos R$ 60 mil. Quando pressionado, calcula a chance em 70%. Se não der certo, restará o sucateiro, por R$ 20 mil.

- **Valor esperado da venda:** 70% de R$ 60 mil mais 30% de R$ 20 mil, igual a R$ 48 mil.
- **Trazido para hoje:** R$ 48 mil divididos por 1,01885 elevado a seis, igual a R$ 42,9 mil.
- **Menos as despesas de seis meses:** R$ 2,2 mil, também em valor de hoje.
- **Resultado:** esperar vale R$ 40,7 mil.

GRAF|Gráfico 1 – Esperar só ganha com chance alta de vender pelo preço cheio|Valor de hoje, em R$|elaboração própria, com seis meses de espera e os dados do exemplo.
: Vender hoje = 78 | 45.000 | *
: Esperar, com 100% de chance = 89 | 51.391
: Esperar, com 85% de chance = 80 | 46.027
: Esperar, com 70% de chance = 70 | 40.663
: Esperar, com 50% de chance = 58 | 33.511

Os R$ 45 mil ganham por R$ 4,3 mil. A decisão se inverte quando a chance de vender pelo preço cheio passa de 82%. Essa é a pergunta a fazer ao vendedor: "você apostaria quatro em cada cinco que isso sai em seis meses?".

Se o dinheiro parado é próprio e estaria aplicado a 13,75% ao ano, o custo cai e o ponto de virada desce para 76%. Com 70% de chance, a oferta ainda vence.

## O menor preço que vale aceitar
TAB|Menor preço de hoje que empata com esperar, em % do preço que se espera obter|elaboração própria; juro de 25,12% ao ano, despesas de R$ 400 por mês em um lote de R$ 60 mil e um terço do preço se a venda falhar.
| Meses de espera | Venda certa | Chance de 85% | Chance de 70% | Chance de 50% |
| 2 | 95 | 85 | 76 | 63 |
| 4 | 90 | 81 | 72 | 59 |
| 6 | 86 | 77 | 68 | 56 |
| 9 | 79 | 71 | 62 | 51 |
| 12 | 73 | 65 | 57 | 46 |

Leia assim: se você espera vender em nove meses e a chance é de 70%, qualquer oferta acima de 62% do preço futuro já é boa. Mesmo a venda certa daqui a um ano perde mais de um quarto do valor. Quem dá 25% de desconto em peça que levaria um ano para sair não perde dinheiro com isso.

A chance pesa mais do que o tempo. Passar de 85% para 50% custa 21 pontos em seis meses. Esperar mais seis meses custa 12. Para estimar a chance, olhe o que já houve: das peças que completaram sete meses paradas no ano passado, quantas saíram pelo preço cheio?

AD

## O imposto e o balanço mudam a data, e às vezes a escolha
**Venda com prejuízo.** No Lucro Real, a diferença entre o custo e o preço reduz o lucro tributável do período. No Presumido e no Simples, o imposto incide sobre a receita, e a perda não abate nada.

**Produto que estragou ou ficou sem uso.** No Lucro Real, a perda só entra no custo com comprovação. Para mercadoria obsoleta sem valor de venda, o regulamento pede laudo de autoridade fiscal chamada a certificar a destruição. Para a vencida ou imprópria, laudo de autoridade sanitária ou de segurança (Brasil, 2018, art. 303, II). Jogar fora sem laudo custa o produto e a dedução.

**Crédito dos tributos novos.** Quem vende barato mantém o crédito de IBS e CBS da compra. Quem deixa a mercadoria perecer, deteriorar ou ser roubada tem de devolvê-lo (Brasil, 2025, art. 47, § 6º). Com a cobrança da CBS a partir de março de 2027, vender por pouco passa a ter mais essa vantagem sobre descartar. O funcionamento está em [crédito de CBS e IBS](/artigos/credito-de-cbs-e-ibs-como-funciona/).

**Balanço.** O estoque aparece pelo menor valor entre o custo e o preço estimado de venda, descontadas as despesas para vender (Conselho Federal de Contabilidade, 2021, item 13.1). Se as luminárias valem R$ 45 mil, mostrar R$ 60 mil engana o sócio e o banco.

## Quando esperar é o certo
A conta aponta para a espera em três situações: produto com data de procura conhecida, como ventilador em julho; item que completa a linha e traz a venda de outros; e falta do produto no fabricante, com preço subindo. Nos três, a chance passa de 85% ou o preço futuro é maior do que o atual.

Cuidado com outro efeito. Liquidar para o mesmo cliente que compra pelo preço cheio ensina-o a aguardar a promoção. Venda o saldo por outro canal, em lote fechado ou para outra região.

## O que fazer com a lista de amanhã
Peça o relatório de itens sem venda há mais de 120 dias, com custo total. Ordene pelo valor. Em geral poucos itens concentram a maior parte do dinheiro.

Para os dez primeiros, escreva três números: preço provável, meses e chance. Consulte a tabela, fixe o menor preço aceitável e dê 30 dias para vender. O que não sair nesse prazo desce uma linha. Ao mesmo tempo, suspenda a compra desses itens, porque a reposição automática é o que costuma criar o próximo lote parado. Para saber quanto o estoque inteiro pesa no caixa, calcule o [ciclo financeiro](/artigos/ciclo-financeiro-quantos-dias-a-empresa-financia-o-cliente/). Para as mudanças de imposto do ano, veja [o que muda em 2027](/artigos/reforma-tributaria-2027-o-que-muda/).
''',
    refs=["BANCO CENTRAL DO BRASIL. **Sistema Gerenciador de Séries Temporais**: Selic (série 432) e juros de capital de giro até 365 dias (série 20722), nov. 2026. Brasília, DF, 2026. Disponível em: <https://api.bcb.gov.br/dados/serie/bcdata.sgs.20722/dados/ultimos/12?formato=json>. Acesso em: 1 jan. 2027.", "BRASIL. **Decreto nº 9.580, de 22 de novembro de 2018**. Regulamenta o imposto sobre a renda. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/decreto/D9580.htm>. Acesso em: 1 jan. 2027.", "BRASIL. **Lei Complementar nº 214, de 16 de janeiro de 2025**. Institui o IBS, a CBS e o Imposto Seletivo. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm>. Acesso em: 1 jan. 2027.", "CASTELLANO, Davide; GLOCK, Christoph H. The average-cost formulation of lot sizing models and inventory carrying charges: a technical note. **Operations Management Research**, v. 14, n. 1, p. 194-201, 2021. Disponível em: <https://link.springer.com/article/10.1007/s12063-021-00191-2>. Acesso em: 1 jan. 2027.", "CONSELHO FEDERAL DE CONTABILIDADE. **NBC TG 1002**: contabilidade para microentidades. Brasília, DF: CFC, 2021. Disponível em: <https://www.normaslegais.com.br/legislacao/nbc-tg-1002-2021.htm>. Acesso em: 1 jan. 2027."],
    pitch='Calculamos o menor preço aceitável para cada item parado, com o seu juro e o seu histórico, e cuidamos do laudo e da nota quando há perda.',
    msg='Olá! Li o artigo sobre estoque parado e quero decidir o que liquidar na minha empresa.',
    chamada='Você envia a lista de itens sem giro com o custo, e recebe o preço mínimo de cada um, o prazo para vender e o tratamento fiscal.',
    faq=[
        ('A partir de quantos dias o estoque é considerado parado?', 'Depende do giro normal do produto. Uma referência prática é o dobro do tempo habitual. Se o item costuma sair em 45 dias e está há 90 sem venda, já merece atenção. Usar o mesmo prazo para tudo erra nos dois sentidos: uma peça de reposição cara pode ficar um ano na prateleira e cumprir sua função, enquanto um alimento ou uma coleção de moda perde valor em semanas. Separe também o que nunca vendeu do que parou de vender. O primeiro caso é erro de compra, e o segundo pode ser preço, exposição ou produto substituído por outro.'),
        ('Posso vender abaixo do custo?', 'Em geral, sim. A empresa define o próprio preço, e a liquidação de saldo, coleção antiga ou produto perto do vencimento é prática comum. O problema concorrencial aparece em outra situação, quando alguém com poder de mercado vende abaixo do custo sem justificativa para tirar o concorrente. Guarde a prova do motivo: relatório de giro, data de compra e anúncio da liquidação. Alguns produtos têm preço mínimo ou regra própria, e nas vendas com ICMS por substituição a base pode não acompanhar o desconto. Ao consumidor, informe defeito ou validade curta de forma visível.'),
        ('Como calcular o custo de estoque parado por mês?', 'Multiplique o valor do estoque parado pelo juro mensal que a empresa paga e some as despesas que só existem por causa dele. Com R$ 100 mil parados e juro de 1,885% ao mês, são R$ 1.885. Acrescente seguro proporcional, depósito alugado fora e a perda média por avaria ou validade. Não some aluguel e salários que continuariam iguais sem a mercadoria. Se a empresa não deve ao banco, use o rendimento que o dinheiro teria aplicado. Refaça quando a taxa mudar, porque o juro costuma ser mais da metade do total.'),
        ('Vale doar a mercadoria que não vende?', 'Pode valer quando o preço de saldo é muito baixo e o produto ainda serve. Compare três valores: o que o sucateiro paga, o custo de guardar ou destruir e o efeito dos tributos sobre a doação. A saída precisa de nota fiscal, e o tratamento do ICMS, do IBS e da CBS muda conforme o produto e quem recebe. No Lucro Real, a dedução de doações tem limites e exige entidade que cumpra requisitos. Consulte antes de entregar, pois uma doação sem documento aparece no inventário como falta de estoque, e a fiscalização pode tratá-la como venda sem nota.'),
        ('Como evitar que o estoque pare de novo?', 'Ataque a origem. Liste os itens parados e anote quem pediu, por que e em que quantidade. Três causas aparecem com frequência: lote mínimo do fornecedor, desconto por volume e pedido automático com parâmetro antigo. Para o desconto por volume, faça a conta: 5% a menos no preço não compensa se metade do lote ficar parada por seis meses, com juro de quase 12% no período. Fixe um limite de dias de estoque por item e peça aprovação para passar dele. Na compra de produto novo, comece com um mês de venda e reponha depois.'),
    ],
    fontes=[],
    leia=['credito-de-cbs-e-ibs-como-funciona', 'reforma-tributaria-2027-o-que-muda', 'ciclo-financeiro-quantos-dias-a-empresa-financia-o-cliente'],
    casos=[
        ('Tenho uma oferta abaixo do custo e não sei se aceito', 'Calculamos quanto a espera vale hoje, com o seu juro e a chance real de venda, e damos o menor preço aceitável.', 'Olá! Li o artigo sobre estoque parado. Recebi uma oferta abaixo do custo e quero saber se aceito.'),
        ('O depósito está cheio e o caixa vazio', 'Ordenamos os itens pelo dinheiro preso, definimos preço e prazo de cada um e mostramos quanto volta para o caixa em 30 e 60 dias.', 'Olá! Li o artigo sobre estoque parado. Estou com muito estoque e pouco caixa e quero um plano.'),
        ('Produto venceu ou ficou obsoleto', 'Verificamos que laudo a perda exige, o efeito no imposto de renda e o crédito a devolver, antes do descarte.', 'Olá! Li o artigo sobre estoque parado. Tenho produto vencido ou obsoleto e quero fazer a baixa corretamente.'),
    ],
    venda={'h': 'Um lote de R$ 60 mil parado custa R$ 1.531 por mês', 'abre': 'Cada item sem giro tem um preço abaixo do qual vale esperar e acima do qual vale vender. Sem esse número, a empresa recusa ofertas boas e dá desconto no que sairia sozinho. Nós calculamos a lista inteira:', 'faz': ['definimos o menor preço aceitável por item, com juro, despesas e chance de venda;', 'indicamos o canal de saída que não atrapalha o preço cheio;', 'cuidamos de laudo, nota e crédito tributário quando a mercadoria se perdeu.'], 'manda': 'Envie a lista de itens sem venda há mais de 120 dias, com custo e data de compra. Respondemos pelos maiores valores.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre estoque parado e quero a lista de preços mínimos para os itens sem giro.'},
)
TEMA = 'contabilidade-e-resultados'
OUTROS_TEMAS = ['caixa-credito-e-dividas']
SUBTEMA = 'custos-e-estoque'
AREA = 'contabilidade-consultiva-e-financas'
ANCORA = 'Estoque parado: liquidar ou esperar'
CONVITE = ('Que item está parado há mais tempo no seu depósito? Envie o custo e a data de compra, e calculamos o menor preço que vale aceitar.', None)
CAPA = ("preco", lambda c: f'{c._barras(150, 500, [260, 260, 260], {0})}{c._cal(520, 170, "MESES", "7")}{c.arrow(810, 330, 900, 330)}{c.coin(1030, 330, 110, "-25%", fs=66)}')
