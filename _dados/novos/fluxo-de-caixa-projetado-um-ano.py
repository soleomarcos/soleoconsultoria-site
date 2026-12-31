# -*- coding: utf-8 -*-
# contas: mapa_mil/B029/contas.py, bloco 6 (função fluxo): menor saldo e saldo final de cada teste
ARTIGO = dict(slug="fluxo-de-caixa-projetado-um-ano", data="2027-02-01", chip=("credito", "Caixa"), crumb="Fluxo de caixa anual",
 title="Fluxo de caixa projetado para um ano: o que testar primeiro",
 h1="Fluxo de caixa projetado para um ano: que hipótese testar primeiro?",
 desc="Quinze dias a mais para receber zeram o caixa em fevereiro. Veja como projetar doze meses e em que ordem testar prazo, venda e margem.",
 alt="Calendário de 2027 e barras com o saldo de cada mês",
 llms="fluxo de caixa projetado para 12 meses: como montar com sete linhas, testes de prazo de recebimento, volume de vendas, margem, inadimplência e custos fixos; menor saldo e saldo final; CBS paga a partir das vendas de março de 2027, 13º salário, estudos sobre erro de previsão na Austrália e nos Estados Unidos.",
 curta="teste primeiro a hipótese que derruba o caixa mais cedo, e em empresa que vende a prazo ela costuma ser o prazo de recebimento. A venda menor vem em seguida: demora mais para aparecer e termina o ano pior. A ordem depende de quanto você vende a prazo e do saldo inicial. No exemplo, quinze dias a mais no prazo levam o caixa a zero já em fevereiro.",
 corpo="""
## O ano que fechava na planilha
Uma indústria de alimentos vende R$ 4,9 milhões por ano. Em janeiro, o administrador projetou os doze meses, e a planilha mostrou saldo positivo em todos. O caixa sairia de R$ 150 mil e terminaria dezembro em R$ 208 mil. A projeção foi aprovada em dez minutos, e ninguém perguntou o que aconteceria se ela estivesse errada.

Das muitas hipóteses de uma projeção, qual se testa primeiro? A pergunta importa a quem paga folha e fornecedor antes de receber do cliente, porque o tempo de reagir acaba antes do ano.

## O que entra em uma projeção de doze meses
Fluxo de caixa projetado é a lista do que deve entrar e sair da conta, mês a mês, na data do pagamento. Difere do resultado, que registra a venda quando ela acontece. E tem função diferente do controle de [13 semanas](/materiais/planilha-fluxo-de-caixa-13-semanas/), que usa boletos já emitidos para decidir a semana. O anual usa hipóteses e serve para decidir contratação, compra de máquina, empréstimo e férias.

Hipótese é o número que alguém supôs: quanto se vende, em quantos dias se recebe, quanto custa a mercadoria. Sensibilidade é o quanto o saldo muda quando uma delas muda e as outras ficam paradas.

Dois resultados resumem cada teste. O menor saldo do ano diz se a empresa atravessa o pior mês. O saldo final diz se ela terminou melhor do que começou. Uma hipótese pode ser grave no primeiro e leve no segundo, e por isso os dois são lidos juntos.

## As datas que a empresa não escolhe
Algumas saídas têm data na lei, e a projeção começa por elas. O salário mensal vence até o quinto dia útil do mês seguinte (Brasil, 1943, art. 459, § 1º). O 13º salário pesa no fim do ano, e quem só o percebe em novembro já perdeu os meses em que poderia ter guardado.

Em 2027 há uma novidade. A CBS passa a ser cobrada sobre as vendas de março, no lugar de PIS e Cofins. Ela é somada ao preço e devida mesmo que o cliente ainda não tenha pago, com desconto dos créditos das compras (Brasil, 2025, arts. 10 e 47). O saldo a pagar tem data própria de vencimento (art. 29). Em venda a prazo, o imposto pode sair antes de o dinheiro entrar, e a linha de tributos da projeção precisa ser dividida em duas: até fevereiro e de março em diante.

As duas regras se somam no mesmo mês ruim. Se a venda diminui, o tributo diminui um mês depois, mas o salário não acompanha.

## Doze meses, sete linhas e cinco testes
A projeção do exemplo tem sete linhas. Entram 40% das vendas à vista e 60% em 30 dias. Saem, no mês seguinte à venda, 56% de matéria-prima e 12% de tributos. As despesas fixas são de R$ 107 mil por mês, há uma parcela de R$ 14 mil, e o 13º custa R$ 30 mil em novembro e outros R$ 30 mil em dezembro. Para simplificar, os 12% valem para o ano inteiro.

Em cada teste, uma hipótese muda desde janeiro.

TAB|O que cada mudança faz com o caixa do ano (em R$ mil)|elaboração própria, com os dados do exemplo.
| Hipótese testada | Menor saldo | Mês do menor saldo | Saldo em dezembro |
| Projeção original | 102 | Fevereiro | 208 |
| Receber em 45 dias em vez de 30 | −2 | Abril | 64 |
| Vender 10% menos | 30 | Novembro | 46 |
| Matéria-prima 3 pontos mais cara | 57 | Julho | 77 |
| Perder 2% das vendas por falta de pagamento | 79 | Julho | 121 |
| Despesas fixas 5% maiores | 85 | Julho | 140 |

A Tabela 1 responde à pergunta. O prazo de recebimento é o único que, sozinho, deixa o saldo negativo, e faz isso logo: em fevereiro, a conta já está em zero. A venda menor demora até novembro para chegar ao fundo, mas termina com o pior dezembro. As despesas fixas, que costumam abrir toda reunião de orçamento, são as que menos alteram o saldo.

{grafico}

AD

O Gráfico 1 mostra a diferença de velocidade. O prazo derruba o caixa de uma vez, porque uma parte das vendas de um mês deixa de entrar e só chega no outro. Depois disso, o saldo volta a subir, mas R$ 144 mil do dezembro original não chegam a entrar no ano. A venda menor tira um pouco por mês e não para.

## Quando a ordem dos testes muda
O resultado depende das vendas a prazo. Em uma padaria que recebe quase tudo à vista, o prazo pouco importa, e o primeiro teste passa a ser o volume. Em uma construtora com três clientes, o primeiro teste é a falta de pagamento de um deles, sem percentual: o maior cliente atrasa 90 dias.

Duas hipóteses ruins também se somam. Vender 10% menos e receber em 45 dias leva o saldo a R$ 86 mil negativos em novembro, bem pior do que cada uma isolada. A combinação merece teste, porque em mercado fraco o cliente pode comprar menos e pedir mais prazo ao mesmo tempo.

O saldo inicial decide quanto erro cabe. Com R$ 260 mil em janeiro em vez de R$ 150 mil, a empresa suportaria até a combinação das duas. Esse número diz quanto guardar, e [onde guardar a reserva](/artigos/reserva-da-empresa-onde-guardar-cdb-ou-fundo/) trata do resto. A projeção, por sua vez, não prevê o ano: a taxa de juros, o preço da matéria-prima e o crédito da CBS nas compras ainda vão mudar até dezembro.

## Fazer orçamento melhora a previsão?
Sozinho, pouco. Uma pesquisa com 3.618 empresas australianas de menos de 200 empregados comparou a venda prevista com a realizada: o erro médio foi de 15%, e metade delas errou até 9,5%. As que tinham relatórios internos frequentes erravam menos, as que tinham relatórios e orçamento, menos ainda, e o orçamento isolado não fez diferença medida (Cassar; Gibson, 2008). O ganho foi maior em negócios de receita incerta.

Entre cerca de 400 empreendedores americanos no começo do negócio, 62% superestimaram as vendas do primeiro ano, e quem havia feito projeções foi quem mais superestimou (Knowledge at Wharton, [s. d.]). A planilha convence o próprio autor. Os dois resultados apontam para a mesma prática: comparar previsto e realizado todo mês, e testar para baixo antes de aprovar. O erro de 15% medido na Austrália é maior do que os 10% do nosso teste de venda.

## A rotina para o resto de 2027
Teste primeiro o prazo, depois a venda, depois a margem. No exemplo, foi essa a ordem em que o caixa ficou em perigo.

Monte as sete linhas com os doze meses anteriores e altere uma hipótese por vez. Anote o menor saldo e o mês. Para cada teste que passar de zero, escreva a resposta antes: cobrar mais cedo, com os passos de [cliente não pagou](/artigos/cliente-nao-pagou-como-cobrar-notificacao-extrajudicial/), alongar o [fornecedor](/artigos/divida-com-fornecedor-como-negociar-sem-perder-abastecimento/) ou contratar crédito com antecedência, comparando o [custo total](/artigos/financiamento-ou-capital-de-giro-custo-total/). Refaça no dia 10 de cada mês, com o realizado ao lado. A partir de abril, corrija a linha de tributos com o primeiro valor da CBS.
""",
 graficos=[{"titulo": "Saldo de caixa em doze meses, conforme a hipótese", "sub": "Em R$ mil, no fim de cada mês", "x": "Mês de 2027", "eixo_x": [0, 2, 4, 6, 8, 10, 12], "eixo_y": [-50, 0, 50, 100, 150], "rot": ("mês {}", "R$ {} mil"),
  "fonte": "elaboração própria, com os dados da Tabela 1.", "esq": 56,
  "linhas": [("Vender 10% menos", "l", [(0, 150), (1, 108.2), (2, 77.9), (3, 70.7), (4, 62.7), (5, 57.6), (6, 44.6), (7, 36.7), (8, 35.2), (9, 35.9), (10, 39.4), (11, 30.3), (12, 46.3)], [(2, 77.9, (6, -12, "start"))]),
   ("Receber em 45 dias", "r", [(0, 150), (1, 121.8), (2, -0.4), (3, 11), (4, -2.4), (5, 2.4), (6, -1.6), (7, 9), (8, 17.8), (9, 26), (10, 40.4), (11, 44), (12, 63.6)], [(12, 63.6, (-4, -12, "end"))])]}],
 refs=["BRASIL. **Decreto-lei nº 5.452, de 1º de maio de 1943**. Consolidação das Leis do Trabalho. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452.htm>. Acesso em: 31 dez. 2026.","BRASIL. **Lei Complementar nº 214, de 16 de janeiro de 2025**. Institui o IBS, a CBS e o Imposto Seletivo. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm>. Acesso em: 31 dez. 2026.","CASSAR, G.; GIBSON, B. Budgets, internal reports, and manager forecast accuracy. **Contemporary Accounting Research**, v. 25, n. 3, p. 707-738, 2008. Disponível em: <https://core.ac.uk/download/132270053.pdf>. Acesso em: 31 dez. 2026.","KNOWLEDGE AT WHARTON. **Biased expectations**: can accounting tools lead to, rather than prevent, executive mistakes? Filadélfia: University of Pennsylvania. Disponível em: <https://knowledge.wharton.upenn.edu/podcast/knowledge-at-wharton-podcast/biased-expectations-can-accounting-tools-lead-to-rather-than-prevent-executive-mistakes/>. Acesso em: 31 dez. 2026."], pitch="", msg="", chamada="",
 faq=[("Qual é a diferença entre fluxo de caixa anual e o de 13 semanas?", "O prazo e a origem dos números. O de 13 semanas usa boletos emitidos, contas já conhecidas e datas exatas, e serve para decidir quem pagar nesta semana. O anual usa hipóteses de venda, prazo e custo, e serve para decidir contratação, investimento e crédito com antecedência. Um não substitui o outro: a cada mês, as semanas mais próximas do anual ficam conhecidas e passam para o controle curto. Comece pelo de 13 semanas se a conta já está apertada. Comece pelo anual se a empresa está em dia e vai tomar uma decisão que compromete o segundo semestre."),
      ("Quantas linhas a projeção precisa ter?", "Poucas. No exemplo do artigo, sete bastam: vendas à vista, vendas a prazo, matéria-prima, tributos, despesas fixas, parcelas de dívida e 13º. Mais linhas dão sensação de precisão e atrapalham os testes, porque ninguém lembra de onde veio cada número. Abra uma linha nova só quando ela tiver data própria ou valor que mude a decisão, como a reforma de uma máquina ou a parcela de um tributo. Some férias e rescisões previstas às despesas fixas do mês certo. O detalhe por conta fica no controle do dia a dia, que alimenta a projeção."),
      ("Como a CBS entra no fluxo de caixa de 2027?", "Ela aparece a partir das vendas de março, somada ao preço e devida com o desconto dos créditos das compras. A venda gera a cobrança, mesmo que o cliente ainda não tenha pago (Brasil, 2025, art. 10). Em venda a prazo, o tributo pode vencer antes do boleto. Separe na projeção a linha de tributos em antiga e nova, retire PIS e Cofins das vendas a partir de março e lance a CBS como entrada, quando recebida do cliente, e como saída, quando paga. Empresa do Simples segue com a guia única, salvo se escolheu recolher a CBS por fora."),
      ("De quanto em quanto tempo refazer a projeção?", "Uma vez por mês, com data marcada, e sempre que uma hipótese importante mudar. Substitua o mês encerrado pelo realizado, compare com o previsto e escreva a causa das duas maiores diferenças. Acrescente um mês no fim, para manter doze à frente. A pesquisa australiana citada no artigo encontrou menos erro nas empresas com relatórios internos frequentes, e nenhuma diferença medida em quem só tinha orçamento (Cassar; Gibson, 2008). A comparação é a parte que ensina. Se a venda sai sempre 10% abaixo do previsto, use esse desvio como hipótese normal na próxima versão."),
      ("O que fazer se o teste mostrar saldo negativo?", "Escolha a resposta enquanto há tempo, na ordem do custo. Primeiro, o que é da empresa: cobrar mais cedo, pedir entrada, vender estoque parado, adiar uma compra. Depois, prazo com fornecedor, negociado antes do atraso. Por último, crédito, contratado com o balanço ainda bom e com prazo igual ao da necessidade. Calcule o valor pelo menor saldo, com uma folga, e não pela média do ano. Se o saldo fica negativo em todos os testes, o problema está na margem ou nas despesas, e um empréstimo só empurra a data. Nesse caso, reveja preço e custos antes de assinar.")],
 fontes=[], leia=["financiamento-ou-capital-de-giro-custo-total", "divida-com-fornecedor-como-negociar-sem-perder-abastecimento", "cliente-nao-pagou-como-cobrar-notificacao-extrajudicial"],
 casos=[("Nunca projetei um ano inteiro", "Montamos a projeção de sete linhas com os seus últimos doze meses, em uma planilha que a equipe consegue atualizar, e fazemos os cinco testes com você.", "Olá! Li o artigo sobre fluxo de caixa projetado. Quero montar a projeção de um ano."),
  ("A projeção mostra um mês negativo", "Calculamos quanto falta e por quanto tempo, e comparamos cobrar antes, alongar fornecedor, vender estoque ou tomar crédito, com o custo de cada saída.", "Olá! Li o artigo sobre fluxo de caixa projetado. A minha projeção mostra um mês negativo."),
  ("Os clientes estão pedindo mais prazo", "Antes de ceder, medimos o efeito no menor saldo do ano. Depois escrevemos a política de prazo, com entrada, limite por cliente e cobrança.", "Olá! Li o artigo sobre fluxo de caixa projetado. Os clientes estão pedindo mais prazo.")],
 venda=dict(h="Mais 15 dias de prazo tiram R$ 144 mil do caixa em um ano", abre="A projeção da indústria do exemplo estava certa e não avisou nada, porque só tinha uma versão. Cinco mudanças simples mostraram que o prazo de recebimento era o ponto fraco, e que dezembro cairia de R$ 208 mil para R$ 64 mil. Fazemos esse teste com os números da sua empresa e preparamos a resposta de cada um:",
  faz=["montamos a projeção de doze meses com as datas de folha, 13º, tributos e parcelas;", "testamos prazo, venda, margem, inadimplência e despesas, e indicamos o mês mais fraco;", "negociamos prazo com clientes, fornecedores e bancos antes de o saldo faltar."],
  manda="Envie primeiro o extrato ou o relatório de entradas e saídas dos últimos doze meses. Depois do contato, marcamos a primeira reunião e mostramos qual hipótese ameaça o caixa antes.", prazo=None,
  msg="Olá! Li o artigo sobre fluxo de caixa projetado para um ano. Quero testar o caixa da minha empresa."))
TEMA = "contabilidade-e-resultados"
OUTROS_TEMAS = ["caixa-credito-e-dividas"]
SUBTEMA = "caixa-e-controles"
AREA = "contabilidade-consultiva-e-financas"
ANCORA = "Fluxo de caixa projetado para um ano"
CONVITE = ("O caixa do ano fecha na planilha? Envie os últimos doze meses, e testamos o que acontece se o cliente atrasar.", None)
CAPA = ("credito", lambda c: f'{c._cal(190, 180, "12 meses", "2027")}{c._barras(560, 500, [230, 90, 130, 190, 270], {1})}')
