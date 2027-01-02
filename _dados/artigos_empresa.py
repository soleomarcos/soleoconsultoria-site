# -*- coding: utf-8 -*-
"""Artigos de direito empresarial, um por área (rodada 13, 23/12/2026).

`corpo` usa uma marcação simples, convertida por _ferramentas/artigos_empresa.py:
## título · ### subtítulo · - lista · 1. **passo** texto · | tabela | · [texto](/url/) · **negrito** · AD (anúncio)
O bloco "Resposta curta" sai de `curta`. Reconferir as fontes a cada revisão.
"""
P = "https://www.planalto.gov.br/ccivil_03/"
CC = (P + "leis/2002/l10406compilada.htm", "Código Civil")
CPC = (P + "_ato2015-2018/2015/lei/l13105.htm", "Código de Processo Civil")
CDC = (P + "leis/l8078compilado.htm", "Código de Defesa do Consumidor")
LC123 = (P + "leis/lcp/lcp123.htm", "LC 123/2006 (Simples Nacional)")
LC214 = (P + "leis/lcp/lcp214.htm", "LC 214/2025 (CBS e IBS)")
LIC = (P + "_ato2019-2022/2021/lei/l14133.htm", "Lei 14.133/2021 (licitações)")
RJ = (P + "_ato2004-2006/2005/lei/l11101.htm", "Lei 11.101/2005 (recuperação e falência)")

ARTIGOS = [
dict(slug="pro-labore-o-que-e-como-calcular", chip=("consult", "Finanças"), crumb="Pró-labore",
 title="Pró-labore: o que é, como calcular e quanto se paga",
 h1="Pró-labore: o que é, quanto se paga de imposto e como definir o valor",
 desc="O que é pró-labore, diferença para o lucro, INSS e imposto de renda em 2026, exemplo com R$ 5 mil e R$ 10 mil e o efeito da retenção de 10% nos dividendos.",
 alt="Duas pilhas de moedas separadas por uma linha: pró-labore e lucro", llms="conceito, INSS e IR em 2026, exemplos calculados e retenção de 10% nos lucros.",
 curta="pró-labore é o pagamento pelo trabalho do sócio na empresa. Em 2026 ele paga 11% de INSS, até o teto, e imposto de renda acima de R$ 5 mil por mês. O lucro é outra coisa: remunera o capital, depende de balanço e tem retenção de 10% quando passa de R$ 50 mil no mês.",
 corpo="""
Se você tira dinheiro do caixa quando precisa, está misturando o seu salário, o lucro da empresa e o imposto que ainda vai vencer. O pró-labore serve para separar o salário do resto. É um valor fixo, pago todo mês ao sócio que trabalha, e entra no custo da empresa como qualquer outra remuneração.

## Pró-labore, lucro e adiantamento
| O que é | Quando se paga | Imposto |
| Pró-labore | Todo mês, a quem trabalha na empresa | INSS e imposto de renda |
| Lucro | Quando a contabilidade mostra resultado | Isento até R$ 50 mil por mês; acima disso, retenção de 10% |
| Adiantamento de lucro | Antes de fechar o ano, com balancete que o sustente | O mesmo do lucro, se o resultado se confirmar |
| Reembolso | Quando o sócio paga despesa da empresa | Nenhum, com nota em nome da empresa |

O sócio que só investe não recebe pró-labore. O que administra ou trabalha deve receber: se toda a retirada sai como lucro, sem balanço, a Receita pode tratar o valor como remuneração e cobrar a contribuição com multa.

## Quanto se paga de imposto em 2026
- **INSS do sócio:** 11% sobre o pró-labore, até o teto de R$ 8.475,55. O desconto máximo é de R$ 932,31 por mês.
- **INSS da empresa:** 20% sobre o pró-labore no lucro presumido e no lucro real. No Simples, a contribuição já está dentro do DAS, exceto para as atividades do Anexo IV, como limpeza, vigilância e construção.
- **Imposto de renda:** zero até R$ 5 mil por mês. Entre R$ 5 mil e R$ 7.350 há um desconto que vai diminuindo. Acima disso vale a tabela progressiva, com alíquota máxima de 27,5%.

### Dois exemplos
| | Pró-labore de R$ 5.000 | Pró-labore de R$ 10.000 |
| INSS do sócio | R$ 550,00 | R$ 932,31 |
| Imposto de renda | R$ 0,00 | R$ 1.584,88 |
| Líquido para o sócio | R$ 4.450,00 | R$ 7.482,81 |
| INSS da empresa fora do Simples | R$ 1.000,00 | R$ 2.000,00 |

Conta feita sem dependentes. Os valores de 2027 mudam em janeiro, com o novo salário mínimo e o novo teto do INSS.

AD

## Como definir o valor
1. **Comece pela função** Quanto a empresa pagaria a um gerente contratado para fazer o que você faz? Esse é o ponto de partida.
2. **Teste no caixa** O valor precisa caber nos meses fracos. Pró-labore que só se paga em dezembro está alto.
3. **Confira o fator R** Prestador de serviço no Simples que chega a 28% de folha sobre a receita, contando o pró-labore, sai do Anexo V e vai para o Anexo III, que é mais barato. Às vezes, aumentar o pró-labore reduz o imposto total.
4. **Pense na aposentadoria** O benefício é calculado sobre o que foi contribuído. Pró-labore mínimo por vinte anos vira aposentadoria mínima.
5. **Registre** Ata ou contrato social com o valor, recibo mensal e lançamento na folha.

## O que mudou com a tributação dos lucros
Desde 2026, a Lei 15.270/2025 manda reter 10% de imposto de renda quando a mesma empresa paga à mesma pessoa mais de R$ 50 mil de lucros no mês. A retenção é sobre o total do mês, e não só sobre o que passou. Quem recebe R$ 50 mil em maio e R$ 50 mil em junho não tem retenção. Quem recebe R$ 100 mil de uma vez em junho deixa R$ 10 mil na fonte. No fim do ano, quem soma mais de R$ 600 mil de renda ainda passa pela conta do imposto mínimo, que abate o que já foi retido.

Faça em janeiro um calendário de distribuição por sócio e por empresa. É simples, e muita gente só lembra em dezembro. Se a empresa tem mais de um sócio, veja também [como organizar entrada, saída e retiradas](/areas-de-atuacao/societario-e-governanca/).

## Erros que aparecem na fiscalização
- Pagar a escola dos filhos e o cartão pessoal pela conta da empresa e lançar tudo como lucro.
- Distribuir lucro com tributo federal em atraso e sem garantia.
- Fixar o pró-labore em um salário mínimo quando o sócio trabalha em tempo integral e retira dez vezes mais como lucro.
- Dividir o lucro fora da proporção das quotas sem previsão no contrato social.
""",
 pitch="Para dizer quanto você pode tirar, olhamos o regime, a folha, o caixa e o contrato social. Se faltar um deles, você corre o risco de pagar imposto a mais ou de ser cobrado depois.",
 msg="Olá! Li o artigo sobre pró-labore e quero definir as retiradas dos sócios para 2027.", chamada="Quer saber qual combinação de pró-labore e lucro custa menos na sua empresa? Envie o regime, a folha e o valor que retira hoje.",
 faq=[("Pró-labore é obrigatório?", "Para o sócio que trabalha na empresa, a Receita entende que sim. O sócio que só investe não recebe pró-labore, recebe lucro."),
  ("Qual é o valor mínimo do pró-labore?", "Um salário mínimo, que é também a base mínima de contribuição ao INSS. O valor deve ser compatível com a função exercida."),
  ("Pró-labore dá direito a 13º e férias?", "Não por lei. A empresa pode pagar valores extras ao sócio, mas eles seguem a mesma tributação do pró-labore."),
  ("MEI precisa de pró-labore?", "Não. O MEI já paga o INSS dentro do DAS mensal. O que sobra na conta é lucro, e a parte isenta depende da atividade ou da contabilidade.")],
 fontes=[(P + "_ato2023-2026/2025/lei/l15270.htm", "Lei 15.270/2025 (lucros e dividendos)"), LC123, CC, ("https://www.connectabil.com/blog/pro-labore-ou-distribuicao-de-lucros-2026", "Teto do INSS e faixas do imposto de renda em 2026 (Connectabil)")],
 leia=["planejamento-tributario-2027-empresas", "como-precificar-com-cbs-e-ibs", "saida-de-socio-como-calcular-haveres"]),

dict(slug="recuperacao-judicial-o-que-e-como-funciona", chip=("credito", "Reestruturação"), crumb="Recuperação judicial",
 title="Recuperação judicial: o que é, como funciona e prazos",
 h1="Recuperação judicial: o que é, como funciona e quando não vale a pena",
 desc="O que é recuperação judicial, quem pode pedir, quais dívidas entram, prazos de 180 e 60 dias, plano especial para pequenas empresas e as alternativas.",
 alt="Gráfico em queda que volta a subir ao lado de um calendário de 180 dias", llms="requisitos, dívidas que entram e ficam de fora, linha do tempo, plano especial de ME e EPP e comparação com a extrajudicial.",
 curta="recuperação judicial é um processo em que a empresa suspende as cobranças por 180 dias e propõe aos credores um plano para pagar as dívidas e continuar funcionando. Só serve para quem dá resultado na operação. Tributos e dívidas com alienação fiduciária ficam de fora.",
 corpo="""
Em 2025, 2.466 empresas entraram em recuperação judicial, o maior número da série da Serasa Experian. No primeiro semestre de 2026 houve 435 pedidos, 14,5% menos que um ano antes, mas a própria Serasa não vê uma queda consistente. O que os números não mostram é quantas chegaram tarde: quando o pedido é feito com a folha atrasada e o estoque vazio, sobra pouco para recuperar.

## O que é recuperação judicial
É um acordo com todos os credores de uma vez, com um juiz acompanhando. A empresa mostra as contas, explica por que entrou em crise e propõe como vai pagar. Os credores votam. Se aprovarem, o plano substitui os contratos antigos: prazos, descontos e juros passam a ser os do plano. A empresa continua sob o comando dos donos, fiscalizada por um administrador judicial.

Falência é o caminho oposto: a atividade para, os bens são vendidos e o dinheiro paga os credores na ordem da lei. Uma recuperação que não cumpre o plano pode virar falência.

## Quem pode pedir
- Empresa com mais de dois anos de atividade regular.
- Que não tenha obtido recuperação judicial nos últimos cinco anos.
- Sem sócio controlador ou administrador condenado por crime falimentar.
- Com a contabilidade dos três últimos exercícios e a projeção de caixa.

O produtor rural também pode, inclusive como pessoa física, se provar a atividade pelo livro-caixa e pela declaração de imposto de renda. Há regras próprias, explicadas na área de [atividade rural](/areas-de-atuacao/direito-rural-e-agronegocio/).

## O que entra e o que fica de fora
| Dívida | Entra no plano? |
| Fornecedores e aluguéis vencidos | Sim |
| Banco sem garantia ou com hipoteca e penhor | Sim |
| Trabalhista | Sim, com pagamento em até um ano, em regra |
| Banco com alienação fiduciária, leasing e reserva de domínio | Não |
| Tributos | Não; há parcelamento e transação próprios |
| Dívida feita depois do pedido | Não; deve ser paga em dia |

Leia a tabela com o contrato do banco na mão. Se a maior parte da dívida tem alienação fiduciária, a recuperação protege pouco. Durante a suspensão, porém, o credor não pode retirar da empresa os bens de capital essenciais à atividade.

AD

## A linha do tempo
1. **Pedido** Petição com balanços, lista de credores, empregados, bens e projeção de caixa.
2. **Deferimento** O juiz confere os documentos, nomeia o administrador judicial e suspende as cobranças por 180 dias, prorrogáveis uma única vez.
3. **Plano em 60 dias** Prazo sem prorrogação. Perdeu, vira falência.
4. **Votação** Se algum credor discordar do plano, a decisão vai para a assembleia de credores.
5. **Concessão** O juiz homologa. A empresa pode ficar sob supervisão por até dois anos.
6. **Cumprimento** Parcela não paga nesse período leva à falência; depois dele, o credor cobra o que está no plano.

Até a aprovação do plano, a empresa não pode distribuir lucros aos sócios.

## Pequena empresa tem caminho mais curto
Micro e pequenas empresas podem apresentar um plano especial: até 36 parcelas mensais iguais, com juros pela Selic e primeira parcela em até 180 dias do pedido. Não há assembleia, e a remuneração do administrador judicial é limitada a 2% dos valores envolvidos, contra 5% nas demais.

## Quando não vale a pena
- **A operação dá prejuízo.** O plano só parcela o que já ficou para trás. Se a margem continua ruim, a dívida volta. Antes, reveja [preço e custo](/artigos/como-precificar-com-cbs-e-ibs/).
- **A dívida é quase toda tributária.** A transação com a Receita e a PGFN resolve mais e custa menos.
- **São poucos credores.** Negociação direta ou recuperação extrajudicial, que vale para o grupo todo com a adesão de mais da metade dos créditos, chega ao mesmo lugar com menos exposição.
- **O dono garantiu tudo com aval.** A recuperação da empresa não impede a cobrança do avalista.

## Um teste rápido antes de decidir
Projete o caixa de 13 semanas sem pagar nenhuma dívida antiga. Se ainda assim faltar dinheiro, o problema está na operação. Se sobrar, divida a sobra mensal pela dívida que entraria no plano: o resultado mostra em quantos anos ela se paga e se há proposta possível.
""",
 pitch="Primeiro separamos as dívidas por garantia e projetamos o caixa. Só depois comparamos negociar direto, fazer uma extrajudicial ou entrar com a judicial.",
 msg="Olá! Li o artigo sobre recuperação judicial e quero avaliar as dívidas da minha empresa.", chamada="As dívidas passaram do que o caixa aguenta? Envie o total, os principais credores e o faturamento mensal.",
 faq=[("Quanto tempo dura uma recuperação judicial?", "Do pedido à votação do plano costuma passar de seis meses a mais de um ano. Depois de aprovada, a supervisão do juiz vai até dois anos, e os pagamentos seguem pelo prazo do plano."),
  ("Empresa em recuperação judicial pode participar de licitação?", "Pode, se demonstrar capacidade econômica para cumprir o contrato. O edital não deve excluir a empresa só porque está em recuperação, conforme decisões do STJ e do TCU."),
  ("O que acontece com os empregados?", "Os contratos continuam. Os salários atrasados dos três meses anteriores ao pedido, até cinco salários mínimos por pessoa, devem ser pagos em 30 dias, e o restante, em regra, em até um ano."),
  ("Qual a diferença entre recuperação judicial e extrajudicial?", "Na extrajudicial, a empresa negocia antes com os credores e leva o acordo pronto para o juiz homologar. É mais rápida, mas não alcança tributos.")],
 fontes=[RJ, ("https://www.serasaexperian.com.br/sala-de-imprensa/indicadores/recuperacoes-judiciais-avancam-no-brasil-e-atingem-25-mil-empresas-em-2025-maior-nivel-da-serie-aponta-serasa-experian/", "Serasa Experian, recuperações judiciais em 2025"), ("https://www.spacemoney.com.br/credito/recuperacao-judicial-primeiro-semestre-2026", "Recuperações judiciais no 1º semestre de 2026 (SpaceMoney, com dados da Serasa)")],
 leia=["financiamento-ou-capital-de-giro-custo-total", "cliente-nao-pagou-como-cobrar-notificacao-extrajudicial", "como-dar-baixa-no-cnpj-encerrar-empresa"]),

dict(slug="como-dar-baixa-no-cnpj-encerrar-empresa", chip=("tool", "Gestão"), crumb="Baixa no CNPJ",
 title="Como dar baixa no CNPJ: passo a passo e dívidas",
 h1="Como dar baixa no CNPJ e encerrar a empresa sem deixar problema para os sócios",
 desc="Passo a passo para dar baixa no CNPJ de MEI, Simples e limitada: ordem das etapas, declarações de encerramento, custo e o que acontece com as dívidas.",
 alt="Porta de loja com placa de fechado e uma lista de etapas concluídas", llms="ordem das etapas, declarações por regime, custos e responsabilidade dos sócios pelas dívidas.",
 curta="a baixa pode ser pedida mesmo com tributos em aberto, e a Junta não cobra pelo registro do encerramento. Mas a dívida não some: passa a ser cobrada dos sócios e administradores. Antes do pedido, rescinda contratos de trabalho, dê destino ao estoque e levante os débitos.",
 corpo="""
Só em 2026, 3,1 milhões de estabelecimentos foram baixados no Brasil. Fechar a porta é fácil. Difícil é descobrir, anos depois, que faltou entregar uma declaração, que a multa cresceu todo mês e que o nome do sócio foi parar no cadastro de devedores. Para isso não acontecer, siga a ordem.

## Antes de fechar, compare três saídas
| Saída | Quando faz sentido | O que observar |
| Baixar | Atividade acabou e não há comprador | Dívidas seguem com os sócios |
| Vender ou passar o ponto | Há clientela, contrato de aluguel ou marca | Quem compra responde por parte do passado |
| Suspender | Parada curta, com data para voltar | As obrigações continuam, mesmo sem faturamento |

Empresa parada não é empresa fechada. Sem movimento, ela ainda precisa entregar declarações, e a omissão torna o CNPJ inapto.

## O passo a passo, na ordem certa
1. **Levante os débitos** Certidões federal, estadual, municipal, do FGTS e trabalhista. O que aparecer aqui é mais barato de negociar antes da baixa.
2. **Encerre os contratos de trabalho** Rescisões pagas e desligamentos enviados ao eSocial. É a primeira dívida a quitar.
3. **Avise quem depende da empresa** Locador, fornecedores, banco, contador, clientes com contrato em andamento. Veja a multa e o aviso prévio de cada contrato.
4. **Dê destino ao estoque e aos equipamentos** Com nota fiscal de venda, transferência ou baixa. Estoque que some no papel vira imposto.
5. **Faça o distrato** O documento diz quem fica com o quê, quem guarda os livros e quem responde pelo que aparecer.
6. **Peça a baixa** O MEI pede no Portal do Empreendedor. As demais empresas fazem o pedido pela Redesim, que integra Receita, Junta, Estado e prefeitura.
7. **Entregue as declarações de encerramento** Cada regime tem a sua, com prazo próprio.

AD

## Declarações de encerramento por regime
| Regime | O que entregar |
| MEI | Declaração anual de situação especial (DASN-Simei) |
| Simples, encerrada até 31/12/2026 | DEFIS de situação especial: até o fim de junho, se fechou de janeiro a abril; até o fim do mês seguinte, se fechou de maio a dezembro |
| Simples, encerrada em 2027 | As informações vão no PGDAS-D do mês do encerramento |
| Lucro presumido e lucro real | ECD e ECF de encerramento |

## Quanto custa
A Junta Comercial não cobra pelo arquivamento do encerramento de empresário individual e limitada, e a baixa do MEI é gratuita. O custo real está nas rescisões, nos tributos em aberto, nas multas de contrato e no trabalho contábil de fechar o último balanço.

## O que acontece com as dívidas
A lei permite a baixa sem certidão negativa. Em troca, os tributos podem ser lançados e cobrados depois, e respondem por eles o titular, os sócios e os administradores do período em que nasceram. Com fornecedores e bancos, o sócio de limitada responde até o valor que recebeu na partilha, além do que garantiu com aval ou fiança.

Quem simplesmente abandona o endereço fica em situação pior. A Súmula 435 do STJ presume encerramento irregular quando a empresa deixa de funcionar no domicílio fiscal sem avisar, e a cobrança vai direto para o administrador.

O débito pode ser parcelado ou negociado antes ou depois da baixa. Em geral, compensa fazer antes: a empresa ainda tem receita, certificado digital e contador. Se a conta não fecha, compare com a [recuperação judicial](/artigos/recuperacao-judicial-o-que-e-como-funciona/) e com a negociação direta.

### MEI: veja antes se a dívida foi perdoada
A LC 238/2026 perdoou a contribuição mensal ao INSS do MEI vencida até 13 de outubro de 2026, inscrita ou não em dívida ativa, parcelada ou não. A baixa é automática, em 1º de janeiro de 2027, sem pedido. Quem discute o débito na Justiça precisa desistir da ação.

O perdão tem uma condição: pagar em dia as contribuições de janeiro a junho de 2027, nos meses em que ainda for MEI. Quem atrasa perde o benefício. ICMS e ISS que vinham na mesma guia continuam devidos, e o que já foi pago não é devolvido.

## O que guardar, e por quanto tempo
Guarde notas, livros e comprovantes de tributos por pelo menos cinco anos, contados do ano seguinte ao do fato. Documentos de empregados pedem mais: a prova de tempo de serviço e de exposição a risco pode ser exigida décadas depois. Combine no distrato quem fica com a pasta.
""",
 pitch="Para fechar, você resolve empregado, imposto, contrato e balanço no mesmo mês. Se a ordem está errada, paga mais e sobra menos para os sócios.",
 msg="Olá! Li o artigo sobre baixa no CNPJ e quero encerrar a minha empresa em ordem.", chamada="Pensando em fechar? Envie o tipo de empresa, se há empregados e se existem débitos.",
 faq=[("Posso dar baixa no CNPJ com dívidas?", "Pode. A baixa não depende de quitação, mas a dívida passa a ser cobrada do titular, dos sócios e dos administradores."),
  ("Quanto tempo leva a baixa?", "O registro na Junta costuma sair em poucos dias úteis quando os documentos estão corretos. Para micro e pequenas empresas, a lei dá até 60 dias para os órgãos efetivarem a baixa nos cadastros."),
  ("Posso abrir outra empresa depois?", "Pode. Débitos da empresa antiga podem dificultar crédito e o enquadramento no Simples de empresas com os mesmos sócios, por isso vale regularizar antes."),
  ("Dá para reabrir um CNPJ baixado?", "Em regra, não. A baixa a pedido é definitiva, e a volta da atividade pede um CNPJ novo. Se há chance de retomar, estude a suspensão.")],
 fontes=[LC123, CC, ("https://mistrelloassessoria.com.br/insights/como-dar-baixa-no-cnpj-encerrar-empresa/", "Como dar baixa no CNPJ em 2026, prazos e declarações (Mistrello)"), (P + "leis/l8934.htm", "Lei 8.934/1994 (Registro de Empresas)"), ("https://fenacon.org.br/noticias/pgfn-esclarece-regras-sobre-perdao-de-dividas-tributarias-para-microempreendedor-individual/", "Perdão de dívidas do MEI, Portaria RFB/PGFN 740/2026 (Fenacon)")],
 leia=["recuperacao-judicial-o-que-e-como-funciona", "saida-de-socio-como-calcular-haveres", "reforma-tributaria-simples-nacional-o-que-muda"]),

dict(slug="como-participar-de-licitacao-mei-pequena-empresa", atual="31/12/2026", chip=("tool", "Licitações"), crumb="Como participar de licitação",
 title="Como participar de licitação: guia para MEI e ME",
 h1="Como participar de licitação: guia para MEI, micro e pequena empresa em 2027",
 desc="Como participar de licitação de prefeitura e do governo federal: cadastro, documentos, vantagens da pequena empresa e o novo limite exclusivo de 2027.",
 alt="Prédio público com colunas ao lado de um envelope de proposta e um selo de verificado", llms="cadastros, documentos, vantagens legais, limite de licitação exclusiva em 2027, preço e recebimento.",
 curta="MEI, micro e pequena empresa podem participar de qualquer licitação e têm vantagens: empate com proposta até 10% maior, cinco dias úteis para regularizar certidão e compras só para elas. Comece pelas dispensas do seu município, com cadastro no SICAF e no portal da prefeitura.",
 corpo="""
Em 2025, o poder público comprou cerca de R$ 1 trilhão, em mais de um milhão de contratações. Micro e pequenas empresas venderam R$ 272,6 bilhões, e os MEIs, R$ 12 bilhões. Boa parte são compras pequenas, de prefeitura e de escola, em que pouca gente disputa porque não tem o documento em dia.

## O que muda em 2027
A LC 238/2026 aumentou a faixa reservada às pequenas. A partir de 1º de janeiro de 2027:

- A licitação exclusiva para micro e pequenas empresas deixa de parar em R$ 80 mil por item. Passa a acompanhar o limite de dispensa para obras, que em 2027 é de R$ 137.634,36 e é corrigido todo ano.
- O órgão pode abrir licitação só para MEI em itens de até metade do limite de dispensa das compras comuns. Pelo valor de 2027, até R$ 34.408,59.
- O teto de faturamento do MEI vai a R$ 110 mil em 2027, se o Orçamento comportar a renúncia, o que abre espaço para contratos maiores.

## Dispensa, pregão e concorrência
| Forma | Quando se usa | Para quem está começando |
| Dispensa de licitação | Abaixo de R$ 68.817,19 em compras e serviços e de R$ 137.634,36 em obras e engenharia (2027) | Melhor porta de entrada |
| Pregão eletrônico | Bens e serviços comuns, de qualquer valor | Bom depois das primeiras entregas |
| Concorrência | Obras e serviços especiais | Exige atestados e balanço mais fortes |

## Passo a passo
1. **Confira o CNAE e o porte** A atividade do CNPJ precisa combinar com o que será vendido. ME e EPP devem estar enquadradas na Junta.
2. **Faça os cadastros** SICAF para o governo federal, no Compras.gov.br, e o sistema usado pela sua prefeitura. O MEI de serviços também pode se credenciar no Contrata+Brasil.
3. **Monte a pasta de documentos** Ato constitutivo, certidões federal, estadual e municipal, FGTS, trabalhista e declarações padrão.
4. **Procure editais** O Portal Nacional de Contratações Públicas (PNCP) reúne avisos de todo o país, com filtro por município.
5. **Leia o edital de trás para a frente** Comece por prazo de entrega, forma de pagamento, multa e garantia. Só depois veja o preço.
6. **Calcule o menor preço possível** Defina antes da sessão o valor abaixo do qual você não vende, com imposto, frete e o tempo até receber.
7. **Dispute e guarde a prova** Se perder por documento, registre na hora a intenção de recorrer. O prazo do recurso é de três dias úteis.

AD

## Vantagens que a lei dá e muita gente não usa
- **Empate a favor:** se a sua proposta ficar até 10% acima da melhor, ou 5% no pregão, você pode cobrir o preço e ganhar.
- **Certidão vencida não elimina na hora:** apresente mesmo assim e peça cinco dias úteis, prorrogáveis, para regularizar.
- **Documentos só do vencedor:** em regra, a habilitação é conferida depois do julgamento.
- **Trava anual:** quem já somou no ano contratos públicos acima do teto de receita da pequena empresa perde os benefícios. O edital pede declaração sobre isso.

## Preço e caixa: onde a pequena quebra
Contrato público costuma pagar depois da entrega e da conferência. Se a compra do material vence em 30 dias e o órgão paga em 45, a diferença sai do seu caixa. Some esse custo ao preço. Para quem está no regime regular, a partir de março de 2027 a proposta também precisa separar CBS e IBS, e contratos antigos podem ter [reequilíbrio pela reforma](/areas-de-atuacao/licitacoes-e-contratos-publicos/).

Se o pagamento atrasar mais de dois meses da emissão da nota, a lei permite suspender o serviço ou pedir o fim do contrato. Faça isso por escrito.

## Os erros que geram punição
Vencer e não assinar, entregar fora do prazo ou apresentar declaração falsa gera processo. A multa vai de 0,5% a 30% do contrato, e a empresa pode ficar até três anos impedida de vender para aquele ente. Então não ganhe o que você não consegue entregar.
""",
 pitch="Primeiro montamos com você a pasta de habilitação e a planilha com o menor preço que dá para oferecer. Depois acompanhamos a disputa, o contrato e o recebimento.",
 msg="Olá! Li o artigo sobre licitação e quero preparar a minha empresa para vender ao poder público.", chamada="Quer participar da primeira licitação em 2027? Envie o que a empresa vende, a cidade e o porte.",
 faq=[("MEI pode participar de licitação?", "Pode, em qualquer modalidade, com as mesmas vantagens da micro e pequena empresa. A partir de 2027, também pode haver licitação só para MEI."),
  ("Precisa pagar para participar?", "O SICAF e o PNCP são gratuitos. Alguns portais privados usados por prefeituras cobram pelo acesso ou pela disputa: confira no edital."),
  ("Quem não pode participar?", "Empresa punida com impedimento ou inidoneidade, quem elaborou o projeto da contratação e quem tem vínculo com o agente que atua na licitação ou na fiscalização, entre outros casos da lei."),
  ("Preciso de atestado de capacidade técnica?", "Só se o edital pedir. Um atestado de cliente particular, com descrição do que foi entregue, costuma servir.")],
 fontes=[LIC, LC123, ("https://zenite.blog.br/lei-complementar-no-123-2006-o-que-mudou-com-a-lc-no-238-2026/", "O que mudou com a LC 238/2026 (Zênite)"), ("https://atlaspublico.com.br/noticias/ministerio-da-gestao-atualiza-valores-da-lei-de-licitacoes-116454", "Portaria MGI 10.379/2026, valores de 2027 (Atlas Público)"), ("https://convergenciadigital.com.br/governo/compras-governamentais-ultrapassam-r-1-trilhao-em-2025/", "Compras públicas em 2025 (Convergência Digital)")],
 leia=["como-precificar-com-cbs-e-ibs", "contratos-longo-prazo-reforma-tributaria-clausulas", "financiamento-ou-capital-de-giro-custo-total"]),

dict(slug="contrato-de-arrendamento-rural-modelo-e-regras", chip=("contratos", "Rural"), crumb="Arrendamento rural",
 title="Contrato de arrendamento rural: modelo e regras",
 h1="Contrato de arrendamento rural: modelo em Word, prazos e regras que não dá para mudar",
 desc="Modelo de contrato de arrendamento rural em Word e as regras do Estatuto da Terra: prazo mínimo, preço, aviso de seis meses, preferência e parceria.",
 alt="Lavoura em faixas com um contrato assinado e uma chave de porteira", llms="modelo em Word, prazo mínimo, preço, renovação, preferência na compra e comparação com a parceria.",
 curta="o contrato de arrendamento rural precisa de prazo mínimo de três anos para lavoura temporária e cinco para permanente, preço em dinheiro e regra para benfeitorias. Para retomar a terra, o dono avisa com seis meses. Baixe o modelo em Word e adapte ao seu caso.",
 corpo="""
Terra arrendada na palavra vai bem até o primeiro desacordo. Aí os dois descobrem que o contrato existia, mesmo sem papel, e que o Estatuto da Terra já trazia boa parte das regras. Colocando por escrito, vocês combinam o que a lei deixa combinar e não prometem o que ela proíbe.

BAIXAR|/baixar/modelo-contrato-arrendamento-rural.docx|Modelo de contrato de arrendamento rural (Word)|14 cláusulas, com os campos para preencher em destaque.

## O que a lei não deixa mudar
| Regra | Como funciona |
| Prazo mínimo | 3 anos para lavoura temporária e pecuária de pequeno e médio porte; 5 anos para lavoura permanente e pecuária de grande porte; 7 anos para exploração florestal |
| Fim do prazo | Só depois da colheita ou da parição pendente |
| Aviso de retomada | Seis meses antes do fim, por cartório ou pela via judicial |
| Renovação | Sem aviso, o contrato se renova; em caso de proposta de terceiro, quem está na terra tem preferência |
| Venda da terra | O arrendatário tem 30 dias para cobrir a oferta; o contrato continua com o comprador |
| Preço | Em dinheiro, com teto ligado ao valor da terra; o pagamento pode ser feito em produto |
| Benfeitorias | As necessárias e as úteis são indenizadas; o arrendatário pode ficar na terra até receber |

A cláusula em que o arrendatário abre mão desses direitos não vale.

## O preço em sacas
O costume de fechar "doze sacas por hectare" esbarra na lei, que manda fixar o preço em dinheiro. Os tribunais têm decisões nos dois sentidos quando o contrato foi cumprido por anos, mas quem redige agora não precisa correr o risco. A saída é escrever o valor em reais por hectare e prever que o pagamento pode ser feito em produto, pela cotação do dia em uma praça definida.

AD

## Arrendamento ou parceria?
| | Arrendamento | Parceria |
| O que o dono recebe | Valor certo | Parte da colheita |
| Quem corre o risco | O arrendatário | Os dois |
| Limite para o dono | Teto sobre o valor da terra | 20% com terra nua, até 50% com terra preparada, benfeitorias, máquinas e sementes |
| Imposto de renda do dono pessoa física | Como aluguel, até 27,5% | Como atividade rural, com base de até 20% da receita |
| CBS e IBS | Como locação, com redução de 70%, se o dono for contribuinte | Cada parceiro segue a regra do produtor rural |

Por causa dessa diferença de imposto, muito arrendamento leva o nome de parceria. Mas, se o dono recebe valor fixo, chova ou não, a Receita pode tratar como aluguel e cobrar a diferença com multa, seja qual for o nome no papel.

## Como preencher o modelo
1. **Identifique a área** Matrícula, CCIR, CAR e um croqui com a parte arrendada. "A parte de baixo da fazenda" não identifica nada.
2. **Defina o uso** Cultura, sistema de plantio e o que é proibido, como subarrendar.
3. **Fixe prazo e colheita** Data de início, de fim e o que acontece se a safra atrasar.
4. **Escreva o preço** Valor por hectare, vencimento, índice de reajuste e forma de pagar em produto.
5. **Trate do solo** Análise na entrada e na saída, correção, curva de nível e quem paga o quê.
6. **Liste as benfeitorias** O que já existe, o que pode ser feito e como se indeniza.
7. **Combine o seguro e a frustração de safra** Quem contrata, quem recebe e se há revisão do preço.
8. **Registre** Testemunhas e registro na matrícula ou no cartório de títulos dão segurança contra terceiros e ajudam no crédito.

## Quem arrenda paga CBS e IBS em 2027?
O dono pessoa física só entra como contribuinte se, no ano anterior, teve receita acima de R$ 240 mil com locação e arrendamento e mais de três imóveis nessa situação. Empresa e holding pagam, com redução de 70%: em 2027, cerca de 3,15% sobre o valor. Veja a conta completa em [CBS e IBS no aluguel e na venda de imóveis](/artigos/reforma-tributaria-aluguel-venda-imoveis/).
""",
 pitch="Comparamos arrendamento e parceria com os números da sua propriedade, avaliamos o efeito no imposto e na sucessão e entregamos o contrato pronto para assinar.",
 msg="Olá! Li o artigo sobre arrendamento rural e quero revisar o contrato da minha área.", chamada="Vai arrendar, renovar ou retomar a terra? Envie a cidade, a cultura, a área e a data do contrato.",
 faq=[("Contrato de arrendamento rural precisa de registro?", "Não para valer entre as partes. O registro protege contra terceiros e costuma ser pedido pelo banco para liberar custeio."),
  ("Qual é o prazo mínimo do arrendamento rural?", "Três anos para lavoura temporária, cinco para lavoura permanente e pecuária de grande porte e sete para exploração florestal."),
  ("E se o arrendador morrer?", "O contrato continua com os herdeiros até o fim do prazo. A morte do arrendatário também não encerra o contrato se a família seguir na exploração."),
  ("Posso arrendar por um ano só?", "Se a lavoura for temporária, o prazo mínimo legal é de três anos. Contrato de um ano corre o risco de ser estendido a pedido do arrendatário.")],
 fontes=[(P + "leis/l4504compilada.htm", "Estatuto da Terra (Lei 4.504/1964)"), (P + "decreto/antigos/d59566.htm", "Decreto 59.566/1966 (contratos agrários)"), LC214],
 leia=["reforma-tributaria-aluguel-venda-imoveis", "holding-familiar-o-que-e-como-funciona", "distrato-imovel-na-planta-quanto-devolver"]),
]
from artigos_empresa2 import ARTIGOS as _B  # noqa: E402

ARTIGOS += _B

from artigos_empresa3 import ARTIGOS as _C  # noqa: E402

ARTIGOS += _C

from novos_artigos import junta_artigos  # noqa: E402

junta_artigos(ARTIGOS)
