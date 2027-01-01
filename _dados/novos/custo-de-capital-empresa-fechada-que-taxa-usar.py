# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='custo-de-capital-empresa-fechada-que-taxa-usar',
    data='2027-02-19',
    chip=('preco', 'Investimento'),
    crumb='Custo de capital',
    title='Custo de capital da empresa fechada: que taxa usar',
    h1='Custo de capital: que taxa usar para avaliar um investimento quando a empresa não tem ação na bolsa?',
    desc='A mesma distribuidora tem taxa de 18% ou de 30% ao ano, conforme o dono concentre ou não o patrimônio nela. Veja a montagem em quatro passos e sete ramos.',
    alt='Balança de moedas, com dívida de um lado e dinheiro do sócio do outro, e uma taxa ao centro',
    llms='custo de capital de empresa fechada: título público prefixado de 13,99% ao ano, desconto do risco do país (2,13 pontos), prêmio de 7,47% para o Brasil e beta total por setor (Damodaran, jan. 2026), custo do sócio de 19,0% ou 33,7% para distribuidora, média ponderada de 18,4% a 31,8%, efeito no valor e na decisão, Gormsen e Huber (2025).',
    curta='monte a taxa em quatro passos: o juro de um título público longo, o prêmio pelo risco do ramo, o ajuste para quem tem o patrimônio concentrado na empresa e a média com o custo da dívida. Com dados de dezembro de 2026, uma distribuidora chega a cerca de 30% ao ano quando o dono tem tudo nela, e a 18% quando o sócio é diversificado. Use a primeira para decidir investimento próprio.',
    corpo='''
## Dois atalhos que dão a resposta errada
Uma distribuidora quer gastar R$ 200 mil em um sistema de separação de pedidos que deve render R$ 72 mil por ano, durante cinco anos. O retorno é de 23,4% ao ano. Vale a pena?

Quem compara com a Selic de 13,75% aprova na hora. Quem compara com o capital de giro, a 25,12% em média (Banco Central do Brasil, 2026), recusa. As duas taxas são fáceis de achar e nenhuma responde. A Selic remunera quem empresta ao governo, sem o risco do negócio. O juro do banco mede o risco de quem recebe primeiro e tem aval ou bem do devedor. O sócio recebe por último, e só se sobrar.

**Custo de capital** é o retorno mínimo que paga, ao mesmo tempo, o banco e o sócio. Empresa aberta estima a parte do sócio pelo comportamento da ação. Sem ação, é preciso pegar emprestado o risco das empresas do mesmo ramo e corrigir a diferença.

## A taxa em quatro passos
**1. Juro sem risco da empresa.** O título prefixado do Tesouro com vencimento em 2037 pagava 13,99% ao ano em 28 de dezembro de 2026 (Meus Dividendos, 2026). Essa taxa já contém um pedaço do risco do país, que Damodaran (2026a) estimava em 2,13 pontos em janeiro de 2026. Como esse risco volta no passo seguinte, desconta-se aqui: sobram 11,86%.

**2. Prêmio do ramo.** Para investir em empresas brasileiras em vez de títulos, o prêmio estimado era de 7,47 pontos por ano (Damodaran, 2026a). Cada ramo oscila mais ou menos do que a média, e essa sensibilidade se chama **beta**. Na distribuição, o beta é 0,95. O prêmio fica em 7,1 pontos, e o custo do sócio, em 19,0%.

**3. Patrimônio concentrado.** Os 19,0% valem para quem tem dezenas de investimentos, porque nessa carteira o azar de uma empresa se compensa com outra. O dono da distribuidora não tem essa compensação. Para ele existe o **beta total**, que soma o risco próprio da empresa. Na distribuição, ele é 2,93 (Damodaran, 2026b). O custo do sócio sobe para 33,7%.

**4. Média com a dívida.** No ramo, a dívida representa perto de 22% do capital (Damodaran, 2026c). Com giro a 25,12% e dedução de 34% no Lucro Real, ela custa 16,6% depois do imposto.

TAB|Custo de capital da distribuidora, em % ao ano|elaboração própria, com Meus Dividendos (2026), Damodaran (2026a, 2026b, 2026c) e Banco Central do Brasil (2026).
| Passo | Sócio diversificado | Dono com tudo na empresa |
| Juro sem risco da empresa | 11,9 | 11,9 |
| Prêmio de risco | 7,1 | 21,9 |
| Custo do sócio | 19,0 | 33,7 |
| Custo da dívida, Lucro Real | 16,6 | 16,6 |
| Média, com 22% de dívida, Lucro Real | 18,4 | 30,0 |
| Média, com 22% de dívida, Simples ou Presumido | 20,3 | 31,8 |

No Simples e no Presumido, o juro não reduz imposto, e a dívida custa os 25,12% inteiros.

## A mesma compra, duas decisões
Com 18,4%, os cinco anos de R$ 72 mil valem R$ 223 mil hoje. O sistema custa R$ 200 mil e deve ser comprado. Com 30,0%, valem R$ 175 mil, e a compra destrói R$ 25 mil.

Qual das duas vale para o dono? A segunda, se ele vai pôr dinheiro próprio e a empresa é quase todo o seu patrimônio. A primeira serve quando o comprador é um fundo ou um grupo com vários negócios. Isso explica por que um investidor aceita pagar mais pela empresa do que ela vale para quem a fundou. Um negócio que rende R$ 300 mil por ano e cresce 5% ao ano vale R$ 2,2 milhões a 18,4% e R$ 1,2 milhão a 30%. A conta completa de venda está em [como calcular o valor de uma empresa](/artigos/como-calcular-o-valor-de-uma-empresa-para-venda/).

## O ramo muda a taxa mais do que se imagina
GRAF|Gráfico 1 – Retorno que o dono concentrado deveria exigir, por ramo|Custo do sócio, em % ao ano|elaboração própria, com beta total por setor (Damodaran, 2026b) e a base do passo 1.
: Alimentos processados = 96 | 48,2
: Software = 95 | 47,3
: Serviços a empresas = 77 | 38,5
: Vestuário = 76 | 38,2
: Distribuição = 67 | 33,7 | *
: Transporte rodoviário = 65 | 32,7
: Máquinas = 63 | 31,7

Alimentos no topo surpreende, já que o ramo é tido como calmo. A explicação está no cálculo. As ações de alimentos pouco acompanham a bolsa: só 12,5% de correlação. Para quem tem carteira, isso é ótimo, e o beta comum é dos menores. Para quem tem uma única fábrica, quase todo o risco é próprio, e o beta total fica oito vezes maior.

Trate os extremos com desconfiança. Os números vêm de empresas americanas com ação em bolsa, muito maiores do que a sua. Servem de ordem de grandeza. Entre 32% e 38% há uma faixa em que cabem os ramos mais comuns.

AD

## O que as grandes fazem com essa taxa
Gormsen e Huber (2025) reuniram as taxas que cerca de 3 mil empresas de 20 países declararam usar. Elas exigem dos projetos, em média, três pontos acima do próprio custo de capital. E demoram a corrigir: quando o custo muda um ponto, a taxa exigida muda 0,25 ponto em média.

Para uma empresa menor, alguma folga é prudente, porque a previsão de retorno costuma ser otimista. Mas uma taxa definida anos atrás, com a Selic em outro nível, recusa bons projetos ou aceita ruins sem que ninguém perceba. São empresas grandes, que têm setor financeiro próprio, e por isso a demora delas tende a ser um piso para a sua.

## Limites da conta
- **Datas diferentes.** O juro é de dezembro e os prêmios são de janeiro de 2026. Uma atualização pode mover a taxa em um ou dois pontos.
- **Moeda.** Os prêmios foram calculados em dólar. Usá-los sobre um juro em reais é uma aproximação comum na prática.
- **Inflação.** A taxa é nominal. O retorno do projeto também precisa incluir os reajustes de preço esperados. Misturar os dois reprova projetos bons.
- **Risco do projeto.** Trocar uma máquina por outra igual é menos arriscado do que abrir em outra cidade. Para substituição com economia certa, aceite a taxa do sócio diversificado. Para mercado novo, some pontos.

E um teste de coerência: a taxa do sócio deve ficar acima da que o banco cobra da sua empresa. Os 19,0% do sócio diversificado ficam abaixo do giro médio. Isso acontece porque o giro de curto prazo carrega inadimplência, tributos e margem do banco. Se a sua conta de dono der menos do que o seu empréstimo, reveja o passo 3.

## A taxa da sua empresa em uma folha
Anote quanto do seu patrimônio está na empresa. Acima de metade, use o beta total. Pegue no contrato a taxa do último empréstimo e, no balanço, a parcela de dívida. Refaça os quatro passos e arredonde.

Escreva a taxa, a data e o motivo, e aplique-a a todos os projetos do ano. Assim a discussão passa a ser sobre o retorno previsto, e a taxa deixa de ser ajustada para aprovar o que já se queria fazer. Revise em janeiro ou quando a Selic mudar mais de dois pontos. Antes de financiar, compare as linhas pelo [custo total](/artigos/financiamento-ou-capital-de-giro-custo-total/), e, se o projeto for uma máquina, comece pela [depreciação](/artigos/depreciacao-de-maquinas-quanto-custa-por-mes/).
''',
    refs=["BANCO CENTRAL DO BRASIL. **Sistema Gerenciador de Séries Temporais**: Selic (série 432) e juros de capital de giro até 365 dias (série 20722), nov. 2026. Brasília, DF, 2026. Disponível em: <https://api.bcb.gov.br/dados/serie/bcdata.sgs.20722/dados/ultimos/12?formato=json>. Acesso em: 1 jan. 2027.", "DAMODARAN, Aswath. **Country default spreads and risk premiums**. New York: New York University, 5 jan. 2026a. Disponível em: <https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/ctryprem.html>. Acesso em: 1 jan. 2027.", "DAMODARAN, Aswath. **Total betas by sector**. New York: New York University, jan. 2026b. Disponível em: <https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/totalbeta.html>. Acesso em: 1 jan. 2027.", "DAMODARAN, Aswath. **Cost of capital by sector (US)**. New York: New York University, jan. 2026c. Disponível em: <https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/wacc.html>. Acesso em: 1 jan. 2027.", "GORMSEN, Niels Joachim; HUBER, Kilian. Firms' discount rates and investment. **NBER Reporter**, Cambridge, n. 3, 2025. Disponível em: <https://www.nber.org/reporter/2025number3/firms-discount-rates-and-investment>. Acesso em: 1 jan. 2027.", "MEUS DIVIDENDOS. **Tesouro Direto**: taxas dos títulos públicos em 28 dez. 2026. [S. l.], 2026. Disponível em: <https://www.meusdividendos.com/indicadores/tesouro-direto>. Acesso em: 1 jan. 2027."],
    pitch='Montamos a taxa mínima de retorno da sua empresa, com o seu ramo, a sua dívida e o seu patrimônio, e testamos o próximo investimento nela.',
    msg='Olá! Li o artigo sobre custo de capital e quero definir a taxa mínima de retorno da minha empresa.',
    chamada='Você envia o balanço, os contratos de empréstimo e o projeto em estudo, e recebe a taxa explicada passo a passo e o resultado da avaliação.',
    faq=[
        ('O que é WACC?', 'É a sigla em inglês para custo médio ponderado de capital. Mistura o custo da dívida e o custo do dinheiro dos sócios, cada um com o peso que tem no financiamento da empresa. Se 78% do capital é dos sócios e custa 33,7%, e 22% é dívida e custa 16,6% depois do imposto, a média é 30,0%. O peso deve usar valores de mercado, porque o patrimônio contábil costuma estar defasado. Na empresa fechada, onde não há preço de mercado, a proporção do ramo é uma boa aproximação para começar.'),
        ('Posso usar a Selic como taxa mínima de retorno?', 'Só para comparar com a alternativa de deixar o dinheiro aplicado. A Selic mostra quanto se ganha quase sem risco, e qualquer investimento na empresa tem risco. Aprovar um projeto que rende 14% porque a Selic está em 13,75% é aceitar todo o risco do negócio por um quarto de ponto. Use a Selic como piso absoluto: abaixo dela, o projeto perde até para a aplicação. Entre a Selic e o custo de capital fica a zona em que o projeto dá lucro na contabilidade e, mesmo assim, paga menos do que o risco pede.'),
        ('O dinheiro do sócio tem custo mesmo sem juro?', 'Tem. O sócio que deixa R$ 500 mil na empresa abre mão do que receberia em outro lugar. Esse retorno perdido é o custo, ainda que não apareça em boleto ou no resultado. Ignorá-lo faz a empresa parecer mais lucrativa do que é. Um teste ajuda: calcule o lucro do ano, já com um salário de mercado para o sócio que trabalha nela, e divida pelo patrimônio. Se o resultado fica abaixo da Selic por anos seguidos, os sócios estão financiando os clientes. A informação serve para decidir retirada, venda ou mudança de preço.'),
        ('Pagar o projeto com empréstimo barato reduz a taxa exigida?', 'Menos do que parece. Se o banco cobra 15% ao ano numa linha para máquinas, é tentador exigir só 15% do projeto. Mas o empréstimo ocupa parte do limite e dos bens que a empresa pode oferecer ao banco, e o próximo projeto pode não conseguir a mesma linha. O risco do sócio também cresce, porque há mais gente para receber antes dele. Use a taxa média para decidir se o projeto é bom, e só depois some o ganho específico da linha subsidiada, em separado. Assim fica claro se o lucro vem do investimento ou do crédito.'),
        ('Que taxa usar para avaliar a compra da parte de um sócio?', 'Depende de quem compra e do que diz o contrato social. Para o sócio que fica, e que vai concentrar ainda mais patrimônio na empresa, a taxa do dono concentrado é a que reflete o risco. Para quem sai, ela produz um valor baixo, e daí nasce a maior parte das discussões. Se o contrato já traz o método de apuração, ele prevalece. Se não traz, a avaliação judicial costuma olhar o patrimônio na data da saída, em vez do lucro futuro. Combine método e taxa antes, com os dois lados vendo a mesma conta.'),
    ],
    fontes=[],
    leia=['como-calcular-o-valor-de-uma-empresa-para-venda', 'financiamento-ou-capital-de-giro-custo-total', 'depreciacao-de-maquinas-quanto-custa-por-mes'],
    casos=[
        ('Tenho um projeto e não sei se compensa', 'Definimos a taxa do seu caso, refazemos a previsão de retorno e mostramos até que custo o projeto ainda se paga.', 'Olá! Li o artigo sobre custo de capital. Tenho um investimento em estudo e quero saber se compensa.'),
        ('Vou vender ou receber um investidor', 'Calculamos o valor pela sua taxa e pela taxa do comprador, e mostramos entre que valores a negociação pode ficar.', 'Olá! Li o artigo sobre custo de capital. Vou negociar a venda de participação e quero calcular a taxa.'),
        ('Cada sócio usa um critério diferente', 'Escrevemos uma regra única de aprovação de investimento, com taxa, prazo e quem decide, para todos os sócios assinarem antes do próximo projeto.', 'Olá! Li o artigo sobre custo de capital. Os sócios divergem sobre investimentos e quero uma regra comum.'),
    ],
    venda={'h': 'De 18% a 30%: a taxa decide antes do projeto', 'abre': 'Um investimento que parece bom com uma taxa vira prejuízo com outra. Quando a taxa não está escrita, cada projeto é aprovado pelo entusiasmo de quem o apresenta. Nós montamos a da sua empresa e deixamos a conta aberta para você conferir:', 'faz': ['calculamos o custo do sócio e da dívida com o seu ramo e os seus contratos;', 'testamos os projetos em estudo e mostramos em que ponto cada um deixa de valer;', 'escrevemos a regra de aprovação, com data de revisão.'], 'manda': 'Envie o último balanço, a taxa dos empréstimos e uma descrição do projeto. Respondemos com a taxa e o resultado.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre custo de capital e quero a taxa mínima de retorno da minha empresa.'},
)
TEMA = 'contabilidade-e-resultados'
OUTROS_TEMAS = ['caixa-credito-e-dividas']
SUBTEMA = 'lucro-e-retirada'
AREA = 'contabilidade-consultiva-e-financas'
ANCORA = 'Que taxa usar para avaliar um investimento'
CONVITE = ('Que retorno um investimento precisa dar na sua empresa? Envie o balanço e o projeto, e calculamos a taxa.', None)
CAPA = ("preco", lambda c: f'{c._pilha(230, 510, 3, c.CREAM)}{c._pilha(400, 510, 8, c.GOLD)}{c.arrow(540, 330, 700, 330)}{c.coin(900, 330, 165, "30%", fs=120)}')
