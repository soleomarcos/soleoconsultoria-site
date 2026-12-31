# -*- coding: utf-8 -*-
ARTIGO = dict(slug="split-payment-conciliacao-lancamento-contabil", data="2027-01-11", chip=("consult", "Escritórios contábeis"), crumb="Split payment na conciliação",
 title="Split payment na conciliação: o que muda no lançamento",
 h1="Split payment na conciliação bancária: como lançar a venda que chega ao banco já sem o imposto",
 desc="O título é de R$ 11.050, e o banco credita R$ 10.000. Veja o lançamento da diferença, os três depósitos possíveis e a conta do caixa por prazo.",
 alt="Seta que divide uma moeda em duas partes ao lado de um documento",
 llms="contabilização do split payment: na venda, contas a receber pelo total e passivo de CBS/IBS; na liquidação, baixa do passivo contra contas a receber (Orientação Técnica CFC 1/2026, itens 22 a 22.3); LC 214, arts. 31 a 35; três depósitos possíveis (R$ 10.000, R$ 10.400 e devolução em 3 dias úteis); efeito no caixa por prazo de venda; estudo Deloitte/Comissão Europeia (2017).",
 curta="a venda é lançada pelo valor total, com o imposto no passivo. Quando o banco separa a CBS e o IBS e credita só o restante, a parte separada baixa o passivo e fecha o título do cliente, sem passar pela conta corrente. A conciliação deixa de comparar dois valores iguais e passa a comparar três: o título, o depósito e o imposto recolhido.",
 corpo="""
## O extrato que não bate com o título
A cobrança venceu, o cliente pagou, e o banco creditou R$ 10.000. O título era de R$ 11.050. No sistema de hoje, isso é pagamento a menor: o título fica aberto, a cobrança liga para quem já pagou, e alguém lança R$ 1.050 em "descontos concedidos" para fechar o mês. O resultado do cliente cai por um desconto que ninguém deu.

Como lançar a venda quando o banco entrega o valor já sem o imposto, e como projetar o caixa a partir daí? A pergunta interessa ao escritório que concilia contas de empresas que vendem a outras empresas, porque é por elas que o mecanismo começa. A previsão é de início opcional no segundo semestre de 2027, conforme [o calendário do split payment](/artigos/split-payment-reforma-tributaria-quando-comeca/).

## O imposto é separado na origem
**Split payment** é o recolhimento do imposto no momento em que o pagamento é liquidado. O banco ou a operadora separa a CBS e o IBS e envia ao governo. O vendedor recebe o que sobra. A alíquota é a mesma, e muda o caminho do dinheiro.

**Liquidação** é a hora em que o pagamento se completa entre os bancos. **Passivo** é o que a empresa deve, e o imposto da venda nasce ali, antes de ser pago. **Extinção** é o termo da lei para o fim dessa dívida. No split, a dívida se extingue por um pagamento que a empresa não fez com as próprias mãos, e por isso ele precisa de lançamento próprio.

## Dois procedimentos, três depósitos
A Lei Complementar nº 214 prevê um procedimento padrão e um simplificado (Brasil, 2025, arts. 31 a 33). No **padrão**, o sistema consulta a nota antes de creditar e separa só a parte do imposto ainda não quitada. Se a consulta falhar, separa tudo e devolve o excesso em até três dias úteis (Brasil, 2026, art. 29, § 5º). No **simplificado**, aplica um percentual fixo, sem relação com o imposto daquela venda, e o acerto vem depois da apuração (Brasil, 2026, art. 30).

A diferença interessa à conciliação porque a mesma venda pode gerar três extratos. E há um detalhe que afeta o comprador: o valor recolhido pelo simplificado não lhe dá crédito (Brasil, 2026, art. 30, § 7º). Cobrança emitida sem informar o imposto cai no simplificado (Brasil, 2026, art. 30, § 3º). Um campo vazio no boleto, portanto, muda o crédito do cliente do seu cliente.

O banco separa e recolhe, mas não responde pela dívida (Brasil, 2026, art. 31, V). Se algo der errado, o Fisco procura o vendedor. Esse é o motivo para conferir o recolhimento, e não só o depósito.

## O lançamento, do faturamento ao extrato
Venda de R$ 10.000 mais 10,5% de CBS e IBS, com boleto de R$ 11.050. A orientação do Conselho Federal de Contabilidade é que o tributo fique fora da receita e entre no passivo desde a venda. Na liquidação com split, baixam-se o passivo e o contas a receber (CFC, 2026a, itens 22 a 22.3).

TAB|Lançamentos da mesma venda, em R$|elaboração própria, com base em CFC (2026a); alíquota somada de 10,5%.
| Momento | Débito | Crédito | Valor |
| Venda | Clientes | Receita de vendas | 10.000 |
| Venda | Clientes | CBS e IBS a recolher | 1.050 |
| Depósito do banco | Banco | Clientes | 10.000 |
| Imposto separado | CBS e IBS a recolher | Clientes | 1.050 |

A quarta linha substitui o falso desconto. O título fecha, o passivo zera, e a receita continua em R$ 10.000.

Agora suponha que R$ 400 do imposto daquela nota já tivessem sido quitados com créditos. No padrão, o banco separa R$ 650 e deposita R$ 10.400. Se a consulta falhar, separa R$ 1.050, deposita R$ 10.000, e a empresa fica com R$ 400 a receber do governo por até três dias úteis. Abra uma conta para isso, "Split a devolver", ou a sobra ficará perdida entre os depósitos sem origem.

GRAF|Gráfico 1 – A mesma cobrança pode chegar com dois valores|Depósito em conta de um boleto de R$ 11.050, em R$|elaboração própria, com base em Brasil (2025; 2026)
: Sem split payment = 11050 | R$ 11.050
: Padrão, com R$ 400 já quitados = 10400 | R$ 10.400
: Padrão, com falha na consulta = 10000 | R$ 10.000 | *

AD

O gráfico mostra por que a regra automática "depósito igual ao título" deixa de servir. A nova regra soma depósito e imposto recolhido e compara com o título. O dado que falta, o valor recolhido por nota, precisa vir do arquivo do banco ou da plataforma pública. Pergunte ao fornecedor do sistema em que campo ele chega.

## Quanto dinheiro sai do caixa, e por quantos dias
O imposto já era devido. O que se perde é o tempo em que ele ficava na conta. Tome uma venda feita em 10 de agosto de 2027. Pelas regras de transição, o saldo estimado de agosto vence no último dia útil de setembro, dia 30 (Brasil, 2026c, art. 4º).

- **À vista:** o imposto ficaria 51 dias na conta. Com split, zero.
- **30 dias:** o cliente paga em 9 de setembro. Ficaria 21 dias.
- **45 dias:** paga em 24 de setembro. Ficaria 6 dias.
- **60 dias:** paga em 9 de outubro, depois do vencimento. A empresa já recolheu do próprio bolso, e o split não tem o que separar.

O último caso contraria a intuição. Quem vende a prazo longo quase não perde caixa com o split, porque já financiava o imposto antes. A lei é clara em manter o vencimento pelo fato gerador, ou seja, pela venda, e não pelo recebimento (Brasil, 2025, art. 34).

Para o mês inteiro, use uma média. Com R$ 500.000 em vendas a 30 dias, distribuídas ao longo de agosto, o recebimento médio cai no dia 15 de setembro, quinze dias antes do vencimento. O imposto de R$ 52.500 deixa de ficar na conta por meio mês, o que equivale a um saldo médio de R$ 26.250. Se metade dele já for quitada por créditos, o efeito cai à metade. Com capital de giro a 1,5% ao mês, taxa que é premissa nossa, o custo máximo fica perto de R$ 394 mensais.

## O que ainda pode mudar essa conta
O percentual do simplificado e o prazo de cada meio de pagamento dependem de ato conjunto. A primeira etapa pode ser opcional e restrita a vendas entre empresas do regime regular. A projeção acima serve para saber quais clientes sentirão mais, e não para fixar limite de crédito.

A Europa fornece um contraponto. Em estudo para a Comissão Europeia, a Deloitte (2017) concluiu que não havia evidência forte de que os benefícios do split amplo superassem os custos. Na opção mais restrita, a perda de caixa das empresas foi estimada em € 16,9 bilhões. A Itália, caso citado, usava o modelo só nas vendas ao governo. O desenho brasileiro é outro, porque consulta créditos antes de separar, e isso reduz a retenção. Ainda assim, o estudo confirma onde olhar: caixa e ligação entre nota e pagamento.

## Três contas novas e um teste com dez títulos
A venda continua lançada pelo total. O imposto separado baixa o passivo e fecha o título. O que for retido a mais vai para uma conta de devolução. Crie as três contas agora, simule dez títulos de um cliente que vende a empresas e peça ao banco dele o leiaute do retorno. Depois, projete o caixa por prazo de venda. Clientes com muita venda à vista entram primeiro, e o prazo do [ressarcimento](/artigos/ressarcimento-cbs-ibs-prazo-30-60-180-dias/) completa a projeção de quem acumula crédito. A outra ponta do trabalho, conferir se o recolhido foi abatido, faz parte da [apuração mensal da CBS](/artigos/primeira-apuracao-cbs-o-que-conferir/).
""",
 refs=["BRASIL. **Lei Complementar nº 214, de 16 de janeiro de 2025**. Institui o IBS, a CBS e o Imposto Seletivo. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm>. Acesso em: 31 dez. 2026.", "BRASIL. **Decreto nº 12.955, de 29 de abril de 2026**. Regulamenta a CBS. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/D12955.htm>. Acesso em: 31 dez. 2026.", "BRASIL. Receita Federal; COMITÊ GESTOR DO IBS. **Ato Conjunto RFB/CGIBS nº 15, de 14 de dezembro de 2026c**. Disponível em: <https://cgibs.gov.br/upload/arquivos/202612/16081724-ato-conjunto-rfb-cgibs-15-14-12-dou.pdf>. Acesso em: 31 dez. 2026.", "CFC. CONSELHO FEDERAL DE CONTABILIDADE. **Orientação Técnica CFC nº 1/2026**: aspectos contábeis do IBS e da CBS. Jul. 2026a. Disponível em: <https://cfc.org.br/wp-content/uploads/2026/07/CFC_Orientacao_Tecnica.pdf>. Acesso em: 31 dez. 2026.", "DELOITTE. **Analysis of the impact of the split payment mechanism as an alternative VAT collection method**: executive summary. Bruxelas: Comissão Europeia, 2017. Disponível em: <https://taxation-customs.ec.europa.eu/system/files/2018-01/split_payment_report_execsummary_2017_en.pdf>. Acesso em: 31 dez. 2026."],
 casos=[
  ("O cliente vende à vista e usa o imposto como giro", "Projetamos o caixa com e sem o recolhimento separado, por prazo de venda, e indicamos quanto de capital será preciso e a partir de quando.", "Olá! Quero projetar o efeito do split payment no caixa de um cliente do meu escritório."),
  ("A conciliação é automática e compara valores iguais", "Escrevemos a regra nova de conciliação, com as contas, os lançamentos e os campos que o sistema precisa ler, para você enviar ao fornecedor.", "Olá! Preciso adaptar a regra de conciliação bancária dos meus clientes ao split payment."),
  ("Os boletos saem sem o valor do imposto", "Mostramos o efeito no crédito do comprador e preparamos a orientação para o financeiro do cliente corrigir a emissão antes do início.", "Olá! Quero orientar um cliente sobre a informação do imposto nos boletos por causa do split payment."),
 ],
 venda=dict(h="R$ 26.250 de caixa que o cliente acha que tem",
  abre="No exemplo, é o imposto que gira na conta até o vencimento e deixará de girar. O valor de cada cliente depende do prazo de venda e dos créditos. Fazemos a projeção e deixamos as medidas em ordem de efeito:",
  faz=["projeção de caixa por prazo de venda, com e sem recolhimento separado;", "medidas de prazo com clientes e fornecedores que reduzem a diferença;", "nota técnica com as contas e os lançamentos para a equipe contábil."],
  manda="Você envia as vendas por prazo e forma de pagamento dos últimos três meses.",
  prazo=None, msg="Olá! Li o artigo sobre split payment na conciliação e quero a projeção de caixa de um cliente."),
 pitch="Projetamos o caixa do seu cliente com o split payment e entregamos os lançamentos em nota técnica.",
 msg="Olá! Li o artigo sobre split payment na conciliação e quero a projeção de caixa de um cliente.",
 chamada="Informe o ramo, o prazo médio de venda e como o cliente recebe: boleto, Pix ou cartão.",
 faq=[
  ("O imposto separado pelo banco entra como receita?", "Não. A orientação do Conselho Federal de Contabilidade trata a CBS e o IBS como valores que a empresa cobra e repassa, fora da receita (CFC, 2026a). O split não altera isso, porque muda apenas quem entrega o dinheiro ao governo. O faturamento da venda de R$ 10.000 continua em R$ 10.000, com ou sem separação. Se o sistema registrar o depósito como receita e o imposto como despesa ou desconto, os dois números ficam errados, e indicadores como margem perdem a comparação com o ano anterior."),
  ("Como lançar quando a venda é parcelada?", "O imposto é separado em proporção, a cada parcela paga (Brasil, 2025, art. 34). Em uma venda de R$ 11.050 em cinco vezes, cada parcela de R$ 2.210 traz R$ 210 de imposto e R$ 2.000 de preço. Lance a baixa do passivo por parcela. Atenção ao vencimento: a dívida inteira é da competência da venda. Se parte das parcelas vencer depois da data de pagamento do imposto, a empresa recolhe a diferença, e o sistema deve considerar quitada aquela parte quando o cliente pagar."),
  ("A antecipação de recebíveis evita a separação?", "Não evita. A lei diz que antecipar o recebimento não altera a obrigação de separar e recolher (Brasil, 2025, art. 34). Na prática, quem antecipa duplicatas ou cartão deve tomar por base o valor sem o imposto, porque é esse que chegará. O banco tende a refazer o limite com o mesmo raciocínio. Peça ao cliente o contrato de antecipação e veja se o cálculo usa o valor cheio da nota. Se usar, a diferença aparecerá como saldo devedor."),
  ("Preciso mudar o contrato de cobrança com o banco agora?", "Ainda não é possível fechar os termos, porque faltam atos sobre etapas e leiautes. O que cabe agora é perguntar por escrito três coisas: em que arquivo virá o valor recolhido por título, em quanto tempo volta o excesso e se haverá tarifa pela separação. A resposta ajuda a escolher o banco de cobrança dos clientes que vendem a empresas. Guarde também o pedido feito ao fornecedor do sistema, porque a adaptação da conciliação depende dos dois."),
 ],
 fontes=[], leia=["split-payment-reforma-tributaria-quando-comeca", "primeira-apuracao-cbs-o-que-conferir", "plano-de-contas-credito-cbs-conta-por-conta"])
TEMA = "contabilidade-e-resultados"
OUTROS_TEMAS = ["reforma-tributaria-2027"]
SUBTEMA = "caixa-e-controles"
AREA = "contabilidade-consultiva-e-financas"
ANCORA = "Split payment na conciliação: o que muda no lançamento"
CONVITE = ("Quer saber quanto o caixa do seu cliente perde? Envie as vendas por prazo, e fazemos a projeção com você.", None)
CAPA = ("consult", lambda c: f'{c.coin(300, 330, 122, "R$", fs=100)}{c.arrow(470, 330, 610, 330)}<g filter="url(#sh)">{c._pilha(760, 510, 10, c.GOLD)}{c._pilha(970, 510, 3, c.GOLD)}</g>')
