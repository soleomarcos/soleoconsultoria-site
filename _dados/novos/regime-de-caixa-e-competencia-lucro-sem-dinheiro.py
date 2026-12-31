# -*- coding: utf-8 -*-
# contas: 300 - 165 - 90 = 45; 45 + 5 - 70 - 25 + 30 = -15; -15 - 18 - 20 = -53; crescimento 10% ao mês: lucro acumulado 50 a 1.059, caixa 36 a 214 (contas.py)
ARTIGO = dict(slug="regime-de-caixa-e-competencia-lucro-sem-dinheiro", data="2027-01-04", chip=("credito", "Finanças"), crumb="Caixa ou competência",
 title="Caixa ou competência: por que o lucro não está no banco",
 h1="Regime de caixa ou competência: por que a empresa deu lucro e o dinheiro não está no banco",
 desc="Lucro de R$ 45 mil e R$ 53 mil a menos na conta, no mesmo mês. Veja a conciliação linha por linha e qual regime usar no imposto e na gestão.",
 alt="Documento com lucro, seta e pilha baixa de moedas",
 llms="diferença entre regime de caixa e de competência, conciliação do lucro com o saldo do banco (clientes, estoque, fornecedores, empréstimo, investimento), fim do regime de caixa no Simples em 2027, escolha entre caixa e competência no Lucro Presumido e efeito da CBS a partir de março de 2027, cobrada na venda.",
 curta="a competência registra a venda e a despesa quando acontecem; o caixa, quando o dinheiro entra ou sai. O lucro some do banco porque está com clientes que ainda não pagaram, no estoque, na parcela do empréstimo ou em máquinas. A contabilidade usa competência. No imposto, só o Lucro Presumido ainda pode usar o caixa, para imposto de renda e contribuição social; no Simples, essa opção acabou em 31 de dezembro de 2026.",
 corpo="""
## Lucro de R$ 45 mil, saldo R$ 53 mil menor
O contador envia o resultado de novembro: lucro de R$ 45 mil. O dono abre o aplicativo do banco e vê R$ 53 mil a menos do que no começo do mês. Alguém errou?

Ninguém errou. Os dois documentos respondem a perguntas diferentes, e a distância entre eles, de R$ 98 mil, tem endereço. Uma parte está com clientes que compraram a prazo. Outra virou mercadoria na prateleira. O resto pagou o banco e um veículo.

A dúvida é comum em distribuidoras, indústrias e prestadores que vendem a prazo. Ela fica perigosa quando os sócios retiram o lucro que leram no relatório, sem conferir se ele já chegou.

## Dois relógios para a mesma venda
No regime de competência, a venda entra no resultado no dia em que o produto é entregue ou o serviço é prestado, mesmo que o cliente pague em 60 dias. A despesa segue a mesma lógica: a energia de novembro é de novembro, ainda que vença em dezembro.

No regime de caixa, só conta o que passou pelo banco. Ele é o extrato organizado.

Contas a receber são vendas feitas e ainda não pagas. Capital de giro é o dinheiro preso entre pagar o fornecedor e receber do cliente. Depreciação é a parcela do custo de uma máquina lançada em cada mês de uso: reduz o lucro e não tira nada do banco naquele mês.

## Qual regime a lei usa em cada lugar
A contabilidade segue a competência. É a regra da lei das sociedades anônimas (Brasil, 1976, art. 177) e das normas aplicadas às demais empresas.

No imposto, a escolha ficou menor. Até 2026, a empresa do Simples podia calcular a guia sobre o que recebia. Desde 1º de janeiro de 2027, a conta é feita sobre a receita do mês em que a venda acontece (Brasil, 2025, arts. 517 e 544, III). Quem usava o caixa soma à receita de dezembro tudo o que vendeu e não recebeu até o dia 31, inclusive parcelas a vencer, na guia de 20 de janeiro. O recebimento posterior não é tributado de novo (Comitê Gestor do Simples Nacional, 2026, art. 144-C).

A empresa do Lucro Presumido ainda pode usar caixa ou competência para imposto de renda e contribuição social, desde que mantenha o mesmo critério e controle nota por nota (Receita Federal, 2020). No Lucro Real, vale a competência, com exceções específicas.

A CBS e o IBS, que substituem tributos sobre a venda, funcionam de outro modo no regime regular. O imposto nasce no fornecimento, mesmo que o cliente ainda não tenha pagado (Brasil, 2025, art. 10). A cobrança da CBS começa em 1º de março de 2027. Uma venda de R$ 300 mil a prazo, com 10,5% de imposto, gera R$ 31.500 de débito antes da primeira parcela, abatidos os créditos das compras.

## Onde foram parar os R$ 98 mil
A Tabela 1 parte do lucro e chega ao banco. A receita do mês foi de R$ 300 mil, a mercadoria vendida custou R$ 165 mil, e as despesas somaram R$ 90 mil, dos quais R$ 5 mil de depreciação.

TAB|Do lucro ao saldo do banco em um mês (em R$)|elaboração própria, com os dados do exemplo.
| Linha | Valor | Por que entra |
| Lucro do mês | 45.000 | Resultado pela competência |
| Depreciação | +5.000 | Reduziu o lucro sem sair do banco |
| Aumento de contas a receber | −70.000 | Clientes que compraram a prazo |
| Aumento do estoque | −25.000 | Mercadoria comprada e não vendida |
| Aumento de fornecedores | +30.000 | Compras que ainda não foram pagas |
| Caixa da operação | −15.000 | O que a atividade gerou |
| Principal do empréstimo | −18.000 | Reduz a dívida, sem ser despesa |
| Veículo à vista | −20.000 | Vira bem da empresa |
| Variação no banco | −53.000 | Confere com o extrato |

A linha do meio merece mais atenção do que as pontas. Mesmo sem empréstimo e sem veículo, a operação consumiu R$ 15 mil. Se todos pagassem à vista, teria gerado R$ 55 mil.

## Crescer 10% ao mês e ficar sem dinheiro
Um mês ruim pode ser coincidência. O Gráfico 1 acompanha uma empresa saudável por um ano. Ela vendia R$ 300 mil por mês, passa a crescer 10% ao mês e lucra 15% do que vende. Recebe em 60 dias, paga o fornecedor em 30 e as demais despesas no próprio mês.

{grafico}

AD

Ao fim de 12 meses, acumulou R$ 1,059 milhão de lucro e só R$ 214 mil de caixa. A diferença financiou os clientes. Se recebesse em 30 dias, teria R$ 770 mil, sem uma venda a mais. Se parar de crescer, o dinheiro preso volta aos poucos. É por isso que empresa em queda às vezes tem caixa folgado, e empresa em alta bate à porta do banco.

## Nem sempre o extrato é o melhor juiz
Seria um erro concluir que o caixa diz a verdade e o lucro engana. Kapons, do INSEAD, e Veenman, da Universidade de Amsterdã (2026), analisaram empresas americanas de 1989 a 2024. O caixa trimestral oscila com a estação do ano, e os ajustes da competência corrigem parte dessa oscilação. Nos dados anuais, o efeito quase não aparece. Uma loja que recebe em janeiro as vendas do Natal parece ótima em janeiro e péssima em novembro, se alguém olhar só o banco.

A reserva, porém, se mede em dias de caixa. Farrell e Wheat (2016) examinaram 597 mil pequenas empresas clientes de um banco americano, em 2015. Metade tinha caixa para até 27 dias de saídas, caso a entrada parasse. Entre restaurantes, eram 16 dias; no comércio, 19. O número é de outro país e de um único banco. Não localizamos medida brasileira equivalente, e cada empresa pode calcular a sua: saldo dividido pela saída média diária.

## Uma página por mês, com as duas respostas
Peça ao contador a demonstração do fluxo de caixa pelo método indireto, que é a Tabela 1 com os números da empresa. "Já recebo o balancete" é resposta comum. Ele contém os dados, mas não mostra o caminho entre as duas pontas.

Antes de retirar lucro, confira o caixa da operação. Antes de aceitar um pedido grande a prazo, calcule quanto ele prende. Se faltar dinheiro por alguns meses, compare as linhas em [financiamento ou capital de giro](/artigos/financiamento-ou-capital-de-giro-custo-total/). Se o cliente não pagar, veja o que acontece com [o imposto da venda](/artigos/cliente-nao-pagou-imposto-da-venda-recuperar/). A nossa [planilha de fluxo de caixa de 13 semanas](/materiais/) ajuda a enxergar o próximo trimestre.
""",
 graficos=[{
  "titulo": "O lucro cresce na frente do dinheiro", "sub": "Valores acumulados, em R$ mil",
  "x": "Meses", "eixo_x": [1, 3, 6, 9, 12], "eixo_y": [0, 200, 400, 600, 800, 1000, 1200],
  "rot": ("mês {}", "R$ {} mil"), "fonte": "elaboração própria, com venda de R$ 300 mil antes do primeiro mês, alta de 10% ao mês e margem de 15%.", "esq": 56,
  "linhas": [
   ("Lucro acumulado", "r", [(1, 50), (2, 104), (3, 164), (4, 230), (5, 302), (6, 382), (7, 470), (8, 566), (9, 672), (10, 789), (11, 917), (12, 1059)], [(6, 382, (-6, -10, "end")), (12, 1059, (-10, -2, "end"))]),
   ("Caixa acumulado", "l", [(1, 36), (2, 46), (3, 56), (4, 68), (5, 81), (6, 95), (7, 110), (8, 127), (9, 146), (10, 166), (11, 189), (12, 214)], [(6, 95, (0, 22, "middle")), (12, 214, (-4, -12, "end"))]),
  ]}],
 refs=["BRASIL. **Lei Complementar nº 214, de 16 de janeiro de 2025**. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm>. Acesso em: 31 dez. 2026.",
  "BRASIL. **Lei nº 6.404, de 15 de dezembro de 1976**. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l6404consol.htm>. Acesso em: 31 dez. 2026.",
  "COMITÊ GESTOR DO SIMPLES NACIONAL. **Resolução CGSN nº 196, de 16 de novembro de 2026**. Altera a Resolução CGSN nº 140, de 2018. Diário Oficial da União, Brasília, DF, 2026. Disponível em: <https://rotadajurisprudencia.com.br/wp-content/uploads/2026/11/RESOLUCAO-CGSN-No-196-DE-16-de-NOVEMBRO-DE-2026-RESOLUCAO-CGSN-No-196-DE-16-de-NOVEMBRO-DE-2026-DOU-Imprensa-Nacional.pdf>. Acesso em: 31 dez. 2026.",
  "FARRELL, D.; WHEAT, C. **Cash is king**: flows, balances, and buffer days. Nova York: JPMorgan Chase Institute, 2016. Disponível em: <https://www.jpmorganchase.com/institute/all-topics/business-growth-and-entrepreneurship/report-cash-flows-balances-and-buffer-days>. Acesso em: 31 dez. 2026.",
  "KAPONS, M.; VEENMAN, D. **What earnings reveal that cash flow hides**. Fontainebleau: INSEAD Knowledge, 14 jul. 2026. Disponível em: <https://knowledge.insead.edu/economics-finance/what-earnings-reveal-cash-flow-hides>. Acesso em: 31 dez. 2026.",
  "RECEITA FEDERAL. **Perguntas e respostas da pessoa jurídica**: capítulo XIII, IRPJ, lucro presumido. Brasília, DF, 2020. Pergunta 038. Disponível em: <https://www.gov.br/receitafederal/pt-br/assuntos/orientacao-tributaria/declaracoes-e-demonstrativos/ecf/perguntas-e-respostas-pessoa-juridica-2020-arquivos/capitulo-xiii-irpj-lucro-presumido-2020.pdf>. Acesso em: 31 dez. 2026."],
 pitch="", msg="", chamada="",
 faq=[("Qual regime é melhor para pagar menos imposto?", "A escolha só existe no Lucro Presumido, para imposto de renda e contribuição social. O total ao longo do tempo tende a ser o mesmo, e o que muda é a data. Quem vende a prazo e usa o caixa paga conforme recebe e evita adiantar imposto com dinheiro próprio. Quem recebe antes de entregar, como escola com matrícula antecipada, pode sair perdendo. Projete dois ou três trimestres com os prazos reais e compare. No Simples, desde janeiro de 2027, a venda entra na guia do mês em que é feita, e a saída é ajustar entrada e prazo com o cliente. A contabilidade continua por competência em todos os regimes."),
      ("Posso distribuir o lucro que ainda não recebi?", "Contabilmente, o lucro apurado existe, mesmo que esteja em contas a receber. Financeiramente, distribuí-lo antes de receber significa usar o dinheiro do fornecedor ou do banco. Verifique três coisas antes: o caixa da operação dos últimos meses, os clientes atrasados e as contas dos próximos 30 dias. Se quiser registrar a decisão sem pagar de imediato, combine datas em ata. Lembre que valores acima de R$ 50 mil por mês para a mesma pessoa têm retenção de 10%, tratada em [dividendos acima de R$ 50 mil](/artigos/tributacao-de-dividendos-acima-de-50-mil/)."),
      ("Parcela de empréstimo é despesa?", "Só os juros são despesa. A parte que devolve o valor emprestado reduz a dívida e não passa pelo resultado. Em uma parcela de R$ 22 mil, com R$ 4 mil de juros, o lucro cai R$ 4 mil, e o banco, R$ 22 mil. É uma das causas mais comuns da diferença entre os dois relatórios. Peça ao banco o demonstrativo que separa juros e principal em cada mês. Sem ele, muitas empresas lançam tudo como despesa, mostram lucro menor do que o real e perdem a informação sobre quanto ainda devem."),
      ("Pequena empresa precisa de contabilidade por competência?", "A empresa do Simples pode manter livro-caixa para efeitos fiscais, mas ele não apura lucro nem mostra quanto há a receber e a pagar. Sem balanço, a retirada isenta dos sócios fica presa a um percentual presumido, e o banco costuma pedir demonstrações para conceder crédito. O microempreendedor individual tem regras mais simples. Para as demais, a escrituração completa costuma se justificar no dia em que os sócios precisam provar de onde veio um valor. Compare o custo mensal com o que está em jogo nas retiradas."),
      ("Como saber quantos dias de caixa a empresa tem?", "Some as saídas dos últimos três meses, incluindo parcelas e retiradas, e divida por 90. Depois, divida o saldo livre de hoje pelo resultado. Se a empresa gasta R$ 270 mil por mês, a saída diária é de R$ 9 mil, e um saldo de R$ 180 mil cobre 20 dias. Não conte limite de cheque especial nem recebíveis que ainda dependem do cliente. O número ideal varia com a concentração de clientes e a estação. Comece por acompanhar a tendência: três quedas seguidas pedem ação antes de o saldo assustar.")],
 fontes=[],
 leia=["financiamento-ou-capital-de-giro-custo-total", "cliente-nao-pagou-imposto-da-venda-recuperar", "distribuir-ou-reinvestir-o-lucro"],
 casos=[
  ("O balancete mostra lucro e falta dinheiro", "Fazemos a ponte entre o lucro e o extrato, linha por linha, e dizemos se o dinheiro está com clientes, no estoque ou na dívida.", "Olá! Li o artigo sobre caixa e competência. Minha empresa tem lucro no balancete e falta dinheiro na conta."),
  ("Estou crescendo e o caixa aperta", "Cada venda a prazo prende dinheiro antes de devolver. Projetamos quanto o crescimento exige e negociamos prazos de clientes e fornecedores antes do empréstimo.", "Olá! Li o artigo sobre caixa e competência. Estou crescendo, o caixa aperta e quero projetar os próximos meses."),
  ("Vendo a prazo e a CBS começa em março", "No regime regular, o imposto nasce na venda, antes do recebimento. Calculamos o efeito no caixa de março em diante e ajustamos prazo, entrada e contrato.", "Olá! Li o artigo sobre caixa e competência. Vendo a prazo e quero saber o efeito da CBS no meu caixa a partir de março."),
 ],
 venda=dict(
  h="Onde estão os R$ 98 mil entre o lucro e o seu saldo",
  abre="No exemplo, R$ 45 mil de lucro conviveram com R$ 53 mil a menos no banco. Quem retira lucro olhando só o relatório descobre a diferença no vencimento da folha. O contador entrega o resultado do mês. Nós fazemos a ponte até o extrato e cuidamos do que prende o dinheiro:",
  faz=["montamos a conciliação entre lucro e caixa dos últimos seis meses, com a causa de cada diferença;", "projetamos o caixa de 13 semanas e o efeito da CBS sobre as vendas a prazo;", "revisamos prazos e cláusulas de pagamento com clientes, fornecedores e banco."],
  manda="Envie primeiro o balancete e o extrato do último mês. Na primeira reunião, dizemos para onde foi a maior parte do lucro.",
  prazo="A cobrança da CBS começa em 1º de março de 2027.",
  msg="Olá! Li o artigo sobre caixa e competência. Quero entender para onde foi o lucro da minha empresa."))
TEMA = "caixa-credito-e-dividas"
AREA = "contabilidade-consultiva-e-financas"
ANCORA = "Caixa ou competência: onde está o lucro"
CONVITE = ("O lucro do seu balancete não aparece no banco? Traga os dois documentos, e mostramos onde ele está.", None)
CAPA = ("credito", lambda c: f'{c.doc(200, 140, 290, 380, 8)}{c.arrow(540, 330, 690, 330)}{c._pilha(860, 450, 2, c.GOLD)}')
