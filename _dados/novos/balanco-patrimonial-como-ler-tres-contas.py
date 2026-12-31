# -*- coding: utf-8 -*-
# contas: mapa_mil/B029/contas.py, bloco 3. Excesso 1.222 - 845 = 377; x 25,12% = 94,7; 120 / 1.222 = 9,8%
ARTIGO = dict(slug="balanco-patrimonial-como-ler-tres-contas", data="2027-02-01", chip=("credito", "Finanças"), crumb="Balanço patrimonial",
 title="Balanço patrimonial: três contas que o dono lê primeiro",
 h1="Balanço patrimonial: que três contas mostram risco antes do prejuízo?",
 desc="Clientes, estoque e dívida de curto prazo mostram o risco enquanto o lucro ainda parece bom. Veja a conta em dias e os dados de um atacado.",
 alt="Balanço em papel, três barras que crescem e um sinal de atenção",
 llms="como ler o balanço patrimonial em três contas: clientes a receber, estoques e dívidas de curto prazo; prazo médio em dias, recursos presos acima do normal, custo com juros, perda que zera o lucro, liquidez corrente que esconde a piora, estudo brasileiro sobre insolvência e estudo americano sobre estoques.",
 curta="olhe primeiro as vendas a receber, o estoque e as dívidas que vencem em até doze meses, comparadas com o balanço anterior. Se as duas primeiras crescem mais do que as vendas e a terceira cresce junto, a empresa financia com dívida mercadoria e prazo que podem não virar dinheiro. O sinal aparece mesmo com lucro, e perde força em negócio que recebe à vista e não tem estoque.",
 corpo="""
## Dois balanços com o mesmo patrimônio
Um atacado de embalagens fechou 2025 e 2026 com os mesmos R$ 700 mil de patrimônio e, em 2026, lucro de R$ 120 mil, todo distribuído. O dono recebeu os dois balanços, viu que o total pouco mudara e guardou os papéis na gaveta. Em janeiro, o banco recusou aumentar o limite.

O que o banco leu que o dono não leu? Em que contas o risco aparece antes de virar prejuízo? A resposta vale para comércio, indústria e serviço que vende a prazo, em especial quando a empresa cresce e o caixa aperta.

## O que existe de cada lado
O balanço é uma fotografia da empresa em uma data. De um lado estão os bens e direitos, chamados de ativo: dinheiro, vendas a receber, mercadoria, máquinas. Do outro, o que ela deve, o passivo, e a parte dos sócios, o patrimônio líquido. Os dois lados somam o mesmo valor, porque todo bem foi pago com dívida, com dinheiro dos sócios ou com lucro que ficou.

As contas são separadas pelo tempo. Circulante é o que vira dinheiro ou vence em até doze meses. Dessa separação sai o indicador mais usado, a liquidez corrente: ativo circulante dividido por passivo circulante. Acima de 1, a empresa teria com que pagar as contas do ano.

O indicador supõe que toda venda será recebida e que todo estoque será vendido. É nessa suposição que o risco se esconde, e por isso a leitura começa pelas três contas que a testam: clientes, estoque e dívida de curto prazo.

## De onde vem a ordem das contas
A lei manda dispor o ativo do que vira dinheiro mais depressa para o que demora mais (Brasil, 1976, art. 178) e separar o que vence no exercício seguinte (arts. 179 e 180). Também exige descontar as perdas prováveis: vendas a receber pelo valor que se espera receber, mercadoria pelo custo ou pelo valor de mercado, quando este for menor (art. 183).

O Código Civil estende o dever a qualquer empresário: o balanço deve mostrar a situação real, com clareza (Brasil, 2002, art. 1.188). Na empresa pequena, os descontos por perda são a parte que mais falta. O contador só consegue lançá-los se alguém informar quem não vai pagar e o que não vai vender.

Empréstimo a sócio é outro ponto de atenção. Na sociedade anônima ele fica fora do circulante (Brasil, 1976, art. 179, II), pois a devolução não segue o ritmo do negócio. Se estiver somado às contas que vencem no ano, a liquidez parece melhor do que é.

## As três contas em dias e em reais
Em reais, clientes e estoque crescem com a venda. Em dias, só crescem quando algo piora. Para clientes, divide-se o saldo pela venda do ano e multiplica-se por 360. Para o estoque, usa-se o custo do que foi vendido.

TAB|Balanço do atacado em 31 de dezembro (em R$ mil)|elaboração própria, com vendas de 3.600 e 3.900 e custo de 70% da venda.
| Conta | 2025 | 2026 | Leitura |
| Dinheiro | 150 | 40 | Queda de 110 |
| Clientes a receber | 360 | 585 | De 36 para 54 dias |
| Estoque | 420 | 637 | De 60 para 84 dias |
| Máquinas e veículos | 300 | 300 | Sem mudança |
| Fornecedores | 350 | 380 | Aumento de 30 |
| Bancos e tributos em atraso, até 12 meses | 180 | 482 | Aumento de 302 |
= Patrimônio líquido | 700 | 700 | Lucro de 120, todo distribuído |

A venda cresceu 8%. Com os prazos de 2025, clientes e estoque somariam R$ 845 mil. Somam R$ 1,222 milhão. Os R$ 377 mil a mais são dinheiro parado, e a Tabela 1 diz quem pagou por ele: bancos e tributos atrasados, o caixa e um pouco dos fornecedores.

Parado, esse valor custa. À taxa média de 25,12% ao ano do capital de giro de até um ano, em novembro de 2026 (Banco Central do Brasil, 2026), R$ 377 mil geram cerca de R$ 95 mil de juros por ano, quase quatro quintos do lucro.

A liquidez corrente foi de 1,75 para 1,46. Continua acima de 1, e foi o número que tranquilizou o dono. Sem o estoque, a mesma conta vai de 0,96 para 0,73: para pagar o que vence em doze meses, a empresa depende de vender mercadoria que está demorando 84 dias para sair.

{grafico}

AD

## Quanto precisa falhar para o lucro desaparecer
O Gráfico 1 altera a principal suposição do balanço, a de que tudo será recebido e vendido. Em 2025, a perda de 15,4% de clientes e estoque anularia um lucro de R$ 120 mil. Em 2026, bastam 9,8%. Se 10% dos clientes não pagarem e 15% do estoque não sair, a perda é de R$ 154 mil, e o ano que parecia lucrativo fecha com prejuízo de R$ 34 mil. Ele já estava no balanço de dezembro, sem lançamento.

A leitura muda em três casos. Quem comprou estoque antes de um aumento anunciado, ou para uma estação, terá mais dias de estoque por escolha. Quem alongou o prazo de um cliente grande e bom, com contrato, corre menos risco do que o número sugere. E no serviço que recebe à vista a primeira conta a olhar é a de tributos e férias a pagar.

O prazo em dias usa o saldo de uma data. Em negócio com estação forte, dezembro distorce, e a média dos doze meses corrige.

## O que as pesquisas encontraram
Um estudo com 66 companhias abertas brasileiras, metade delas insolvente entre 1995 e 2006, separou os dois grupos com 89,4% de acerto usando quatro medidas: lucros retidos, dívida financeira, capital de giro e saldo de tesouraria em relação às vendas (Brito; Assaf Neto; Corrar, 2009). As três últimas saem das contas deste artigo. A amostra é pequena e de empresas grandes, e o modelo não deve ser copiado para uma limitada.

No varejo americano, com 323 redes entre 1993 e 2009, o estoque que cresce além do esperado tem relação de U invertido com o lucro do ano seguinte: um pouco a mais acompanha melhora, e muito a mais, piora (Kesavan; Mani, 2013). O balanço levanta a pergunta. A resposta exige saber por que o estoque cresceu.

## O que pedir antes do próximo balanço
Clientes, estoque e dívida de curto prazo mostraram, em dezembro, um risco que a liquidez e o lucro escondiam.

Peça ao contador três listas, na data do balanço: vendas a receber por atraso, itens sem saída há mais de 120 dias e dívidas por vencimento, com tributos atrasados separados. Calcule os dias e compare com o ano anterior. Se clientes cresceram, comece pela [cobrança](/artigos/cliente-nao-pagou-como-cobrar-notificacao-extrajudicial/). Se a dívida de curto prazo cresceu, compare [financiamento e capital de giro](/artigos/financiamento-ou-capital-de-giro-custo-total/) antes de renovar. Se as três pioraram juntas, leia [os primeiros 100 dias da empresa em crise](/artigos/turnaround-primeiros-100-dias-empresa-em-crise/). E antes de dividir o lucro, veja [quanto pode sair](/artigos/lucros-acumulados-quanto-pode-sair/).
""",
 graficos=[{"titulo": "Lucro do ano conforme a parte de clientes e estoque que não vira dinheiro", "sub": "Em R$ mil, lucro de R$ 120 mil antes das perdas", "x": "Parte de clientes e estoque perdida, em %", "eixo_x": [0, 3, 6, 9, 12, 15], "eixo_y": [-90, -60, -30, 0, 30, 60, 90, 120], "rot": ("perda de {}%", "R$ {} mil"),
  "fonte": "elaboração própria, com os dados da Tabela 1.", "esq": 56,
  "linhas": [("Balanço de 2026", "r", [(0, 120), (15, -63.3)], [(12, -26.6, (-8, 20, "end"))]),
   ("Balanço de 2025", "l", [(0, 120), (15, 3)], [(12, 26.4, (4, -12, "start"))])]}],
 refs=["BANCO CENTRAL DO BRASIL. **Sistema Gerenciador de Séries Temporais**: séries 432, 20722 e 20723. Brasília, DF, 2026. Disponível em: <https://www3.bcb.gov.br/sgspub/>. Acesso em: 31 dez. 2026.","BRASIL. **Lei nº 6.404, de 15 de dezembro de 1976**. Dispõe sobre as sociedades por ações. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l6404consol.htm>. Acesso em: 31 dez. 2026.","BRASIL. **Lei nº 10.406, de 10 de janeiro de 2002**. Institui o Código Civil. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm>. Acesso em: 31 dez. 2026.","BRITO, G. A. S.; ASSAF NETO, A.; CORRAR, L. J. Sistema de classificação de risco de crédito: uma aplicação a companhias abertas no Brasil. **Revista Contabilidade & Finanças**, v. 20, n. 51, p. 28-43, 2009. Disponível em: <https://www.redalyc.org/pdf/2571/257119520009.pdf>. Acesso em: 31 dez. 2026.","KESAVAN, S.; MANI, V. The relationship between abnormal inventory growth and future earnings for U.S. public retailers. **Manufacturing & Service Operations Management**, 2013. Disponível em: <https://core.ac.uk/download/482072021.pdf>. Acesso em: 31 dez. 2026."], pitch="", msg="", chamada="",
 faq=[("O que é liquidez corrente e qual valor é bom?", "É o ativo circulante dividido pelo passivo circulante, isto é, o que deve virar dinheiro em doze meses sobre o que vence no mesmo prazo. Acima de 1, a empresa teria com que pagar as contas do ano, se vender todo o estoque e receber de todos os clientes. Não há um valor bom para todos: um supermercado opera com número baixo, porque vende à vista e paga a prazo. Compare com o ano anterior e calcule também sem o estoque. No exemplo do artigo, a liquidez de 1,46 parecia folgada, e sem o estoque era de 0,73."),
      ("Por que o balanço tem lucro se a empresa está sem dinheiro?", "Porque o lucro nasce quando a venda acontece, e o dinheiro chega depois. Enquanto isso, ele fica preso nas vendas a receber e na mercadoria comprada para a próxima venda. No atacado do exemplo, clientes e estoque cresceram R$ 442 mil em um ano, muito mais do que o lucro de R$ 120 mil, que ainda foi todo distribuído. A diferença veio de bancos, de tributos atrasados e do caixa. Para ver o caminho do dinheiro, peça a demonstração do fluxo de caixa pelo método indireto, que parte do lucro e mostra cada conta que o consumiu."),
      ("Minha empresa é do Simples. Preciso ter balanço?", "Precisa manter contabilidade, salvo o pequeno empresário que a lei dispensa, como o MEI (Brasil, 2002, art. 1.179). O balanço anual também serve para distribuir lucro acima do limite presumido, tomar crédito, participar de licitação, vender a empresa e apurar a parte de um sócio que sai. Para microentidades, a norma contábil pede um conjunto menor: balanço, resultado e a demonstração dos lucros acumulados. Se o balanço é feito só para cumprir obrigação, os descontos por atraso de clientes e por estoque parado costumam faltar. Forneça as listas ao contador antes do fechamento, para que o documento mostre a situação real."),
      ("Como saber se o estoque está alto demais?", "Calcule quantos dias ele dura: saldo do estoque dividido pelo custo das vendas do ano, vezes 360. Compare com o prazo que o fornecedor leva para entregar, mais uma folga. Se o fornecedor entrega em 20 dias e o estoque dura 84, há mercadoria demais ou mercadoria errada. A média esconde o problema, por isso separe os itens sem saída há mais de 120 dias. No varejo americano, um aumento moderado do estoque acompanhou lucro maior no ano seguinte, e um aumento grande, lucro menor (Kesavan; Mani, 2013). O número pede uma explicação antes de uma liquidação."),
      ("Tributo parcelado entra na dívida de curto prazo?", "Entra a parte das parcelas que vence nos próximos doze meses. O restante fica no passivo não circulante. Um parcelamento em dia transforma dívida vencida em dívida com prazo, melhora a leitura do balanço e permite obter a certidão positiva com efeito de negativa. Tributo atrasado sem parcelamento fica inteiro no curto prazo, com multa e juros, porque pode ser cobrado a qualquer momento. Alguns balanços deixam de registrar esses acréscimos. Peça ao contador o relatório de situação fiscal da mesma data e confira se o valor do balanço bate com o que a Receita e o Estado cobram.")],
 fontes=[], leia=["cliente-nao-pagou-como-cobrar-notificacao-extrajudicial", "financiamento-ou-capital-de-giro-custo-total", "turnaround-primeiros-100-dias-empresa-em-crise"],
 casos=[("O banco pediu o balanço e recusou crédito", "O banco lê prazo de clientes, estoque e dívida curta. Refazemos essa leitura, mostramos o que pesou e preparamos a explicação que acompanha o próximo pedido.", "Olá! Li o artigo sobre balanço patrimonial. O banco recusou crédito depois de ver o nosso balanço."),
  ("Clientes atrasam cada vez mais", "Separamos os títulos por atraso, cobramos por escrito e revisamos contrato, entrada e limite de crédito, para que o prazo em dias volte ao que era.", "Olá! Li o artigo sobre balanço patrimonial. O prazo de recebimento dos clientes aumentou muito."),
  ("Dívida de curto prazo cresceu com a venda", "Quando dívida curta paga estoque e prazo de cliente, a renovação fica mais cara a cada vez. Comparamos alongar, renegociar e reduzir o que está parado.", "Olá! Li o artigo sobre balanço patrimonial. A nossa dívida de curto prazo cresceu junto com as vendas.")],
 venda=dict(h="R$ 377 mil parados em estoque e prazo, com lucro no papel", abre="O atacado do exemplo tinha lucro, patrimônio estável e liquidez acima de 1. As três contas mostravam que uma perda de 9,8% bastava para zerar o ano. O balanço já estava pronto e correto; faltava alguém que o traduzisse em cobrança, compra e negociação. É essa parte que fazemos:",
  faz=["calculamos os dias de clientes e de estoque dos dois últimos balanços e o valor parado;", "cobramos os clientes em atraso e revisamos o contrato de venda a prazo;", "renegociamos bancos e tributos vencidos com um plano que caiba no caixa."],
  manda="Envie primeiro os dois últimos balanços, mesmo que estejam simples. Depois do contato, marcamos a primeira reunião e mostramos qual das três contas pede atenção antes.", prazo=None,
  msg="Olá! Li o artigo sobre balanço patrimonial. Quero uma leitura das três contas da minha empresa."))
TEMA = "contabilidade-e-resultados"
OUTROS_TEMAS = ["caixa-credito-e-dividas"]
SUBTEMA = "balanco-e-demonstracoes"
AREA = "contabilidade-consultiva-e-financas"
ANCORA = "Balanço: três contas que mostram risco"
CONVITE = ("Recebeu o balanço e não sabe por onde começar? Envie os dois últimos, e apontamos a conta que pede atenção.", None)
CAPA = ("credito", lambda c: f'{c.doc(160, 130, 270, 380, 8)}{c._barras(490, 500, [130, 220, 320], {2})}{c.coin(980, 330, 96, "!", fs=100)}')
