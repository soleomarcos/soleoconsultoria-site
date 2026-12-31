# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='previsao-de-demanda-qual-metodo-erra-menos',
    data='2027-01-29',
    chip=('credito', 'Números'),
    crumb='Previsão de demanda',
    title='Previsão de demanda: a média de três meses erra em dezembro',
    h1='Previsão de demanda: qual método simples erra menos na hora de comprar estoque, testado em sete ramos do varejo',
    desc='Testamos nove métodos em 58 meses do varejo. A média de três meses errou 9%; com ajuste de estação, 4%. Veja como montar o seu na planilha.',
    alt='Barras de vendas mensais com um pico e uma linha de previsão',
    llms='previsão de demanda com métodos simples: levantamento próprio com sete segmentos do varejo (IBGE, jan/2022 a out/2026, 58 previsões um mês à frente), média móvel de 3 meses 9,1% de erro, mesmo mês do ano anterior 5,5%, suavização com índice sazonal 4,0%; Makridakis e outros (2018) e competição M5 (2022); passo a passo do índice sazonal e quanto comprar acima da previsão.',
    curta='o que considera a estação do ano. Em sete ramos do varejo e 58 meses, a média dos três últimos meses errou 9,1% em média. Repetir o mesmo mês do ano anterior errou 5,5%. A média de três meses com ajuste de estação errou 4,2%, e a suavização com o mesmo ajuste, 4,0%. A diferença cabe em uma coluna a mais na planilha.',
    corpo='''
## Dezembro de 2025, visto de novembro
Suponha que você compra roupa para revender e usa a conta mais comum: a média dos três últimos meses. No comércio de roupas e calçados do país, em índice de volume, setembro deu 84, outubro 91 e novembro 105. A média é 93. Você compra para vender 93.

Dezembro deu **170** (Banco Central do Brasil, 2026).

Em janeiro, assustado com a falta, você refaz a média, agora com dezembro dentro. Ela manda comprar 122. Janeiro dá 83. Em dois meses, faltou mercadoria na semana do Natal e sobrou em seguida. O método é honesto, a conta está certa, e o estoque errou duas vezes. Existe outro tão simples que erre menos?

## Cinco maneiras de prever o mês que vem
**Repetir o último mês.** É o piso: se um método não ganha dele, não serve.

**Média móvel.** Soma os últimos meses e divide. Com três, reage rápido. Com doze, quase não se mexe.

**Suavização exponencial.** É uma média que dá mais peso ao mês recente. A nova previsão é uma parte da última venda mais o restante da previsão anterior. Com peso de 0,5, metade vem de cada uma.

**Mesmo mês do ano anterior.** Dezembro repete dezembro.

**Ajuste de estação.** Primeiro se mede quanto cada mês costuma ficar acima ou abaixo da média: é o **índice sazonal**. Em roupas, o de dezembro é 1,86, ou 86% acima do normal. Tira-se a estação dos dados, faz-se a média e devolve-se a estação no fim.

## Quem erra menos em sete ramos
Aplicamos nove variações a sete segmentos: combustíveis, supermercados, roupas, móveis e eletrodomésticos, farmácias, informática e veículos. Cada previsão usou só o que se sabia até o mês anterior. Foram 58 meses por segmento, de janeiro de 2022 a outubro de 2026.

TAB|Erro médio da previsão de um mês à frente, em %|elaboração própria, com o volume de vendas do varejo medido pelo IBGE, em Banco Central do Brasil (2026). A média reúne os sete segmentos.
| Método | Média | Roupas | Supermercados |
| Repetir o último mês | 9,0 | 20,5 | 6,0 |
| Média de 3 meses | 9,1 | 23,9 | 5,3 |
| Média de 12 meses | 7,3 | 15,4 | 3,6 |
| Suavização, peso 0,3 | 8,0 | 18,5 | 4,6 |
| Suavização, peso 0,5 | 8,3 | 19,5 | 5,2 |
| Mesmo mês do ano anterior | 5,5 | 6,4 | 2,7 |
| Média de 3 meses, com estação | 4,2 | 7,6 | 1,5 |
| Suavização 0,3, com estação | 4,1 | 7,3 | 1,6 |
| Suavização 0,5, com estação | 4,0 | 6,8 | 1,7 |

Três leituras saem da tabela. A média de três meses, a preferida das planilhas, não ganhou nem do palpite de repetir o último mês. O ajuste de estação cortou o erro pela metade. E, feito o ajuste, a escolha entre média e suavização quase não importa: 4,2 contra 4,0.

O Gráfico 1 mostra o motivo. A média chega sempre um mês atrasada ao pico, e exagera quando ele já passou.

GRAF|Gráfico 1 – A média de três meses chega atrasada ao Natal|Roupas e calçados, índice de volume de vendas, previsão e venda real|elaboração própria, com dados do IBGE em Banco Central do Brasil (2026)
: Novembro de 2025, previsão = 90 | 90
: Novembro de 2025, venda = 105 | 105 | *
: Dezembro de 2025, previsão = 93 | 93
: Dezembro de 2025, venda = 170 | 170 | *
: Janeiro de 2026, previsão = 122 | 122
: Janeiro de 2026, venda = 83 | 83 | *

## Refaça dezembro com o ajuste
TAB|Previsão de dezembro de 2025 para roupas, com índice sazonal|elaboração própria, com dados do IBGE em Banco Central do Brasil (2026). Índice calculado com 2016 a novembro de 2025.
| Mês | Venda | Índice sazonal | Venda sem a estação |
| Setembro | 83,9 | 0,90 | 93,5 |
| Outubro | 90,5 | 0,96 | 93,8 |
| Novembro | 105,2 | 1,09 | 96,6 |
= Dezembro, previsto | 176,2 | 1,86 | 94,6 |

Nos três primeiros meses, divida a venda pelo índice. A média dos resultados é 94,6. Em dezembro, faça o caminho de volta: 94,6 vezes o índice, com todas as casas decimais, dá 176,2.

A venda foi 170. O erro cai de 45% para 4%.

Para achar o índice do seu negócio, divida a venda de cada mês pela média dos doze meses daquele ano e tire a média dos resultados por mês, com três anos se houver. Na nossa conta, a média é centrada em cada mês, o que corrige o crescimento. Em uma empresa estável, a versão simples chega perto.

AD

## Programa caro melhora muito?
Spyros Makridakis organiza há décadas campeonatos de previsão. Em um teste com 1.045 séries mensais, métodos estatísticos simples erraram menos do que redes neurais: 7,25% na suavização e 11,67% em uma rede bastante usada (Makridakis; Spiliotis; Assimakopoulos, 2018).

Em 2020 o placar mudou, com um aviso. Na competição com dados do Walmart, 5.507 equipes disputaram com 42.840 séries, e o vencedor, com aprendizado de máquina, ficou 22,4% à frente do melhor método simples. Só que 92,5% das equipes perderam para a suavização. E, no nível em que a loja compra, cada produto em cada loja, a vantagem média das cinquenta melhores foi de cerca de 3% (Makridakis; Spiliotis; Assimakopoulos, 2022).

Para uma empresa com algumas centenas de itens, a ordem é: primeiro a estação, depois a suavização, e programa pago só se ele ganhar das duas com os seus dados.

## Da previsão ao pedido: quanto comprar a mais
Comprar exatamente a previsão deixa faltar mercadoria em cerca de metade das vezes. Quanto a mais? Depende do custo de cada erro. Suponha que uma peça em falta faça perder R$ 60 de margem, e uma peça encalhada, R$ 20 na liquidação. Divida 60 pela soma dos dois: 75%. Você quer que o estoque baste em 75% das vezes.

Agora pegue as últimas doze previsões e divida a venda real pela prevista. Suponha que, em ordem, dê: 0,88; 0,91; 0,94; 0,96; 0,98; 1,00; 1,02; 1,04; 1,06; 1,09; 1,13; 1,18. O nono de doze é 1,06, que cobre 75% dos casos. Se a previsão é de 500 peças, peça 530.

Se a peça for cara e perder metade do valor na virada da coleção, a conta se inverte, e o pedido fica abaixo da previsão. O dinheiro para bancar o pedido maior também entra na decisão: veja o custo total entre [financiamento e capital de giro](/artigos/financiamento-ou-capital-de-giro-custo-total/).

## Três erros que nenhum método corrige
**Venda não é demanda.** Se faltou produto em novembro, a planilha registra pouco, e a previsão repete a falta. Anote os dias sem estoque e corrija antes.

**Promoção vira estação.** Uma liquidação em maio infla o índice de maio para sempre. Marque o mês e troque pelo valor normal.

**O passado mudou.** Loja nova, concorrente na rua, imposto novo no preço: nada disso está nos dados. Em 2027, o preço de vários produtos muda com a [CBS e o IBS](/artigos/como-precificar-com-cbs-e-ibs/), e a quantidade pode mudar junto.

O nosso levantamento tem uma limitação a mais: ele usa o total do país. Um item em uma loja oscila muito mais, e o seu erro será maior do que 4%. A ordem dos métodos é que tende a se manter, e vale conferir.

## Teste com o ano que passou
Pegue a venda mensal de 2024 a 2026. Finja que está em dezembro de 2025 e preveja cada mês de 2026 com dois métodos: a média de três meses e o mesmo mês do ano anterior. Anote o erro de cada um. Leva meia hora. Se o segundo ganhar, sua empresa tem estação, e a próxima coluna da planilha é o índice. Com a previsão do mês, você preenche as [treze semanas de caixa](/materiais/planilha-fluxo-de-caixa-13-semanas/) com um número que tem erro conhecido.
''',
    refs=["BANCO CENTRAL DO BRASIL. **Sistema Gerenciador de Séries Temporais**: volume de vendas no varejo (séries 1483, 1496, 1509, 1522, 1548, 20099 e 20102, com dados do IBGE), salário mínimo (1619) e taxa de desocupação (24369). Brasília, DF, 2026. Disponível em: <https://api.bcb.gov.br/dados/serie/bcdata.sgs.1509/dados?formato=json&dataInicial=01/01/2016&dataFinal=30/11/2026>. Acesso em: 31 dez. 2026.", "MAKRIDAKIS, S.; SPILIOTIS, E.; ASSIMAKOPOULOS, V. Statistical and machine learning forecasting methods: concerns and ways forward. **PLoS ONE**, v. 13, n. 3, e0194889, 2018. Disponível em: <https://pmc.ncbi.nlm.nih.gov/articles/PMC5870978>. Acesso em: 31 dez. 2026.", "MAKRIDAKIS, S.; SPILIOTIS, E.; ASSIMAKOPOULOS, V. M5 accuracy competition: results, findings, and conclusions. **International Journal of Forecasting**, v. 38, n. 4, p. 1346-1364, 2022. Disponível em: <https://statmodeling.stat.columbia.edu/wp-content/uploads/2021/10/M5_accuracy_competition.pdf>. Acesso em: 31 dez. 2026."],
    pitch='Testamos os métodos com as suas vendas, montamos a planilha com índice de estação e calculamos quanto pedir acima da previsão.',
    msg='Olá! Li o artigo sobre previsão de demanda e quero montar a previsão da minha empresa.',
    chamada='Você envia as vendas mensais, e recebe o erro de cada método nos seus dados e a planilha pronta para o próximo pedido.',
    faq=[
        ('Quantos meses de histórico preciso ter?', 'Para o índice de estação, no mínimo 24 meses, porque com um ano só não há como separar o efeito do mês de um acontecimento isolado. Com 36 ou mais, a média fica firme. Quem tem menos pode usar o índice do ramo, calculado com a pesquisa mensal do comércio, e aplicar sobre a média da própria empresa. É uma aproximação razoável para o primeiro ano. Para produto novo, use a curva de um parecido que você já vendeu, corrigida pela primeira ou segunda semana de venda, e faça um pedido inicial menor, com reposição combinada com o fornecedor.'),
        ('Qual peso usar na suavização?', 'Comece com 0,3 em venda estável e 0,5 quando o nível muda com frequência. No nosso teste, com a estação ajustada, os dois ficaram praticamente empatados: 4,1% e 4,0%. Em vez de discutir o peso, teste com o seu ano passado: calcule a previsão dos doze meses com 0,2, 0,3, 0,5 e 0,7 e fique com o que errou menos. Peso perto de 1 equivale a repetir o último mês. Peso perto de zero quase ignora as novidades. Se o melhor for sempre o mais alto, há uma mudança de nível em curso que merece explicação.'),
        ('Devo prever por produto ou pelo total da loja?', 'Pelo total primeiro, porque ele oscila menos e o erro é menor. Depois distribua pela participação de cada grupo. Itens que representam a maior parte da venda merecem previsão própria. Para os de giro baixo, que vendem duas ou três unidades por mês, nenhum método de média funciona bem, e a solução é uma regra de reposição: quando chegar a tantas unidades, compre tantas. Some as previsões dos grupos e compare com a do total. Se a soma passar muito, alguém está otimista em cada linha, e o pedido final vai sobrar.'),
        ('Como medir se a previsão está boa?', 'Use o erro percentual médio: para cada mês, a diferença entre previsto e vendido, sem sinal, dividida pelo vendido. Depois, a média dos meses. Compare com o erro de repetir o mesmo mês do ano anterior, que é o adversário a vencer. Olhe também o sinal: se você erra para cima em nove de doze meses, há um viés, e o estoque cresce sem que ninguém perceba. Registre o motivo dos três maiores erros do ano. Em geral, são falta de produto, promoção ou feriado que mudou de mês, e cada um tem correção própria.'),
        ('A previsão serve para negociar com banco e fornecedor?', 'Serve, principalmente quando vem com o erro ao lado. Um pedido de crédito para o estoque de fim de ano fica mais convincente com três anos de venda, o índice do mês e o acerto da previsão anterior. Com o fornecedor, a previsão permite trocar volume firme por prazo ou por entrega em duas vezes, o que reduz o risco de sobra. Deixe claro no pedido o que é compromisso e o que é estimativa. Uma mensagem com quantidade prevista, sem essa separação, pode ser lida como encomenda e virar cobrança.'),
    ],
    fontes=[],
    leia=['correlacao-na-planilha-de-vendas-engana', 'financiamento-ou-capital-de-giro-custo-total', 'simulacao-de-monte-carlo-na-planilha'],
    casos=[
        ('Faltou mercadoria em dezembro e sobrou em janeiro', 'É o sinal clássico de previsão sem estação. Calculamos o índice de cada mês com as suas vendas e refazemos o pedido do próximo pico, com a sobra que compensa ter.', 'Olá! Li o artigo sobre previsão de demanda. Faltou estoque no pico e sobrou depois, e quero corrigir o próximo pedido.'),
        ('Tenho dinheiro preso em estoque parado', 'O encalhe mostra onde a previsão erra sempre para cima. Separamos os itens pelo giro, medimos o erro de cada grupo e definimos quanto comprar e quanto liquidar.', 'Olá! Li o artigo sobre previsão de demanda. Tenho estoque parado e quero reduzir sem perder venda.'),
        ('Vão me vender um programa de previsão', 'Antes de contratar, o programa precisa ganhar da planilha com os seus dados. Preparamos o teste com doze meses e lemos o contrato, inclusive prazo, reajuste e saída.', 'Olá! Li o artigo sobre previsão de demanda. Recebi proposta de um programa e quero testar antes de contratar.'),
    ],
    venda={'h': 'Com a estação na conta, o erro caiu de 9,1% para 4,2%', 'abre': 'Cada ponto de erro vira prateleira vazia ou dinheiro parado, e a empresa paga os dois no mesmo ano. A correção é uma coluna na planilha, desde que o índice seja calculado com as suas vendas e limpo de promoção e falta de produto. Nós montamos essa conta:', 'faz': ['testamos cada método nos seus últimos doze meses e mostramos o erro de cada um;', 'calculamos o índice de estação por grupo de produto, sem promoções e faltas;', 'definimos quanto pedir acima da previsão, conforme a margem e o custo do encalhe.'], 'manda': 'Envie primeiro as vendas por mês dos últimos dois ou três anos, por grupo de produto se tiver. Devolvemos a comparação dos métodos.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre previsão de demanda e quero montar a previsão da minha empresa.'},
)
TEMA = 'economia-e-comportamento'
OUTROS_TEMAS = ['contabilidade-e-resultados']
SUBTEMA = 'como-a-empresa-decide'
AREA = 'contabilidade-consultiva-e-financas'
ANCORA = 'Previsão de demanda: o método que erra menos'
CONVITE = ('Vai fazer o próximo pedido? Envie as vendas mensais, e testamos qual método erra menos na sua empresa.', None)
CAPA = ("credito", lambda c: f'{c._barras(240, 500, [110, 120, 140, 330, 105], (3,), 84, 22)}{c._cal(860, 180, "DEZ", "170")}')
