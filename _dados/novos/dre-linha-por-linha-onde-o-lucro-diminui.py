# -*- coding: utf-8 -*-
# contas: mapa_mil/B029/contas.py, bloco 2. 8% de 2.300 = 184; 184 - 46 = 138 = 69 + 46 + 46 - 23; 1 - 60/63 = 4,8%
ARTIGO = dict(slug="dre-linha-por-linha-onde-o-lucro-diminui", data="2027-02-01", chip=("credito", "Finanças"), crumb="DRE linha por linha",
 title="DRE linha por linha: descubra onde o lucro diminui",
 h1="Como ler a DRE linha por linha e achar onde o lucro diminui?",
 desc="A empresa vendeu R$ 300 mil a mais e lucrou R$ 114 mil a menos. Veja o cálculo que mostra quanto cada linha da DRE tirou do resultado.",
 alt="Relatório de resultado ao lado de barras que diminuem",
 llms="DRE linha por linha: receita bruta, deduções, receita líquida, custo, lucro bruto, despesas, resultado operacional, financeiras, imposto e lucro líquido; comparação de dois períodos em percentual da receita líquida; decomposição da queda do lucro; CBS e IBS fora da receita bruta em 2027; CPC 51 para companhias abertas.",
 curta="divida cada linha pela receita líquida, faça o mesmo com o período anterior e veja quais percentuais mudaram. A linha que mais aumentou, medida sobre a receita atual, é a que mais diminuiu o lucro. A comparação só vale entre períodos de mesma estação e com o mesmo critério de lançamento. No exemplo, o lucro foi reduzido por custo, vendas e juros, e o maior peso foi o do custo.",
 corpo="""
## Um semestre recorde com lucro menor
Uma confecção de uniformes comemorou o segundo semestre de 2026: R$ 2,3 milhões de receita líquida, 15% acima do mesmo período de 2025. Em janeiro, a demonstração do resultado chegou com lucro de R$ 46 mil. No ano anterior, tinham sido R$ 160 mil.

O dono suspeitou da folha do escritório, e o gerente, do preço do tecido. Em qual linha o lucro diminuiu, e quanto cada uma tirou? A pergunta serve para empresas que crescem e sentem o resultado encolher, em qualquer regime de imposto.

## O caminho da venda até o lucro
A demonstração do resultado do exercício, ou DRE, começa pelo que a empresa vendeu e vai subtraindo, em ordem, o que a venda consumiu. Cada subtotal responde a uma pergunta.

- Receita bruta é o total das vendas. Tirando devoluções, descontos e impostos incluídos no preço, chega-se à receita líquida, que é o valor com o qual a empresa trabalha.
- Lucro bruto é a receita líquida menos o custo do que foi vendido. Ele mostra se o preço cobre o produto.
- Resultado operacional é o lucro bruto menos as despesas de vender e de administrar. Mostra se o negócio se paga sem banco.
- Lucro líquido é o que resta depois de juros e do imposto sobre o lucro.

A ordem ajuda a localizar o problema. Se o lucro bruto está estável e o operacional diminuiu, a causa está nas despesas. Se o operacional está bem e o líquido não, está no banco ou no imposto.

## Por que as linhas seguem essa ordem
A sequência vem da Lei das S.A. (Brasil, 1976, art. 187), e as normas de contabilidade a levam às empresas menores. A mesma lei manda registrar receitas e despesas no período em que ocorrem, recebidas ou não (art. 187, § 1º). Uma venda de dezembro com pagamento em março está na DRE de dezembro.

Duas regras afetam a leitura em 2027. A primeira é a dos impostos sobre a venda. CBS e IBS, cobrados à parte do comprador, não fazem parte da receita bruta (Brasil, 1977, art. 12, § 4º), ao passo que PIS e Cofins estavam dentro do preço e apareciam como dedução. A receita bruta de 2027 pode parecer menor sem que a venda tenha diminuído. A comparação entre os dois anos deve partir da receita líquida.

A segunda alcança as companhias abertas. O pronunciamento CPC 51 criou subtotais obrigatórios, como o lucro operacional, a partir de 1º de janeiro de 2027 (Comissão de Valores Mobiliários, 2025). Até dezembro de 2026, não localizamos mudança equivalente na norma da pequena empresa. Nossa previsão é que bancos e grandes clientes passem a pedir a ela o resultado operacional calculado do mesmo jeito.

## Quanto cada linha tirou do lucro
A conta tem três passos. Primeiro, dividir cada linha pela receita líquida do período, para comparar tamanhos diferentes. Depois, subtrair os percentuais. Por fim, multiplicar a diferença pela receita atual, o que devolve o valor em reais.

TAB|Resultado do segundo semestre, em R$ mil e em % da receita líquida|elaboração própria, com os dados do exemplo.
| Linha | 2025 | % | 2026 | % | Efeito no lucro |
| Receita líquida | 2.000 | 100 | 2.300 | 100 | |
| Custo dos produtos | 1.200 | 60 | 1.449 | 63 | −69 |
| Despesas com vendas | 240 | 12 | 322 | 14 | −46 |
| Despesas administrativas | 300 | 15 | 322 | 14 | +23 |
| Juros e tarifas | 40 | 2 | 92 | 4 | −46 |
| Imposto sobre o lucro | 60 | 3 | 69 | 3 | 0 |
= Lucro líquido | 160 | 8 | 46 | 2 | −138 |

Se a empresa tivesse mantido os 8% de 2025, lucraria R$ 184 mil. Lucrou R$ 46 mil, e a Tabela 1 distribui os R$ 138 mil que faltam. O custo responde por metade. Vendas e juros dividem quase todo o resto. O escritório, primeiro suspeito, melhorou o resultado em R$ 23 mil.

O percentual do custo merece uma tradução. Passar de 60% para 63% da receita, com o mesmo custo por peça, equivale a ter vendido com desconto médio de 4,8%. No exemplo, foi o que ocorreu: contratos grandes fechados com preço menor. O crescimento e a queda do lucro tiveram a mesma causa.

{grafico}

AD

## Um reajuste resolve?
O Gráfico 1 testa a saída mais lembrada, aumentar o preço. Sem perder pedido, um reajuste de 6% leva o lucro do semestre de R$ 46 mil para R$ 161 mil. Se cada 1% de aumento fizer a empresa perder 1% das peças, o mesmo reajuste rende R$ 126 mil. O ganho desaparece quando a perda passa de cerca de 3,3% das peças para cada 1% de aumento, e acima disso o reajuste piora o resultado.

A leitura por percentual tem três limites. Comparar o segundo semestre com o primeiro mistura estação com desempenho. Mudar o critério entre períodos, como lançar frete ora no custo, ora em vendas, cria uma piora que não existe. E a despesa que não varia com a venda, como o aluguel, perde peso quando a receita cresce: a melhora do escritório no exemplo veio daí.

O que a DRE não mostra é o prazo. Uma empresa pode melhorar todas as linhas e ficar sem dinheiro, porque a venda entra no resultado antes de ser recebida. Para isso serve a [demonstração do fluxo de caixa](/artigos/demonstracao-fluxo-de-caixa-metodo-direto-ou-indireto/).

## O lucro bruto prevê mais do que parece
Um estudo com empresas americanas de capital aberto comparou medidas de resultado e concluiu que o lucro bruto dividido pelos ativos ajuda a prever o retorno das ações quase tanto quanto o indicador mais usado, o valor patrimonial sobre o preço de mercado (Novy-Marx, 2013). O autor atribui o efeito à posição da linha: quanto mais perto da venda, menos ela recebe decisões passageiras, como uma campanha grande. Lemos o resumo. O trabalho mede ações de companhias grandes, e seu resultado não se transfere direto para uma confecção. A lição prática é a de começar a leitura pelo lucro bruto, antes de procurar culpados nas despesas.

## O que fazer com a DRE deste mês
O lucro diminuiu no custo, em R$ 69 mil, nas vendas, em R$ 46 mil, e nos juros, em R$ 46 mil. O escritório ajudou.

Peça ao contador a DRE de dois períodos iguais, em colunas, com o percentual sobre a receita líquida. Circule as linhas que pioraram mais de um ponto. Se for o custo, veja descontos e [formação de preço](/artigos/como-precificar-com-cbs-e-ibs/). Se forem os juros, separe [tarifas](/artigos/tarifas-bancarias-da-empresa-o-que-pode-ser-cobrado/) de empréstimos e confira o [balanço](/artigos/balanco-patrimonial-como-ler-tres-contas/). Se forem despesas fixas, use a ordem de [cortar custos fixos](/artigos/cortar-custos-fixos-aluguel-energia-folha-por-onde-comecar/). Repita todo mês, até o dia 20, com o mesmo critério.
""",
 graficos=[{"titulo": "Lucro do semestre conforme o reajuste de preço", "sub": "Em R$ mil, com e sem perda de pedidos", "x": "Reajuste médio de preço, em %", "eixo_x": [0, 2, 4, 6, 8], "eixo_y": [0, 50, 100, 150, 200], "rot": ("reajuste de {}%", "R$ {} mil"),
  "fonte": "elaboração própria, com os dados da Tabela 1.", "esq": 56,
  "linhas": [("Sem perder pedidos", "r", [(0, 46), (2, 84.2), (4, 122.4), (6, 160.54), (8, 198.7)], [(6, 160.54, (-8, -10, "end"))]),
   ("Perdendo 1% das peças a cada 1% de reajuste", "l", [(0, 46), (2, 74.2), (4, 100.9), (6, 126.1), (8, 149.7)], [(6, 126.1, (6, 24, "start"))])]}],
 refs=["BANCO CENTRAL DO BRASIL. **Sistema Gerenciador de Séries Temporais**: séries 432, 20722 e 20723. Brasília, DF, 2026. Disponível em: <https://www3.bcb.gov.br/sgspub/>. Acesso em: 31 dez. 2026.","BRASIL. **Decreto-lei nº 1.598, de 26 de dezembro de 1977**. Altera a legislação do imposto sobre a renda. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/decreto-lei/del1598.htm>. Acesso em: 31 dez. 2026.","BRASIL. **Lei nº 6.404, de 15 de dezembro de 1976**. Dispõe sobre as sociedades por ações. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l6404consol.htm>. Acesso em: 31 dez. 2026.","COMISSÃO DE VALORES MOBILIÁRIOS. **Resolução CVM nº 237, de 23 de dezembro de 2025**. Aprova o Pronunciamento Técnico CPC 51. Rio de Janeiro, 2025. Disponível em: <https://conteudo.cvm.gov.br/export/sites/cvm/legislacao/resolucoes/anexos/200/resol237.pdf>. Acesso em: 31 dez. 2026.","NOVY-MARX, R. The other side of value: the gross profitability premium. **Journal of Financial Economics**, v. 108, n. 1, p. 1-28, 2013. Resumo disponível em: <https://nber.org/papers/w15940>. Acesso em: 31 dez. 2026."], pitch="", msg="", chamada="",
 faq=[("Qual é a diferença entre a DRE e o balanço?", "A DRE conta o que aconteceu em um período: quanto se vendeu, quanto se gastou e o que sobrou. O balanço mostra o que a empresa tem e deve em uma data. As duas peças se ligam pelo lucro, que nasce na DRE e aumenta o patrimônio no balanço, até ser distribuído. Uma empresa pode ter DRE boa e balanço fraco, se lucra e deve muito, ou o contrário. Para decidir preço, custo e despesa, use a DRE. Para avaliar dívida, atraso de clientes e estoque parado, use o balanço. Peça as duas na mesma data, porque uma explica a outra."),
      ("De quanto em quanto tempo devo olhar a DRE?", "Todo mês, com fechamento até o dia 20 do mês seguinte, e uma leitura mais completa a cada trimestre. A mensal serve para agir enquanto a causa ainda está em curso, como um desconto fora da regra ou uma comissão mal calculada. A trimestral reduz o ruído de um mês atípico. Compare sempre com o mesmo mês do ano anterior quando o negócio tem estação. Se a contabilidade só entrega a DRE uma vez por ano, combine um relatório gerencial mais simples, com as sete linhas do artigo. Ele não substitui a escrituração, mas mostra a direção a tempo de corrigir."),
      ("O pró-labore entra em qual linha?", "Nas despesas administrativas, ou no custo, se o sócio trabalha na produção. É remuneração pelo trabalho e reduz o resultado, ao contrário da distribuição de lucros, que ocorre depois da última linha e não aparece na DRE. O erro comum é não lançar pró-labore, ou lançar um valor simbólico. O lucro parece maior, e parte dele é salário do dono. Antes de comparar a sua empresa com outra, ou de avaliar a venda do negócio, ajuste essa linha para o que custaria contratar alguém para a função. O percentual administrativo costuma mudar bastante com a correção."),
      ("Um percentual de lucro líquido de 8% é bom?", "Depende do setor, do capital aplicado e do giro. Um mercado pode viver com 2% porque vende o estoque muitas vezes por ano. Uma consultoria com 8% talvez esteja cobrando pouco. Por isso a comparação mais útil é com a própria empresa, no mesmo período do ano anterior, como na Tabela 1. A segunda é com o que o dinheiro renderia fora do negócio. Se a empresa tem R$ 2 milhões aplicados em estoque, máquinas e prazo de clientes e lucra R$ 100 mil no ano, ela rende 5%, bem menos do que os 13,75% da taxa básica de juros em dezembro de 2026 (Banco Central do Brasil, 2026)."),
      ("Por que a receita bruta de 2027 pode cair sem a venda cair?", "Porque os tributos mudaram de lugar. Até fevereiro, PIS e Cofins estão dentro do preço, entram na receita bruta e são subtraídos em seguida. Com a CBS cobrada a partir de março, o tributo passa a ser destacado, somado ao preço na nota e recebido do comprador em nome do governo. A lei do imposto de renda exclui da receita bruta os tributos não cumulativos cobrados à parte (Brasil, 1977, art. 12, § 4º). Compare 2026 e 2027 pela receita líquida e pelo lucro bruto. Avise também o banco e quem recebe comissão sobre a receita bruta, porque metas e limites podem precisar de ajuste.")],
 fontes=[], leia=["como-precificar-com-cbs-e-ibs", "preco-ou-volume-1-por-cento-lucro-operacional", "cortar-custos-fixos-aluguel-energia-folha-por-onde-comecar"],
 casos=[("Vendemos mais e lucramos menos", "Comparamos dois períodos iguais, calculamos quanto cada linha tirou do lucro e mostramos por onde começar. Em geral, uma ou duas linhas explicam a maior parte da queda.", "Olá! Li o artigo sobre DRE linha por linha. Vendemos mais e o lucro diminuiu."),
  ("Só recebo a DRE uma vez por ano", "Montamos com o seu contador um relatório mensal curto, com as mesmas linhas da contabilidade e fechamento até o dia 20, para corrigir desvios no mês seguinte.", "Olá! Li o artigo sobre DRE linha por linha. Quero receber um resultado mensal."),
  ("Os juros consomem o resultado", "Quando o operacional é bom e o líquido é fraco, a causa está no banco. Revisamos contratos e tarifas e negociamos prazo e taxa com base no resultado.", "Olá! Li o artigo sobre DRE linha por linha. Os juros estão consumindo o nosso lucro.")],
 venda=dict(h="R$ 138 mil saíram do lucro por três linhas da DRE", abre="Na confecção do exemplo, o dono ia cortar o escritório, a única área que tinha melhorado. Metade da perda vinha de contratos grandes com desconto. O contador entrega a demonstração correta. A leitura que leva à decisão pede preço, contrato e banco na mesma mesa, e é nela que trabalhamos:",
  faz=["comparamos dois períodos e calculamos quanto cada linha tirou do lucro;", "revisamos os contratos e os descontos que aumentaram o custo em relação à receita;", "negociamos com o banco as tarifas e os juros que aparecem abaixo do resultado operacional."],
  manda="Envie primeiro a DRE de dois períodos iguais, como dois semestres ou dois anos. Depois do contato, marcamos a primeira reunião e apontamos as linhas que mais pesaram.", prazo=None,
  msg="Olá! Li o artigo sobre DRE linha por linha. Quero saber onde o lucro da empresa está diminuindo."))
TEMA = "contabilidade-e-resultados"
OUTROS_TEMAS = ["preco-e-margem"]
SUBTEMA = "balanco-e-demonstracoes"
AREA = "contabilidade-consultiva-e-financas"
ANCORA = "DRE linha por linha"
CONVITE = ("Vendeu mais e lucrou menos? Envie a DRE de dois períodos iguais, e mostramos qual linha pesou.", None)
CAPA = ("preco", lambda c: f'{c.doc(210, 130, 290, 390, 9)}{c._barras(600, 500, [300, 230, 150, 60], {3})}')
