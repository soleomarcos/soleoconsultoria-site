# -*- coding: utf-8 -*-
ARTIGO = dict(slug="juros-sobre-juros-capitalizacao-diaria-no-contrato", data="2027-01-29", chip=("credito", "Bancos"), crumb="Juros sobre juros no contrato",
 title="Juros sobre juros no contrato: como achar a capitalização",
 h1="Juros sobre juros: três contas para descobrir a capitalização no contrato da empresa",
 desc="A taxa de 3% ao mês vira 36%, 42,58% ou 43,31% ao ano, conforme a capitalização. Três contas mostram qual delas está no contrato da sua empresa.",
 alt="Contrato com três moedas de tamanho crescente que representam taxas de juros",
 llms="capitalização de juros em contrato bancário de empresa: teste das doze vezes, teste da taxa anual e teste diário; Súmulas 539 e 541 do STJ, ADI 2.316 do STF, Lei 10.931/2004, art. 28, Tema 1.474 do STJ pendente; R$ 100 mil a 3% ao mês por 12 meses: R$ 36.000, R$ 42.576 e R$ 43.307 de juros.",
 curta="juro sobre juro é permitido em contrato com banco quando está escrito de forma clara. Para achá-lo, multiplique a taxa mensal por doze. Se a taxa anual do contrato for maior, há capitalização. Depois eleve a taxa mensal a doze meses: se a anual ainda for maior, a capitalização pode ser diária. Em R$ 100 mil a 3% ao mês, passar de mensal para diária custa R$ 731 em um ano.",
 corpo="""
## Um contrato, três taxas
Um atacadista de bebidas tomou R$ 100 mil para pagar em uma única parcela, doze meses depois. O gerente falou em 3% ao mês. O contrato traz também 43,31% ao ano e uma linha miúda: “juros capitalizados diariamente”. O financeiro esperava dever R$ 136 mil no vencimento e recebeu a previsão de R$ 143.307.

De onde vieram os R$ 7.307, e o banco podia cobrar isso? A dúvida é de qualquer empresa com empréstimo de parcela única, cheque especial, conta garantida ou parcela atrasada, porque é nesses casos que o juro não pago entra na dívida e passa a render.

## O que significa capitalizar
**Capitalizar** é somar o juro vencido à dívida, para que o juro seguinte incida sobre o total. No juro simples, os 3% sempre recaem sobre os R$ 100 mil. Com capitalização mensal, no segundo mês eles recaem sobre R$ 103 mil. Com a diária, a soma acontece todo dia, e a dívida cresce um pouco mais depressa.

Duas expressões costumam vir com isso. **Taxa nominal** é a que o banco anuncia antes de capitalizar. **Taxa efetiva** é a que resulta depois de todas as somas. Um contrato que informa 3% ao mês nominais, com capitalização diária, cobra na realidade 3,04% ao mês.

Quem paga a parcela em dia, em empréstimo de parcelas mensais, quase não sente a diferença, já que o juro do mês é quitado antes de virar dívida. O efeito aparece quando o prazo corre sem pagamento.

## Quando o juro sobre juro é permitido
A regra geral brasileira é antiga e restritiva. A Lei da Usura, de 1933, proíbe contar juro sobre juro, com exceção para a soma anual em conta corrente (Brasil, 1933, art. 4º). Os bancos têm autorização própria. O Supremo Tribunal Federal confirmou, em 2024, a validade da medida provisória que permite a eles capitalizar em período menor do que um ano (Migalhas, 2024).

A autorização tem uma condição: precisa estar no contrato. O Superior Tribunal de Justiça a resume na Súmula 539, que exige acordo expresso em contrato assinado a partir de 31 de março de 2000 (Brasil, STJ, Súmula 539). A Cédula de Crédito Bancário, título que documenta boa parte dos empréstimos a empresas, segue a mesma ideia: a lei deixa as partes combinarem a capitalização, os critérios e a periodicidade (Brasil, 2004, art. 28, § 1º, I).

O que conta como “expresso”? Basta que a taxa anual impressa seja superior a doze vezes a mensal (Brasil, STJ, Súmula 541). A consequência é prática. O contrato pode capitalizar sem usar a palavra, e quem procura só o termo “capitalização” não a encontra.

Desde 30 de agosto de 2024, a Lei da Usura também deixou de valer para obrigações contratadas entre pessoas jurídicas (Brasil, 2024, art. 3º). Um fornecedor pode, portanto, combinar juro sobre juro com o cliente empresa, desde que escreva.

## As três contas, com o contrato aberto
Você precisa de duas informações, a taxa ao mês e a taxa ao ano. Elas costumam estar no quadro-resumo da primeira página.

1. **Multiplique a taxa mensal por doze.** Três por cento vezes doze dá 36%. Se o contrato informa esse número, o juro é simples. Se informa mais, há capitalização, e a Súmula 541 a considera combinada.
2. **Capitalize a taxa mensal por doze meses.** Na planilha, a fórmula é =(1+3%)^12-1, e o resultado é 42,58%. Se a taxa anual do contrato for igual, a soma é mensal.
3. **Refaça por dia.** Divida 3% por 30 e use =(1+0,1%)^360-1. O resultado é 43,31%. Se o contrato bate com esse número, a soma é diária. Procure então a taxa ao dia no quadro ou na cláusula de juros.

TAB|A mesma taxa mensal em três formas de contar (% ao ano)|elaboração própria, com mês de 30 dias e ano de 360 dias.
| Taxa ao mês | Simples | Capitalização mensal | Capitalização diária |
| 2% | 24,00 | 26,82 | 27,11 |
| 3% | 36,00 | 42,58 | 43,31 |
| 8% | 96,00 | 151,82 | 160,84 |

O contrato do atacadista passou nas duas primeiras contas e bateu com a terceira. Uma taxa anual que não coincide com nenhuma coluna pede atenção. Pode haver ano de 365 dias, tarifa embutida ou erro, e o banco deve explicar.

## Quanto cada forma custa em reais
Antes de brigar pela capitalização, meça quanto ela pesa.

GRAF|Gráfico 1 – A maior diferença está entre o juro simples e o mensal|Juros de R$ 100 mil a 3% ao mês, pagos em uma parcela depois de 12 meses, em reais|elaboração própria, com as premissas da Tabela 1.
: Simples = 36000 | 36.000
: Capitalização mensal = 42576 | 42.576
: Capitalização diária = 43307 | 43.307 | *

O Gráfico 1 separa duas discussões que costumam vir misturadas. Passar do juro simples ao mensal acrescenta R$ 6.576. Passar do mensal ao diário acrescenta R$ 731. Quem consegue provar que nada foi combinado discute o valor maior. Quem reclama só da contagem diária discute o menor. No primeiro mês, essa diferença seria de R$ 44.

AD

A proporção muda com a taxa. A 8% ao mês, faixa de linhas rotativas, a contagem diária acrescenta nove pontos à taxa anual. Por isso o cheque especial e a conta garantida merecem a conferência antes do empréstimo de parcelas fixas.

## O contrato diz “diária” e não informa a taxa ao dia
Esse é o ponto ainda aberto nos tribunais. Em 2020, a Segunda Seção do Superior Tribunal de Justiça decidiu, em um caso de consumidor, que o banco precisa informar a taxa diária, porque sem ela o cliente não consegue prever quanto vai dever (Brasil, 2020). Em maio de 2026, a Quarta Turma entendeu que a falta desse número não troca a capitalização por juro simples, se ela foi combinada e as taxas mensal e anual estão no contrato (Brasil, 2026a).

O próprio tribunal reconheceu a divergência. Vai decidir a questão no Tema 1.474, com efeito para todos os processos iguais, e suspendeu os recursos que chegaram a ele sobre o assunto (Brasil, 2026b). Até lá, uma ação baseada só nesse argumento pode demorar e terminar em qualquer dos dois sentidos. A empresa tem ainda uma dificuldade a mais, pois a proteção do consumidor nem sempre se aplica a crédito usado na atividade.

A Alemanha segue caminho contrário. Lá é nulo o acordo prévio para que juros vencidos rendam juros, com exceção de depósitos bancários e poucos outros casos (Alemanha, BGB, § 248). Entre comerciantes com conta corrente, o saldo apurado pode render, ainda que inclua juros (Alemanha, HGB, § 355). O empresário alemão parte da proibição e procura a exceção. O brasileiro, diante de um banco, parte da permissão e verifica se ela foi escrita.

A clareza da informação tem peso porque o erro de cálculo é comum. Em amostra representativa da população dos Estados Unidos, cerca de um terço das pessoas tratou juro composto como se fosse simples (Levy; Tasoff, 2016). O estudo é com famílias, e o financeiro de uma empresa tende a errar menos, mas a conta de cabeça do gerente e a do sócio costuma ser justamente “três vezes doze”.

## O que fazer com o resultado
Juro sobre juro em banco é legal quando o contrato mostra, e as três contas dizem se ele mostra. A partir delas, há três destinos possíveis.

- **A taxa anual bate com a conta mensal ou diária e está impressa.** A cobrança está combinada. O esforço rende mais na redução da taxa, como explicamos em [juros abusivos e taxa média](/artigos/juros-abusivos-taxa-media-do-banco-central-empresa/), ou na [quitação antecipada](/artigos/quitar-emprestimo-antes-abatimento-de-juros-empresa/).
- **O contrato só informa a taxa mensal, e a cobrança é composta.** Peça ao banco a planilha de cálculo. A lei obriga o credor da cédula a apresentar a dívida com clareza, com juros, critérios e capitalização (Brasil, 2004, art. 28, § 2º).
- **O credor não é banco.** Procure a cláusula expressa e a data do contrato, porque a regra mudou em agosto de 2024.

Se o banco levar à Justiça uma cobrança acima do que o contrato permite, a lei prevê devolução em dobro do que foi cobrado a mais (Brasil, 2004, art. 28, § 3º). Vale guardar a planilha desde já. A conferência das demais tarifas e lançamentos está em [tarifas bancárias da empresa](/artigos/tarifas-bancarias-da-empresa-o-que-pode-ser-cobrado/).
""",
 refs=["ALEMANHA. **Bürgerliches Gesetzbuch (BGB)**, § 248, Zinseszinsen. Berlim: Bundesministerium der Justiz. Disponível em: <https://www.gesetze-im-internet.de/bgb/__248.html>. Acesso em: 31 dez. 2026.", "ALEMANHA. **Handelsgesetzbuch (HGB)**, § 355, Laufende Rechnung, Kontokorrent. Berlim: Bundesministerium der Justiz. Disponível em: <https://www.gesetze-im-internet.de/hgb/__355.html>. Acesso em: 31 dez. 2026.", "BRASIL. **Decreto nº 22.626, de 7 de abril de 1933**. Dispõe sobre os juros nos contratos. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/decreto/d22626.htm>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei nº 10.931, de 2 de agosto de 2004**. Dispõe, entre outros temas, sobre a Cédula de Crédito Bancário. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2004/lei/l10.931.htm>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei nº 14.905, de 28 de junho de 2024**. Altera o Código Civil quanto a atualização monetária e juros. Brasília, DF: Senado Federal. Disponível em: <https://legis.senado.leg.br/norma/38672088/publicacao/38672548>. Acesso em: 31 dez. 2026.", "BRASIL. Superior Tribunal de Justiça. Segunda Seção. **REsp nº 1.826.463/SC**. Dever de informar a taxa diária na capitalização de juros. 14 out. 2020. Resumo do julgado. Disponível em: <https://juris.damasio.com.br/jurisprudencia/julgado/682/dever-da-instituicao-financeira-de-informar-ao-consumidor-a-taxa-diaria-na-capitalizacao-de-juros>. Acesso em: 31 dez. 2026.", "BRASIL. Superior Tribunal de Justiça. Quarta Turma. **REsp nº 2.227.062/RS**. Falta de menção à taxa diária em contrato bancário. 12 maio 2026a. Notícia do julgamento. Disponível em: <https://www.lex.com.br/falta-de-mencao-a-taxa-diaria-em-contrato-bancario-nao-autoriza-substituir-capitalizacao-por-juros-simples/>. Acesso em: 31 dez. 2026.", "BRASIL. Superior Tribunal de Justiça. **Repetitivo vai definir exigência de previsão expressa da taxa diária de juros em contrato bancário** (Tema 1.474). 19 out. 2026b. Disponível em: <https://www.stj.jus.br/sites/portalp/Paginas/Comunicacao/Noticias/2026/19102026-Repetitivo-vai-definir-exigencia-de-previsao-expressa-da-taxa-diaria-de-juros-em-contrato-bancario.aspx>. Acesso em: 31 dez. 2026.", "BRASIL. Superior Tribunal de Justiça. **Súmula nº 539**. Capitalização de juros com periodicidade inferior à anual. Disponível em: <https://scon.stj.jus.br/SCON/sumstj/doc.jsp?sumula=539>. Acesso em: 31 dez. 2026.", "BRASIL. Superior Tribunal de Justiça. **Súmula nº 541**. Taxa anual superior ao duodécuplo da mensal. Disponível em: <https://www.legjur.com/sumula/stj/541>. Acesso em: 31 dez. 2026.", "LEVY, M.; TASOFF, J. Exponential-growth bias and life-cycle consumption. **Journal of the European Economic Association**, v. 14, n. 3, p. 545-583, 2016. Disponível em: <https://researchonline.lse.ac.uk/id/eprint/102087>. Acesso em: 31 dez. 2026.", "MIGALHAS. **STF valida capitalização mensal de juros em contratos bancários**. 1 jul. 2024. Disponível em: <https://www.migalhas.com.br/quentes/410366/stf-valida-capitalizacao-mensal-de-juros-em-contratos-bancarios>. Acesso em: 31 dez. 2026."],
 casos=[
  ("A taxa anual não bate com doze vezes a mensal", "Fazemos as três contas com o seu contrato, identificamos o tipo de capitalização e dizemos se ela está escrita como a lei exige.", "Olá! A taxa anual do meu contrato não bate com a mensal e quero entender a cobrança."),
  ("O limite da conta cresce mesmo com depósitos", "Refazemos o saldo dia a dia, separamos juros, imposto e tarifa e mostramos quanto vem da capitalização e quanto vem do uso do limite.", "Olá! A dívida do limite da conta da empresa não para de crescer e quero uma conferência."),
  ("O fornecedor cobra juros sobre a parcela atrasada", "Lemos o pedido, a nota e o contrato para verificar se houve acordo de juro composto e qual é o valor que a empresa realmente deve.", "Olá! Um fornecedor está cobrando juros sobre juros e quero saber quanto devo de fato."),
 ],
 venda=dict(h="R$ 6.576 separam o juro simples do composto",
  abre="Essa é a diferença em R$ 100 mil no prazo de um ano. Se o contrato não autoriza a cobrança composta, há valor a discutir. Se autoriza, insistir no tema gasta tempo que a negociação da taxa aproveitaria melhor. Para saber em qual situação a empresa está, nós cuidamos de:",
  faz=["fazer as três contas em todos os contratos em aberto;", "pedir ao banco a planilha com juros, critérios e periodicidade;", "negociar a taxa ou preparar a defesa, conforme o que o contrato disser."],
  manda="Você envia os contratos com o quadro-resumo e o último extrato da dívida.",
  prazo=None, msg="Olá! Li o artigo sobre juros sobre juros e quero conferir os contratos da empresa."),
 pitch="Conferimos se a capitalização está escrita no contrato e quanto ela custa.",
 msg="Olá! Li o artigo sobre juros sobre juros e quero conferir os contratos da empresa.",
 chamada="Informe a taxa ao mês, a taxa ao ano e o tipo de empréstimo.",
 faq=[
  ("Anatocismo e capitalização são a mesma coisa?", "No uso diário, sim. Anatocismo é o nome jurídico antigo para a cobrança de juro sobre juro vencido e não pago. Capitalização é o termo usado em contratos e nas súmulas do Superior Tribunal de Justiça. Alguns autores separam os dois e dizem que só há anatocismo quando o juro em atraso é somado à dívida. A distinção interessa ao perito. Para quem lê o contrato, o que resolve é verificar a taxa anual e a cláusula de periodicidade, porque os tribunais decidem com base nelas."),
  ("A Tabela Price cobra juro sobre juro?", "Depende da prova em cada contrato. Quando a parcela é paga em dia, ela cobre todo o juro do mês, e nada é somado à dívida. Há quem sustente que a própria fórmula de cálculo é composta. O Superior Tribunal de Justiça não deu resposta única e deixou a verificação para a perícia. Em empréstimo bancário com capitalização combinada, a discussão perde utilidade prática, porque a cobrança estaria autorizada de qualquer modo. Em venda parcelada por empresa que não é banco, ela pode ter efeito."),
  ("Quanto custa a capitalização diária em um empréstimo parcelado?", "Pouco, se as parcelas são mensais e pagas em dia. O juro acumulado dia a dia dentro do mês é quitado na data da parcela. Uma taxa nominal de 3% ao mês passa a 3,04% efetivos. Sobre um saldo de R$ 100 mil, são R$ 44 no mês. O valor cresce quando há atraso, porque o saldo não pago continua somando juros todos os dias, além da multa e dos encargos de mora. Compare o custo com o da perícia antes de abrir uma discussão judicial."),
  ("Posso pedir a troca para juros simples na renegociação?", "Pode pedir, e o banco dificilmente aceitará com esse nome. O caminho mais produtivo é negociar o resultado: valor total a pagar, quantidade de parcelas e taxa efetiva anual. Se o banco reduzir a taxa, o efeito pode ser igual ou melhor. No exemplo de R$ 100 mil por um ano, juro composto de 2,6% ao mês custa cerca de R$ 36 mil, o mesmo que 3% de juro simples. Leve essa conta pronta e peça que a taxa ao dia, ao mês e ao ano apareçam no novo contrato."),
 ],
 fontes=[], leia=["tabela-price-sac-ou-parcela-unica-juros-total", "juros-abusivos-taxa-media-do-banco-central-empresa", "renegociar-divida-com-banco-como-ler-a-proposta"])
TEMA = "caixa-credito-e-dividas"
OUTROS_TEMAS = []
SUBTEMA = "banco-e-credito"
AREA = "reestruturacao-e-credito"
ANCORA = "Juros sobre juros: três contas no contrato"
CONVITE = ("A taxa anual do contrato não bate com a mensal? Envie o quadro-resumo, e fazemos as três contas.", None)
CAPA = ("credito", lambda c: f'{c.doc(190, 140, 260, 360, 8)}{c.coin(560, 400, 62, "36", fs=54)}{c.coin(740, 350, 88, "42", fs=78)}{c.coin(980, 300, 122, "43%", fs=78)}')
