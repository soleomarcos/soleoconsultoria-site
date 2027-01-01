# -*- coding: utf-8 -*-
# contas: mapa_mil/B030/contas.py, bloco 2, e contas_tempo.py (tempo do CNJ). 500 mil: Justiça com apelação 27.500 + 113.700; sem recurso 7.500 + 75.800; comum 30.000 + 99.487; expedita 30.000 + 37.900; equilíbrio: taxas 778 mil a 1,055 milhão, comum 258 e 309 mil, expedita 88 mil
ARTIGO = dict(slug="quanto-custa-arbitragem-a-partir-de-que-valor", data="2027-02-01", chip=("preco", "Arbitragem"), crumb="Quanto custa a arbitragem",
 title="Quanto custa a arbitragem e a partir de que valor compensa",
 h1="Quanto custa uma arbitragem e a partir de que valor ela compensa para a empresa?",
 desc="Em uma disputa de R$ 500 mil, a taxa da arbitragem é parecida com a da Justiça. A espera muda a conta. Veja os valores por faixa e o ponto de equilíbrio.",
 alt="Barras de altura decrescente e moeda com cifrão",
 llms="custo de arbitragem no Brasil em 2026/2027: tabela da CAMES (registro, administração, árbitro), CIESP/FIESP expedita, taxa judiciária de São Paulo, custo da espera a 11,37% ao ano, tempo médio da Justiça estadual (CNJ), ponto de equilíbrio perto de R$ 1 milhão só pelas taxas, R$ 310 mil na arbitragem comum e R$ 90 mil na expedita quando há apelação, efeito da falta de recurso, de três árbitros e de perícia.",
 curta="com um árbitro, uma disputa de R$ 500 mil custa cerca de R$ 30 mil em taxas e honorários do árbitro, perto dos R$ 27,5 mil da Justiça paulista. Só pelas taxas, a arbitragem fica mais barata perto de R$ 1 milhão. Contando o dinheiro parado e uma apelação na Justiça, o ponto cai para uns R$ 310 mil, ou R$ 90 mil no rito expedito. Sem apelação, com três árbitros ou com perícia, a conta muda.",
 corpo="""
## R$ 500 mil em discussão
Um fabricante de embalagens entregou um lote sob medida, e o cliente se recusa a pagar R$ 500 mil por discordar da qualidade. O contrato permite escolher entre a Justiça e uma câmara de arbitragem. O dono pediu orçamento à câmara, viu cobrança em três linhas, registro, administração e árbitro, e concluiu que era cara.

Ele comparou o orçamento com nada, porque ninguém lhe mostrou o preço da outra porta. Como somar taxa, árbitro e tempo, e a partir de que valor a arbitragem compensa? A conta serve para quem vai assinar um contrato, momento em que ainda se escolhe, e para quem já tem um conflito aberto.

## As parcelas do preço
Câmara de arbitragem é a instituição que organiza o processo: recebe o pedido, guarda os documentos, controla os prazos. Ela cobra uma taxa de registro e outra de administração. O árbitro, que julga, recebe honorários à parte. Nas câmaras brasileiras, esses três valores costumam seguir uma tabela por faixa do valor em disputa.

Na Justiça, o serviço também é pago. Taxa judiciária é o nome do que se recolhe ao Estado para abrir o processo e para recorrer. O juiz não cobra por caso. Em troca, cabe recurso, e cada recurso acrescenta meses.

Essa diferença de duração tem preço. Enquanto o cliente não paga, o fabricante financia a falta de R$ 500 mil com crédito de banco. Chamamos isso de custo da espera. Advogado e perito existem nas duas portas e entram na discussão, mais adiante.

## Quem paga e o que a lei manda
A lei não fixa preço para a arbitragem. As partes podem definir os honorários do árbitro no contrato (Brasil, 1996, art. 11), e a sentença decide quem responde pelas custas no fim, respeitado o que foi combinado (art. 27). No começo, cada lado costuma adiantar metade. Se um deles não deposita, o outro precisa cobrir ou o caso para, conforme o regulamento da câmara.

Na Justiça de São Paulo, a taxa é de 1,5% do valor da causa na entrada e de 4% na apelação, com teto de 3.000 unidades fiscais em cada uma, R$ 120.210 em 2027 (Tribunal de Justiça de São Paulo, 2026). Quem perde devolve o que o outro gastou.

O atraso é compensado só em parte. Sem outro índice no contrato, a dívida cresce pela inflação mais a taxa legal, soma que equivale à Selic (Brasil, 2002, arts. 389 e 406), hoje em 13,75% ao ano. O crédito para capital de giro custava 25,12% em novembro (Banco Central do Brasil, 2026). A diferença de 11,37 pontos por ano sai do bolso de quem espera.

## A soma, faixa por faixa
A Tabela 1 usa três preços publicados: a taxa judiciária paulista com uma apelação, a tabela da CAMES, câmara com sede em Minas Gerais, e a do rito expedito da câmara do CIESP/FIESP, em São Paulo.

TAB|Taxas e honorários do árbitro, por valor da disputa, em reais|elaboração própria, com base em CAMES Brasil (2026), CIESP/FIESP (2021) e Tribunal de Justiça de São Paulo (2026). Sem advogado e sem perícia.
| Valor da disputa | Justiça paulista, com apelação | CAMES, um árbitro | CAMES, três árbitros | CIESP/FIESP expedita, um árbitro |
| 200 mil | 11.000 | 18.000 | 34.000 | 37.100 a 41.100 |
| 500 mil | 27.500 | 30.000 | 59.600 | 44.300 |
| 1 milhão | 55.000 | 51.250 | 106.850 | 64.000 |
| 2 milhões | 110.000 | 78.000 | 164.400 | 88.300 |
| 5 milhões | 195.210 | 119.000 | 247.000 | acima da faixa consultada |

A taxa judiciária sobe na mesma proporção do valor, 5,5%, até bater no teto. A da câmara começa alta e cresce devagar: 9% de uma disputa de R$ 200 mil, 2,4% de uma de R$ 5 milhões. Por isso as linhas se cruzam. Com um árbitro na CAMES, elas se cruzam pela primeira vez em R$ 778 mil e se alternam, a cada degrau da tabela, até R$ 1,05 milhão. Dali em diante a câmara cobra menos. No CIESP/FIESP, o cruzamento fica perto de R$ 1,39 milhão. Com três árbitros, ele não aparece em nenhuma faixa da tabela.

Agora entra o tempo. Na Justiça dos estados, o processo leva em média 1 ano e 4 meses até a sentença, e o recurso fica mais oito meses no tribunal (Conselho Nacional de Justiça, 2026, p. 241 e 244). São 24 meses para quem enfrenta uma apelação. Nas câmaras brasileiras, uma arbitragem sem perícia levou 21 meses, e a expedita, cerca de oito (Lemes, 2026). Para o fabricante, a 11,37% ao ano sobre R$ 500 mil e com os preços da CAMES nos dois ritos:

GRAF|Quanto custa a disputa de R$ 500 mil quando a espera entra na soma|Taxas mais custo do dinheiro parado, em reais|elaboração própria, com os dados da Tabela 1 e juros líquidos de 11,37% ao ano (Banco Central do Brasil, 2026)
: Justiça com apelação, 24 meses = 141200 | R$ 141.200
: Arbitragem comum, 21 meses = 129487 | R$ 129.487
: Justiça sem recurso, 16 meses = 83300 | R$ 83.300
: Arbitragem expedita, 8 meses = 67900 | R$ 67.900 | *

O Gráfico 1 mostra o que a tabela esconde: nas quatro situações, a espera custa mais do que a taxa. Com apelação, ela responde por 81% do gasto na Justiça. O ponto de equilíbrio da arbitragem comum cai para R$ 258 mil e se firma em R$ 309 mil, depois do último degrau em que a Justiça ainda ganha. Na expedita, que poupa 16 meses, ele fica em R$ 88 mil.

A barra da Justiça sem recurso traz o aviso. Se o devedor aceitar a sentença, o fabricante gasta R$ 83.300, menos do que na arbitragem comum, que leva cinco meses a mais. Nesse caso, a arbitragem comum não compensa em nenhum valor, e a expedita só ganha a partir de R$ 237 mil.

AD

## O que derruba essa conta
A primeira premissa é a apelação. A segunda é a de que não haverá perícia. A arbitragem com perícia levou 49 meses em média, e o perito custou R$ 407.946,27, também em média (Lemes, 2026). Esse número vem de casos grandes, de engenharia principalmente. No lote de embalagens, um exame de laboratório custaria uma fração disso, mas uma perícia longa apaga a vantagem do tempo. Por isso o contrato deve dizer como a qualidade será medida, e por quem.

Há três situações em que a Justiça segue melhor:

- A dívida está em documento que permite execução direta. A fase de julgamento deixa de existir, e com ela o ganho da arbitragem.
- A disputa é pequena. A taxa mínima de R$ 18 mil consome 36% de uma causa de R$ 50 mil.
- O dinheiro do devedor precisa ser alcançado à força. O árbitro decide, e a penhora continua com o juiz.

O cálculo tem limites. Os 24 meses são médias de todo tipo de causa nos tribunais estaduais, das simples às complexas, e não contam a subida do processo ao tribunal nem um recurso a Brasília. Os 21 vêm de oito câmaras com casos maiores do que o do exemplo. O advogado também pesa. Em 221 decisões de 2012 da Câmara de Comércio Internacional, com sede em Paris, 83% do gasto foi das próprias partes com advogados, técnicos e viagens, 15% com árbitros e 2% com a câmara (International Chamber of Commerce, 2015). São casos internacionais, mais caros que os nossos, e a proporção ajuda a ver onde está a economia: menos etapas, menos petições, menos peritos.

## Qual porta escolher
Até R$ 90 mil, a Justiça tende a sair mais barata. Daí em diante, a arbitragem expedita compensa para quem depende de crédito e espera uma apelação. A comum, com um árbitro, só passa a compensar perto de R$ 310 mil, e acima de R$ 1,05 milhão ganha até nas taxas. Se o outro lado costuma pagar depois da primeira decisão, fique com a Justiça ou com o rito expedito. Três árbitros só fazem sentido em disputa grande ou muito técnica.

Peça a tabela da câmara antes de assinar e escreva na cláusula o número de árbitros por faixa de valor. As contas acima usam tabelas de 2026, e o valor precisa ser conferido na data do pedido. O modelo está em [cláusula arbitral cheia ou vazia](/artigos/clausula-arbitral-modelo-cheia-ou-vazia/). Se a cláusula já está assinada e falta dinheiro, leia [o que decidiram os tribunais](/artigos/clausula-de-arbitragem-sem-dinheiro-para-pagar/). Para o lado da Justiça, há o estudo sobre [tempo de cobrança por estado](/artigos/tempo-para-cobrar-contrato-na-justica-por-estado/).
""",
 refs=["BANCO CENTRAL DO BRASIL. **Sistema Gerenciador de Séries Temporais**: séries 432 e 20722. Brasília, DF, 2026. Disponível em: <https://www3.bcb.gov.br/sgspub/>. Acesso em: 31 dez. 2026.","BRASIL. **Lei nº 10.406, de 10 de janeiro de 2002**. Institui o Código Civil. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm>. Acesso em: 31 dez. 2026.","BRASIL. **Lei nº 9.307, de 23 de setembro de 1996**. Dispõe sobre a arbitragem. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l9307.htm>. Acesso em: 31 dez. 2026.","CAMES BRASIL. **Tabela de custas de arbitragem**. Belo Horizonte, 2026. Disponível em: <https://camesbrasil.com.br/resolucao-de-disputas/arbitragem/tabela-arbitragem/>. Acesso em: 31 dez. 2026.","CIESP/FIESP. Câmara de Conciliação, Mediação e Arbitragem. **Resolução nº 7/2021**: arbitragem expedita e tabela de custas. São Paulo, 2021. Disponível em: <https://www.camaradearbitragemsp.com.br/>. Acesso em: 31 dez. 2026.","CONSELHO NACIONAL DE JUSTIÇA. **Justiça em números 2026**. Brasília, DF: CNJ, 2026. Disponível em: <https://www.cnj.jus.br/wp-content/uploads/2026/06/relatorio-justica-em-numeros2026-1.pdf>. Acesso em: 1 jan. 2027.","INTERNATIONAL CHAMBER OF COMMERCE. Decisions on costs in international arbitration. Paris: ICC Commission on Arbitration and ADR, 2015. Disponível em: <https://iccwbo.org/wp-content/uploads/sites/3/2015/12/Decisions-on-Costs-in-International-Arbitration.pdf>. Acesso em: 31 dez. 2026.","LEMES, S. F. **Arbitragem em números 2025**: pesquisa 2023/2024. São Paulo, 2026. Disponível em: <https://www.aasp.org.br/wp-content/uploads/2026/04/Arbitragem-em-numeros.pdf>. Acesso em: 31 dez. 2026.","TRIBUNAL DE JUSTIÇA DE SÃO PAULO. **Taxa judiciária**. São Paulo, 2026. Disponível em: <https://www.tjsp.jus.br/indicestaxasjudiciarias/despesasprocessuais/taxajudiciaria>. Acesso em: 31 dez. 2026."], pitch="", msg="", chamada="",
 faq=[("Quem paga a arbitragem, quem entra ou quem perde?", "No começo, em geral, cada parte adianta metade dos honorários do árbitro e da administração, e quem pede paga o registro. No fim, a sentença diz quem responde pelas custas e despesas, seguindo o que o contrato combinou (Brasil, 1996, art. 27). O mais comum é o vencido devolver o que o vencedor gastou, por inteiro ou em proporção ao resultado. O contrato pode prever outra divisão. Se uma das partes não depositar a metade dela, o regulamento costuma permitir que a outra cubra e cobre depois. Leia esse ponto antes de escolher a câmara, porque ele define quanto caixa você precisa ter na largada."),
      ("Dá para fazer arbitragem com um árbitro só?", "Dá. A lei permite um ou mais árbitros, sempre em número ímpar (Brasil, 1996, art. 13). Um árbitro reduz o custo e facilita marcar audiências. Na tabela usada neste artigo, uma disputa de R$ 1 milhão custa R$ 51.250 com um e R$ 106.850 com três, porque cada um dos outros dois recebe 80% dos honorários do presidente. Três julgadores diluem o risco de um erro que não poderá ser corrigido por recurso. Uma solução intermediária é escrever na cláusula um valor de corte: abaixo dele, árbitro único; acima, três. O corte evita discutir o assunto quando as partes já não conversam."),
      ("O que é arbitragem expedita?", "É um rito com menos etapas, prazos menores e, quase sempre, um único árbitro. As câmaras o oferecem para casos de menor valor ou quando as partes escolhem. O levantamento com oito câmaras brasileiras encontrou duração próxima de oito meses e 40 casos expeditos iniciados em 2024 (Lemes, 2026). O preço nem sempre cai: na tabela do CIESP/FIESP, uma disputa de R$ 500 mil soma R$ 44.300, mais do que a arbitragem comum com um árbitro em outra câmara. A economia vem do tempo. O rito serve mal a casos com muitas testemunhas ou perícia de campo, em que a pressa prejudica a prova."),
      ("O valor da taxa é fixo ou muda no caminho?", "Muda, se o valor da disputa mudar. As tabelas usam faixas, e um contra-ataque da outra parte, chamado reconvenção, pode somar o valor dela ao seu e subir a faixa. Audiência em outra cidade, tradução e perícia são cobradas à parte. A tabela também é reajustada, em geral por ano, e vale a que estiver em vigor quando o pedido for apresentado. Peça à câmara uma simulação por escrito com três hipóteses: só o seu pedido, com reconvenção e com perícia. Com esses números, dá para decidir quanto reservar e se o conflito merece ser levado até o fim ou negociado."),
      ("Posso colocar um limite de custo na cláusula?", "Pode, mas com cuidado. Em um caso julgado em São Paulo, o contrato limitava as custas a R$ 100 mil, nenhuma câmara aceitou o teto, e as partes foram discutir no tribunal como consertar a cláusula (Revisão..., 2022). O limite que deveria economizar criou um processo a mais. Funciona melhor escolher uma câmara cuja tabela já caiba no valor do contrato, prever árbitro único abaixo de certa quantia e adotar o rito expedito. Se quiser mesmo um teto, escreva o que acontece quando ele for insuficiente, por exemplo, a troca por outra câmara nomeada ou a volta à Justiça.")],
 fontes=[], leia=["clausula-arbitral-modelo-cheia-ou-vazia", "clausula-de-arbitragem-sem-dinheiro-para-pagar", "tempo-para-cobrar-contrato-na-justica-por-estado"],
 casos=[("Vou assinar um contrato grande", "Simulamos o custo de um conflito na Justiça e em duas câmaras, com o seu valor e o seu custo de crédito, e escrevemos a cláusula que sair mais barata.", "Olá! Li o artigo sobre quanto custa a arbitragem. Vou assinar um contrato grande."),
  ("Já existe uma disputa e posso escolher", "Somamos taxa, árbitro, perícia provável e meses de espera para cada caminho, e mostramos em qual valor vale fazer acordo em vez de litigar.", "Olá! Li o artigo sobre quanto custa a arbitragem. Tenho uma disputa e posso escolher o caminho."),
  ("Recebi a conta da câmara e achei alta", "Conferimos a faixa aplicada, o número de árbitros e o que pode ser reduzido pelo regulamento, e comparamos com o que a Justiça cobraria no mesmo caso.", "Olá! Li o artigo sobre quanto custa a arbitragem. Recebi a conta da câmara.")],
 venda=dict(h="Em R$ 500 mil, 16 meses a menos valem R$ 75.800", abre="O fabricante recusou a câmara por causa de R$ 2.500 de diferença nas taxas e não viu o custo do dinheiro parado. A soma completa cabe em uma folha e muda a escolha antes da assinatura, quando ainda dá para escolher. É assim que ajudamos:",
  faz=["simulamos taxas, honorários e espera na Justiça e em câmaras que atendem ao seu valor;", "definimos número de árbitros, rito e forma de medir a qualidade para evitar perícia longa;", "redigimos a cláusula e revisamos os contratos em que ela já existe."],
  manda="Envie primeiro o contrato, o valor em discussão e a taxa do seu crédito de giro. Depois do contato, marcamos a primeira reunião e mostramos o custo de cada caminho.", prazo=None,
  msg="Olá! Li o artigo sobre quanto custa a arbitragem. Quero comparar os caminhos para o meu caso."))
TEMA = "processos-e-cobranca"
OUTROS_TEMAS = ["contratos"]
SUBTEMA = "arbitragem-e-acordo"
AREA = "contratos-empresariais"
ANCORA = "Quanto custa a arbitragem"
CONVITE = ("Quer saber qual caminho custa menos no seu caso? Diga o valor em disputa, e fazemos a comparação.", None)
CAPA = ("preco", lambda c: f'{c._barras(230, 480, [310, 240, 130], (2,), 100, 30)}{c.coin(830, 330, 130, "R$", fs=110)}')
