# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='simulacao-de-monte-carlo-na-planilha',
    data='2027-01-29',
    chip=('credito', 'Números'),
    crumb='Simulação na planilha',
    title='Simulação de Monte Carlo na planilha, em cinco fórmulas',
    h1='Simulação de Monte Carlo na planilha: mil cenários com cinco fórmulas para saber a chance de o plano dar prejuízo',
    desc='O plano mostrava lucro de R$ 8 mil. Mil sorteios na planilha mostraram 30% de chance de prejuízo. Copie as cinco fórmulas e teste o seu.',
    alt='Barras em forma de sino ao lado de uma planilha',
    llms='simulação de Monte Carlo em Excel ou Google Planilhas sem programa pago: cinco fórmulas em português (INV.NORM.N, ALEATÓRIO, MÍNIMO, SE, CONT.SE), exemplo hipotético com lucro planejado de R$ 8.000 e 29,7% de chance de prejuízo, comparação de decisões, quantas linhas usar e erro da simulação; Metropolis (1987), Savage (2002) e Microsoft.',
    curta='com uma linha por cenário e mil linhas. Em cada uma, a planilha sorteia a demanda e o custo dentro de faixas que você define e calcula o lucro. No fim, conta quantas linhas deram prejuízo. No exemplo deste texto, o plano prometia R$ 8 mil por mês, e a simulação mostrou média de R$ 3,3 mil, com 30% de chance de fechar no vermelho. São cinco fórmulas, sem programa pago.',
    corpo='''
## O plano que só tinha um futuro
Uma pequena fábrica de molhos quer lançar um produto. O plano cabe em uma linha: vender mil caixas por mês a R$ 90, com custo de R$ 52 cada, e pagar R$ 30 mil de despesa fixa. Lucro: **R$ 8.000 por mês**.

O dono pergunta ao contador: e se vender menos? O contador faz três cenários, pessimista, provável e otimista, e entrega três lucros. O dono continua sem saber o que mais importa: qual é a **chance** de cada um?

Há um jeito de responder que nasceu no laboratório de Los Alamos, em 1946, em volta do primeiro computador eletrônico. Stanislaw Ulam, matemático que gostava de pôquer e de paciência, percebeu que a máquina podia fazer o que ninguém faria à mão: jogar milhares de partidas e contar os resultados. O colega Nicholas Metropolis escolheu o nome por causa de um tio de Ulam, que pedia dinheiro emprestado à família porque “precisava ir a Monte Carlo” (Metropolis, 1987). Hoje, a planilha joga as partidas.

## Troque cada número por uma faixa
Simular é substituir o número único por um sorteio com regras. Para cada incerteza, você escolhe uma forma.

**Curva normal**, em forma de sino, quando o valor oscila para os dois lados em volta de uma média. Serve para a demanda: média de 1.000 caixas, com desvio de 250. Em cerca de dois terços dos meses, a venda fica entre 750 e 1.250.

**Triângulo**, quando você só sabe o mínimo, o mais provável e o máximo. Serve para o custo: 48, 52 e 64 reais. Repare que ele pende para cima. Vidro e tomate sobem mais do que descem.

E há o que não se sorteia: a fábrica só produz **1.100 caixas**. Se a demanda for 1.400, ela vende 1.100.

## As cinco fórmulas
Abra uma planilha nova. A linha 1 é o título. Na linha 2, copie:

TAB|Fórmulas para o Excel em português, linha 2|elaboração própria. Preço de R$ 90, despesa fixa de R$ 30.000, dados hipotéticos. Testadas em planilha com mil linhas.
| Célula | O que é | Fórmula |
| A2 | Demanda | =MÁXIMO(0;INV.NORM.N(ALEATÓRIO();1000;250)) |
| B2 | Venda possível | =MÍNIMO(A2;1100) |
| C2 | Sorteio do custo | =ALEATÓRIO() |
| D2 | Custo por caixa | =SE(C2<0,25;48+RAIZ(C2*64);64-RAIZ((1-C2)*192)) |
| E2 | Lucro do mês | =B2*(90-D2)-30000 |

Copie a linha 2 até a linha 1001. São mil meses possíveis. Agora pergunte o que interessa:

- Chance de prejuízo: =CONT.SE(E2:E1001;"<0")/1000
- Lucro médio: =MÉDIA(E2:E1001)
- Mês muito ruim, um em vinte: =PERCENTIL.INC(E2:E1001;0,05)

Os números da coluna D vêm do triângulo. O 0,25 é a distância do mínimo ao mais provável, 4, dividida pela largura, 16. O 64 é a largura vezes aquela distância, 16 × 4. O 192 é a largura vezes a distância do mais provável ao máximo, 16 × 12. Troque pelos seus valores e refaça essas três contas.

A cada alteração, a planilha sorteia tudo de novo. Para guardar um resultado, copie e cole só os valores.

## O que mil meses mostraram
A chance de prejuízo é de 30%. O lucro médio é de R$ 3.294, menos da metade do plano.

GRAF|Gráfico 1 – Em cada cem meses, quantos caem em cada faixa|Lucro ou prejuízo do produto, em % dos sorteios|elaboração própria, com quatro milhões de sorteios e os dados da Tabela 1
: Prejuízo acima de R$ 10 mil = 4.8 | 4,8
: Prejuízo de R$ 5 a 10 mil = 8.9 | 8,9
: Prejuízo de até R$ 5 mil = 16.0 | 16,0
: Lucro de até R$ 5 mil = 24.5 | 24,5 | *
: Lucro de R$ 5 a 10 mil = 26.8 | 26,8 | *
: Lucro de R$ 10 a 15 mil = 18.4 | 18,4 | *
: Lucro acima de R$ 15 mil = 0.7 | 0,7 | *

Por que a média é menor do que o plano, se a demanda média é a mesma do plano? Por dois motivos. O custo pende para cima: o mais provável é 52, e a média é 54,67. E a capacidade corta os meses bons sem cortar os ruins. Quando a demanda vai a 700, a fábrica perde. Quando vai a 1.400, não ganha a diferença.

Sam Savage chamou isso de falha das médias: o plano feito com valores médios costuma dar errado. O exemplo dele é o estatístico que se afoga ao atravessar um rio com um metro de profundidade, em média (Savage, 2002).

AD

## Mude uma decisão por vez e compare
Saber que há 30% de chance de prejuízo não resolve nada. O ganho vem quando você muda uma célula por vez e compara.

TAB|O que cada decisão faz com o mesmo produto|elaboração própria, com quatro milhões de sorteios por linha e dados hipotéticos.
| Decisão | Lucro médio por mês | Chance de prejuízo |
| Plano original | R$ 3.294 | 30% |
| Travar o custo em R$ 54 com o fornecedor | R$ 3.925 | 25% |
| Cortar a despesa fixa para R$ 26 mil | R$ 7.295 | 16% |
| Aumentar a capacidade para 1.300, com R$ 2 mil a mais de despesa | R$ 2.834 | 37% |
| Dar 10% de desconto quando a demanda cai abaixo de 900, sem ganhar venda | R$ 1.023 | 38% |

A ampliação da fábrica, que parecia o passo natural, piora o resultado. O desconto dado no susto também. O [corte da despesa fixa](/artigos/cortar-custos-fixos-aluguel-energia-folha-por-onde-comecar/) quase reduz o risco à metade, e é o que se negocia antes de assinar o aluguel. Se a empresa puder escolher só uma conversa nesta semana, é com o dono do galpão.

## Quantas linhas bastam
Cada vez que a planilha recalcula, o resultado muda um pouco. Com cem linhas, a chance de prejuízo pode aparecer entre 21% e 39%. Com mil, entre 27% e 32%. Com dez mil, entre 29% e 31%. Mil linhas são suficientes para decidir, e o próprio material de ajuda da Microsoft usa esse tamanho (Microsoft, [2026]). Se duas opções ficarem a menos de cinco pontos uma da outra, trate como empate ou aumente as linhas.

Guarde o que esse intervalo mede: só o erro do sorteio. O erro das suas faixas é outro, e costuma ser maior.

## De onde vêm as faixas
Uma simulação com faixas inventadas devolve um palpite com casas decimais. Três cuidados reduzem isso.

Use o seu histórico. O desvio da demanda sai da função DESVPAD.A sobre as vendas mensais, de preferência depois de tirar a estação, como em [previsão de demanda](/artigos/previsao-de-demanda-qual-metodo-erra-menos/).

Peça faixa a quem compra e a quem vende, separadamente, e pergunte pelo valor que só seria ultrapassado uma vez em vinte. As pessoas estreitam demais as faixas.

Verifique o que anda junto. Nossa planilha sorteia demanda e custo de forma independente. Se o tomate sobe quando a safra é ruim e o consumidor compra menos, os dois problemas chegam no mesmo mês, e o risco real é maior do que 30%.

O modelo também não inclui impostos, atraso de cliente nem o tempo até a demanda se firmar. Para o caixa, leve os percentis à [planilha de 13 semanas](/materiais/planilha-fluxo-de-caixa-13-semanas/): se o mês ruim de R$ 9.820 de prejuízo se repetir três vezes, há dinheiro para atravessar?

## Antes de assinar, sorteie
Escolha a próxima decisão com aluguel, máquina ou contrato longo. Liste os dois números de que você menos tem certeza, dê a cada um uma faixa e rode as mil linhas. Se a chance de prejuízo assustar, procure a cláusula, a despesa ou o prazo que a reduz, e só então assine. Uma tarde de planilha custa menos do que um ano de contrato.
''',
    refs=["METROPOLIS, N. The beginning of the Monte Carlo method. **Los Alamos Science**, n. especial, p. 125-130, 1987. Disponível em: <https://mcnpx.lanl.gov/pdf_files/Article_1987_LAS_Metropolis_125--130.pdf>. Acesso em: 31 dez. 2026.", "MICROSOFT. **Introduction to Monte Carlo simulation in Excel**. [2026]. Disponível em: <https://support.microsoft.com/en-us/excel/introduction-to-monte-carlo-simulation-in-excel>. Acesso em: 31 dez. 2026.", "SAVAGE, S. The flaw of averages. **Harvard Business Review**, nov. 2002. Disponível em: <https://online210.psych.wisc.edu/wp-content/uploads/PSY-210_Unit_Materials/PSY-210_Unit05_Materials/Savage_HBR_2002.pdf>. Acesso em: 31 dez. 2026."],
    pitch='Montamos a simulação da sua decisão, com as suas faixas, e mostramos qual cláusula ou despesa mais reduz a chance de prejuízo.',
    msg='Olá! Li o artigo sobre simulação na planilha e quero testar uma decisão da minha empresa.',
    chamada='Você conta a decisão e os números de que não tem certeza, e recebe a chance de prejuízo de cada opção.',
    faq=[
        ('Funciona no Google Planilhas?', 'Funciona, com as mesmas ideias e nomes parecidos. Em português, ALEATÓRIO, MÍNIMO, MÁXIMO, SE, RAIZ, MÉDIA e CONT.SE existem nos dois. Se INV.NORM.N não for aceita na sua versão, use INV.NORM, a forma antiga, com os mesmos três argumentos. No LibreOffice, a lógica é igual. Confira o separador: em português, os argumentos são separados por ponto e vírgula, e os decimais, por vírgula. Para verificar se tudo entrou certo, tire a média da coluna A, que deve ficar perto de 1.000, e a da coluna D, perto de 54,67.'),
        ('Por que não usar só pessimista, provável e otimista?', 'Os três cenários ajudam a conversar, e param aí. Eles não dizem a chance de cada um, e o pessimista costuma juntar tudo de ruim ao mesmo tempo, o que é raro, enquanto o otimista faz o contrário. A simulação mistura: um mês com demanda alta e custo alto, outro com os dois no meio. O resultado é uma distribuição, da qual você lê a chance de prejuízo e o tamanho do mês ruim. Se quiser manter a apresentação em três colunas, use os percentis de 5%, 50% e 95% da simulação, que têm significado definido.'),
        ('Posso apresentar a simulação ao banco ou a um sócio?', 'Pode, e ela melhora a conversa quando vem com as premissas escritas. Mostre a faixa de cada número, a origem e o que ficou de fora. Um banco quer saber em que proporção dos meses o caixa cobre a parcela, e isso é uma conta a mais na planilha: conte as linhas em que o lucro supera a prestação. Entre sócios, registre em ata qual hipótese foi aceita. Se o resultado vier diferente, vocês discutem a premissa que falhou, com a ata na mão.'),
        ('Como simular algo que acontece ou não acontece?', 'Use um sorteio simples. Se a chance de perder o maior cliente no ano é de 10%, escreva =SE(ALEATÓRIO()<0,1;1;0) e multiplique a receita dele por um menos o resultado. Serve para licença negada, multa, quebra de máquina e processo judicial. Para processos, junte a chance de perder com uma faixa de valor, em triângulo, e some os casos: a carteira inteira ganha uma estimativa de custo com margem. Evento raro e caro pede mais linhas, porque em mil sorteios uma chance de 1% aparece só dez vezes.'),
        ('Quando vale pagar por um programa?', 'Quando há muitas variáveis ligadas entre si, vários produtos com capacidade compartilhada ou necessidade de repetir o estudo todo mês com outras pessoas. Programas próprios facilitam escolher curvas, impor relação entre variáveis e apresentar gráficos. Para uma decisão com duas a cinco incertezas, a planilha resolve e tem uma vantagem: qualquer sócio abre a fórmula e entende. Comece por ela. Se depois de duas ou três decisões você sentir falta de recursos, saberá exatamente o que pedir ao fornecedor e poderá comparar o resultado dele com o seu.'),
    ],
    fontes=[],
    leia=['previsao-de-demanda-qual-metodo-erra-menos', 'financiamento-ou-capital-de-giro-custo-total', 'como-precificar-com-cbs-e-ibs'],
    casos=[
        ('Vou lançar um produto ou abrir uma unidade', 'O plano mostra um lucro, e a decisão depende da chance de prejuízo. Montamos a simulação com as suas faixas e apontamos a despesa que mais pesa antes da assinatura.', 'Olá! Li o artigo sobre simulação. Vou abrir uma unidade ou lançar um produto e quero saber a chance de prejuízo.'),
        ('Preciso decidir entre alugar, comprar ou terceirizar', 'Cada opção troca despesa fixa por variável, e isso muda o tamanho do mês ruim. Simulamos as três com a mesma demanda e lemos os contratos de cada uma.', 'Olá! Li o artigo sobre simulação. Estou entre alugar, comprar e terceirizar e quero comparar os riscos.'),
        ('Meu sócio e eu discordamos sobre o risco', 'A discussão melhora quando cada hipótese vira uma faixa na planilha. Conduzimos a conversa, rodamos os dois pontos de vista e registramos a premissa que foi aceita.', 'Olá! Li o artigo sobre simulação. Meu sócio e eu discordamos sobre um investimento e queremos uma análise.'),
    ],
    venda={'h': 'O plano prometia R$ 8.000 e tinha 30% de chance de prejuízo', 'abre': 'A despesa fixa respondia pela maior parte do risco, e ela ainda estava em negociação. Depois da assinatura, o mesmo cálculo só serviria para explicar o que deu errado. Nós montamos a simulação enquanto ainda dá para mudar o contrato:', 'faz': ['definimos com você as faixas de venda, custo e prazo, a partir do seu histórico;', 'rodamos cada opção e mostramos o lucro médio, a chance de prejuízo e o mês ruim;', 'negociamos ou reescrevemos a cláusula que mais reduz o risco da decisão.'], 'manda': 'Envie primeiro o plano que você já tem, mesmo que seja uma folha. Devolvemos a lista das faixas que faltam e o que simular.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre simulação na planilha e quero testar uma decisão da minha empresa.'},
)
TEMA = 'economia-e-comportamento'
OUTROS_TEMAS = ['contabilidade-e-resultados']
SUBTEMA = 'como-a-empresa-decide'
AREA = 'contabilidade-consultiva-e-financas'
ANCORA = 'Monte Carlo na planilha: cinco fórmulas'
CONVITE = ('Vai assinar um contrato longo ou comprar uma máquina? Conte a decisão, e calculamos a chance de prejuízo.', None)
CAPA = ("rt2", lambda c: f'{c.doc(220, 160, 260, 340, 8)}{c._barras(550, 500, [60, 130, 220, 290, 210, 110], (3, 4, 5), 62, 14)}')
