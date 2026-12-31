# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='ticket-medio-engana-media-mediana',
    data='2027-02-08',
    chip=('preco', 'Números'),
    crumb='Tíquete médio',
    title='Tíquete médio: por que ele engana e o que usar no lugar',
    h1='Tíquete médio: por que ele descreve um cliente que quase não existe, com a conta em 69.579 pedidos',
    desc='Em 69.579 pedidos, só 7,5% ficaram perto do tíquete médio. A mediana foi 28% menor. Veja como usar os dois números no frete, na meta e no caixa.',
    alt='Fila de moedas de tamanhos parecidos e uma muito maior no fim',
    llms='tíquete médio, média e mediana: levantamento próprio com 69.579 pedidos da CDNOW (média US$ 35,93, mediana US$ 25,98, 34% dos pedidos acima da média, 7,5% a até 10% dela), frete grátis definido pela média ou pela mediana, meta de vendas, exemplo de dez pedidos, Daniels (1952) e o piloto médio; quando a média é a medida certa (caixa e receita).',
    curta='porque poucas vendas grandes puxam a média para cima, e ela passa a descrever um pedido raro. Em 69.579 pedidos que medimos, a média foi US$ 35,93, e o pedido do meio, US$ 25,98. Só 7,5% ficaram perto da média. Para frete, oferta e meta de vendedor, use a mediana. Para prever o caixa, continue com a média.',
    corpo='''
## Dez vendas e um cliente imaginário
Uma loja fez dez vendas na terça-feira, em reais: 35, 38, 40, 42, 45, 48, 50, 52, 60 e 590.

A soma é R$ 1.000. O tíquete médio, R$ 100.

Olhe a lista de novo. Ninguém gastou nada parecido com R$ 100. Nove pessoas gastaram até R$ 60, e uma levou quase seiscentos. Se a gerente criar um kit de R$ 99 "para o cliente típico", terá feito um produto para alguém que não passou pela porta.

Agora ponha as dez em ordem e olhe o meio: entre 45 e 48. É a **mediana**, R$ 46,50. Metade gastou menos, metade gastou mais. Tire a venda de 590, e a média despenca para R$ 45,56. A mediana vai a R$ 45. Uma depende de um único cliente. A outra quase não se mexeu.

## O mesmo efeito em 69.579 pedidos
Dez vendas são um exemplo montado. Para ver um caso real, medimos todos os pedidos com valor de uma loja virtual americana de discos, a CDNOW, entre janeiro de 1997 e junho de 1998, em uma base aberta usada em estudos de recompra (Fader; Hardie, 2001; Hardie, 2013).

A média foi de **US$ 35,93**. A mediana, de **US$ 25,98**, ou 28% menor. Dois em cada três pedidos ficaram abaixo da média.

E quantos ficaram perto dela, com até 10% de diferença para cima ou para baixo? Só 7,5%.

GRAF|Gráfico 1 – Onde os pedidos realmente estão|Parte dos pedidos em cada faixa de valor, em %|elaboração própria, com os dados descritos em Hardie (2013). A média, de US$ 35,93, cai na faixa marcada.
: Até US$ 10 = 5 | 5,4%
: US$ 10 a 15 = 25 | 25,1%
: US$ 15 a 20 = 10 | 10,1%
: US$ 20 a 30 = 19 | 19,3%
: US$ 30 a 40 = 11 | 11,1% | *
: US$ 40 a 60 = 15 | 14,9%
: US$ 60 a 100 = 10 | 9,6%
: Acima de US$ 100 = 5 | 4,5%

O valor mais frequente de todos foi US$ 11,77, repetido 2.325 vezes. Provavelmente é um disco com frete. A loja tinha, portanto, três respostas para "quanto o cliente gasta": 12, 26 e 36. Cada uma serve a uma decisão.

O mesmo ocorre com o cliente, somadas todas as compras dele. Em dezoito meses, a média foi de US$ 106,08 por pessoa, e a mediana, de US$ 43,40. Quem calcula quanto pode gastar para atrair um comprador pela média paga mais do que a maioria deles devolve.

## O piloto médio não cabia em nenhum avião
A história mais famosa sobre isso é militar. Em 1952, Gilbert Daniels comparou 4.063 aviadores americanos em dez medidas do corpo usadas para projetar roupas. Chamou de "médio" quem ficava na faixa central de cada medida, perto de 30% do grupo.

Na primeira medida, sobraram 1.055 homens. Na segunda, 302. Na terceira, 143. Ao fim das dez, **nenhum** (Daniels, 1952).

Quem projetasse para o piloto médio projetaria para ninguém. Com clientes acontece igual: o gasto médio, na frequência média, com a idade média e no horário médio descreve uma pessoa que talvez não esteja no cadastro.

AD

## Frete grátis: a decisão que a média estraga
Um conselho comum manda fixar o frete grátis um pouco acima do tíquete médio, para que o cliente acrescente um item. Aplicamos o conselho aos pedidos da base, com limite 20% acima da média e, depois, 20% acima da mediana.

TAB|Quem o limite do frete grátis alcança, conforme a referência usada|elaboração própria, com os dados descritos em Hardie (2013).
| Situação do pedido | Limite pela média, US$ 43,12 | Limite pela mediana, US$ 31,18 |
| Já passava do limite | 25,6% | 38,4% |
| Faltavam até US$ 10 | 10,9% | 19,9% |
| Faltava mais do que isso | 63,5% | 41,7% |

O alvo do frete grátis é a segunda linha: quem está perto e pode acrescentar um item. Com a média, são 11 em cada 100 pedidos. Com a mediana, 20. A oferta passa a falar com quase o dobro de gente.

Há um custo, e ele está na primeira linha. Com o limite menor, 38% dos pedidos ganham frete sem mudar nada, contra 26%. A escolha depende da margem. Suponha frete de R$ 12 e margem de R$ 15 no item acrescentado. A loja gasta 12 com cada um dos que já passavam e ganha 3 com cada um que acrescenta. Nem todos os 20 acrescentando pagariam a conta. O frete grátis se sustenta quando o item extra tem margem alta ou quando ele traz pedido que não viria. **Teste antes de anunciar**, com a quantidade de visitas calculada em [quantas visitas um teste precisa](/artigos/teste-ab-loja-pequena-quantas-visitas/).

## Quando a média é o número certo
A mediana tem um defeito: não soma. Multiplique a mediana pelos 69.579 pedidos, e a receita calculada fica 28% abaixo da verdadeira. A média, multiplicada pelo número de vendas, devolve o total exato.

TAB|Qual medida usar em cada decisão|elaboração própria.
| Decisão | Medida | Motivo |
| Prever receita e caixa | Média | Multiplicada pelas vendas, dá o total |
| Frete grátis, kit e brinde | Mediana | Mostra o pedido comum |
| Meta de vendedor | Mediana e quantidade | Uma venda rara não salva o mês |
| Limite de crédito e estoque de segurança | Faixa dos 10% maiores | O risco está na ponta |
| Preço de entrada | Valor mais repetido | É por onde o cliente começa |

O erro contrário também custa. Uma empresa de projetos que ignora a venda grande por ser "exceção" pode cortar o vendedor que traz, uma vez por ano, um terço da receita. No levantamento, o 1% de pedidos mais altos somou 7,1% do faturamento.

## A meta que premia a sorte
Imagine dois vendedores com vinte vendas no mês. O primeiro fecha com média de R$ 210 e mediana de R$ 80, por causa de um pedido enorme. O segundo tem média de R$ 130 e mediana de R$ 125.

Pela média, o primeiro ganha o prêmio. Pela mediana, percebe-se que o segundo vende melhor quase todos os dias, e que vale descobrir o que ele oferece no balcão. A premiação justa olha as duas coisas: o valor que entrou e a venda comum. Se há comissão em contrato, a troca da regra pede acordo por escrito, como na [representação comercial](/artigos/representacao-comercial-comissao-e-rescisao/).

## Três fórmulas e uma ordem de trabalho
Exporte as vendas de três meses com o valor de cada pedido. Na planilha, com os valores em B2:B1001:

**=MÉDIA(B2:B1001)** dá o tíquete médio.

**=MED(B2:B1001)** dá a mediana.

**=PERCENTIL(B2:B1001;0,9)** dá o valor que só 10% dos pedidos ultrapassam.

Divida a mediana pela média. Perto de 1, os pedidos são parecidos, e tanto faz. Abaixo de 0,8, existe cauda, e as decisões voltadas ao cliente comum pedem a mediana. Na nossa base deu 0,72.

Se der abaixo de 0,5, desconfie de dois públicos misturados, como consumidor e revenda. Separe os dois antes de qualquer média. O [preço de cada grupo](/artigos/como-precificar-com-cbs-e-ibs/) também muda, porque a empresa que compra pode aproveitar crédito de imposto e o consumidor não.

A base que usamos é antiga e de um produto só, então as proporções não se transferem para a sua loja. O formato, muitos pedidos pequenos e poucos enormes, aparece em quase todo comércio, e a divisão acima revela em um minuto se é o seu caso. Faça essa conta hoje, antes de fixar o próximo limite de frete, e guarde o resultado para repetir em três meses.
''',
    refs=["DANIELS, G. S. **The “average man”?** Wright-Patterson Air Force Base: Wright Air Development Center, 1952. (Technical Note WCRD 53-7). Disponível em: <https://apps.dtic.mil/sti/tr/pdf/AD0010203.pdf>. Acesso em: 31 dez. 2026.", "FADER, P. S.; HARDIE, B. G. S. Forecasting repeat sales at CDNOW: a case study. **Interfaces**, v. 31, n. 3, p. S94-S107, 2001. Disponível em: <https://brucehardie.com/abstracts/abstract-cdnow.html>. Acesso em: 31 dez. 2026.", "HARDIE, B. G. S. **Notes on the CDNOW master data set**. Londres, 2013. Disponível em: <https://www.brucehardie.com/notes/026/notes_on_CDNOW_master.pdf>. Acesso em: 31 dez. 2026."],
    pitch='Analisamos os seus pedidos, separamos os públicos e refazemos frete grátis, kits e metas com o número certo para cada decisão.',
    msg='Olá! Li o artigo sobre tíquete médio e quero analisar os pedidos da minha loja.',
    chamada='Você envia a lista de pedidos de três meses, e recebe média, mediana, faixas e o limite de frete que alcança mais gente.',
    faq=[
        ('Qual a diferença entre média, mediana e moda?', 'A média é a soma dividida pela quantidade. A mediana é o valor do meio, com as vendas em ordem. A moda é o valor que mais se repete. Em uma lista com 10, 10, 20, 30 e 130, a média é 40, a mediana é 20 e a moda é 10. Quando os valores são parecidos entre si, as três quase coincidem. Quando existe cauda, com poucas vendas muito altas, a média sobe e se afasta das outras. Por isso, o relatório útil mostra as três lado a lado, com o número de pedidos do período e a data de início e fim.'),
        ('Aumentar o tíquete médio é uma boa meta?', 'É uma meta fácil de cumprir do jeito errado. Basta perder os clientes pequenos, e a média sobe com a receita caindo. Também sobe quando entra uma venda atípica que não volta. Se quiser usar, acompanhe junto o número de pedidos e a margem total. A combinação mostra se o crescimento é saudável: mais dinheiro por pedido, sem menos pedidos e sem desconto que consuma o ganho. Outra opção é medir itens por pedido, que o vendedor controla melhor, e fixar a meta pela mediana, que não muda por causa de uma compra só.'),
        ('Devo retirar as vendas muito grandes do cálculo?', 'Retirar em silêncio, não. Elas são receita de verdade. Mostre as duas contas, com e sem, e diga qual foi o corte. No levantamento, sem o 1% de pedidos mais altos, a média caiu de US$ 35,93 para US$ 33,74, e a mediana mal saiu do lugar. Retire definitivamente apenas o que é erro: pedido duplicado, digitação com zero a mais, venda cancelada ainda na lista. Para o resto, a saída é separar por tipo de cliente. Revenda, empresa e consumidor têm pedidos de tamanhos tão diferentes que uma média única deles informa pouco sobre qualquer um.'),
        ('Quantos pedidos preciso para confiar na mediana?', 'Com cem pedidos a mediana já é bastante estável para decisões de frete e kit. Com menos de trinta, ela ainda muda de uma semana para outra, embora oscile menos que a média quando há vendas muito altas. Uma verificação rápida: calcule a mediana da primeira metade do período e a da segunda. Se a diferença passar de 15%, espere juntar mais vendas ou veja se houve promoção no meio. Compare sempre períodos iguais, porque dezembro e datas de presente mudam o pedido comum. Anote também o número de pedidos ao lado do resultado, para quem lê saber o peso dele.'),
        ('Como usar isso para prever o caixa?', 'Use a média, porque ela multiplicada pela quantidade de vendas dá a receita. O cuidado está em reconhecer quanto dela depende de poucas vendas. Monte duas previsões: uma com todos os pedidos e outra sem os maiores. A diferença é o dinheiro que pode não aparecer no mês. Se as contas fixas só fecham na primeira previsão, a empresa depende de vendas raras e precisa de reserva ou de linha de crédito contratada antes. A planilha de treze semanas de caixa disponível no site aceita as duas versões, semana a semana, e mostra em qual delas o saldo fica negativo.'),
    ],
    fontes=[],
    leia=['regra-80-20-clientes-pequena-empresa', 'teste-ab-loja-pequena-quantas-visitas', 'como-precificar-com-cbs-e-ibs'],
    casos=[
        ('Meu frete por minha conta dá prejuízo', 'Medimos quantos pedidos já passavam do limite, quantos acrescentaram item e a margem de cada grupo. Com isso, definimos novo limite ou encerramos a oferta.', 'Olá! Li o artigo sobre tíquete médio. O frete que eu pago está dando prejuízo e quero rever o limite.'),
        ('Quero mudar a meta dos vendedores', 'Comparamos média, mediana e quantidade de cada vendedor e propomos uma regra que premie a venda de todo dia, com a mudança escrita e assinada.', 'Olá! Li o artigo sobre tíquete médio. Quero mudar a meta de vendas sem criar problema com a equipe.'),
        ('Vendo para empresa e para consumidor', 'Separamos os dois públicos, porque pedido, preço e imposto são diferentes. Cada um recebe tabela, pedido mínimo e condição de pagamento próprios.', 'Olá! Li o artigo sobre tíquete médio. Vendo para empresa e consumidor e quero separar as contas.'),
    ],
    venda={'h': 'Só 7,5% dos pedidos ficavam perto do tíquete médio', 'abre': 'Frete, kit, brinde e meta calculados pela média falam com um cliente raro, e a loja paga a oferta para quem já compraria. A correção começa com a lista de pedidos que você já tem no sistema. Nós transformamos essa lista em decisão:', 'faz': ['separamos os públicos e calculamos média, mediana e faixas de cada um;', 'definimos o limite de frete e o valor do kit pela margem, com teste antes do anúncio;', 'reescrevemos a regra de meta e comissão para premiar a venda de todo dia.'], 'manda': 'Envie primeiro a exportação dos pedidos de três meses, com data e valor, sem nome de cliente. Devolvemos as faixas.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre tíquete médio e quero rever frete, kits e metas com os meus pedidos.'},
)
TEMA = 'economia-e-comportamento'
OUTROS_TEMAS = ['preco-e-margem']
SUBTEMA = 'economia-e-numeros'
AREA = 'contabilidade-consultiva-e-financas'
ANCORA = 'Tíquete médio: por que ele engana'
CONVITE = ('O seu frete grátis fala com o cliente comum? Envie a lista de pedidos, e calculamos o limite certo.', None)
CAPA = ("preco", lambda c: f'{"".join(c.coin(200 + i*112, 440, 46, "R$", fill="url(#cream)", fs=34) for i in range(5))}{c.coin(910, 330, 165, "590", fs=110)}')
