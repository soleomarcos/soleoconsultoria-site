# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='frete-proprio-ou-terceirizado-custo-por-quilometro',
    data='2027-02-17',
    chip=('preco', 'Transporte'),
    crumb='Frete próprio ou terceirizado',
    title='Frete próprio ou terceirizado: o custo real por quilômetro',
    h1='Frete próprio ou terceirizado: o que a conta por quilômetro costuma esquecer',
    desc='Diesel e motorista somam R$ 3,41 por km. Com depreciação, capital, pneu e volta vazia, são R$ 5,96. Veja a conta em duas rotas com resultados opostos.',
    alt='Duas barras e duas moedas com os valores 3,41 e 5,96',
    llms='frete próprio ou terceirizado: planilha de um caminhão de três eixos, custo fixo mensal de R$ 16.200 e variável de R$ 3,26 por km, comparação com o piso da ANTT (Portaria SUROC 22/2026) em rotas de 250 km e de 60 km, empate em 35 viagens por mês, estudo de Wernke e Ferrari (2024) e custos dos EUA (ATRI, 2026).',
    curta='a conta costuma esquecer a depreciação, o dinheiro preso no caminhão, o pneu, a manutenção, o veículo reserva e a volta vazia. No exemplo deste artigo, diesel e motorista dão R$ 3,41 por quilômetro, e o custo completo é de R$ 5,96. Com o número completo, a entrega de 250 km sai mais barata com transportadora, e a entrega de 60 km, feita duas vezes por dia, sai mais barata com caminhão próprio.',
    corpo='''
## A planilha que cabe em duas linhas
O gerente soma o diesel e o salário do motorista, divide pelos quilômetros do mês e conclui que o caminhão da empresa custa menos do que a transportadora. A conta cabe em duas linhas, e as linhas que faltam só aparecem quando o veículo quebra ou precisa ser trocado.

Indústrias, distribuidoras e lojas que entregam com frota própria tomam essa decisão uma vez e vivem com ela por anos. Falta saber que despesas ficaram de fora e se, com elas, o caminhão próprio ainda vence. A seguir, a mesma planilha com todas as linhas, aplicada a duas rotas.

## Custo que anda e custo que fica parado
**Custo variável** é o que só existe quando o caminhão roda: diesel, pneu, óleo, manutenção por uso. **Custo fixo** é o que chega todo mês com o veículo na garagem: motorista, seguro, imposto, depreciação.

Dois itens do custo fixo somem com frequência. A **depreciação** é a perda de valor do veículo com o tempo, e ninguém manda boleto por ela. O **custo de capital** é o rendimento que o dinheiro daria se não estivesse no caminhão, ou o juro do financiamento. Os dois são reais: o primeiro aparece na revenda, e o segundo, no caixa.

## Um caminhão de três eixos, linha por linha
O exemplo usa um caminhão que custou R$ 480 mil e deve ser vendido por R$ 240 mil em oito anos. Fora o diesel, os valores são hipotéticos e servem para mostrar o método. O diesel de R$ 7,33 é o preço médio usado pela ANTT na última tabela (ANTT, 2026), com consumo de 3,1 quilômetros por litro.

TAB|As linhas da planilha completa|elaboração própria, com valores hipotéticos e diesel de ANTT (2026).
| Linha | Valor | Entra na conta curta? |
| Motorista, com encargos e diárias | R$ 6.300 por mês | Sim |
| Diesel | R$ 2,36 por km | Sim |
| Depreciação | R$ 2.500 por mês | Não |
| Custo do capital, a 1% ao mês | R$ 3.600 por mês | Não |
| Seguro, licenciamento e imposto | R$ 1.900 por mês | Às vezes |
| Rastreador e administração | R$ 900 por mês | Não |
| Reserva para veículo e motorista substitutos | R$ 1.000 por mês | Não |
| Pneus, manutenção e óleo | R$ 0,90 por km | Não |

O fixo soma R$ 16.200 por mês. O variável soma R$ 3,26 por quilômetro. O capital foi calculado sobre R$ 360 mil, média entre o preço de compra e o de revenda.

## Duas rotas, duas respostas
Na primeira rota o cliente está a 250 km, e o caminhão faz doze viagens por mês. Na segunda está a 60 km, com duas viagens por dia em 22 dias. Nas duas, a volta é vazia. Do lado da transportadora, o preço é o piso da ANTT para carga geral em três eixos: R$ 5,2177 por quilômetro carregado mais R$ 541,86 por viagem, sem pedágio (ANTT, 2026).

TAB|O mês das duas rotas, em R$|elaboração própria, com base nos valores da Tabela 1 e em ANTT (2026).
| Conta | Rota de 250 km | Rota de 60 km |
| Viagens no mês | 12 | 44 |
| Quilômetros rodados, com a volta | 6.000 | 5.280 |
| Conta curta (diesel e motorista) | 20.487 | 18.785 |
| Caminhão próprio, conta completa | 35.787 | 33.437 |
| Custo completo por km | 5,96 | 6,33 |
| Transportadora, pelo piso | 22.155 | 37.617 |
| Opção mais barata | Transportadora, por 13.632 | Própria, por 4.180 |

Na rota longa, a conta curta engana: R$ 20.487 parecem menos do que R$ 22.155. Por quilômetro, ela dá R$ 3,41, e a conta completa dá R$ 5,96. Com todas as linhas, o caminhão próprio custa R$ 13.632 a mais por mês. O motivo é a volta. A empresa paga os 500 quilômetros, e a transportadora recebe pelos 250 carregados, porque procura outra carga para o retorno.

Na rota curta, o resultado se inverte. Cada viagem contratada carrega os R$ 541,86 de carga e descarga, que pesam muito em 60 quilômetros. O caminhão próprio dilui o fixo em 44 viagens.

AD

## O número de viagens decide
GRAF|Gráfico 1 – Na rota de 60 km, o caminhão próprio empata com 35 viagens por mês|Custo por viagem com caminhão próprio, em R$; a transportadora custa R$ 855|elaboração própria, com base nas Tabelas 1 e 2
: 10 viagens = 2012 | R$ 2.012
: 20 viagens = 1202 | R$ 1.202
: 35 viagens = 855 | R$ 855 | *
: 44 viagens = 760 | R$ 760
: 60 viagens = 662 | R$ 662

Com vinte entregas no mês, a viagem própria custa R$ 1.202 contra R$ 855 da transportadora. Com 44, custa R$ 760. O custo fixo do mês, de R$ 16.200, explica a diferença: dividido por dez viagens, pesa R$ 1.620 em cada uma, e por sessenta, R$ 270. O gasto variável da viagem, de R$ 392, fica quase igual em qualquer volume. A frota própria exige movimento constante, e o mês fraco derruba a vantagem.

Duas mudanças alteram o ponto de empate. Se a transportadora cobrar 20% acima do piso, ele cai para 26 viagens. Se o caminhão já estiver quitado e a empresa não pretender trocá-lo, a tentação é tirar depreciação e capital. Convém manter as duas linhas, com o valor de revenda de hoje, porque vender o veículo continua sendo uma opção.

Na rota de 250 km, o empate pediria mais de 75 viagens por mês, o que um caminhão não faz. Só uma carga de retorno regular mudaria a resposta.

## Uma indústria fez a conta em 25 rotas
Wernke e Ferrari (2024) aplicaram o custo total a uma empresa com 25 rotas de entrega. O custo por quilômetro da frota própria foi de R$ 8,23 na rota mais barata a R$ 74,16 na mais cara. Em sete rotas, terceirizar economizaria cerca de R$ 62,6 mil por mês. Nas outras dezoito, a frota própria ganhava por R$ 33,7 mil.

Os autores concluem que a média única por quilômetro pode ser inadequada para decidir. O exemplo deste artigo chega ao mesmo lugar com um caminhão só: a pergunta certa é feita rota por rota, e a resposta pode ser mista.

Nos Estados Unidos, o instituto de pesquisa do setor calculou o custo médio de operar um caminhão em US$ 2,336 por milha em 2025, alta de 3,4%. Sem combustível, foram US$ 1,854 (American Transportation Research Institute, 2026). Ou seja, perto de 80% do custo fica fora da bomba. Quem acompanha só o diesel olha para um quinto da despesa.

## O que entra junto com a transportadora
Terceirizar troca custo por contrato, e o contrato traz deveres. Desde a mudança de 2026, o piso da ANTT é vinculativo, e quem contrata abaixo dele pode pagar indenização de até duas vezes o piso (Brasil, 2026). Um preço muito bom pode sair caro.

Há ainda o risco de acidente e de vínculo de emprego, com regras próprias. Os artigos sobre [acidente com caminhão terceirizado](/artigos/acidente-com-caminhao-terceirizado-quem-indeniza/) e [motorista agregado](/artigos/motorista-agregado-tem-vinculo-de-emprego-decisoes/) explicam cada um. O valor do frete também entra no [preço de venda](/artigos/como-precificar-com-cbs-e-ibs/), e uma conta errada aqui vira margem errada lá.

## Comece pela rota mais longa
Separe as viagens dos últimos três meses por destino. Para cada rota, anote quilômetros com a volta, número de viagens e frete cotado. Depois divida o custo fixo do caminhão pelo total de viagens e some o variável. A rota mais longa e menos frequente costuma ser a primeira candidata a sair da frota. Só então decida quantos caminhões trocar, vender ou manter.
''',
    graficos=[],
    refs=["AGÊNCIA GOV. **AGU garante piso mínimo do frete e fiscalização pela ANTT**. 27 abr. 2026. Disponível em: <https://agenciagov.ebc.com.br/noticias/202604/agu-garante-piso-minimo-do-frete-e-fiscalizacao-pela-antt>. Acesso em: 1 jan. 2027.","AMERICAN TRANSPORTATION RESEARCH INSTITUTE. **New ATRI report details accelerating costs and low profitability despite cuts**. Jul. 2026. Disponível em: <https://truckingresearch.org/2026/07/new-atri-report-details-accelerating-costs-and-low-profitability-despite-cuts/>. Acesso em: 1 jan. 2027.","ANTT. Agência Nacional de Transportes Terrestres. **Portaria SUROC nº 22, de 28 de setembro de 2026**. Atualiza os coeficientes dos pisos mínimos de frete. Brasília, DF: ANTT, 2026. Disponível em: <https://www.contadores.cnt.br/legislacoes/portaria-suroc-no-22-de-28-09-2026.html>. Acesso em: 1 jan. 2027.","BRASIL. **Lei nº 15.485, de 5 de agosto de 2026**. Altera a legislação do frete rodoviário de cargas. Brasília, DF: Câmara dos Deputados. Disponível em: <https://www2.camara.leg.br/legin/fed/lei/2026/lei-15485-5-agosto-2026-799699-publicacaooriginal-180707-pl.html>. Acesso em: 1 jan. 2027.","WERNKE, R.; FERRARI, M. J. Custo total de propriedade aplicado na decisão de manter frota própria ou terceirizar o transporte de cargas. In: CONGRESSO BRASILEIRO DE CUSTOS, 31., 2024. **Anais** [...]. 2024. Disponível em: <https://anaiscbc.emnuvens.com.br/anais/article/download/5201/5214/5357>. Acesso em: 1 jan. 2027."],
    pitch='A conta curta diz R$ 3,41 por quilômetro, e a completa diz R$ 5,96. Nós montamos a planilha da sua frota, rota por rota, e mostramos quais entregas vale manter e quais contratar.',
    msg='Olá! Li o artigo sobre frete próprio ou terceirizado e quero a conta das minhas rotas.',
    chamada='Você envia as viagens de três meses, as despesas dos veículos e as cotações que tiver, e recebe o custo por rota e o ponto de empate.',
    faq=[
        ('Quanto custa um quilômetro de caminhão próprio?', 'Depende dos quilômetros rodados por mês, porque o custo fixo é dividido por eles. No exemplo deste artigo, um caminhão de três eixos que roda 6 mil quilômetros custa R$ 5,96 por quilômetro. Rodando 3 mil, o mesmo veículo custaria R$ 8,66. Rodando 10 mil, R$ 4,88. Os R$ 3,26 de diesel, pneu e manutenção quase não mudam, e a diferença vem dos R$ 16.200 mensais que chegam de qualquer jeito. Por isso uma tabela pronta da internet raramente serve: troque os valores pelos seus e use a sua quilometragem média.'),
        ('Posso contratar frete abaixo do piso da ANTT?', 'O piso é obrigatório para o transporte rodoviário remunerado de cargas. A lei de 2026 reforçou a regra: vedou contratar, registrar ou quitar operação abaixo do valor mínimo e manteve a indenização ao transportador, que pode chegar a duas vezes o piso (Brasil, 2026). Há uma ação no Supremo contra a política de pisos, ainda sem julgamento definitivo na última notícia oficial consultada, e a tabela continua valendo (Agência Gov, 2026). Antes de fechar, faça a conta com a distância, o número de eixos e o tipo de carga, e guarde o cálculo com o contrato.'),
        ('Vale a pena ter um caminhão e terceirizar o resto?', 'Muitas vezes é a melhor combinação. O caminhão próprio fica com as entregas curtas, repetidas e previsíveis, que diluem o custo fixo. A transportadora fica com as rotas longas, os picos e os destinos raros. No estudo de Wernke e Ferrari (2024), dezoito rotas ganhavam com a frota própria e sete com a terceirização, na mesma empresa. Para chegar à divisão, ordene as rotas pelo número de viagens por mês e vá passando as menos frequentes para a transportadora até o caminhão próprio ficar ocupado quase todos os dias.'),
        ('Como incluo a volta vazia na conta?', 'Some os quilômetros da ida e da volta no custo do caminhão próprio, porque o diesel, o pneu e as horas do motorista existem nos dois sentidos. Divida o total pelas viagens de entrega, e não pelos quilômetros carregados. Na rota de 250 km do exemplo, só a volta custa R$ 816 em despesas variáveis. Se a empresa compra matéria-prima perto do cliente e pode trazê-la no retorno, desconte o frete que deixaria de pagar. Essa carga de retorno é, muitas vezes, o único jeito de a frota própria vencer em rota longa.'),
        ('Caminhão quitado ainda tem custo de capital?', 'Tem. O dinheiro parado no veículo poderia pagar uma dívida, comprar estoque ou render no banco. Use o valor de revenda de hoje e a taxa que a empresa paga quando toma crédito. Um caminhão que vale R$ 240 mil, a 1% ao mês, custa R$ 2.400 mensais mesmo sem parcela. A depreciação também continua, em ritmo menor. Retirar as duas linhas faz a frota antiga parecer barata até o dia da troca, quando a empresa descobre que não guardou o dinheiro do próximo veículo.'),
    ],
    fontes=[],
    leia=['como-precificar-com-cbs-e-ibs','acidente-com-caminhao-terceirizado-quem-indeniza','cabotagem-ou-caminhao-distancia-que-compensa'],
    casos=[
        ('Tenho frota própria e não sei quanto custa', 'Montamos a planilha com custo fixo, variável e volta vazia por veículo, e mostramos o custo de cada rota e o número de viagens em que ela se paga.', 'Olá! Li o artigo sobre frete próprio ou terceirizado. Quero saber quanto custa cada rota da minha frota.'),
        ('Penso em vender os caminhões e contratar', 'Comparamos as rotas com cotações reais, calculamos o caixa da venda e redigimos o contrato com a transportadora, com piso, prazo e responsabilidade.', 'Olá! Li o artigo sobre frete próprio ou terceirizado. Quero avaliar a venda dos meus caminhões.'),
        ('O frete subiu e a margem do produto caiu', 'Separamos o frete por cliente e por região, apontamos onde a entrega dá prejuízo e recalculamos preço mínimo ou pedido mínimo.', 'Olá! Li o artigo sobre frete próprio ou terceirizado. O frete está comendo a margem e quero refazer o preço.'),
    ],
    venda={'h': 'De R$ 3,41 a R$ 5,96 por quilômetro: a conta completa', 'abre': 'Na rota de 250 km do exemplo, a conta curta aprova o caminhão próprio, e a completa mostra R$ 13.632 a mais por mês. Na de 60 km, a frota ganha. As suas rotas também têm as duas respostas, e dá para saber qual é qual:', 'faz': ['montamos a planilha de custo por veículo e por rota, com a volta vazia;', 'calculamos o número de viagens em que o caminhão próprio empata com o piso da ANTT;', 'redigimos o contrato de transporte das rotas que saírem da frota.'], 'manda': 'Você envia a lista de viagens, as despesas dos veículos e as cotações. Devolvemos a tabela com a melhor opção por rota.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre frete próprio ou terceirizado e quero a planilha das minhas rotas.'},
)
TEMA = 'preco-e-margem'
OUTROS_TEMAS = ['setores-regulados']
SUBTEMA = 'formar-preco'
AREA = 'contabilidade-consultiva-e-financas'
ANCORA = 'Frete próprio ou terceirizado: as despesas que a conta por quilômetro esquece'
CONVITE = ('Caminhão próprio ou transportadora? Calculamos o ponto de empate de cada rota.', None)
CAPA = ("preco", lambda c: f'{c._barras(240, 500, [180, 315], (1,), 130, 44)}{c.coin(700, 400, 84, "3,41", fill="url(#cream)", fs=46)}{c.coin(930, 290, 120, "5,96", fs=66)}')
