# -*- coding: utf-8 -*-
# contas: mapa_mil/B075/contas.py, bloco 7. 200.000 x (1 - 31,3%) = 137.400; custo real = (200/137,4)^(1/n) x 1,02 - 1; inversao com divida a 20%: 2,3 anos
ARTIGO = dict(slug="precatorio-rpv-quanto-demora-quanto-perde-ao-vender", data="2027-02-24", chip=("consult", "Dívida do governo"), crumb="Precatório e RPV",
 title="Precatório e RPV: quanto demora e quanto se perde ao vender",
 h1="Precatório e RPV: quanto tempo demora para receber e quanto se perde ao vender antes",
 desc="A RPV sai em cerca de dois meses. O precatório da União, no ano seguinte; o de alguns municípios, em décadas. Veja a conta de vender com 31% de desconto.",
 alt="Prédio público, uma ampulheta e uma seta até uma moeda",
 llms="precatório e requisição de pequeno valor (RPV): limite federal de 60 salários mínimos (R$ 104.580 em 2027), prazo de 60 dias, precatório federal apresentado até 1º de fevereiro pago até o fim do ano seguinte (CF, art. 100, § 5º, EC 136/2025), atraso de estados e municípios, cessão de crédito com deságio médio de 31,3% no TRF3 em 2025, custo anual da venda conforme a espera, escritura pública e Resolução CNJ 705/2026, Tema 1.418 do STJ.",
 curta="a RPV, que é a dívida pequena do governo, sai em cerca de dois meses. O precatório da União apresentado até 1º de fevereiro é pago até o fim do ano seguinte. O de estados e municípios pode levar de um ano a mais de vinte. Na venda a terceiros, o desconto médio medido em processos federais foi de 31,3%. Vender costuma ser caro quando o pagamento está a um ano de distância e pode compensar quando a fila é longa ou a sua dívida cobra mais de 20% ao ano.",
 corpo="""
## Uma carta com R$ 137.400
Uma fornecedora de material escolar venceu uma ação contra a União e tem R$ 200 mil a receber. Chegou uma oferta pelo WhatsApp: R$ 137.400 na conta, em poucos dias. Ela deve no banco e quer saber se aceita.

A resposta depende de outra pergunta: **quando esse dinheiro sairia se ela não vendesse?**

## Duas filas, com velocidades diferentes
Quando o governo perde um processo sem mais recurso, não paga na hora. O valor define a fila.

**RPV**, ou requisição de pequeno valor, é a fila rápida. Contra a União, serve para créditos de até 60 salários mínimos, R$ 104.580 em 2027, e o depósito deve ocorrer em 60 dias (Brasil, 2001, art. 17). Contra estados e municípios, o prazo é de dois meses da entrega da requisição (Brasil, 2015, art. 535). O limite de cada um é fixado em lei local. Sem ela, valem 40 salários mínimos para o estado e 30 para o município (Brasil, 1988, ADCT, art. 87).

**Precatório** é a fila comprida, para o que passa desses limites. O tribunal manda o governo pôr a dívida no orçamento. O que é apresentado até 1º de fevereiro deve ser pago até o fim do ano seguinte (Brasil, 1988, art. 100, § 5º). Perder essa data por uma semana custa um ano. Antes dela ainda há o tempo do próprio processo, que medimos em [tempo para cobrar na Justiça](/artigos/tempo-para-cobrar-contrato-na-justica-por-estado/).

## Quanto demora, de verdade
TAB|Prazo de recebimento conforme o devedor|elaboração própria, com base em Brasil (1988; 2001; 2015), Curi (2026) e Delmondes (2026)
| Crédito | Prazo da lei | O que se vê |
| RPV da União | 60 dias | Perto disso |
| RPV de estado ou município | 2 meses | Varia; o juiz pode bloquear a conta |
| Precatório da União apresentado em janeiro de 2027 | Até dezembro de 2028 | Em regra, no ano previsto |
| Precatório do estado de São Paulo | Fila com teto anual | Estimativa de mais de 13 anos |
| Precatório de Santo André (SP) | Fila com teto anual | Até 27 anos |

As duas últimas linhas têm explicação. Desde 2025, estados e municípios pagam por ano apenas de 1% a 5% da receita, conforme o tamanho do atraso. São Paulo deve cerca de R$ 33 bilhões e, com 1%, paga perto de R$ 2,5 bilhões por ano (Curi, 2026). No Grande ABC, em abril de 2026, Santo André ainda pagava precatórios de 1999 e a fila podia chegar a 27 anos, enquanto Diadema estava em 2021 (Delmondes, 2026). Na mesma região, são 22 anos de diferença.

Por isso, “vendo ou espero?” só tem resposta com o nome do devedor.

AD

## A conta da venda
Na oferta, o desconto é de 31,3%. É a média encontrada pelo Conselho da Justiça Federal em 662 cessões de créditos previdenciários analisadas no tribunal de São Paulo e Mato Grosso do Sul, em 2025. Em 12% dos processos, passou da metade do valor; em 0,7%, chegou a 90% (Instituto Brasileiro de Direito Previdenciário, 2026).

Para comparar com um empréstimo, transformamos o desconto em taxa por ano. Supomos que o precatório rende inflação mais 2% ao ano, a correção atual quando fica abaixo da Selic.

GRAF|Gráfico 1 – Custo anual de vender R$ 200 mil por R$ 137.400|Taxa acima da inflação, conforme a espera que se evita|elaboração própria
: Pagamento em 1 ano = 48.5 | 48,5% | *
: Pagamento em 2 anos = 23.1 | 23,1%
: Pagamento em 3 anos = 15.6 | 15,6%
: Pagamento em 5 anos = 10.0 | 10,0%
: Pagamento em 10 anos = 5.9 | 5,9%

A mesma oferta é péssima ou aceitável conforme a fila. Se o precatório da fornecedora sair em um ano, vender equivale a tomar empréstimo a 48,5% ao ano acima da inflação. Se demorar dez anos, o custo cai a 5,9%, menos que quase qualquer linha de crédito para empresa pequena.

**O ponto de virada.** Suponha que a dívida dela no banco custe 20% ao ano acima da inflação. Vender só compensa se a espera passar de **2 anos e 4 meses**. Como o devedor é a União e o crédito foi apresentado em janeiro, a resposta é esperar, ou negociar um desconto menor.

## Três contas que mudam a resposta
**O imposto.** A 2ª Turma do Superior Tribunal de Justiça decidiu que não há imposto de renda sobre o valor recebido na venda com desconto, porque não existe ganho. O imposto continua ligado ao precatório e será retido no pagamento, conforme a natureza do crédito (Brasil, 2022). Na empresa, a receita da ação e a perda na venda passam pela contabilidade.

**Os honorários.** Se o contrato com o advogado prevê 30%, a parte dele pode estar destacada. A oferta é sobre os R$ 200 mil ou sobre os R$ 140 mil que são seus? Pergunte antes de comparar.

**A preferência.** Quem tem 60 anos ou mais, doença grave ou deficiência passa à frente nos créditos de natureza alimentar, até o triplo do limite da RPV (Brasil, 1988, art. 100, § 2º). Na União, isso dá R$ 313.740 em 2027. Muita gente vende sem saber que tinha esse direito. O comprador não herda a preferência.

## Alternativas que quase não aparecem na oferta
- **Renunciar ao excesso.** Um crédito de R$ 115 mil contra a União pode virar RPV se o dono abrir mão de R$ 10.420. Perde 9% e recebe em dois meses, em vez de esperar até dois anos.
- **Vender só uma parte.** A Constituição permite ceder uma fração. A fornecedora pode vender o bastante para quitar o banco e manter o resto na fila.
- **Abater tributo próprio.** A Constituição admite usar o crédito para quitar débitos inscritos em dívida ativa, conforme a lei de cada ente (Brasil, 1988, art. 100, § 11). Veja as condições de [transação com a Procuradoria da Fazenda](/artigos/transacao-pgfn-divida-ativa-desconto/).
- **Acordo com o devedor.** Estados e municípios atrasados abrem câmaras de conciliação. O desconto existe, mas é conhecido antes.

## O que se sabe sobre decidir com pressa
Nos anos 1990, o governo dos Estados Unidos ofereceu a mais de 65 mil militares duas saídas: um valor à vista ou uma renda anual. Quem escolhia o valor à vista abria mão de uma taxa de retorno acima de 17% ao ano, e ainda assim a maioria o escolheu (Warner; Pleeter, 2001).

Parte deles podia ter boas razões, como dívidas mais caras que isso. O estudo indica, ainda assim, que o dinheiro imediato pesa na decisão mais do que a conta recomenda. Por isso, transforme a oferta em taxa anual antes de responder à mensagem. Peça três dias para isso.

Os mesmos Estados Unidos reduziram o problema na origem. Condenações contra o governo federal são pagas por um fundo permanente, em geral em cerca de duas semanas depois do pedido completo (Estados Unidos, 2026). Sem fila longa, sobra pouco espaço para um mercado de descontos. O nosso existe porque a espera existe.

## Se decidir vender
A Resolução nº 705, de 2026, do Conselho Nacional de Justiça exige escritura pública e comunicação ao tribunal e ao governo devedor, e criou uma central de cessões, ainda em implantação (Ribeiro, 2026). Sem a comunicação, a venda não produz efeito. Antes de assinar:

1. Consulte no tribunal o número, o valor atualizado e a posição na fila.
2. Peça três ofertas por escrito, sobre o mesmo valor líquido.
3. Receba no ato da escritura, e não “após a homologação”.
4. Recuse pagar taxa para liberar o crédito. Tribunal não cobra isso.
5. Deixe escrito quem suporta o risco se o precatório for reduzido ou cancelado.

Se o crédito for de aposentadoria ou benefício do INSS, espere mais um pouco. O Superior Tribunal de Justiça discute se esse tipo pode ser vendido e se o juiz pode rever o desconto por conta própria. Houve audiência pública em 27 de novembro de 2026, e a decisão não tinha saído quando este texto foi fechado (Instituto Brasileiro de Direito Previdenciário, 2026).

Para quem vende ao governo e quer evitar o processo, vale ler também sobre o [reequilíbrio do contrato público](/artigos/reequilibrio-de-contrato-publico-com-a-cbs/): discutir o preço durante o contrato custa menos que vendê-lo com desconto dez anos depois.
""",
 refs=["BRASIL. **Constituição da República Federativa do Brasil de 1988**. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm>. Acesso em: 1 jan. 2027.", "BRASIL. **Lei nº 10.259, de 12 de julho de 2001**. Institui os Juizados Especiais Federais. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/leis_2001/l10259.htm>. Acesso em: 1 jan. 2027.", "BRASIL. **Lei nº 13.105, de 16 de março de 2015**. Código de Processo Civil. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13105.htm>. Acesso em: 1 jan. 2027.", "BRASIL. Superior Tribunal de Justiça. 2ª Turma. **Recurso Especial nº 1.785.762/RJ**. Relator: Min. Francisco Falcão. Brasília, DF, 2022. Resumo do Informativo nº 751, reproduzido por Damásio. Disponível em: <https://juris.damasio.com.br/jurisprudencia/julgado/751/imposto-de-renda-resp-1-785-762-rj>. Acesso em: 1 jan. 2027.", "CURI, L. São Paulo destinará 1% da RCL para precatórios em 2026. **Migalhas**, 8 maio 2026. Disponível em: <https://www.migalhas.com.br/depeso/455184/sao-paulo-destinara-1-da-rcl-para-precatorios-em-2026>. Acesso em: 1 jan. 2027.", "DELMONDES, F. Credores do Grande ABC ficam até 27 anos na fila para receber precatórios. **Diário do Grande ABC**, Santo André, 18 abr. 2026. Disponível em: <https://www.dgabc.com.br/Noticia/4315300/credores-do-grande-abc-ficam-ate-27-anos-na-fila-para-receber-precatorios>. Acesso em: 1 jan. 2027.", "ESTADOS UNIDOS. Department of the Treasury. **Judgment Fund**: frequently asked questions. Washington, DC, 2026. Disponível em: <https://fiscal.treasury.gov/payments-from-government/judgment-fund/faqs>. Acesso em: 1 jan. 2027.", "INSTITUTO BRASILEIRO DE DIREITO PREVIDENCIÁRIO. **Mercado avisa STJ que controlar deságio inviabiliza cessão de precatórios**. 30 nov. 2026. Disponível em: <https://www.ibdp.org.br/2026/11/30/mercado-avisa-stj-que-controlar-desagio-inviabiliza-cessao-de-precatorios/>. Acesso em: 1 jan. 2027.", "RIBEIRO, P. Precatórios terão novas regras em 2027. **Correio**, Salvador, 30 dez. 2026. Disponível em: <https://www.correio24horas.com.br/brasil/precatorios-terao-novas-regras-em-2027-veja-o-que-pode-mudar-nos-pagamentos-e-na-negociacao-dos-creditos-1226>. Acesso em: 1 jan. 2027.", "WARNER, J. T.; PLEETER, S. The personal discount rate: evidence from military downsizing programs. **American Economic Review**, v. 91, n. 1, p. 33-53, 2001. Resumo. Disponível em: <https://ideas.repec.org/a/aea/aecrev/v91y2001i1p33-53.html>. Acesso em: 1 jan. 2027."],
 casos=[
  ("Recebi uma oferta pelo meu precatório", "Conferimos valor, fila e honorários, transformamos o desconto em taxa anual e dizemos a partir de que preço a venda compensa.", "Olá! Recebi proposta de compra do meu precatório e quero avaliar."),
  ("O meu crédito passa pouco do limite da RPV", "Calculamos quanto custa renunciar ao excesso e quanto tempo isso economiza, antes de o precatório ser expedido pelo tribunal competente.", "Olá! Meu crédito contra o governo passa pouco do limite da RPV."),
  ("A prefeitura não paga há anos", "Verificamos a posição na lista, o direito à preferência, o acordo com desconto e o pedido de bloqueio, quando cabe.", "Olá! Tenho precatório municipal atrasado e quero saber as saídas."),
 ],
 venda=dict(h="48,5% ao ano ou 5,9%: a mesma oferta, duas filas",
  abre="O desconto é igual e o custo é oito vezes maior, conforme o devedor e a data. Nós calculamos isso para o seu crédito antes da resposta ao comprador e, se a venda fizer sentido, cuidamos da escritura. Entregamos:",
  faz=["posição na fila, valor líquido e data provável;", "taxa anual da oferta e preço mínimo aceitável;", "revisão da escritura e comunicação ao tribunal."],
  manda="Você envia o número do processo ou do precatório e a proposta recebida.",
  prazo="", msg="Olá! Li o artigo sobre precatório e quero avaliar uma proposta."),
 pitch="Calculamos quanto custa vender o seu precatório e a partir de que preço compensa.",
 msg="Olá! Li o artigo sobre precatório e quero avaliar uma proposta.",
 chamada="Informe o devedor, o valor, o ano do precatório e a oferta recebida.",
 faq=[
  ("Como descubro a posição do meu precatório na fila?", "Cada tribunal publica a lista em ordem cronológica, no próprio site, em uma área chamada “precatórios”. Procure pelo número do precatório, e não pelo número da ação: são diferentes. Precatório federal aparece no Tribunal Regional Federal da sua região; estadual e municipal, no Tribunal de Justiça do estado. Anote o ano do orçamento, a natureza, alimentar ou comum, e o valor atualizado. Se a lista só mostra iniciais, o advogado da causa consulta com a senha do processo. Desconfie de quem liga sabendo esses dados: a lista é pública, e a ligação não prova que a pessoa trabalha no tribunal."),
  ("Quem comprou o meu precatório pode voltar atrás?", "Depende do contrato. Se a cessão foi comunicada e paga, o risco da demora passa ao comprador. Já a existência do crédito costuma ficar com quem vendeu: se o valor cair por erro de cálculo ou decisão posterior, ele pode pedir a diferença. Leia a cláusula de “evicção” ou de responsabilidade e limite o valor e o prazo dessa cobrança. Recuse a que obriga a devolver tudo com juros se o governo atrasar. A comunicação ao tribunal e ao devedor é condição para a venda valer perante eles (Brasil, 1988, art. 100, § 14)."),
  ("Herdeiro recebe o precatório do pai?", "Recebe, depois de habilitado no processo. Apresentam-se a certidão de óbito, os documentos dos herdeiros e o inventário ou a escritura de partilha, e o tribunal troca o nome do credor. O crédito entra no inventário e sofre o imposto sobre herança. A preferência por idade ou doença vale também para quem recebeu o crédito por herança e preenche o requisito (Brasil, 1988, art. 100, § 2º). Se um dos irmãos tem 62 anos e o crédito é alimentar, a parte dele pode sair antes. Não venda antes da habilitação: o comprador pagará menos por um crédito com documentos pendentes."),
  ("Empresa pode usar precatório de terceiros para pagar imposto?", "A Constituição admite a oferta de créditos próprios ou comprados de terceiros para quitar débitos parcelados ou inscritos em dívida ativa, conforme a lei do ente devedor (Brasil, 1988, art. 100, § 11). Na prática, cada governo regula à sua maneira, e muitos só aceitam o próprio precatório contra a própria dívida. Comprar crédito do estado de São Paulo para pagar tributo federal não funciona. Antes de comprar, confirme por escrito a regra, o percentual aceito e o índice de correção. Ofertas de “quitação de imposto com precatório” por metade do preço costumam terminar em cobrança com multa."),
 ],
 fontes=[], leia=["transacao-pgfn-divida-ativa-desconto", "tempo-para-cobrar-contrato-na-justica-por-estado", "reequilibrio-de-contrato-publico-com-a-cbs"])
TEMA = "processos-e-cobranca"
OUTROS_TEMAS = ["licitacoes", "caixa-credito-e-dividas"]
SUBTEMA = "cobrar-na-justica"
AREA = "reestruturacao-e-credito"
ANCORA = "Precatório e RPV: prazo e perda na venda"
CONVITE = ("Recebeu oferta pelo seu precatório? Envie o valor, o devedor e o ano: calculamos a taxa antes da sua resposta.", None)
CAPA = ("consult", lambda c: f'<g filter="url(#sh)"><g transform="translate(130 510)"><path d="M-20 -230 L130 -320 L280 -230 z" fill="url(#gold)"/><rect x="0" y="-30" width="260" height="30" fill="url(#gold)"/><rect x="18" y="-220" width="36" height="188" fill="url(#cream)"/><rect x="80" y="-220" width="36" height="188" fill="url(#cream)"/><rect x="142" y="-220" width="36" height="188" fill="url(#cream)"/><rect x="204" y="-220" width="36" height="188" fill="url(#cream)"/></g></g><g filter="url(#sh)"><g transform="translate(540 330)"><rect x="-96" y="-180" width="192" height="30" rx="8" fill="url(#gold)"/><rect x="-96" y="150" width="192" height="30" rx="8" fill="url(#gold)"/><path d="M-74 -150 H74 q0 100 -60 150 q60 50 60 150 H-74 q0 -100 60 -150 q-60 -50 -60 -150 z" fill="#dfe8f2" fill-opacity=".6"/><path d="M-46 -80 H46 q-10 46 -46 76 q-36 -30 -46 -76 z M-66 146 q6 -56 66 -84 q60 28 66 84 z" fill="#c9a24b"/></g></g>{c.arrow(690, 340, 790, 340)}{c.coin(950, 345, 112, "R$", fs=86)}')
