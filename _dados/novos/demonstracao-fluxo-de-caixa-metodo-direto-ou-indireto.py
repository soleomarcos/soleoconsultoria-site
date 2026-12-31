# -*- coding: utf-8 -*-
# contas: mapa_mil/B029/contas.py, bloco 7. Indireto 180 + 60 + 80 - 140 - 90 + 30 + 10 = 130; direto 2.860 - 1.860 - 750 - 120 = 130; caixa 130 - 100 - 130 = -100
ARTIGO = dict(slug="demonstracao-fluxo-de-caixa-metodo-direto-ou-indireto", data="2027-02-01", chip=("credito", "Finanças"), crumb="DFC direto e indireto",
 title="Demonstração do fluxo de caixa: método direto ou indireto?",
 h1="Demonstração do fluxo de caixa: método direto ou indireto, qual ajuda a decidir?",
 desc="Lucro de R$ 180 mil e R$ 100 mil a menos na conta. Veja a mesma empresa pelos dois métodos da DFC e o que cada um permite decidir.",
 alt="Dois documentos e uma seta que leva à mesma pilha de moedas",
 llms="demonstração dos fluxos de caixa (DFC): método direto e indireto com os mesmos números, qual responde a cada decisão, quem precisa apresentar no Brasil (NBC TG 1001 exige o indireto; microentidade dispensada; CPC 03 permite os dois), mudança de 2027 com o CPC 51, estudos dos Estados Unidos e do Novo Mercado.",
 curta="o indireto ajuda a entender por que o lucro não virou dinheiro, e o direto ajuda a decidir o que pagar, cobrar e projetar. Os dois chegam ao mesmo total. Pequena empresa com receita acima de R$ 4,8 milhões e até R$ 78 milhões apresenta o indireto por norma contábil, e nada impede que use o direto por dentro. Se só puder ter um para gerir o mês, fique com o direto.",
 corpo="""
## O lucro subiu, e a conta diminuiu
Uma metalúrgica terminou o ano com lucro de R$ 180 mil e R$ 100 mil a menos no banco. O contador entregou a demonstração do fluxo de caixa, com uma coluna de ajustes que começava no lucro. A sócia pediu outra versão, "com o que entrou e o que saiu". Recebeu as duas, com o mesmo total e linhas quase todas diferentes.

Qual delas ajuda a decidir? A questão interessa a quem recebe essa demonstração todo ano, por obrigação ou por exigência do banco, e nunca a usou. Também interessa a empresas menores, que podem escolher o formato.

## Dois caminhos até o mesmo número
A demonstração dos fluxos de caixa, ou DFC, explica por que o dinheiro da empresa aumentou ou diminuiu em um período. Ela separa o movimento em três grupos. Operação é vender, comprar e pagar equipe. Investimento é comprar e vender máquinas, imóveis e participações. Financiamento é tomar e pagar empréstimo, receber dinheiro dos sócios e distribuir lucros.

O método só muda a parte da operação. No direto, somam-se os recebimentos de clientes e subtraem-se os pagamentos a fornecedores, empregados e governo. No indireto, parte-se do lucro e corrige-se tudo o que o afasta do dinheiro: a depreciação, que é despesa sem pagamento, e as mudanças em clientes, estoque e fornecedores.

A relação entre os dois é simples. Se a empresa vendeu R$ 3 milhões e as contas a receber aumentaram R$ 140 mil, recebeu R$ 2,86 milhões. O direto mostra os R$ 2,86 milhões. O indireto mostra os R$ 140 mil.

## Quem precisa apresentar, e em qual formato
A resposta depende do tamanho, e as normas não coincidem.

- Microentidade, com receita de até R$ 4,8 milhões por ano, entrega balanço, resultado e lucros acumulados. A DFC não está no conjunto obrigatório (Conselho Federal de Contabilidade, 2021b, item 3.6).
- Pequena empresa, acima de R$ 4,8 milhões e até R$ 78 milhões, apresenta a DFC pelo método indireto (Conselho Federal de Contabilidade, 2021a, itens 3.5 e 7.6).
- Quem segue as normas completas, como a companhia aberta, escolhe entre os dois. Se usar o direto, mostra também a passagem do lucro ao caixa (Comitê de Pronunciamentos Contábeis, 2010, itens 18 e 20A).
- Na sociedade anônima fechada com patrimônio abaixo de R$ 2 milhões, a lei dispensa a demonstração (Brasil, 1976, art. 176, § 6º).

O motivo de exigir a passagem é permitir a conferência: o leitor vê se o lucro tem dinheiro por trás. A regra vai mudar para as grandes. A partir de 2027, com o CPC 51, o método indireto passa a começar no lucro operacional, e a escolha de onde classificar juros e dividendos acaba para a maior parte das companhias (Moore Global, 2026). A pequena empresa já lança juros pagos no financiamento (Conselho Federal de Contabilidade, 2021a, item 7.9), critério que usamos a seguir.

## A metalúrgica pelos dois métodos
Os dados: vendas de R$ 3 milhões, custo de R$ 1,8 milhão, despesas de R$ 760 mil, depreciação de R$ 60 mil, juros de R$ 80 mil e imposto de R$ 120 mil. Durante o ano, clientes a receber cresceram R$ 140 mil, o estoque, R$ 90 mil, e as contas com fornecedores e empregados, R$ 30 mil e R$ 10 mil.

TAB|O caixa da operação pelos dois métodos (em R$ mil)|elaboração própria, com os dados do exemplo.
| Método direto | Valor | Método indireto | Valor |
| Recebido de clientes | 2.860 | Lucro líquido | 180 |
| Pago a fornecedores | −1.860 | Depreciação | 60 |
| Pago a empregados e despesas | −750 | Juros, que vão para o financiamento | 80 |
| Imposto sobre o lucro | −120 | Aumento de clientes a receber | −140 |
| | | Aumento do estoque | −90 |
| | | Aumento de fornecedores e salários a pagar | 40 |
= Caixa da operação | 130 | Caixa da operação | 130 |

O restante é igual nos dois. Saíram R$ 100 mil em máquinas, R$ 80 mil em juros, R$ 60 mil em parcelas e R$ 90 mil em lucros, e entraram R$ 100 mil de um empréstimo novo. O resultado é a queda de R$ 100 mil.

A Tabela 1 responde a perguntas diferentes em cada lado. À esquerda, a sócia vê que cada R$ 100 recebidos deixam R$ 65 com fornecedores: é o maior pagamento e o primeiro a negociar. À direita, vê que clientes e estoque retiveram R$ 230 mil, mais do que o lucro inteiro. Nenhum lado, sozinho, mostra os dois fatos.

{grafico}

AD

## O que mudaria a leitura
O Gráfico 1 altera a hipótese que mais pesou, o prazo dos clientes. Os R$ 140 mil correspondem a 17 dias a mais para receber. Sem esse aumento, a operação teria gerado R$ 270 mil. Com 32 dias, geraria zero. O lucro seria de R$ 180 mil em todos os casos. Até 11 dias de aumento, a operação ainda produz mais dinheiro do que lucro, por causa da depreciação e dos juros. Daí em diante, a relação se inverte.

A preferência também se inverte conforme a decisão. Para renegociar prazo com cliente ou reduzir estoque, o indireto aponta o valor. Para saber se a empresa paga o 13º, ou quanto pode reservar por mês, o direto é mais útil, porque suas linhas são as mesmas do extrato e da [projeção de um ano](/artigos/fluxo-de-caixa-projetado-um-ano/).

Dois cuidados valem para ambos. Compra de máquina paga pelo banco direto ao vendedor não passa pela conta e fica fora da demonstração, em nota (Comitê de Pronunciamentos Contábeis, 2010, item 43). E um caixa operacional alto pode vir do atraso com fornecedores, que melhora o número deste ano e piora o do próximo.

## O que o direto acrescenta, segundo a pesquisa
Nos Estados Unidos, mais de 97% das empresas abertas usam o indireto. Um estudo reuniu 119 que publicaram o direto entre 1989 e 2000 e testou se a informação extra servia. Os recebimentos e pagamentos não puderam ser estimados com precisão a partir das outras demonstrações, e incluí-los melhorou a previsão do caixa do ano seguinte: a parcela explicada foi de 43% para 49% (Orpurt; Zang, 2009). São empresas que escolheram publicar, o que pode favorecer o resultado.

No Brasil, 111 de 112 empresas do Novo Mercado usavam o indireto de 2010 a 2015 (Silva; Martins; Lima, 2018). O formato dominante atende ao auditor e ao analista, que comparam empresas. O dono compara meses, e tem acesso ao extrato que o analista não vê.

## Qual pedir ao contador
Use o indireto uma vez por ano, para explicar a diferença entre lucro e dinheiro, e o direto todo mês, para decidir. Na metalúrgica, o primeiro mostrou R$ 230 mil presos em clientes e estoque, e o segundo, onde renegociar.

Peça a DFC anual junto com o balanço, até abril. Procure no indireto as linhas maiores do que o lucro. Monte o direto com o extrato, em oito linhas, e confira se o total coincide. Se clientes pesaram, revise a [cobrança](/artigos/cliente-nao-pagou-como-cobrar-notificacao-extrajudicial/). Se foi a parcela do banco, leia a [proposta de renegociação](/artigos/renegociar-divida-com-banco-como-ler-a-proposta/) antes de assinar. E confirme na [DRE](/artigos/dre-linha-por-linha-onde-o-lucro-diminui/) se o lucro de partida está certo.
""",
 graficos=[{"titulo": "Lucro e caixa da operação conforme o prazo dos clientes", "sub": "Em R$ mil no ano, com venda de R$ 3 milhões", "x": "Dias a mais para receber dos clientes", "eixo_x": [0, 8, 16, 24, 32, 40], "eixo_y": [-100, 0, 100, 200, 300], "rot": ("{} dias a mais", "R$ {} mil"),
  "fonte": "elaboração própria, com os dados da Tabela 1.", "esq": 56,
  "linhas": [("Caixa da operação", "l", [(0, 270), (40, -63.3)], [(16, 136.7, (6, -10, "start"))]),
   ("Lucro líquido", "r", [(0, 180), (40, 180)], [(32, 180, (0, -10, "middle"))])]}],
 refs=["BRASIL. **Lei nº 6.404, de 15 de dezembro de 1976**. Dispõe sobre as sociedades por ações. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l6404consol.htm>. Acesso em: 31 dez. 2026.","COMITÊ DE PRONUNCIAMENTOS CONTÁBEIS. **Pronunciamento Técnico CPC 03 (R2)**: demonstração dos fluxos de caixa. Brasília, DF, 2010. Disponível em: <https://conteudo.cvm.gov.br/export/sites/cvm/menu/regulados/normascontabeis/cpc/CPC_03_R2_rev_10.pdf>. Acesso em: 31 dez. 2026.","CONSELHO FEDERAL DE CONTABILIDADE. **NBC TG 1001**: contabilidade para pequenas empresas. Brasília, DF, 2021a. Disponível em: <https://www.ibet.com.br/wp-content/uploads/2022/01/NBCTG1001.pdf>. Acesso em: 31 dez. 2026.","CONSELHO FEDERAL DE CONTABILIDADE. **NBC TG 1002**: contabilidade para microentidades. Brasília, DF, 2021b. Disponível em: <https://www.ibet.com.br/wp-content/uploads/2022/01/NBCTG1002.pdf>. Acesso em: 31 dez. 2026.","MOORE GLOBAL. **IFRS 18**: guia sobre apresentação e divulgação nas demonstrações financeiras. Londres, 2026. Disponível em: <https://www.moore-global.com/wp-content/uploads/2026/09/Moore-IFRS-18-Guidance_160926_PORT.pdf>. Acesso em: 31 dez. 2026.","ORPURT, S. F.; ZANG, Y. Do direct cash flow disclosures help predict future operating cash flows and earnings? **The Accounting Review**, v. 84, n. 3, p. 893-935, 2009. Disponível em: <https://core.ac.uk/download/13239518.pdf>. Acesso em: 31 dez. 2026.","SILVA, D. M. da; MARTINS, V. A.; LIMA, F. G. Escolhas contábeis na demonstração dos fluxos de caixa em companhias listadas no Novo Mercado da B3. **Revista Contemporânea de Contabilidade**, v. 15, n. 36, p. 143-165, 2018. Disponível em: <https://www.redalyc.org/journal/762/76262968007/76262968007.pdf>. Acesso em: 31 dez. 2026."], pitch="", msg="", chamada="",
 faq=[("A empresa do Simples precisa fazer a DFC?", "Depende da receita. O regime de imposto não decide isso. Com receita de até R$ 4,8 milhões por ano, a empresa pode seguir a norma das microentidades, que pede balanço, resultado e lucros acumulados, sem a DFC (Conselho Federal de Contabilidade, 2021b). Como o limite do Simples é o mesmo, a maioria fica dispensada. O banco ou um investidor pode pedir mesmo assim. E a dispensa vale para a entrega formal: um quadro mensal com entradas e saídas, pelo método direto, continua sendo a forma mais curta de saber se a empresa paga as próprias contas. Pergunte ao contador qual norma ele aplica ao seu balanço."),
      ("Os dois métodos podem dar resultados diferentes?", "Não. O caixa da operação é o mesmo, e o total precisa bater com a diferença entre o saldo inicial e o final das contas bancárias e aplicações imediatas. Se não bater, há erro de lançamento ou de classificação. O mais comum é juros pagos ficarem na operação em um quadro e no financiamento em outro. Também ocorre de a compra financiada de um veículo aparecer como saída, embora o dinheiro nunca tenha passado pela conta. Use a conferência como teste: some os três grupos, compare com o extrato de 31 de dezembro e peça explicação para qualquer diferença."),
      ("Por que a depreciação aumenta o caixa no método indireto?", "Ela não aumenta. A depreciação reparte o custo de uma máquina pelos anos de uso e reduz o lucro sem que haja pagamento naquele ano. Como o método indireto parte do lucro, precisa devolver o que foi subtraído sem sair da conta. No exemplo do artigo, são R$ 60 mil. O dinheiro da máquina saiu de uma vez, no ano da compra, e aparece no grupo de investimento. Essa linha confunde quem lê pela primeira vez e leva algumas pessoas a tratar depreciação como fonte de recursos. No método direto ela nem aparece, porque não houve recebimento nem pagamento."),
      ("Caixa da operação negativo é sempre ruim?", "Nem sempre. Uma empresa que cresce depressa compra estoque e dá prazo antes de receber, e pode ter alguns períodos negativos com lucro. O que importa é a causa e a duração. Se o valor negativo vem de clientes e estoque que cresceram junto com a venda, e há crédito contratado para isso, a situação pode ser planejada. Se vem de prazo maior com venda igual, ou de prejuízo, o sinal é de problema. Dois anos seguidos negativos, cobertos por empréstimo, pedem revisão de preço, de prazo e de compras. O método indireto mostra a causa em uma página."),
      ("Como montar o método direto a partir do extrato?", "Baixe os extratos do mês e classifique cada movimento em oito linhas: recebido de clientes, fornecedores, salários e encargos, tributos, outras despesas, máquinas, empréstimos e sócios. Transferência entre contas da mesma empresa sai da soma. As cinco primeiras linhas formam a operação. Confira se o saldo inicial, mais as entradas, menos as saídas, dá o saldo final. Vendas no cartão entram pelo valor recebido, e a taxa vai para outras despesas. O primeiro mês leva algumas horas; os seguintes, menos, porque os lançamentos se repetem. Guarde a regra usada para cada linha, para que os meses sejam comparáveis.")],
 fontes=[], leia=["renegociar-divida-com-banco-como-ler-a-proposta", "cliente-nao-pagou-como-cobrar-notificacao-extrajudicial", "financiamento-ou-capital-de-giro-custo-total"],
 casos=[("Há lucro, e o dinheiro não aparece", "O método indireto mostra em que conta o lucro ficou. Fazemos a leitura com o seu balanço e tratamos a causa: prazo, estoque, dívida ou retirada.", "Olá! Li o artigo sobre demonstração do fluxo de caixa. Temos lucro, mas o dinheiro não aparece."),
  ("O banco pediu a demonstração", "Conferimos se a DFC bate com o extrato e se juros e parcelas estão no grupo certo, e preparamos a explicação das linhas que o banco vai questionar.", "Olá! Li o artigo sobre demonstração do fluxo de caixa. O banco pediu a nossa DFC."),
  ("Quero um quadro mensal simples", "Montamos o método direto em oito linhas, a partir dos extratos, com regra de classificação escrita, para a sua equipe atualizar todo mês.", "Olá! Li o artigo sobre demonstração do fluxo de caixa. Quero um quadro mensal de entradas e saídas.")],
 venda=dict(h="R$ 230 mil presos em clientes e estoque, mais do que o lucro", abre="A metalúrgica do exemplo tinha a resposta em mãos desde o fechamento, em uma página que ninguém leu. O contador cumpre a norma e entrega o método indireto. Transformar aquela página em prazo menor, compra menor e parcela que cabe no mês é um trabalho de gestão e de contrato, e nós o fazemos:",
  faz=["lemos a DFC com o balanço e apontamos as contas que retiveram o lucro;", "montamos o quadro mensal pelo método direto, conferido com o extrato;", "renegociamos prazos com clientes, fornecedores e bancos a partir das maiores linhas."],
  manda="Envie primeiro o balanço e a DFC do último ano ou, se não houver, os extratos de três meses. Depois do contato, marcamos a primeira reunião e mostramos onde o lucro ficou.", prazo=None,
  msg="Olá! Li o artigo sobre demonstração do fluxo de caixa. Quero entender para onde foi o lucro da empresa."))
TEMA = "contabilidade-e-resultados"
OUTROS_TEMAS = []
SUBTEMA = "balanco-e-demonstracoes"
AREA = "contabilidade-consultiva-e-financas"
ANCORA = "DFC: método direto ou indireto"
CONVITE = ("A empresa lucra e a conta não mostra? Envie o balanço e a DFC, e apontamos em que linha o dinheiro ficou.", None)
CAPA = ("credito", lambda c: f'{c.doc(140, 130, 230, 330, 7)}{c.doc(420, 190, 230, 330, 7)}{c.arrow(690, 340, 800, 340)}{c._pilha(950, 450, 3, c.GOLD)}')
