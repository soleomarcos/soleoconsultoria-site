# -*- coding: utf-8 -*-
# contas: mapa_mil/B081/contas.py, A3. Débito de R$ 60 mil compensado e não homologado; 20% de multa de mora e Selic de 13,75% ao ano constante, soma simples
ARTIGO = dict(slug="per-dcomp-compensacao-de-tributos-federais", data="2027-02-26", chip=("consult", "Créditos"), crumb="PER/DCOMP",
 title="PER/DCOMP: como compensar tributos federais sem erro",
 h1="Como usar crédito de imposto federal pelo PER/DCOMP?",
 desc="Que crédito paga qual débito, o que a lei proíbe e quanto custa se a Receita negar: R$ 60 mil compensados podem virar R$ 96.750 em três anos.",
 alt="Crédito e débito de tributos se encontrando em uma declaração",
 llms="Lei 9.430, art. 74: crédito próprio de tributo administrado pela Receita pode pagar débito próprio pela DCOMP, que extingue o débito sob condição; a Receita tem 5 anos para negar. Negada: 30 dias corridos para pagar ou apresentar manifestação de inconformidade; 20 dias úteis para recurso ao Carf. Multa de 50% derrubada pelo STF (Tema 736); ficam 20% de mora e Selic. Crédito de terceiro, título público ou ação não encerrada: não declarada.",
 curta="a empresa informa um crédito próprio, já calculado e provado, e o débito federal que quer pagar com ele. O débito é quitado na hora, sob condição: a Receita tem cinco anos para conferir. Se negar, a empresa tem 30 dias corridos para pagar com 20% de multa e Selic, ou para contestar.",
 corpo="""
## Pagou duas vezes e quer usar a diferença
Uma clínica descobriu que recolheu IRPJ em duplicidade: R$ 60 mil a mais. No mesmo mês vence um débito federal de valor parecido. Ela pode pedir o dinheiro de volta e esperar, ou usar o valor agora.

Que crédito serve, contra qual débito, e o que acontece se a Receita discordar? A questão interessa a quem pagou a mais, teve imposto retido além do devido, fechou o ano com saldo a favor ou ganhou uma ação. Para descobrir se há crédito, comece pelo artigo sobre [recuperação de tributos](/artigos/recuperacao-de-creditos-tributarios-empresas/). Aqui, o crédito já existe, e a dúvida é como usá-lo.

## Três nomes para um acerto de contas
Crédito é o que o governo deve à empresa. Débito é o que a empresa deve ao governo. Compensar é fazer os dois se anularem. O PER/DCOMP é o programa da Receita em que isso é declarado: PER, quando se pede o dinheiro; DCOMP, quando se usa o crédito para pagar.

Outra palavra decide o resto do texto. Homologar é confirmar. A DCOMP extingue o débito no dia em que é entregue, mas sob condição de a Receita confirmar depois (Brasil, 1996, art. 74, § 2º). Ela tem cinco anos para isso e, se ficar em silêncio, a compensação vale (§ 5º). Por outro lado, a declaração é confissão do débito (§ 6º). A empresa não poderá dizer, mais tarde, que não devia.

A facilidade tem uma lógica. O governo aceita o acerto sem exame prévio, e em troca a empresa assume o risco de ter errado.

## O que pode pagar o quê
TAB|Créditos e débitos na compensação federal|elaboração própria, com base em Brasil (1966, art. 170-A; 1996, arts. 74 e 74-A) e Receita Federal do Brasil (2026a).
| Situação | Pode? | Observação |
| Pagamento a mais de tributo federal | Sim | DARF localizado e declaração coerente |
| Saldo negativo de IRPJ ou CSLL | Sim | Depois de entregar a ECF, para quem está fora do Simples |
| Crédito de ação encerrada | Sim | Habilitação prévia; limite mensal a partir de R$ 10 milhões |
| Crédito de ação ainda em curso | Não | CTN, art. 170-A |
| Crédito comprado de outra empresa | Não | Considerada não declarada |
| Título público | Não | Considerada não declarada |
| Débito já inscrito na PGFN ou parcelado | Não | Resolver na própria cobrança |
| Estimativa mensal de IRPJ e CSLL | Não | Débito vedado desde 2018 |
| CBS | Por pedido separado | Sistema próprio, com análise antes do efeito |

Duas linhas da Tabela 1 são recentes. Desde março de 2026, a empresa fora do Simples precisa ter transmitido a ECF do ano anterior antes de usar boa parte dos créditos (Rota da Jurisprudência, 2026). E o saldo de PIS e Cofins pode abater a CBS por outro pedido, no qual o débito não é extinto na entrega (LegisWeb, 2026). Não conte com ele para um vencimento da mesma semana.

Nos créditos de ação judicial há dois relógios. A lei exige a primeira declaração em até cinco anos do fim do processo (Brasil, 1996, art. 74-A, § 2º). Em 2025, uma turma do STJ foi além e entendeu que os cinco anos valem para terminar de usar o crédito (Monitor Mercantil, 2025). A decisão não obriga os outros tribunais, mas convém planejar para caber no prazo menor.

AD

## Quanto custa um crédito que não existia
Suponha que os R$ 60 mil da clínica não se confirmem. A Receita descobre depois de três anos. A dívida volta com multa de mora de 20% e Selic, aqui constante em 13,75% ao ano e sem juros sobre juros: R$ 12.000 mais R$ 24.750. Total de R$ 96.750.

GRAF|Gráfico 1 – Dívida de R$ 60 mil compensada com crédito inexistente, em R$ mil, conforme o ano da negativa|Multa de mora de 20% e Selic de 13,75% ao ano, soma simples|elaboração própria, com Brasil (1996, arts. 61 e 74).
: 1 ano = 80.3 | 80,3
: 2 anos = 88.5 | 88,5
: 3 anos = 96.8 | 96,8 | *
: 4 anos = 105 | 105,0
: 5 anos = 113.3 | 113,3

O Gráfico 1 mostra que uma compensação errada funciona como um empréstimo com taxa de entrada de 20%. Negada em um ano, custa 33,75% sobre o valor. Negada em cinco, 88,75%. Não há vantagem em esperar calado: a cada ano, a conta cresce R$ 8.250.

Se parte do crédito for boa, só o restante volta. Com R$ 45 mil confirmados e R$ 15 mil recusados, a cobrança em três anos seria de R$ 24.187,50. Por isso vale separar, em declarações diferentes, o crédito seguro do discutível.

Até 2023 havia ainda uma multa de 50% sobre o débito não confirmado. O Supremo a considerou inconstitucional no Tema 736, porque pedir não é infração (Supremo Tribunal Federal, 2023). Ficou de fora quem mente: falsidade na declaração gera multa própria, calculada em dobro sobre os 75% (Brasil, 2003, art. 18). E a mentira precisa ser provada. Em junho de 2026, o Carf cancelou uma multa desse tipo, de mais de R$ 190 milhões, por falta de prova de intenção, embora tenha mantido a recusa dos créditos (Carf, 2026a).

## Depois do despacho, um relógio de 30 dias
Negada a compensação, a empresa tem 30 dias corridos para pagar ou apresentar a manifestação de inconformidade, nome da defesa contra essa decisão. Ela suspende a cobrança. Se for recusada, o recurso ao Carf tem outro prazo, de 20 dias úteis (Receita Federal do Brasil, 2026b, itens 13 e 14). Confundir os dois é um erro caro, porque os prazos de defesa de outros autos mudaram em 2026 e este não.

O erro mais comum está na conversa entre declarações. A empresa pagou a mais, mas a DCTF ainda informa o valor cheio como devido, e o sistema não encontra sobra. Corrija a DCTF antes de enviar a DCOMP. Depois do despacho, retificar não basta: é preciso provar o erro com a contabilidade (Carf, 2026b, Súmula 164). Engano de preenchimento na própria DCOMP ainda pode ser demonstrado (Súmula 168).

Quando a compensação é tratada como não declarada, nada disso se aplica. Não há manifestação com suspensão, e o débito segue em aberto desde o vencimento. É o que ocorre com crédito de terceiros.

## Espanha decide antes, o Brasil decide depois
Na Espanha, o contribuinte pede a compensação, e a agência tem seis meses para responder. O débito só se extingue com a concordância, e a recusa abre novo prazo de pagamento (Espanha, 2026). O empresário brasileiro ganha rapidez e fica anos com uma dúvida aberta no balanço.

A espera também custa. Na África do Sul, atrasos na devolução do IVA reduziram o investimento, sobretudo nas empresas pequenas (Brusco; Piek; Velayudhan, 2024). Lemos o resumo. Isso ajuda a entender por que tantos preferem compensar a pedir restituição, mesmo com o risco.

## A decisão da clínica
Com DARF duplicado, contabilidade e DCTF coerentes, a clínica deve compensar: o crédito é próprio, federal e fácil de provar. Se a tese fosse discutível, o caminho prudente seria pedir a restituição ou aguardar a ação, porque o imposto do mês estaria pago.

Antes de transmitir, reúna o comprovante do pagamento, a memória do cálculo, a declaração que mostra o valor correto e o recibo da ECF. Anote no calendário a data em que se completam cinco anos e consulte a caixa postal do e-CAC toda semana. Guarde a pasta até lá. Se já existe dívida inscrita, a compensação não serve, e vale comparar com a [transação da PGFN](/artigos/transacao-pgfn-divida-ativa-desconto/).
""",
 graficos=[], refs=["BRASIL. **Lei nº 5.172, de 25 de outubro de 1966**. Código Tributário Nacional. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l5172compilado.htm>. Acesso em: 1º jan. 2027.", "BRASIL. **Lei nº 9.430, de 27 de dezembro de 1996**. Dispõe sobre a legislação tributária federal. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l9430compilada.htm>. Acesso em: 1º jan. 2027.", "BRASIL. **Lei nº 10.833, de 29 de dezembro de 2003**. Altera a legislação tributária federal. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/2003/l10.833.htm>. Acesso em: 1º jan. 2027.", "BRUSCO, G.; PIEK, M.; VELAYUDHAN, T. **Wait no more**: how the administration of VAT refunds impacts firm behaviour. Helsinque: UNU-WIDER, 2024. (WIDER Working Paper, 2024/58). Resumo disponível em: <https://ideas.repec.org/p/unu/wpaper/wp-2024-58.html>. Acesso em: 1º jan. 2027.", "CARF. Conselho Administrativo de Recursos Fiscais. **Acórdão nº 3402-013.231**. Processo nº 13074.723971/2022-23. Brasília, DF, 2026a. Notícia da decisão. Disponível em: <https://rotadajurisprudencia.com.br/2026/06/carf-cancela-multa-isolada-por-falta-de-prova-de-dolo-em-compensacao-nao-homologada/>. Acesso em: 1º jan. 2027.", "CARF. Conselho Administrativo de Recursos Fiscais. **Súmulas CARF**: matérias comuns às turmas da Câmara Superior. Brasília, DF, 2026b. Disponível em: <https://www.gov.br/carf/pt-br/jurisprudencia/sumulas-carf/pleno>. Acesso em: 1º jan. 2027.", "ESPANHA. Agencia Tributaria. **Compensación a instancia del obligado**. Madri, 2026. Disponível em: <https://sede.agenciatributaria.gob.es/Sede/procedimientos/RC01.shtml>. Acesso em: 1º jan. 2027.", "LEGISWEB. **Reforma Tributária**: Receita Federal cria o PUC (Pedido de Utilização de Crédito) para abatimento de débitos da CBS. Dez. 2026. Disponível em: <https://www.legisweb.com.br/noticia/?id=35200>. Acesso em: 1º jan. 2027.", "MONITOR MERCANTIL. **STJ firma entendimento sobre prazo de cinco anos para compensação tributária**. Rio de Janeiro, 5 jun. 2025. Disponível em: <https://monitormercantil.com.br/stj-firma-entendimento-sobre-prazo-de-cinco-anos-para-compensacao-tributaria/>. Acesso em: 1º jan. 2027.", "RECEITA FEDERAL DO BRASIL. **Meios para solicitar ou compensar cada tipo de crédito**. Brasília, DF, 2026a. Disponível em: <https://www.gov.br/receitafederal/pt-br/assuntos/orientacao-tributaria/restituicao-ressarcimento-reembolso-e-compensacao/meios-para-solicitar-ou-compensar-cada-tipo-de-credito>. Acesso em: 1º jan. 2027.", "RECEITA FEDERAL DO BRASIL. **Perguntas e respostas**: prazos processuais, Lei Complementar nº 227/2026. Brasília, DF, 2026b. Disponível em: <https://www.gov.br/receitafederal/pt-br/centrais-de-conteudo/publicacoes/perguntas-e-respostas/piloto-da-reforma-tributaria/perguntas-e-respostas-prazos-processuais-v2-final.pdf>. Acesso em: 1º jan. 2027.", "ROTA DA JURISPRUDÊNCIA. **Receita Federal redefine critérios para ressarcimento e compensação em nova instrução normativa**. 2026. Disponível em: <https://rotadajurisprudencia.com.br/2026/03/receita-federal-redefine-criterios-para-ressarcimento-e-compensacao-em-nova-instrucao-normativa/>. Acesso em: 1º jan. 2027.", "SUPREMO TRIBUNAL FEDERAL. **Recurso Extraordinário nº 796.939/RS** (Tema 736) e ADI nº 4.905. Plenário, mar. 2023. Comentário de Machado Meyer Advogados. Disponível em: <https://www.machadomeyer.com.br/inteligencia-juridica/tributario/multa-de-50-sobre-compensacao-tributaria-nao-homologada-e-inconstitucional>. Acesso em: 1º jan. 2027."], pitch="", msg="", chamada="",
 faq=[("Qual a diferença entre restituição e compensação?", "Na restituição, a empresa pede o dinheiro de volta e continua pagando os impostos do mês normalmente. Na compensação, usa o crédito para quitar um débito e não desembolsa. A restituição é mais lenta, mas não cria dívida se for negada: a empresa apenas deixa de receber. A compensação dá alívio imediato ao caixa e traz o risco da cobrança com multa e Selic se o crédito não for aceito. Com crédito claro e débito próximo, compensar costuma ser melhor. Com crédito que depende de interpretação, o pedido de restituição protege mais. Os dois são feitos no mesmo programa."),
      ("Empresa do Simples pode usar o PER/DCOMP?", "Pagamento a mais no DAS tem caminho próprio: a compensação é feita no Portal do Simples Nacional, entre tributos do mesmo tipo e do mesmo governo. Um crédito de DAS não paga contribuição sobre a folha, por exemplo. Já os valores federais recolhidos fora do DAS, como um DARF pago em duplicidade, seguem as regras gerais da Receita. Antes de enviar qualquer pedido, confira se o PGDAS-D do mês está certo, porque a sobra só aparece quando o valor declarado é menor do que o valor pago. Retificar a apuração vem primeiro; o pedido vem depois."),
      ("Posso comprar crédito de outra empresa para pagar meus impostos?", "Na compensação federal, não. A lei trata como não declarada a compensação feita com crédito de terceiro, com título público ou com decisão judicial ainda sujeita a recurso. Na prática, o imposto continua em aberto desde o vencimento, a defesa não suspende a cobrança e ainda existe multa isolada. Desconfie de oferta com desconto sobre o imposto do mês e pedido de senha ou procuração eletrônica. Situação diferente é comprar a empresa que tem o crédito ou incorporá-la, operação societária com regras próprias. Nesse caso, a análise começa pela razão do negócio e pela origem do crédito."),
      ("Como acompanho se a Receita aceitou a compensação?", "Pelo e-CAC, na consulta do processamento do PER/DCOMP, que mostra se a declaração está em análise, homologada ou com pendência. Avisos de inconsistência chegam pela caixa postal eletrônica antes da decisão, e alguns permitem corrigir a declaração nessa fase. Escolha uma pessoa responsável por abrir a caixa postal, porque a ciência pode ser considerada feita mesmo sem leitura. Se nada acontecer em cinco anos da entrega, a compensação vale por falta de resposta. Até essa data, guarde comprovantes, cálculo e recibos na mesma pasta, com o número da declaração no nome do arquivo."),
      ("Compensei e percebi o erro antes da Receita. O que faço?", "Enquanto a declaração estiver pendente de decisão, em regra é possível retificá-la ou pedir o cancelamento, conforme o tipo de erro. Aumentar o débito compensado costuma exigir nova declaração. Se o crédito não existia, cancele e pague o débito com os acréscimos de atraso. Isso interrompe a Selic e evita um despacho negativo no histórico. Se só parte do crédito estava errada, corrija o valor e pague a diferença. Faça a conta do atraso no dia do pagamento, pelo programa da Receita, e guarde a explicação do engano, que mostra boa-fé se houver pergunta mais tarde.")],
 fontes=[], leia=["recuperacao-de-creditos-tributarios-empresas", "transacao-pgfn-divida-ativa-desconto", "credito-de-cbs-e-ibs-como-funciona"],
 casos=[("Tenho crédito e nunca usei", "Conferimos origem, valor, prazo e declarações e dizemos se o melhor é compensar, pedir de volta ou corrigir algo antes.", "Olá! Li o artigo sobre PER/DCOMP. Tenho um crédito federal e quero usar."),
  ("A Receita negou minha compensação", "Lemos o despacho, localizamos a divergência e preparamos a defesa ou o pagamento dentro dos 30 dias corridos previstos na regra.", "Olá! Li o artigo sobre PER/DCOMP. Minha compensação foi negada."),
  ("Tenho compensações antigas em aberto", "Listamos as declarações ainda sujeitas a exame, medimos o risco de cada crédito e mostramos quanto custaria corrigir cada uma hoje.", "Olá! Li o artigo sobre PER/DCOMP. Quero revisar compensações já enviadas.")],
 venda=dict(h="Um crédito errado de R$ 60 mil volta como R$ 96.750", abre="A clínica do exemplo tem um crédito simples e, mesmo assim, perderia a discussão se a DCTF continuasse com o valor antigo. Conferir as declarações antes do envio custa horas. Depois do despacho, custa prova contábil, defesa e anos de Selic. Nosso trabalho é fazer essa conferência e escolher o caminho de cada crédito:",
  faz=["comparamos pagamento, DCTF, ECF e contabilidade para confirmar o valor;", "separamos crédito seguro de crédito discutível e definimos o uso de cada um;", "preparamos a declaração, a pasta de provas e a agenda de prazos."],
  manda="Conte que tributo foi pago a mais, em que ano e o valor aproximado. Senha e certificado digital não são necessários nessa etapa.", prazo=None,
  msg="Olá! Li o artigo sobre compensação pelo PER/DCOMP. Meu crédito é de "))
TEMA = "credito-e-nota-fiscal"
OUTROS_TEMAS = ["contabilidade-e-resultados"]
SUBTEMA = "credito-de-imposto"
AREA = "consultoria-tributaria"
ANCORA = "compensação pelo PER/DCOMP"
CONVITE = ("Pagou imposto federal a mais? Diga o tributo, o ano e o valor, e indicamos o caminho.", None)
CAPA = ("consult", lambda c: f'{c.coin(260, 310, 105, "R$")}{c.arrow(410, 310, 540, 310)}{c.doc(600, 130, 250, 360, 7)}{c.coin(980, 310, 80, "ok", fs=54)}')
