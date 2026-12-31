# -*- coding: utf-8 -*-
ARTIGO = dict(slug="juros-de-mora-multa-e-correcao-boleto-atrasado", data="2027-01-29", chip=("credito", "Cobrança"), crumb="Juros de boleto atrasado",
 title="Boleto atrasado: juros, multa e correção sem contrato",
 h1="Juros de mora, multa e correção no boleto atrasado: qual taxa usar quando o contrato não diz",
 desc="Um boleto de R$ 18.500 pago com três meses de atraso rende R$ 737 ou R$ 2.960 de encargos, conforme o contrato. Veja a conta e a taxa legal de 2026.",
 alt="Boleto vencido ao lado de calendário e de uma pilha de moedas que cresce",
 llms="encargos de boleto atrasado entre empresas: sem contrato, IPCA (Código Civil, art. 389) mais taxa legal (art. 406, Selic menos IPCA, Resolução CMN 5.171/2024), sem multa; exemplo de R$ 18.500 por três meses: R$ 737,62 contra R$ 2.960 com multa de 10% e juros de 2% ao mês; Lei 14.905/2024, art. 3º.",
 curta="sem contrato, a lei permite cobrar a correção pelo IPCA e os juros da taxa legal, publicada todo mês pelo Banco Central. Multa, só se foi combinada. Em um boleto de R$ 18.500 com três meses de atraso, isso dá R$ 737,62. Com multa de 10% e juros de 2% ao mês no contrato, daria R$ 2.960. Entre empresas, essa combinação é válida, com os limites do Código Civil.",
 corpo="""
## A mesma fatura, dois valores
Uma metalúrgica vendeu R$ 18.500 em peças, com vencimento em 31 de agosto de 2026. O cliente pagou em 30 de novembro. O sistema da metalúrgica soma 2% de multa e 1% de juros por mês em qualquer boleto, e a cobrança saiu com R$ 925 a mais. O comprador respondeu que nunca assinou nada com esses percentuais.

Ele tem razão? Quanto a metalúrgica pode cobrar quando o contrato não diz, e quanto poderia cobrar se dissesse?

A dúvida é de quem vende a prazo e de quem recebe uma cobrança inflada. O programa de emissão de boletos preenche os encargos automaticamente, e poucos conferem se existe um acordo por trás do número.

## Três cobranças com funções diferentes
**Correção monetária** repõe o que a inflação tirou do dinheiro. Não é ganho. **Juros de mora** compensam o tempo em que o credor ficou sem receber. **Multa** é a punição combinada para o caso de atraso, com valor fixo, que não cresce com os dias.

As três podem ser somadas, porque cada uma cobre uma coisa. O erro comum é tratá-las como um pacote que nasce com o boleto. Só as duas primeiras vêm da lei. A terceira depende de acordo.

O atraso, chamado **mora**, começa sozinho no dia seguinte ao vencimento quando a data estava marcada (Brasil, 2002, art. 397). Aviso e protesto ajudam na prova e na pressão, mas não são condição para os juros correrem.

## A regra de quem não combinou nada
Desde 30 de agosto de 2024, o Código Civil traz uma resposta completa. Se as partes não escolheram índice, a correção segue o IPCA (Brasil, 2002, art. 389, parágrafo único). Se não escolheram juros, vale a **taxa legal**, que é a Selic menos o IPCA, nunca abaixo de zero (Brasil, 2002, art. 406, §§ 1º a 3º).

O Banco Central calcula e divulga essa taxa todo mês, com os dados do mês anterior. Os meses são somados, sem juro sobre juro, e as frações contam por dia corrido (Conselho Monetário Nacional, 2024). Há uma ferramenta pública de simulação no site do órgão, exigida pela própria lei (Brasil, 2024, art. 4º).

A lógica é separar inflação e juro. A Selic já embute uma expectativa de inflação. Cobrar Selic e IPCA cheios contaria a mesma perda duas vezes, e por isso a lei desconta um do outro.

Para dívidas anteriores à mudança, o Superior Tribunal de Justiça decidiu que se aplica a Selic, no lugar do antigo 1% ao mês mais índice (Migalhas, 2025). O velho costume de cobrar “1% porque a lei manda” não tem mais apoio em nenhum dos dois períodos.

GRAF|Gráfico 1 – A taxa legal só passou de 1% em dois meses de 2026|Taxa legal de cada mês, em % ao mês|elaboração própria, com Banco Central do Brasil (2026), série 29543.
: Janeiro = 0.97 | 0,97
: Fevereiro = 0.96 | 0,96
: Março = 0.16 | 0,16
: Abril = 0.77 | 0,77
: Maio = 0.20 | 0,20
: Junho = 0.45 | 0,45
: Julho = 0.71 | 0,71
: Agosto = 1.15 | 1,15 | *
: Setembro = 1.50 | 1,50 | *
: Outubro = 0.38 | 0,38
: Novembro = 0.75 | 0,75
: Dezembro = 0.75 | 0,75

O Gráfico 1 explica por que não dá para usar um percentual fixo. A taxa varia conforme a inflação do mês anterior: quando o IPCA cai, ela sobe. A soma de 2026 foi de 8,74%, menos do que os 12% de quem cobra 1% ao mês.

AD

## Quatro contratos para o mesmo boleto
Voltemos à metalúrgica. Entre 31 de agosto e 30 de novembro, o IPCA acumulou 1,32% e a taxa legal somou 2,63%.

1. **Correção.** R$ 18.500 vezes 1,3246% dá R$ 245,05. A dívida vai a R$ 18.745,05.
2. **Juros.** R$ 18.745,05 vezes 2,6277% dá R$ 492,57.
3. **Multa.** Não há, porque ninguém a combinou.

TAB|Encargos de um boleto de R$ 18.500 pago com três meses de atraso (em R$)|elaboração própria, com Brasil (2002) e Banco Central do Brasil (2026). As três últimas linhas não incluem correção.
| O que o contrato diz | Multa | Juros e correção | Total |
| Nada | 0,00 | 737,62 | 737,62 |
| Multa de 2% e juros de 1% ao mês | 370,00 | 555,00 | 925,00 |
| Multa de 10% e juros de 1% ao mês | 1.850,00 | 555,00 | 2.405,00 |
| Multa de 10% e juros de 2% ao mês | 1.850,00 | 1.110,00 | 2.960,00 |

O comprador tem razão em parte. Ele não deve os R$ 925, mas deve R$ 737,62. A diferença para o contrato mais completo é de R$ 2.222. Em uma carteira com dez boletos atrasados como esse por trimestre, a falta de uma cláusula custaria mais de R$ 88 mil por ano.

A multa pesa mais no atraso curto, por ser fixa. Em um mês, os 10% rendem R$ 1.850, e os juros, R$ 185. Depois de dez meses os dois empatam, no contrato de 1% ao mês. Quem sofre com atrasos de poucos dias protege melhor o caixa com a multa. Quem enfrenta atrasos longos depende dos juros.

## Até onde o contrato pode ir
Entre empresas, os limites antigos mudaram. A Lei da Usura restringia os juros ao dobro da taxa legal e a multa a 10% (Brasil, 1933, arts. 1º e 9º). Desde agosto de 2024, ela não se aplica às obrigações contratadas entre pessoas jurídicas (Brasil, 2024, art. 3º). Juros de 2% ao mês passaram a ser um acordo possível.

Restam os freios do Código Civil. A multa não pode ultrapassar o valor da obrigação principal (art. 412), e o juiz deve reduzi-la se for manifestamente excessiva ou se parte da dívida tiver sido paga (art. 413). Uma multa de 10% é usual. Uma de 50% em atraso de uma semana dificilmente sobrevive.

Duas situações pedem cuidado.

- **Cliente consumidor.** Na venda a prazo a pessoa física, a multa por atraso para em 2% da prestação (Brasil, 1990, art. 52, § 1º).
- **Empresário individual.** Ele tem CNPJ, mas não é pessoa jurídica. Na nossa leitura, o teto da Lei da Usura pode continuar a valer, o que limitaria os juros a duas vezes a taxa legal. Nos três meses do exemplo, seriam 5,26%, ou R$ 972,26. Não encontramos decisão de tribunal superior sobre o ponto.

O boleto sozinho cria o acordo? A nossa posição é que não. Ele é emitido por um lado só. Se o cliente recebeu o pedido com os percentuais, aprovou e comprou várias vezes nas mesmas condições, a prova melhora. O caminho seguro é um aceite escrito no cadastro ou no pedido.

A Europa preferiu tirar o assunto do contrato. Uma diretiva garante às empresas, sem necessidade de cláusula, juros de pelo menos oito pontos acima da taxa do Banco Central Europeu e um mínimo de 40 euros por fatura para despesas de cobrança (União Europeia, [s. d.]). O credor silencioso está mais protegido lá do que aqui. Um estudo encontrou efeito nas empresas: a exigência de pagar em dia reduziu o fechamento de firmas nos setores que mais vendem a governos (Conti et al., 2021). O resultado trata de vendas ao poder público, e a aplicação a clientes privados é uma hipótese nossa.

## Cobre o que é devido e escreva o próximo contrato
Para a venda que já aconteceu sem contrato, a taxa é a legal, com IPCA e sem multa. Cobrar mais do que isso dá ao devedor um motivo para discutir e adiar. A rotina pode ser esta:

1. Separe os boletos vencidos entre os que têm aceite escrito e os que não têm.
2. Nos que não têm, simule o valor no site do Banco Central e envie a conta aberta, com índice, taxa e datas.
3. Corrija o cadastro do emissor de boletos, para que ele não some multa sem base.
4. Inclua no pedido padrão uma frase com multa, juros por mês, índice e data de início.

A cobrança passo a passo está em [cliente não pagou](/artigos/cliente-nao-pagou-como-cobrar-notificacao-extrajudicial/). O tamanho da multa em outros descumprimentos está em [multa contratual](/artigos/multa-contratual-quanto-pode-cobrar/). E, se o boleto é antigo, verifique antes [o prazo de cobrança](/artigos/divida-prescrita-ainda-pode-ser-cobrada/), porque a dívida prescrita já não pode ser exigida na Justiça.
""",
 refs=["BANCO CENTRAL DO BRASIL. **Sistema Gerenciador de Séries Temporais**: séries 433, 4390 e 29543. Brasília, DF, 2026. Disponível em: <https://www3.bcb.gov.br/sgspub/>. Acesso em: 31 dez. 2026.", "BRASIL. **Decreto nº 22.626, de 7 de abril de 1933**. Dispõe sobre os juros nos contratos. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/decreto/d22626.htm>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei nº 8.078, de 11 de setembro de 1990**. Dispõe sobre a proteção do consumidor. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei nº 10.406, de 10 de janeiro de 2002**. Institui o Código Civil. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei nº 14.905, de 28 de junho de 2024**. Altera o Código Civil quanto a atualização monetária e juros. Brasília, DF: Senado Federal. Disponível em: <https://legis.senado.leg.br/norma/38672088/publicacao/38672548>. Acesso em: 31 dez. 2026.", "CONSELHO MONETÁRIO NACIONAL. **Resolução CMN nº 5.171, de 29 de agosto de 2024**. Dispõe sobre a metodologia de cálculo da taxa legal. Disponível em: <https://www.bcb.gov.br/content/estabilidadefinanceira/especialnor/Resolu%C3%A7%C3%A3o5171.pdf>. Acesso em: 31 dez. 2026.", "CONTI, M.; ELIA, L.; FERRARA, A. R.; FERRARESI, M. Governments' late payments and firms' survival: evidence from the European Union. **The Journal of Law and Economics**, v. 64, n. 3, 2021. Disponível em: <https://chicagounbound.uchicago.edu/jle/vol64/iss3/6/>. Acesso em: 31 dez. 2026.", "MIGALHAS. **STJ confirma aplicação da Selic em dívidas civis anteriores à nova lei**. Out. 2025. Disponível em: <https://www.migalhas.com.br/quentes/442406/stj-confirma-aplicacao-da-selic-em-dividas-civis-anteriores-a-nova-lei>. Acesso em: 31 dez. 2026.", "UNIÃO EUROPEIA. Comissão Europeia. **Late payment** (Diretiva 2011/7/UE). Bruxelas. Disponível em: <https://single-market-economy.ec.europa.eu/smes/challenges-and-resilience/late-payment_en>. Acesso em: 31 dez. 2026."],
 casos=[
  ("O cliente contesta os juros do boleto", "Verificamos se há aceite dos percentuais, refazemos a conta pela regra correta e respondemos com um valor que ele não consegue contestar.", "Olá! Um cliente contestou os juros do boleto atrasado e quero cobrar o valor certo."),
  ("A empresa recebeu cobrança com multa alta", "Conferimos se a multa foi combinada, aplicamos os limites do Código Civil e propomos ao credor o pagamento do que é devido.", "Olá! Recebi uma cobrança com multa e juros altos e quero saber quanto devo."),
  ("Os pedidos de venda não falam de atraso", "Redigimos a cláusula de multa, juros e correção para o seu pedido e indicamos como colher o aceite dos clientes atuais.", "Olá! Meus pedidos de venda não preveem multa nem juros e quero corrigir isso."),
 ],
 venda=dict(h="R$ 2.222 a menos por não ter uma frase no pedido",
  abre="Foi o que a metalúrgica deixou de poder cobrar em um único boleto de R$ 18.500. A frase não custa nada ao cliente que paga em dia e define a conta de quem atrasa. Para colocar isso em ordem, nós fazemos:",
  faz=["a cláusula de atraso adequada ao seu tipo de cliente;", "o cálculo dos boletos vencidos, com a taxa certa em cada um;", "a notificação e a cobrança dos valores em aberto."],
  manda="Você envia o modelo de pedido ou contrato e a lista de boletos vencidos.",
  prazo=None, msg="Olá! Li o artigo sobre juros de boleto atrasado e quero revisar a cobrança da empresa."),
 pitch="Calculamos os encargos corretos dos boletos vencidos e escrevemos a cláusula dos próximos.",
 msg="Olá! Li o artigo sobre juros de boleto atrasado e quero revisar a cobrança da empresa.",
 chamada="Informe o valor, o vencimento, a data do pagamento e o que o pedido ou contrato diz sobre atraso.",
 faq=[
  ("Posso cobrar honorários de advogado no boleto?", "Pode, se o contrato prever e houver trabalho de cobrança de fato. O Código Civil inclui os honorários entre as consequências do atraso (Brasil, 2002, art. 389), e o valor discutido na Justiça segue as regras do processo. Colocar 20% automáticos em um lembrete enviado pelo próprio sistema costuma gerar contestação. Reserve a cobrança para a fase em que um advogado atuou, descreva o serviço e use percentual moderado. Na Cédula de Crédito Bancário, por exemplo, a lei limita a despesa fora da Justiça a 10% do valor devido."),
  ("Os juros contam do vencimento ou da cobrança?", "Do vencimento, quando a dívida tem valor certo e data marcada. A lei considera o devedor em atraso no próprio dia seguinte, sem necessidade de aviso (Brasil, 2002, art. 397). Se não havia data, os juros começam quando a empresa cobra por escrito, e a prova do recebimento passa a ser decisiva. Por isso, em serviço sem data de pagamento combinada, envie logo a cobrança formal. Na conta, use os dias corridos, inclusive fins de semana, e a taxa de cada mês atravessado pelo atraso."),
  ("Como fazer a conta quando o atraso pega meses quebrados?", "Aplique a taxa legal de cada mês na proporção dos dias. Um boleto vencido em 15 de agosto e pago em 20 de dezembro de 2026 soma 127 dias. Usamos 16 dias de agosto, os meses inteiros de setembro, outubro e novembro e 20 dias de dezembro. O total da taxa foi de 3,71%, ou R$ 685,61 em juros sobre R$ 18.500, sem contar a correção pelo IPCA. A ferramenta do Banco Central faz essa divisão sozinha, e a tela com o resultado pode acompanhar a cobrança."),
  ("Vale perdoar a multa para receber logo?", "Muitas vezes, sim. A multa é a parte mais fácil de negociar, porque não representa dinheiro que saiu da empresa. O principal e a correção representam. Uma proposta comum é dispensar a multa se o pagamento ocorrer em até cinco dias e mantê-la em caso contrário. Escreva a condição com data, para que a dispensa não vire regra. Se o cliente atrasa sempre, o perdão repetido ensina que atrasar não custa nada, e o melhor é rever o limite de crédito ou pedir entrada."),
 ],
 fontes=[], leia=["cliente-nao-pagou-como-cobrar-notificacao-extrajudicial", "multa-contratual-quanto-pode-cobrar", "divida-prescrita-ainda-pode-ser-cobrada"])
TEMA = "processos-e-cobranca"
OUTROS_TEMAS = ["contratos"]
SUBTEMA = "cobrar-na-justica"
AREA = "contratos-empresariais"
ANCORA = "Boleto atrasado: qual taxa cobrar sem contrato"
CONVITE = ("O pedido de venda não fala de atraso? Envie o modelo, e escrevemos a cláusula de multa, juros e correção.", None)
CAPA = ("credito", lambda c: f'{c._cal(190, 170, "venceu", "31")}{c.doc(520, 140, 250, 360, 7)}{c.arrow(800, 320, 890, 320)}<g filter="url(#sh)">{c._pilha(1000, 490, 7, c.GOLD)}</g>')
