# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='regra-80-20-clientes-pequena-empresa',
    data='2027-02-10',
    chip=('credito', 'Números'),
    crumb='Regra 80/20',
    title='Regra 80/20: vale para os clientes da pequena empresa?',
    h1='Regra 80/20 nos clientes: medimos 23.570 compradores de uma loja, e os 20% maiores trouxeram 68% da receita',
    desc='Em uma loja com 23.570 clientes, os 20% maiores fizeram 68% da receita em 18 meses. Com 30 clientes, o número oscila muito. Veja como medir o seu.',
    alt='Barras em ordem decrescente, com a primeira muito maior que as outras',
    llms='regra 80/20 (Pareto) aplicada a clientes: levantamento próprio com a base pública da CDNOW (23.570 clientes, 69.659 pedidos, 1997-1998), 20% maiores = 50,7% da receita em um mês e 67,8% em 18 meses; metade dos maiores não volta no semestre seguinte; faixa por tamanho de amostra (30, 50, 200 e 1.000 clientes); McCarthy e Winer (2019), Sharp e outros (2019), Juran (1974).',
    curta='em geral, menos do que 80. Na base que medimos, com 23.570 clientes, os 20% maiores fizeram 51% da receita em um mês e 68% em dezoito meses. Em 339 empresas de capital aberto, a média foi 67%. Com 30 ou 50 clientes, o acaso sozinho move o resultado mais de dez pontos para cada lado.',
    corpo='''
## O número que ninguém confere
A frase circula em reunião de vendas há décadas: vinte por cento dos clientes trazem oitenta por cento da receita. Dela saem decisões caras, como dispensar os pequenos, dar desconto aos grandes e dividir a equipe em duas.

O próprio autor da ideia, no mundo da gestão, voltou atrás em um ponto. Joseph Juran contou, em 1974, que havia aplicado o nome errado ao princípio. Vilfredo Pareto estudou a distribuição desigual da riqueza. Quem estendeu a observação a defeitos, estoque e clientes foi Juran, e o nome do economista italiano ficou por engano (Juran, 1974).

A dúvida útil é outra. Na sua empresa, qual é o número?

## O que medimos em 69.659 pedidos
Usamos uma base pública conhecida de quem estuda recompra: a loja de discos CDNOW, que vendia pela internet nos Estados Unidos. São 23.570 pessoas que compraram pela primeira vez entre janeiro e março de 1997, com todos os pedidos até junho de 1998, no total de US$ 2,5 milhões (Fader; Hardie, 2001; Hardie, 2013). Ordenamos os clientes pelo gasto e somamos a fatia dos 20% maiores.

TAB|Quanto da receita veio dos 20% maiores clientes, por período observado|elaboração própria, com os dados descritos em Hardie (2013).
| Período | Fatia dos 20% maiores | Clientes para somar 80% da receita |
| Primeiro mês | 50,7% | 50,5% |
| Três meses | 55,0% | 47,0% |
| Seis meses | 59,9% | 41,7% |
| Doze meses | 65,0% | 35,9% |
| Dezoito meses | 67,8% | 32,6% |

A regra não apareceu em nenhuma linha. E a mesma carteira deu 51% ou 68%, conforme o tempo da foto. No primeiro mês quase todos têm uma compra só, então ninguém está muito à frente. Com o passar dos meses, uns voltam e outros somem, e a distância cresce.

Esse é o primeiro cuidado: comparar a sua fatia de um trimestre com o 80 da frase é comparar períodos diferentes.

## O que dizem estudos com mais empresas
McCarthy e Winer (2019) calcularam a fatia em 339 empresas de capital aberto. A média foi de **67%**, com 68% em produtos sem assinatura e 59% em assinaturas. O resultado do nosso levantamento caiu quase em cima.

Em bens de supermercado, com mais de 100 mil famílias americanas acompanhadas por seis anos, a média por marca foi de 73% (Kim; Singh; Winer, 2017). Já Sharp, Romaniuk e Graham (2019) observaram perto de 50% quando a janela é de um ano, e cerca de 40% em um trimestre.

Produto, setor e janela mudam o número. Em um ano ou mais, a faixa honesta vai de 50 a 75. O 80 é um caso possível, longe de ser a regra.

O lucro é outra história. McCarthy e Winer (2019) encontraram concentração bem maior quando a conta usa lucro no lugar de venda, porque parte dos clientes dá prejuízo e puxa a soma para baixo.

## Com 30 clientes, o acaso fala mais alto
A pequena empresa raramente tem 23 mil compradores. Para ver o que acontece com poucos, sorteamos grupos da mesma base, 4.000 vezes cada tamanho, e refizemos a conta.

GRAF|Gráfico 1 – Quanto a fatia dos 20% maiores varia por sorteio|Diferença entre o resultado alto e o baixo, em pontos percentuais, em nove de cada dez sorteios|elaboração própria, com os dados descritos em Hardie (2013)
: 30 clientes = 29 | 28,9 | *
: 50 clientes = 23 | 23,0
: 200 clientes = 13 | 13,3
: 1.000 clientes = 6 | 6,4

Com 30 clientes, a fatia ficou entre 51% e 80%. A clientela de origem era idêntica em todos os sorteios. Ou seja, um escritório que mede 78% neste ano e 60% no próximo pode não ter mudado nada.

Vale também o contrário. Em grupos de 30, quase 5% dos sorteios passaram de 80. Quem encontra "o 80/20" na própria planilha talvez tenha encontrado só um ano com um comprador muito grande.

AD

## Os maiores de hoje são os maiores de amanhã?
Aqui está a parte que muda a decisão. Pegamos os 4.714 clientes que formavam os 20% maiores no primeiro semestre de 1997 e olhamos o semestre seguinte.

Só **52,6% compraram de novo**. Quase metade do grupo de elite não voltou nos seis meses seguintes. Ainda assim, os que voltaram fizeram 63,2% da receita do período.

Sharp, Romaniuk e Graham (2019) chegaram a resultado parecido com marcas de consumo: cerca de metade dos maiores compradores de um ano deixa o grupo no ano seguinte, e os compradores leves respondem por quase metade da venda.

A explicação é conhecida em estatística como **regressão à média**. Quem fez uma compra atípica entrou na lista dos maiores por causa dela. No período seguinte, volta ao seu normal. Um programa de vantagens montado só com a foto do ano passado premia, em parte, quem já foi embora.

## Meça a sua em seis colunas
Exporte as vendas de 12 meses com cliente, data e valor. Some por cliente, ordene do maior para o menor e calcule a fatia dos 20% primeiros. Depois:

**Repita com o ano anterior.** Conte quantos nomes estão nas duas listas. Se menos da metade se repete, trate a lista como passageira.

**Troque receita por margem.** Desconte frete, prazo, devolução e horas de atendimento. O maior em venda pode cair para o fim da fila, e a página sobre [preço e volume](/artigos/preco-ou-volume-1-por-cento-lucro-operacional/) mostra por que um desconto pequeno pesa tanto.

**Separe cliente de contrato.** Três empresas do mesmo dono são um cliente só.

TAB|O que fazer conforme a repetição da lista de maiores|elaboração própria, a partir do levantamento e de Sharp, Romaniuk e Graham (2019).
| A lista de maiores | Leitura | Próximo passo |
| Repete 70% ou mais dos nomes | Relação estável | Contrato, prazo e reajuste por escrito com cada um |
| Repete de 40% a 70% | Metade é ocasião | Contato no segundo e no terceiro mês sem compra |
| Repete menos de 40% | A venda vem de novos clientes | Investir em atrair, e não em clube de vantagens |

Os cortes da Tabela 2 são nossos e servem de partida. Ajuste ao intervalo normal entre compras do seu ramo: quem vende colchão não espera recompra em um ano.

## Quando esquecer a regra
Em venda recorrente com preço único, como mensalidade, a fatia dos 20% maiores fica perto de 20, e a pergunta útil passa a ser quem cancela. Em empresa com menos de quinze clientes, a porcentagem diz pouco: leia nome por nome e calcule quanto tempo o caixa aguenta sem o primeiro. O caminho para essa conta está em [como medir a concentração da carteira](/artigos/concentracao-de-clientes-como-calcular-hhi/).

Nosso levantamento tem limites claros. É uma loja, de um produto, em outro país, e nos anos 1990. A proporção exata não se transfere. O que se transfere é o comportamento: a fatia cresce com o tempo da janela, balança em grupo pequeno e troca de nomes a cada período.

## O que levar para a próxima reunião
Antes de dispensar pequenos ou dar desconto a grandes, leve duas listas, a deste ano e a do anterior, ordenadas pela margem. Marque quem aparece nas duas. Esses merecem contrato e visita. Os que apareceram uma vez merecem um telefonema, para descobrir se vão voltar. A decisão sobre os pequenos fica para depois de saber quantos dos atuais grandes começaram assim, e o [preço que cobre o custo de cada um](/artigos/como-precificar-com-cbs-e-ibs/) entra na mesma planilha.
''',
    refs=["FADER, P. S.; HARDIE, B. G. S. Forecasting repeat sales at CDNOW: a case study. **Interfaces**, v. 31, n. 3, p. S94-S107, 2001. Disponível em: <https://brucehardie.com/abstracts/abstract-cdnow.html>. Acesso em: 31 dez. 2026.", "HARDIE, B. G. S. **Notes on the CDNOW master data set**. Londres, 2013. Disponível em: <https://www.brucehardie.com/notes/026/notes_on_CDNOW_master.pdf>. Acesso em: 31 dez. 2026.", "JURAN, J. M. **The non-Pareto principle**: mea culpa. 1974. Disponível em: <https://www.juran.com/wp-content/uploads/2021/03/The-Non-Pareto-Principle-1974.pdf>. Acesso em: 31 dez. 2026.", "KIM, B. J.; SINGH, V.; WINER, R. S. The Pareto rule for frequently purchased packaged goods: an empirical generalization. **Marketing Letters**, v. 28, n. 4, p. 491-507, 2017. Resumo. Disponível em: <https://ideas.repec.org/a/kap/mktlet/v28y2017i4d10.1007_s11002-017-9442-5.html>. Acesso em: 31 dez. 2026.", "McCARTHY, D. M.; WINER, R. S. The Pareto rule in marketing revisited: is it 80/20 or 70/20? **Marketing Letters**, v. 30, n. 2, p. 139-150, 2019. Resumo. Disponível em: <https://ideas.repec.org/a/kap/mktlet/v30y2019i2d10.1007_s11002-019-09490-y.html>. Acesso em: 31 dez. 2026.", "SHARP, B.; ROMANIUK, J.; GRAHAM, C. **Marketing's 60/20 Pareto law**. Adelaide: Ehrenberg-Bass Institute, 2019. Disponível em: <https://openresearch.lsbu.ac.uk/item/88vw1>. Acesso em: 31 dez. 2026."],
    pitch='Medimos a concentração da sua carteira por receita e por margem, em dois anos, e dizemos quais clientes pedem contrato e quais pedem contato.',
    msg='Olá! Li o artigo sobre a regra 80/20 e quero medir a concentração da minha carteira de clientes.',
    chamada='Você envia as vendas por cliente de dois anos, e recebe a lista ordenada por margem, com quem se repete e quem sumiu.',
    faq=[
        ('Qual período usar para calcular o 80/20?', 'Doze meses, na maioria dos casos, porque cobrem as estações do ano e permitem comparar com o ano anterior. No nosso levantamento, a mesma carteira deu 51% em um mês e 68% em dezoito, então a janela precisa ser igual nas duas medidas. Se o cliente compra a cada dois ou três anos, como em móveis e equipamentos, use trinta e seis meses. Se compra toda semana, seis meses bastam. Anote a janela ao lado do número. Uma fatia sem o período escrito não serve para comparar com nada, nem com a própria empresa.'),
        ('Devo dispensar os clientes pequenos?', 'Antes de decidir, calcule a margem de cada um depois do custo de atender. Parte dos pequenos paga preço cheio e dá pouco trabalho. Outra parte consome horas e devolve produto. Para esse segundo grupo, há caminhos anteriores à dispensa: pedido mínimo, atendimento por canal único, tabela própria ou frete cobrado à parte. Lembre também que os grandes de hoje já foram pequenos. Veja na sua lista quantos dos dez maiores começaram com pedido abaixo da média. Se forem muitos, cortar a base é cortar a origem dos próximos grandes.'),
        ('A regra 80/20 vale para produtos e estoque?', 'A forma é a mesma, com poucos itens somando muita venda, e o número também varia. Em produto existe uma diferença que pesa: o item de baixo giro pode ser o motivo da visita. A loja de material de construção vende pouco de uma conexão rara, e perde o carrinho inteiro se ela faltar. Por isso, antes de cortar a cauda, veja com o que cada item é comprado. O mesmo cuidado de tamanho se aplica: com poucos meses de venda, a classificação de itens de giro lento muda por acaso, e um único pedido grande troca a ordem.'),
        ('Como saber se a concentração aumentou de verdade?', 'Compare a variação com o tamanho da base. Pelos nossos sorteios, em um grupo de 50 clientes a fatia vai de 55% a 78% só por acaso, em nove de cada dez vezes. Uma alta de 62% para 70% está dentro desse balanço. Com 1.000 clientes, a faixa cai para seis pontos, e a mesma alta já indica mudança. Um teste simples ajuda: retire o maior cliente do ano e refaça a conta. Se a diferença some, o que mudou foi um nome, e a conversa deve ser sobre ele, sobre o contrato e sobre o prazo.'),
        ('Vale a pena um programa de vantagens para os maiores?', 'Depende de quantos se repetem. Na base que medimos, 47,4% dos maiores de um semestre não compraram no seguinte. Um desconto dado a todos eles teria ido, em boa parte, para quem voltaria de qualquer modo ou para quem não voltaria com desconto nenhum. Comece por um grupo pequeno: metade dos maiores recebe a vantagem, metade não, com sorteio. Depois de dois ou três ciclos de compra, compare a margem dos dois grupos, já descontado o benefício. Se a diferença não pagar o programa, encerre. Escreva as regras e o prazo de validade antes de anunciar.'),
    ],
    fontes=[],
    leia=['concentracao-de-clientes-como-calcular-hhi', 'ticket-medio-engana-media-mediana', 'preco-ou-volume-1-por-cento-lucro-operacional'],
    casos=[
        ('Quero dar condição especial aos meus maiores clientes', 'Antes do desconto, vemos quem está na lista dos dois últimos anos e quanto sobra em cada um. A condição vai para quem se repete, com prazo e volume por escrito.', 'Olá! Li o artigo sobre a regra 80/20. Quero criar condição especial para os maiores clientes sem perder margem.'),
        ('Tenho muitos clientes pequenos e pouca margem', 'Calculamos o custo de atender cada faixa e separamos quem dá lucro. Em seguida, definimos pedido mínimo, tabela ou canal próprio para o restante.', 'Olá! Li o artigo sobre a regra 80/20. Tenho muitos clientes pequenos e quero saber quais dão lucro.'),
        ('Meus melhores clientes somem de um ano para o outro', 'Cruzamos as listas de dois anos e medimos quanto da perda é normal do ramo. O restante vira uma rotina de contato, com data e responsável.', 'Olá! Li o artigo sobre a regra 80/20. Meus maiores clientes mudam todo ano e quero entender o motivo.'),
    ],
    venda={'h': 'Quase metade dos maiores não voltou: só 52,6% compraram de novo', 'abre': 'Desconto, brinde e tempo de vendedor costumam ir para uma lista feita uma vez por ano, com base na receita. Se metade dos nomes muda e a margem não entra na conta, a empresa gasta para agradar quem já saiu. Nós refazemos essa lista com você:', 'faz': ['ordenamos os clientes por margem, em dois anos, juntando empresas do mesmo dono;', 'mostramos quem se repete, quem sumiu e quanto dessa troca é só acaso;', 'definimos a condição de cada grupo e escrevemos a proposta ou o contrato dos principais.'], 'manda': 'Envie primeiro a planilha de vendas com cliente, data e valor, dos dois últimos anos. Devolvemos a lista comparada.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre a regra 80/20 e quero refazer a lista dos meus principais clientes.'},
)
TEMA = 'economia-e-comportamento'
OUTROS_TEMAS = ['preco-e-margem']
SUBTEMA = 'como-o-cliente-decide'
AREA = 'contabilidade-consultiva-e-financas'
ANCORA = 'Regra 80/20: o que medimos em 23.570 clientes'
CONVITE = ('Quer saber quais clientes sustentam a empresa? Envie as vendas de dois anos, e devolvemos a lista por margem.', None)
CAPA = ("credito", lambda c: f'{c._barras(230, 500, [330, 84, 42, 26, 14], (0,), 96, 26)}{c.coin(950, 260, 120, "68%", fs=78)}')
