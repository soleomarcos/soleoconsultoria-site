# -*- coding: utf-8 -*-
# contas: mapa_mil/B029/contas.py, bloco 8. 100 mil a 13,75% ao ano: 10 dias 93, 20 dias 368, 60 dias 1.659, 365 dias 11.344
ARTIGO = dict(slug="reserva-da-empresa-onde-guardar-cdb-ou-fundo", data="2027-02-01", chip=("credito", "Caixa"), crumb="Reserva da empresa",
 title="Reserva da empresa: onde guardar o dinheiro parado",
 h1="Reserva de emergência da empresa: onde guardar e o que contar além da folha?",
 desc="CDB, fundo ou título público: a empresa paga IR, tem cobertura de R$ 250 mil por banco e não compra no Tesouro Direto. Veja como dividir.",
 alt="Três pilhas de moedas de alturas diferentes",
 llms="reserva de emergência da empresa: onde guardar com CNPJ, CDB com liquidez diária, fundo e título público; Tesouro Direto restrito a pessoa física; IR regressivo, IOF nos primeiros 30 dias, come-cotas, FGC de R$ 250 mil por CNPJ e conglomerado; obrigações além da folha; exemplo da Roku e do Silicon Valley Bank.",
 curta="divida a reserva em três partes: um mês de despesas em aplicação com resgate no mesmo dia, o dinheiro das obrigações com data em título que vence antes delas, e o restante em outra instituição. Conte, além da folha, 13º, férias, tributos, parcelas e uma rescisão. Até R$ 250 mil por banco, o CDB tem cobertura do FGC. Quem deve no cheque especial paga essa dívida antes.",
 corpo="""
## R$ 400 mil na conta corrente
Uma empresa de logística juntou R$ 400 mil em dois anos e deixou o valor na conta em que recebe dos clientes. O dono queria "ter à mão". O gerente do banco ofereceu um título com vencimento em dois anos, e um amigo sugeriu o Tesouro Direto, que usa na pessoa física.

Onde guardar a reserva da empresa, e o que ela precisa cobrir além da folha? A resposta serve a quem já tem algum dinheiro separado, de qualquer porte. Quantos dias a empresa aguenta sem receber é outra conta. Aqui o valor existe, e a decisão é onde ele fica.

## Três qualidades que não vêm juntas
Reserva é o dinheiro separado para uma despesa que não se escolheu. Para cumprir essa função, a aplicação precisa ser avaliada por três qualidades. Liquidez é a rapidez com que o valor volta para a conta. Segurança é a chance de receber tudo de volta. Rendimento é o que sobra depois do imposto.

Os produtos mais comuns combinam essas qualidades de formas diferentes. O CDB é um empréstimo ao banco, que paga uma porcentagem do CDI, taxa que acompanha a Selic. O fundo reúne o dinheiro de vários investidores, compra títulos e cobra administração. O título público é um empréstimo ao governo federal.

Quanto mais liquidez, menor tende a ser o rendimento. A saída é dar a cada parte da reserva a qualidade de que ela precisa.

## As regras que mudam com o CNPJ
O Tesouro Direto não atende empresas. O regulamento define o investidor como pessoa física, e o limite de compra é controlado por CPF (Brasil, 2024). Empresa não financeira compra título público por meio de instituição autorizada, ou por um fundo que os compre (Brasil, 2026).

A cobertura do Fundo Garantidor de Créditos, o FGC, alcança conta corrente e CDB até R$ 250 mil por CPF ou CNPJ em cada conglomerado financeiro, com teto de R$ 1 milhão a cada quatro anos. Cota de fundo fica fora dela (Fundo Garantidor de Créditos, 2026). Dois bancos do mesmo grupo contam como um. Matriz e filiais são a mesma pessoa jurídica, e convém somar os saldos de todas.

O imposto diminui com o tempo: 22,5% do rendimento até 180 dias, 20% até 360, 17,5% até 720 e 15% depois (Brasil, 2004, art. 1º). No Simples, a retenção é definitiva e não passa pela guia mensal. No Lucro Presumido e no Real, o rendimento entra na base do trimestre ou do ano, e o imposto retido é descontado do devido (Brasil, 2018, art. 858). Nos fundos, uma parte é cobrada em maio e novembro, mesmo sem resgate (Brasil, 2023, art. 17).

O IOF interage com a liquidez. Quem resgata antes de 30 dias perde uma fatia do rendimento, que começa em 96% no primeiro dia e chega a zero no trigésimo (Brasil, 2007, Anexo). A regra desestimula usar a aplicação como conta corrente.

## Quanto rende cada parte
As contas usam R$ 100 mil a 13,75% ao ano, valor da Selic em dezembro de 2026 (Banco Central do Brasil, 2026), para um CDB que pague 100% da taxa.

TAB|Rendimento de R$ 100 mil conforme o dia do resgate (em R$)|elaboração própria, com juros de 13,75% ao ano, IOF e IR (Brasil, 2004; 2007).
| Resgate em | Rendimento bruto | IOF | Imposto de renda | Líquido |
| 10 dias | 354 | 233 | 27 | 93 |
| 20 dias | 708 | 234 | 107 | 368 |
| 60 dias | 2.140 | 0 | 482 | 1.659 |
| 200 dias | 7.314 | 0 | 1.463 | 5.852 |
| 365 dias | 13.750 | 0 | 2.406 | 11.344 |

Nos primeiros dias, quase todo o rendimento vai para o imposto, que nunca alcança o valor aplicado. Em um ano, os R$ 400 mil da empresa renderiam perto de R$ 45 mil líquidos, que a conta corrente não paga.

O fundo entra na comparação pela taxa. Com administração de 0,5% ao ano, ele rende o mesmo que um CDB de 96% do CDI. Se o banco oferece à empresa 90%, o fundo ganha. Se oferece 100%, o CDB ganha. Pessoa jurídica costuma receber proposta menor do que a pessoa física, e a porcentagem é negociável.

{grafico}

AD

## O que contar além da folha
O Gráfico 1 mostra por que o dinheiro que pode sair em duas semanas quase não rende: a empresa só fica com metade do rendimento bruto por volta do vigésimo dia. Essa parte da reserva deve ser pequena. Para saber o tamanho das outras, a empresa lista o que tem data.

TAB|Como dividir a reserva de R$ 400 mil (em R$ mil)|elaboração própria, com os dados do exemplo.
| Parte | O que cobre | Valor | Onde |
| Imediata | Um mês de folha, aluguel e despesas fixas | 100 | CDB com resgate diário, no banco da empresa |
| Com data | 13º e férias (80), tributos do trimestre (25), três parcelas (15) | 120 | CDB que vença antes de cada data |
| Risco | Perda de um cliente, uma rescisão, reparo de veículo | 180 | Outro grupo financeiro ou fundo de títulos públicos |
= Total | | 400 | |

Na Tabela 2, o banco principal fica com R$ 220 mil, abaixo do limite do FGC, com folga para os rendimentos e para o saldo do dia. Se tudo permanecesse em um só banco, R$ 150 mil estariam descobertos.

A divisão se inverte quando a empresa tem dívida cara. O capital de giro de até um ano custava, em média, 25,12% ao ano em novembro de 2026 (Banco Central do Brasil, 2026). Guardar R$ 100 mil, que rendem R$ 11.344 líquidos, e dever o mesmo valor a 25,12% custa quase R$ 14 mil por ano. Nesse caso, a parte de risco paga a dívida primeiro, desde que a empresa mantenha a parte imediata e um limite de crédito contratado e não usado.

O cálculo depende da Selic, que muda em 2027. E a cobertura do FGC tem prazo: na liquidação do Banco Master, em novembro de 2025, os pagamentos começaram em 19 de janeiro de 2026, cerca de dois meses depois (Jornal do Brasil, 2026). Empresa que tinha a folha inteira ali precisou de outra fonte.

## Quando o banco para antes da empresa
Em março de 2023, a americana Roku informou que tinha cerca de US$ 487 milhões no Silicon Valley Bank, 26% do seu dinheiro, em boa parte sem seguro (Roku, 2023). O banco havia sido fechado naquele dia. Dois dias depois, o governo anunciou que todos os depositantes teriam acesso ao valor inteiro na segunda-feira (Estados Unidos, 2023). A decisão foi excepcional, e o regulamento do FGC brasileiro não prevê pagamento acima do limite.

As empresas americanas guardam mais do que guardavam. Entre 1980 e 2004, a parte do ativo mantida em caixa pelas indústrias cresceu 129%, e o estudo a explica sobretudo pela precaução, com receitas mais incertas e menos estoque (Bates; Kahle; Stulz, 2009). Lemos o resumo. A pesquisa trata do tamanho da reserva e não examina onde ela fica.

## A decisão desta semana
Guarde um mês em resgate diário, as obrigações com data em títulos que vençam antes delas e o restante fora do banco principal. O valor vai além da folha: no exemplo, R$ 120 mil tinham data marcada.

Liste as saídas de 2027 que não são mensais, com dia e valor. Peça ao banco, por escrito, a porcentagem do CDI, o prazo de resgate e o nome do grupo financeiro. Some conta corrente e CDB por grupo e compare com R$ 250 mil. Confira também as [tarifas](/artigos/tarifas-bancarias-da-empresa-o-que-pode-ser-cobrado/) do pacote que veio com a proposta. Se houver dívida, veja [como ler a proposta de renegociação](/artigos/renegociar-divida-com-banco-como-ler-a-proposta/) antes de aplicar. E projete os doze meses com o [teste de prazo e venda](/artigos/fluxo-de-caixa-projetado-um-ano/), que indica quanto a parte de risco precisa ter.
""",
 graficos=[{"titulo": "Rendimento de R$ 100 mil nos primeiros 60 dias", "sub": "Em R$, antes e depois de IOF e imposto de renda", "x": "Dias até o resgate", "eixo_x": [0, 10, 20, 30, 40, 50, 60], "eixo_y": [0, 500, 1000, 1500, 2000, 2500], "rot": ("{} dias", "R$ {}"),
  "fonte": "elaboração própria, com juros de 13,75% ao ano.", "esq": 56,
  "linhas": [("Depois de IOF e imposto", "l", [(0, 0), (5, 23), (10, 93), (15, 206), (20, 368), (25, 577), (30, 825), (45, 1241), (60, 1659)], [(30, 825, (8, 20, "start"))]),
   ("Antes dos descontos", "r", [(0, 0), (30, 1065), (60, 2140)], [(30, 1065, (-8, -8, "end"))])]}],
 refs=["BANCO CENTRAL DO BRASIL. **Sistema Gerenciador de Séries Temporais**: séries 432, 20722 e 20723. Brasília, DF, 2026. Disponível em: <https://www3.bcb.gov.br/sgspub/>. Acesso em: 31 dez. 2026.","BATES, T. W.; KAHLE, K. M.; STULZ, R. M. Why do U.S. firms hold so much more cash than they used to? **The Journal of Finance**, v. 64, n. 5, p. 1985-2021, 2009. Resumo disponível em: <https://www.nber.org/papers/w12534>. Acesso em: 31 dez. 2026.","BRASIL. **Decreto nº 6.306, de 14 de dezembro de 2007**. Regulamenta o IOF. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2007/decreto/d6306.htm>. Acesso em: 31 dez. 2026.","BRASIL. **Decreto nº 9.580, de 22 de novembro de 2018**. Regulamenta o imposto sobre a renda. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/decreto/D9580.htm>. Acesso em: 31 dez. 2026.","BRASIL. **Lei nº 11.033, de 21 de dezembro de 2004**. Altera a tributação do mercado financeiro e de capitais. Texto atualizado. Brasília, DF: Câmara dos Deputados. Disponível em: <https://www2.camara.leg.br/legin/fed/lei/2004/lei-11033-21-dezembro-2004-535177-normaatualizada-pl.html>. Acesso em: 31 dez. 2026.","BRASIL. **Lei nº 14.754, de 12 de dezembro de 2023**. Dispõe sobre a tributação de aplicações em fundos de investimento. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/lei/L14754.htm>. Acesso em: 31 dez. 2026.","BRASIL. Secretaria do Tesouro Nacional. **Regulamento do Tesouro Direto**. Brasília, DF, 11 out. 2024. Disponível em: <https://www.tesourodireto.com.br/data/files/22/C0/3B/84/205439100153F339894D49A8/REGULAMENTO_DO_TESOURO_DIRETO___11.10.2024.pdf>. Acesso em: 31 dez. 2026.","BRASIL. Secretaria do Tesouro Nacional. **Compra de títulos públicos**: perguntas frequentes. Brasília, DF, 2026. Disponível em: <https://www.gov.br/tesouronacional/pt-br/perguntas-frequentes/divida-publica/compra-de-titulos-publicos>. Acesso em: 31 dez. 2026.","ESTADOS UNIDOS. Department of the Treasury; Federal Reserve; FDIC. **Joint statement**. Washington, DC, 12 mar. 2023. Disponível em: <https://www.federalreserve.gov/newsevents/pressreleases/monetary20230312b.htm>. Acesso em: 31 dez. 2026.","FUNDO GARANTIDOR DE CRÉDITOS. **Regulamento do FGC**. São Paulo, 2026. Disponível em: <https://fgc.org.br/documents/d/asset-library-52554/regulamento-fgc>. Acesso em: 31 dez. 2026.","JORNAL DO BRASIL. **Fundo Garantidor começa a ressarcir clientes do Master**. Rio de Janeiro, jan. 2026. Disponível em: <https://www.jb.com.br/economia/2026/01/1058388-fundo-garantidor-comeca-a-ressarcir-clientes-do-master.html>. Acesso em: 31 dez. 2026.","ROKU, INC. **Current report (Form 8-K)**. Washington, DC: Securities and Exchange Commission, 10 mar. 2023. Disponível em: <https://www.sec.gov/Archives/edgar/data/1428439/000142843923000010/wk-20230310.htm>. Acesso em: 31 dez. 2026."], pitch="", msg="", chamada="",
 faq=[("Empresa pode investir no Tesouro Direto?", "Não. O regulamento do programa define o investidor como pessoa física e controla os limites por CPF (Brasil, 2024). A empresa pode comprar títulos públicos por meio de um banco ou corretora autorizada, no mercado em que as instituições negociam, com valor mínimo maior e nem sempre disponível para contas pequenas (Brasil, 2026). O caminho mais simples é um fundo que só compre títulos públicos federais. Compare a taxa de administração e o prazo de resgate. Não use o CPF do sócio para guardar dinheiro da empresa: a transferência vira retirada ou empréstimo, com efeito no imposto e na contabilidade."),
      ("O FGC cobre fundo de investimento da empresa?", "Não. A cobertura alcança depósitos e títulos emitidos por banco, como conta corrente e CDB, até R$ 250 mil por CNPJ em cada conglomerado (Fundo Garantidor de Créditos, 2026). No fundo, o dinheiro não pertence ao banco que o vende. Ele compra títulos em nome dos cotistas, e o risco é o desses títulos. Um fundo que só tem papéis do governo depende do governo; um que compra dívida de empresas depende delas. Antes de aplicar, leia na lâmina o que o fundo compra, quanto cobra e em quantos dias devolve o dinheiro. Evite, na reserva, os que podem ter queda no valor da cota."),
      ("LCI e LCA são isentas para empresa?", "Não. O tratamento favorecido desses títulos é da pessoa física. Para a empresa, o rendimento é tributado pela tabela regressiva, de 22,5% a 15%, conforme o prazo. Como eles costumam pagar uma porcentagem menor do CDI, por causa de um benefício que a empresa não tem, quase sempre perdem para um CDB do mesmo banco. Também têm prazo mínimo de resgate, o que atrapalha a reserva. Se o gerente oferecer, peça a comparação já com o imposto do CNPJ. A vantagem que resta é a cobertura do FGC, idêntica à do CDB e somada no mesmo limite."),
      ("Quais obrigações entram na conta além da folha?", "As que têm data e não aparecem todo mês: 13º e seus encargos, férias com o terço, tributos trimestrais, parcelas de dívida, seguro, licença, IPTU e manutenção programada. Some também uma rescisão provável, com multa do FGTS, porque a dispensa costuma ocorrer quando a receita diminui, e as verbas vencem em dez dias. Em negócio com estação, inclua a compra de estoque do período forte. No exemplo do artigo, as obrigações com data somam R$ 120 mil, mais do que um mês inteiro de despesas fixas. Uma lista de doze meses, revista a cada trimestre, resolve."),
      ("Devo pagar a dívida ou montar a reserva primeiro?", "Compare as duas taxas depois do imposto. Uma aplicação de R$ 100 mil a 13,75% deixa R$ 11.344 líquidos em um ano, e o capital de giro custava em média 25,12% em novembro de 2026 (Banco Central do Brasil, 2026). Cada R$ 100 mil guardados enquanto se deve o mesmo valor custam perto de R$ 14 mil por ano. Por isso, monte primeiro a parte imediata, de um mês, e use o excedente para reduzir a dívida mais cara. Mantenha as parcelas de um financiamento barato e longo. Antes de quitar, peça o valor com desconto dos juros futuros e confirme se o limite continuará disponível.")],
 fontes=[], leia=["tarifas-bancarias-da-empresa-o-que-pode-ser-cobrado", "renegociar-divida-com-banco-como-ler-a-proposta", "financiamento-ou-capital-de-giro-custo-total"],
 casos=[("Todo o dinheiro está em um banco só", "Somamos os saldos por grupo financeiro, mostramos o que passa do limite do FGC e propomos a divisão em três partes, com o prazo de cada uma.", "Olá! Li o artigo sobre a reserva da empresa. Todo o nosso dinheiro está em um banco só."),
  ("Temos reserva e também dívida", "Comparamos o custo de cada contrato com o rendimento líquido e indicamos quanto usar para quitar, sem deixar a empresa sem o mês de segurança.", "Olá! Li o artigo sobre a reserva da empresa. Temos dinheiro aplicado e dívida ao mesmo tempo."),
  ("Nunca listei as obrigações do ano", "Montamos o calendário de 13º, férias, tributos, seguros e parcelas e calculamos quanto separar por mês para que cada data chegue paga.", "Olá! Li o artigo sobre a reserva da empresa. Quero listar as obrigações do ano.")],
 venda=dict(h="R$ 150 mil estavam sem cobertura na conta da empresa", abre="A empresa de logística do exemplo tinha dinheiro, e mesmo assim corria dois riscos: um só banco e nenhuma lista das datas do ano. O gerente oferece o produto dele. Nós não vendemos aplicação e ajudamos a decidir quanto separar, em que prazo e o que negociar com o banco:",
  faz=["montamos o calendário de obrigações do ano e o valor de cada parte da reserva;", "comparamos as propostas de bancos já com IR, IOF, taxa e limite do FGC;", "negociamos tarifas, limite de crédito e dívida cara antes de aplicar o restante."],
  manda="Envie primeiro o saldo por banco e a lista de dívidas, sem senhas nem extratos completos. Depois do contato, marcamos a primeira reunião e mostramos como dividir.", prazo=None,
  msg="Olá! Li o artigo sobre a reserva da empresa. Quero decidir onde guardar e quanto separar."))
TEMA = "contabilidade-e-resultados"
OUTROS_TEMAS = ["caixa-credito-e-dividas"]
SUBTEMA = "caixa-e-controles"
AREA = "contabilidade-consultiva-e-financas"
ANCORA = "Reserva da empresa: onde guardar"
CONVITE = ("Tem dinheiro parado na conta da empresa? Diga quanto e em quantos bancos, e indicamos como dividir.", None)
CAPA = ("credito", lambda c: f'{c._pilha(260, 450, 2, c.GOLD)}{c._pilha(560, 450, 3, c.GOLD)}{c._pilha(860, 450, 5, c.GOLD)}')
