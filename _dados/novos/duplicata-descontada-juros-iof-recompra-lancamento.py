# -*- coding: utf-8 -*-
ARTIGO = dict(slug="duplicata-descontada-juros-iof-recompra-lancamento", data="2027-01-08", chip=("consult", "Escritórios contábeis"), crumb="Duplicata descontada",
 title="Duplicata descontada: juros, IOF e recompra no balancete",
 h1="Duplicata descontada: onde lançar os juros, o IOF e a recompra",
 desc="R$ 100 mil em duplicatas viram R$ 97 mil na conta. Veja os lançamentos, o custo real de 27,4% ao ano e o que fazer quando o cliente não paga.",
 alt="Duplicata trocada por uma moeda menor, com calendário de quarenta e cinco dias",
 llms="contabilização de duplicata descontada: ativo mantido e passivo pelo valor recebido quando há risco de recompra (CPC 48, 3.2.6 e 3.2.15; NBC TG 1001, item 11.17), IOF do Decreto 6.306/2007 (0,0082% ao dia e 0,38%), recompra limitada ao valor recebido (STJ, REsp 2.278.775); exemplo de R$ 100 mil, 45 dias, 1,40% ao mês, líquido de R$ 97.016,73.",
 curta="se a empresa precisa recomprar o título quando o cliente não paga, a duplicata continua no ativo e o dinheiro recebido entra como empréstimo no passivo. Juros, IOF e tarifa ficam como encargos a apropriar e vão para o resultado dia a dia, até o vencimento. Só há baixa do ativo quando o risco passa para quem comprou o título.",
 corpo="""
## O cliente vendeu a duplicata ou tomou um empréstimo?
Na sexta-feira, a distribuidora levou R$ 100 mil em duplicatas ao banco e recebeu R$ 97.016,73. O extrato mostra um crédito só. No fechamento, alguém precisa decidir o que aconteceu: a empresa recebeu dos clientes, vendeu um ativo ou pegou dinheiro emprestado?

O contrato responde. Se houver a cláusula de recompra, em que o banco devolve o título não pago e cobra o cedente, a empresa continua com o risco. Para a contabilidade, isso é empréstimo com garantia, mesmo que o gerente chame de venda de recebíveis. A diferença muda o endividamento, o prazo médio de recebimento e a conversa com o próximo banco.

## Desconto, cessão, recompra e juros a apropriar
**Desconto** é a antecipação feita pelo banco, que retém o juro na entrada. **Cessão** é a transferência do crédito a outra pessoa, como uma securitizadora ou um fundo. **Recompra** é a obrigação de pagar pelo título que o cliente não quitou. **Encargos a apropriar** é a conta redutora do passivo que guarda o custo ainda não vencido.

A regra das normas contábeis segue o risco. Quem mantém substancialmente os riscos do recebível continua com ele no ativo e registra um passivo pelo que recebeu (CPC, 2026, itens 3.2.6 e 3.2.15). Para pequenas empresas, a norma específica diz o mesmo, em linguagem mais curta (CFC, 2021, item 11.17), e o Conselho Federal de Contabilidade repete a orientação para as duplicatas descontadas (CFC, 2026).

## A conta de R$ 97.016,73, linha por linha
A taxa anunciada foi de 1,40% ao mês, e os títulos vencem em 45 dias. O juro é calculado sobre o valor de face e retirado na entrada.

O IOF tem duas partes: 0,0082% por dia e 0,38% fixo, sobre o valor líquido entregue (Brasil, 2007, art. 7º). Para empresa do Simples, em operação de até R$ 30 mil, a parte diária é menor. Vale separar os lotes por valor antes de levar ao banco.

TAB|Do valor de face ao dinheiro na conta, em 45 dias|cálculo próprio, com alíquotas de Brasil (2007) e taxa de exemplo.
| Etapa | Conta | Valor |
| Valor das duplicatas | | R$ 100.000,00 |
| Juro de 1,40% ao mês | 100.000 × 1,40% × 1,5 | R$ 2.100,00 |
| IOF | 97.900 × 0,749% | R$ 733,27 |
| Tarifa | Contrato | R$ 150,00 |
=| Dinheiro recebido | | R$ 97.016,73 |

O custo total é de R$ 2.983,27. Dividido pelo que entrou, dá 3,08% em 45 dias, ou **27,4% ao ano**. A taxa anunciada, sozinha, equivale a 18,2%. A média do mercado para desconto de duplicatas, em novembro, foi de 18,17% ao ano (Banco Central do Brasil, 2026), sem contar IOF nem tarifa.

GRAF|Gráfico 1 – IOF e tarifa pesam mais que o juro cobrado na entrada|Custo da mesma operação, em % ao ano|cálculo próprio, com o exemplo do texto
: Taxa anunciada, 1,40% ao mês = 18.2 | 18,2%
: Com o juro retirado na entrada = 18.5 | 18,5%
: Com IOF e tarifa = 27.4 | 27,4% | *

AD

O salto de nove pontos vem de custos fixos em prazo curto. O IOF de 0,38% é o mesmo em 15 ou em 90 dias. Dobrar o prazo dos títulos dilui essa parte, e descontar um lote por semana, com tarifa em cada um, faz o contrário.

## Os lançamentos, do crédito ao vencimento
No dia do desconto, entram R$ 97.016,73 em bancos e R$ 2.983,27 em encargos a apropriar. A contrapartida é **duplicatas descontadas**, no passivo, por R$ 100 mil. Clientes não muda.

Se 20 dos 45 dias caem no mês do desconto, uma parte proporcional dos encargos vai para o resultado nesse mês, perto de R$ 1.326, e o restante no seguinte. A norma pede o método da taxa efetiva; em 45 dias, a diferença para a conta linear é pequena.

No vencimento, há dois caminhos:

- **o cliente pagou ao banco:** debite duplicatas descontadas e credite clientes, por R$ 100 mil;
- **o cliente não pagou e o banco debitou a empresa:** debite duplicatas descontadas e credite bancos. Clientes continua aberto, agora com título vencido.

O segundo caminho costuma ser lançado como "despesa bancária", e aí o escritório perde duas informações: a dívida do cliente e a perda que pode ser [estimada no balanço e deduzida no imposto](/artigos/perda-com-cliente-conta-redutora-e-lalur/).

## Quando o ativo realmente sai
Se o contrato transfere o risco, sem recompra por falta de pagamento, a duplicata pode ser baixada, e a diferença vai para o resultado. A leitura precisa ir além do título do documento. Fundos e securitizadoras costumam escrever "cessão definitiva" na capa e incluir recompra em uma cláusula do meio.

Quando a recompra existe, ela tem teto. Em 2026, o Superior Tribunal de Justiça decidiu que o fundo só pode exigir o que pagou pelo crédito, com juros e despesas, sem somar o desconto que havia retido (Migalhas, 2026). No exemplo, a base seria perto de R$ 97 mil, e não os R$ 100 mil. A notícia trata de fundo de recebíveis, e a aplicação ao desconto bancário comum ainda depende de cada contrato.

## O balanço fica mais feio. Isso prejudica o cliente?
Muitos escritórios lançam a operação como redução de clientes, porque a dívida some e o balanço melhora. O efeito é curto. O banco enxerga a operação nos registros de crédito e percebe que o balancete não a mostra. Uma dívida declarada tem explicação; uma omitida levanta dúvida sobre o resto.

Há também um uso bom para o custo real. Se a empresa vende com margem de 5% e gasta 3,08% para antecipar o recebimento, sobra menos de 2% antes das despesas fixas. A informação cabe no relatório mensal e muda a política de prazo.

O Banco Mundial observou que a antecipação de recebíveis cresce onde há bons cadastros de crédito, porque o financiador olha para o cliente que vai pagar, mais do que para quem vende (Klapper, 2005). No México, um programa público levou grandes compradores a registrar as faturas em uma plataforma, e o fornecedor pequeno passou a antecipar com o risco do comprador grande. O estudo é de 2005 e descreve países muito diferentes, mas a lição serve: escolher quais clientes descontar pode render mais do que negociar a taxa.

## Três perguntas ao contrato
Antes de fechar o mês, responda: quem paga se o cliente não pagar? Quanto custou tudo, por ano? Quais títulos voltaram?

Peça ao cliente o borderô de cada operação e o contrato de cessão, refaça uma delas e acerte o saldo de duplicatas descontadas com o banco. Se a taxa não bater, faça o [teste da parcela e das tarifas](/artigos/extrato-e-contrato-bancario-cobranca-a-mais/). Para comparar com outras linhas, use o texto sobre [custo total de capital de giro](/artigos/financiamento-ou-capital-de-giro-custo-total/). A Soléo Consultoria Empresarial lê a cláusula de recompra e negocia os títulos devolvidos junto com o escritório, na área [para contadores](/para-contadores/servicos/).
""",
 refs=["BANCO CENTRAL DO BRASIL. **Sistema Gerenciador de Séries Temporais**: séries 432, 4390, 20719, 20722, 20723 e 20726. Brasília, DF, 2026. Disponível em: <https://www3.bcb.gov.br/sgspub/>. Acesso em: 31 dez. 2026.", "BRASIL. **Decreto nº 6.306, de 14 de dezembro de 2007**. Regulamenta o IOF. Texto atualizado. Brasília, DF: Câmara dos Deputados. Disponível em: <https://www2.camara.leg.br/legin/fed/decret/2007/decreto-6306-14-dezembro-2007-566561-normaatualizada-pe.pdf>. Acesso em: 31 dez. 2026.", "CFC. CONSELHO FEDERAL DE CONTABILIDADE. **NBC TG 1001, de 18 de novembro de 2021**. Contabilidade para pequenas empresas. Disponível em: <https://www.normaslegais.com.br/legislacao/nbc-tg-1001-2021.htm>. Acesso em: 31 dez. 2026.", "CFC. CONSELHO FEDERAL DE CONTABILIDADE. **Perguntas frequentes**: duplicatas descontadas. Brasília, DF, [2026]. Disponível em: <https://cfc.org.br/tecnica/perguntas-frequentes/duplicatas-descontadas/>. Acesso em: 31 dez. 2026.", "CPC. COMITÊ DE PRONUNCIAMENTOS CONTÁBEIS. **Pronunciamento Técnico CPC 48**: instrumentos financeiros. Revisão 17. Brasília, DF. Disponível em: <https://conteudo.cvm.gov.br/cvm_institucional/export/sites/cvm/menu/regulados/normascontabeis/cpc/CPC_48_Rev_17.pdf>. Acesso em: 31 dez. 2026.", "KLAPPER, L. **The role of factoring for financing small and medium enterprises**. Washington, DC: World Bank, 2005. (Policy Research Working Paper, 3593). Resumo. Disponível em: <https://openknowledge.worldbank.org/entities/publication/ca360326-9544-57a8-a303-354706933ded>. Acesso em: 31 dez. 2026.", "MIGALHAS. **STJ limita recompra de títulos cedidos a FIDC** (REsp nº 2.278.775). Dez. 2026. Disponível em: <https://www.migalhas.com.br/quentes/469628>. Acesso em: 31 dez. 2026."],
 casos=[
  ("O banco devolveu títulos e debitou a conta", "Conferimos a cláusula de recompra e o valor cobrado, organizamos a cobrança do cliente que não pagou e indicamos o registro correto.", "Olá! O banco debitou duplicatas não pagas de um cliente e quero conferir a recompra."),
  ("O contrato diz cessão, mas o risco ficou", "Lemos o documento inteiro e dizemos, por escrito, se há transferência de risco, para o escritório decidir entre baixar e manter o ativo.", "Olá! Quero saber se a cessão de recebíveis do meu cliente transfere o risco."),
  ("O cliente desconta títulos toda semana", "Calculamos o custo anual da rotina, comparamos com outras linhas e negociamos prazo e tarifa com o banco ou o fundo.", "Olá! Meu cliente desconta duplicatas toda semana e quero reduzir o custo."),
 ],
 venda=dict(h="1,40% ao mês no anúncio, 27,4% ao ano no extrato",
  abre="A diferença estava no IOF, na tarifa e no prazo curto, e não aparece no contrato em uma linha só. Com três borderôs, mostramos quanto o seu cliente paga e o que acontece com os títulos que voltam:",
  faz=["custo efetivo de cada operação e comparação com outras linhas;", "leitura da cláusula de recompra, com o limite do que pode ser cobrado;", "negociação com banco ou fundo e cobrança dos clientes que não pagaram."],
  manda="Você envia os borderôs, o contrato de desconto ou cessão e a lista de títulos devolvidos.",
  prazo=None, msg="Olá! Li o artigo sobre duplicata descontada e quero conferir a operação de um cliente."),
 pitch="Lemos o contrato de desconto, calculamos o custo real e tratamos os títulos devolvidos.",
 msg="Olá! Li o artigo sobre duplicata descontada e quero conferir a operação de um cliente.",
 chamada="Informe o valor dos títulos, o prazo, o que caiu na conta e se houve recompra.",
 faq=[
  ("Os juros do desconto entram na base do Simples ou do lucro presumido?", "Não reduzem a base. No Simples e no lucro presumido, o imposto incide sobre a receita da venda, pelo valor cheio da nota, e o custo de antecipar não é descontado. Uma venda de R$ 100 mil paga imposto sobre R$ 100 mil, mesmo que tenham entrado R$ 97 mil. No lucro real, os encargos são despesa financeira e reduzem o lucro no período a que pertencem. Por isso, a apropriação mensal correta também tem efeito fiscal."),
  ("Antecipação de cartão segue a mesma regra?", "Depende do risco. Na antecipação de vendas no cartão, quem deve pagar é a credenciadora, e em geral a loja não responde se o portador atrasar a fatura. Quando não há obrigação de devolver, a baixa do recebível costuma ser adequada, com a taxa no resultado. A exceção é a contestação da compra, que pode voltar para a loja. Leia o contrato da maquininha e trate a contestação como risco à parte, com estimativa se for frequente."),
  ("Como conferir o saldo de duplicatas descontadas?", "Peça ao banco a posição dos títulos em aberto na data do balancete e compare com o razão, um por um. As diferenças mais comuns são título liquidado que não foi baixado, recompra lançada em despesa e operação do último dia registrada pelo valor líquido. Faça a mesma conferência em clientes: todo título descontado precisa continuar lá até a liquidação. Se o cliente usa dois bancos, mantenha uma conta para cada um."),
  ("A empresa pode descontar título de cliente em recuperação judicial?", "O banco tende a recusar, e a empresa deve informar o que sabe. Vender um crédito escondendo o problema do devedor pode gerar responsabilidade, mesmo em cessão sem recompra, porque o cedente responde pela existência do crédito. Se o título já estava descontado quando o cliente pediu recuperação, verifique a recompra e o prazo para habilitar o crédito no processo. Quem estiver com o título na data é quem deve aparecer na relação de credores."),
 ],
 fontes=[], leia=["extrato-e-contrato-bancario-cobranca-a-mais", "financiamento-ou-capital-de-giro-custo-total", "perda-com-cliente-conta-redutora-e-lalur"])
TEMA = "contabilidade-e-resultados"
OUTROS_TEMAS = ["caixa-credito-e-dividas"]
SUBTEMA = "balanco-e-demonstracoes"
AREA = "contabilidade-consultiva-e-financas"
ANCORA = "Duplicata descontada: como lançar"
CONVITE = ("O cliente desconta duplicatas? Envie um borderô e o contrato, e dizemos quanto custa e quem fica com o risco.", None)
CAPA = ("credito", lambda c: f'{c.doc(180, 150, 280, 350, 8)}{c.arrow(490, 320, 620, 320)}{c.coin(745, 320, 100, "97", fs=100)}{c._cal(890, 210, "dias", "45")}')
