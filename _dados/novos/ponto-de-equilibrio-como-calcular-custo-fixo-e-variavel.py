# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='ponto-de-equilibrio-como-calcular-custo-fixo-e-variavel',
    data='2027-02-11',
    chip=('preco', 'Números'),
    crumb='Ponto de equilíbrio',
    title='Ponto de equilíbrio: cálculo com custo fixo e variável',
    h1='Ponto de equilíbrio: como separar custo fixo e variável e achar o faturamento mínimo da empresa',
    desc='Com doze meses de receita e gastos, três fórmulas de planilha separam custo fixo e variável. No exemplo, o faturamento mínimo é de R$ 103,7 mil.',
    alt='Loja ao lado de um calendário com o dia 20 marcado como mês pago',
    llms='ponto de equilíbrio, cálculo: custo fixo dividido pela margem de contribuição; como separar custo fixo e variável com doze meses de dados e as funções INCLINAÇÃO, INTERCEPÇÃO e RQUAD; exemplo de restaurante por quilo (fixo de R$ 47,4 mil, variável de 54,3%, mínimo de R$ 103,7 mil); ponto de equilíbrio de caixa de R$ 110,7 mil; margem de segurança; estudos de Boente, Melo e Tarso (2006) e Souza e Cruz.',
    curta='divida o custo fixo mensal pela parte de cada real vendido que sobra depois do custo variável. Para separar os dois custos, use receita e gasto total de doze meses e três fórmulas de planilha. Em um restaurante com custo fixo de R$ 47,4 mil e variável de 54,3%, o mínimo é de R$ 103,7 mil por mês. Com a parcela do empréstimo, sobe para R$ 110,7 mil.',
    corpo='''
## Doze linhas bastam
O dono de um restaurante por quilo quer saber quanto precisa vender para o mês não fechar no vermelho. Ele já leu a fórmula: custo fixo dividido pela margem de contribuição. Travou na primeira palavra. Gás é fixo ou variável? E a diarista que só vem quando o movimento aumenta?

Existe um caminho que dispensa classificar conta por conta. Pegue a receita e o gasto total dos últimos doze meses.

TAB|Receita e gasto total do restaurante, em R$ mil|elaboração própria, com valores de exemplo. O gasto inclui imposto, pró-labore e depreciação.
| Mês | Receita | Gasto | Mês | Receita | Gasto |
| Jan. | 108 | 106,5 | Jul. | 120 | 112,2 |
| Fev. | 112 | 107,5 | Ago. | 139 | 122,2 |
| Mar. | 131 | 118,7 | Set. | 146 | 127,3 |
| Abr. | 138 | 121,3 | Out. | 148 | 127,3 |
| Maio | 142 | 124,8 | Nov. | 151 | 129,5 |
| Jun. | 135 | 121,6 | Dez. | 162 | 135,0 |

De janeiro a dezembro, a receita subiu R$ 54 mil, e o gasto, R$ 28,5 mil. Essa relação já contém a resposta.

## As palavras da fórmula
**Custo fixo** é o que a empresa gasta mesmo sem vender naquele mês: aluguel, salários, contador.

**Custo variável** acompanha a venda: comida, embalagem, taxa do cartão, imposto sobre a nota.

**Margem de contribuição** é o que sobra de cada real vendido depois do variável. Ela paga o fixo. Quando termina de pagar, começa o lucro.

**Ponto de equilíbrio** é a receita em que a margem paga exatamente o fixo. Lucro zero, prejuízo zero.

O gás do restaurante é um pouco de cada, e por isso a classificação conta por conta trava. Com os totais do mês, a planilha separa a parte que se mexe da parte que fica parada.

## Três fórmulas de planilha
Ponha a receita em B2:B13 e o gasto em C2:C13.

**=INCLINAÇÃO(C2:C13;B2:B13)** dá o custo variável por real vendido. Aqui, 0,543.

**=INTERCEPÇÃO(C2:C13;B2:B13)** dá o custo fixo do mês. Aqui, R$ 47,4 mil.

**=RQUAD(C2:C13;B2:B13)** diz quanto da variação do gasto a receita explica. Vai de zero a um. Aqui, 0,995. Abaixo de 0,8, procure um mês estranho antes de confiar nos outros dois números.

Cada real vendido deixa R$ 0,457 de margem. Divida: 47,4 por 0,457 dá **R$ 103,7 mil por mês**.

O fixo responde por 39% do gasto médio deste restaurante. Entre 96 mil empresas da Croácia, a parcela do meio era de 30% (Allinger; Huljak, 2022). A comparação dá só uma ordem de grandeza, porque o país e os setores são outros, mas indica um negócio que depende mais de movimento do que a média.

{grafico}

No Gráfico 1, a linha da receita começa abaixo da linha do gasto e a ultrapassa nesse ponto. Com a receita média de R$ 136 mil e 26 dias de funcionamento, o restaurante paga o mês no vigésimo dia. Os seis restantes são o lucro.

A técnica se chama regressão linear, e funciona em empresa pequena. Um estudo de uma empresa comercial com 14 meses de dados chegou a uma reta que explicava cerca de 98% do custo, e os autores recomendam combinar o resultado com a leitura das contas (Boente; Melo; Tarso, 2006). Outro, com 26 meses de uma cooperativa de reciclagem de Curitiba, passou de 99% e sugere repetir o cálculo de tempos em tempos (Souza; Cruz, [2009?]).

AD

## Três pontos de equilíbrio, três respostas
O mesmo restaurante tem mais de um faturamento mínimo. Depende do que se coloca na conta.

TAB|O faturamento mínimo conforme o que entra no custo fixo|elaboração própria, com os valores do exemplo.
| Pergunta | Custo fixo | Faturamento mínimo | Dia do mês |
| Sem o pró-labore de R$ 8 mil (erro comum) | R$ 39,4 mil | R$ 86,2 mil | 17º |
| Lucro zero, com o dono pago | R$ 47,4 mil | R$ 103,7 mil | 20º |
| Dinheiro para pagar tudo, com a parcela do empréstimo | R$ 50,6 mil | R$ 110,7 mil | 22º |

A primeira linha engana. O dono trabalha doze horas por dia e acha que o negócio empata com R$ 86 mil.

A terceira troca lucro por dinheiro. Ela retira os R$ 2,2 mil de depreciação, que é gasto sem saída de caixa, e acrescenta os R$ 5,4 mil da parte da parcela que devolve o empréstimo, que é saída sem ser gasto. Resultado: em janeiro, com R$ 108 mil, o restaurante teve lucro na contabilidade e faltou dinheiro na conta. As duas coisas aconteceram no mesmo mês.

Use a segunda linha para preço e meta. Use a terceira para saber se paga o banco, e coloque o resultado na [planilha de 13 semanas](/materiais/planilha-fluxo-de-caixa-13-semanas/).

## Quanto cada decisão empurra o mínimo
Com a margem de 45,7%, a tradução é direta: cada R$ 1.000 de custo fixo a mais pede R$ 2.188 de venda.

- Contratar alguém que custa R$ 3,4 mil por mês, com encargos: mais R$ 7,4 mil de venda.
- Perder dois pontos de margem por aumento da carne: o mínimo vai a R$ 108,5 mil.
- Baixar o aluguel em R$ 1,5 mil: menos R$ 3,3 mil.

A distância entre a venda atual e o mínimo se chama **margem de segurança**. De R$ 136 mil até R$ 103,7 mil são 23,7%. É o quanto o movimento pode cair antes do prejuízo. Se ela for curta, o próximo passo é decidir [por onde cortar o custo fixo](/artigos/cortar-custos-fixos-aluguel-energia-folha-por-onde-comecar/).

## Quando a reta mente
O método supõe que o ano inteiro teve os mesmos preços. Se o aluguel subiu em julho, os meses não são comparáveis: corrija os antigos pelo valor novo antes de rodar.

Ele também vale só para a faixa que você já viveu. O restaurante vendeu entre R$ 108 mil e R$ 162 mil. Com R$ 60 mil, o dono cortaria gente. Com R$ 250 mil, precisaria de outra cozinha. Os R$ 47,4 mil servem para decidir perto do movimento atual. Uma filial pede outra conta.

E há empresas em que a receita é sempre a mesma, como uma escola com mensalidade e turmas fechadas. Sem variação, a planilha não tem o que medir, e sobra a classificação conta por conta. Fizemos esse teste no restaurante: marcando cada conta "no olho", saiu um fixo de R$ 60,5 mil e um mínimo de R$ 109 mil. Chegou perto. O erro apareceu na previsão: para um mês de R$ 110 mil, a classificação previa lucro de R$ 550, e a reta, de R$ 2.870.

Por fim, o imposto entra no custo variável. Quem está no regime regular terá outra alíquota em março de 2027, com a CBS, e precisa refazer a conta com o [preço novo](/artigos/como-precificar-com-cbs-e-ibs/).

## Por que fazer isso em um dia comum
Entre as micro e pequenas empresas de serviços abertas no Brasil, 75,7% seguem ativas depois de cinco anos. No comércio, 74,3% (Sebrae, 2026, p. 50). O relatório não informa por que as outras fecharam, e seria forçado culpar a falta desta conta. O que se pode dizer é que quem conhece o próprio mínimo percebe no dia 20 que o mês vai mal, sem esperar o balanço.

Peça ao contador a receita e o gasto total de cada um dos últimos doze meses. Copie as três fórmulas. Escreva o faturamento mínimo de caixa na parede da cozinha, com o dia em que ele deve ser atingido. Se esse dia passar do fim do mês por dois meses seguidos, a decisão sobre aluguel, equipe ou preço tem de ser tomada antes do terceiro.
''',
    graficos=[{"titulo": "Onde a receita alcança o gasto", "sub": "Em R$ mil por mês", "x": "Receita do mês (R$ mil)", "eixo_x": [60, 80, 100, 120, 140, 160], "eixo_y": [60, 80, 100, 120, 140, 160], "rot": ("R$ {} mil", "R$ {} mil"), "fonte": "elaboração própria, com a reta calculada a partir da Tabela 1.", "esq": 56,
      "linhas": [("Receita", "r", [(60, 60), (160, 160)], [(103.7, 103.7, (10, 26, "start"))]),
                 ("Gasto total", "l", [(60, 80.0), (160, 134.3)], [(160, 134.3, (-6, 24, "end"))])]}],
    refs=["ALLINGER, K.; HULJAK, I. **Operating leverage and its importance during the COVID-19 pandemic**. Viena: SUERF, 2022. (Policy Brief n. 256). Disponível em: <https://www.suerf.org/suerf-policy-brief/38919/operating-leverage-and-its-importance-during-the-covid-19-pandemic>. Acesso em: 31 dez. 2026.", "BOENTE, D. R.; MELO, C. L. L. de; TARSO, P. de. Métodos de estimação de custos: estudo de caso de uma empresa comercial com enfoque na análise de regressão. *In*: CONGRESSO BRASILEIRO DE CUSTOS, 13., 2006, Belo Horizonte. **Anais**. Belo Horizonte: ABC, 2006. Disponível em: <https://anaiscbc.emnuvens.com.br/anais/article/viewFile/1873/1873>. Acesso em: 31 dez. 2026.", "SEBRAE. **Sobrevivência das empresas mercantis brasileiras**: 2021 a 2025. Brasília, DF: Sebrae, 2026. Disponível em: <https://datasebrae.com.br/wp-content/uploads/2026/03/Relatorio-tecnico-Sobrevivencia-das-empresas-mercantis-brasileiras-2021-2025.pdf>. Acesso em: 31 dez. 2026.", "SOUZA, A.; CRUZ, J. A. W. Classificando custos fixos e variáveis por meio de métodos estatísticos. **Revista Mineira de Contabilidade**, Belo Horizonte, p. 22-28, [2009?]. Disponível em: <https://revista.crcmg.org.br/rmc/article/download/370/178/1330>. Acesso em: 31 dez. 2026."],
    pitch='Separamos custo fixo e variável com os seus doze meses, calculamos o faturamento mínimo de lucro e de caixa e testamos as decisões.',
    msg='Olá! Li o artigo sobre ponto de equilíbrio e quero calcular o faturamento mínimo da minha empresa.',
    chamada='Você envia receita e gasto total de doze meses, e recebe o custo fixo, a margem, os dois mínimos e o dia do mês em que são atingidos.',
    faq=[
        ('Qual é a fórmula do ponto de equilíbrio?', 'Em reais: custo fixo dividido pela margem de contribuição em porcentagem. Com fixo de R$ 47,4 mil e margem de 45,7%, dá R$ 103,7 mil. Em quantidade: custo fixo dividido pela margem de cada unidade. Uma marmitaria com fixo de R$ 12 mil, preço de R$ 25 e custo variável de R$ 13 ganha R$ 12 por marmita e precisa vender mil por mês, ou 39 por dia em 26 dias. Use a fórmula em reais quando há muitos produtos com preços diferentes, e a de quantidade quando há um produto principal. As duas dão o mesmo resultado se os dados forem os mesmos.'),
        ('Quantos meses de dados eu preciso?', 'Doze é um bom começo, porque cobre as estações do ano. Com menos de oito, um único mês atípico muda o resultado. Vinte e quatro melhoram a precisão, desde que os valores do ano anterior sejam corrigidos pelos reajustes de aluguel, salário e preço. Empresa nova não tem essa história. Nesse caso, comece pela classificação das contas, com uma margem de erro de 10% para mais no custo fixo, e troque pelo cálculo da planilha quando completar o primeiro ano. Retire meses de reforma, fechamento ou evento fora do comum, e anote quais retirou.'),
        ('O que fazer se o RQUAD der baixo?', 'Olhe primeiro os meses em que o gasto ficou longe da reta. Quase sempre há uma causa pontual: 13º lançado de uma vez, estoque comprado para três meses, conserto caro. Distribua o 13º pelos doze meses, troque a compra pelo custo do que foi vendido e separe o conserto. Se ainda assim ficar abaixo de 0,8, a receita pode não ser o que move o gasto. Em transporte, ele acompanha os quilômetros. Em clínica, os atendimentos. Repita a conta com essa medida no lugar da receita. Uma reta ruim é informação: mostra que o custo depende de outra coisa.'),
        ('Minha empresa vende produtos com margens diferentes. Como faço?', 'A planilha usa a margem média da mistura que você vendeu no ano, e o mínimo vale enquanto essa mistura continuar parecida. Se as bebidas, com margem de 65%, passarem de 15% para 25% da venda, a margem média sobe e o mínimo cai. Calcule a margem de cada grupo e multiplique pela participação dele para ver o efeito. Esse exercício mostra onde vender mais ajuda de verdade: R$ 1.000 de um produto com margem de 65% pagam o mesmo custo fixo que R$ 2.170 de outro com 30%. Refaça o cálculo quando o cardápio ou a tabela mudar.'),
        ('Ponto de equilíbrio serve para definir meta de vendas?', 'Serve como piso. A meta precisa incluir o lucro desejado: some esse lucro ao custo fixo antes de dividir pela margem. Para R$ 15 mil de lucro, o restaurante do exemplo precisa de 62,4 divididos por 0,457, ou R$ 136,5 mil. Ponha as duas marcas no calendário: o dia em que o mês fica pago e o dia em que a meta seria alcançada no ritmo atual. A equipe entende melhor um dia do que uma porcentagem. E evite prometer comissão a partir do mínimo sem contar a própria comissão, que também é custo variável e empurra o ponto para cima.'),
    ],
    fontes=[],
    leia=['cortar-custos-fixos-aluguel-energia-folha-por-onde-comecar', 'alavancagem-operacional-vender-menos-lucro-pela-metade', 'preco-ou-volume-1-por-cento-lucro-operacional'],
    casos=[
        ('Tenho lucro no papel e falta dinheiro', 'Calculamos os dois mínimos, o de lucro e o de caixa, e mostramos quanto da diferença é parcela de empréstimo. Se for o caso, revemos o prazo da dívida.', 'Olá! Li o artigo sobre ponto de equilíbrio. Tenho lucro no papel e falta dinheiro na conta.'),
        ('Quero contratar e não sei se aguento', 'Traduzimos o novo custo em venda necessária por mês e por dia, e comparamos com o seu movimento. A contratação sai com uma meta definida.', 'Olá! Li o artigo sobre ponto de equilíbrio. Quero contratar e saber quanto preciso vender a mais.'),
        ('Nunca separei custo fixo de variável', 'Usamos os totais de doze meses que o seu contador já tem. Você recebe a planilha pronta, com as três fórmulas e a explicação de cada número.', 'Olá! Li o artigo sobre ponto de equilíbrio. Nunca separei custo fixo e variável e quero começar.'),
    ],
    venda={'h': 'O mínimo era de R$ 103,7 mil, e o dono contava com R$ 86 mil', 'abre': 'Esquecer o pró-labore ou a parcela do banco muda o faturamento mínimo em dezenas de milhares de reais. Com os dois números certos, contratar, trocar de ponto e mexer no preço viram contas de um minuto. Nós montamos essa base com você:', 'faz': ['separamos custo fixo e variável com doze meses de dados e explicamos os meses fora da curva;', 'calculamos o mínimo de lucro, o de caixa e a margem de segurança;', 'testamos as decisões em aberto, como contratação, aluguel, preço e dívida.'], 'manda': 'Envie primeiro a receita e o gasto total de cada um dos últimos doze meses. Devolvemos os dois mínimos.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre ponto de equilíbrio e quero descobrir o faturamento mínimo da minha empresa.'},
)
TEMA = 'preco-e-margem'
OUTROS_TEMAS = ['contabilidade-e-resultados']
SUBTEMA = 'lucro-e-metas'
AREA = 'contabilidade-consultiva-e-financas'
ANCORA = 'Como calcular o ponto de equilíbrio'
CONVITE = ('Em que dia do mês a sua empresa começa a ter lucro? Envie doze meses de receita e gasto, e calculamos.', None)
CAPA = ("preco", lambda c: f'{c.store(330, 330, 1.0)}{c._cal(760, 170, "MÊS PAGO", "20")}{c.coin(1000, 500, 70, "R$", fs=54)}')
