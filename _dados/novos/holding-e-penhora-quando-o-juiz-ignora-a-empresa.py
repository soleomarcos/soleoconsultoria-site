# -*- coding: utf-8 -*-
# contas: mapa_mil/B031/contas.py, bloco 8. Bens penhoráveis 1.500 + 900 + 200 = 2.600; dívidas 900 + 300 = 1.200; sobram 1.700, 1.100 e 200
ARTIGO = dict(slug="holding-e-penhora-quando-o-juiz-ignora-a-empresa", data="2027-02-02", chip=("consult", "Holding e sucessão"), crumb="Holding e penhora",
 title="Holding e penhora: quando o juiz ignora a empresa",
 h1="Holding e penhora: em que situação passar bens para a empresa é visto como fraude",
 desc="Quem deve R$ 1,2 milhão pode transferir um galpão e não o outro. Veja a conta, a linha do tempo e quatro decisões do STJ sobre fraude e holding.",
 alt="Galpão e uma seta que aponta para um contrato com uma moeda ao lado",
 llms="holding e penhora: fraude contra credores (Código Civil, arts. 158 a 165), fraude à execução (CPC, art. 792), desconsideração inversa (Código Civil, art. 50, § 3º; CPC, art. 133), penhora de quotas (CPC, art. 861), dívida ativa (CTN, art. 185), decisões do STJ: Tema 1.210, EREsp 1.896.456, REsp 1.792.271, AREsp 2.847.102; teste de solvência com exemplo de R$ 2,6 milhões em bens e R$ 1,2 milhão de dívida.",
 curta="o juiz passa por cima da holding em três situações: quando a transferência deixou o dono sem bens para pagar o que já devia, quando foi feita com um processo capaz de quebrá-lo em andamento e quando a empresa paga as contas dele como se fosse uma carteira. Fora disso, a holding é respeitada, mas as quotas dela podem ser penhoradas.",
 corpo="""
## A mesma holding, duas datas
O dono de uma transportadora avalizou um empréstimo da empresa em março. Em outubro, criou uma holding e passou para ela dois galpões que estavam no nome dele. No ano seguinte, a transportadora perdeu contratos, o empréstimo atrasou e o banco foi à Justiça. O advogado do banco encontrou a holding na primeira busca.

Se a holding tivesse nascido cinco anos antes, a conversa seria outra. A data pesa, mas não decide sozinha. O que o juiz verifica é se, no dia da transferência, já havia dívida e se sobrou patrimônio para pagá-la. Quando transferir bens é organização, e quando é fraude? A pergunta serve a quem tem aval em banco, imposto em atraso ou processo trabalhista e pensa em uma holding.

## O que muda de dono quando o imóvel entra na holding
**Holding** é uma empresa que guarda bens da família. Ao entrar com o galpão, o dono entrega o imóvel e recebe quotas do mesmo valor. O patrimônio dele troca de forma e continua existindo. O credor que antes penhoraria o galpão pode penhorar as quotas, e a lei prevê o passo a passo: balanço especial em até três meses, oferta aos sócios e, se ninguém comprar, liquidação (Brasil, 2015, art. 861).

O problema costuma nascer no ato seguinte, a doação das quotas aos filhos. Doar tira valor do patrimônio e não põe nada no lugar. Uma sequência de integralização e doação, feita em poucas semanas por quem está endividado, é lida pelo juiz como um ato só.

## Três caminhos do credor
A lei dá ao credor três instrumentos, e cada um pede uma prova. A Tabela 1 os compara.

TAB|Como o credor alcança o bem transferido|elaboração própria, com base em Brasil (2002, arts. 50, 158, 159, 161 e 178; 2015, arts. 133, 134 e 792).
| Caminho | O que o credor prova | Como corre |
| Fraude contra credores | Dívida anterior e dono sem bens suficientes; na venda, também que a insolvência era conhecida | Ação própria, em até 4 anos do negócio |
| Fraude à execução | Processo em andamento, na data da transferência, capaz de deixar o dono sem bens | No próprio processo; quem recebeu é ouvido em 15 dias |
| Desconsideração inversa | Abuso: contas misturadas ou empresa usada para prejudicar credores | Pedido dentro do processo, com defesa da holding |

Na doação, a primeira linha fica mais fácil para o credor. O ato gratuito de quem já não pode pagar, ou fica assim por causa dele, pode ser anulado mesmo que o doador ignore a situação (Brasil, 2002, art. 158). A regra parte de uma escolha: entre quem recebeu de graça e quem emprestou, protege-se quem emprestou.

O imposto tem regra mais dura. Depois da inscrição em dívida ativa, a transferência é presumida fraudulenta, salvo se o devedor reservar bens suficientes para pagar (Brasil, 1966, art. 185). Essa ressalva contém o critério que serve para todos os casos: quanto sobrou.

## O teste do que sobra
Voltemos ao dono da transportadora. Ele tem o galpão A, de R$ 1,5 milhão, o galpão B, de R$ 900 mil, e R$ 200 mil aplicados. São R$ 2,6 milhões que um credor pode penhorar; a casa em que mora fica fora da conta. Do outro lado, o aval é de R$ 900 mil e há R$ 300 mil de impostos no nome dele. A dívida soma R$ 1,2 milhão.

GRAF|Gráfico 1 – O que sobra para os credores depois da doação|em R$ mil; a dívida é de R$ 1,2 milhão|elaboração própria, com os dados do exemplo.
: Nenhuma doação = 2600 | R$ 2,6 milhões
: Doa só o galpão B = 1700 | R$ 1,7 milhão | *
: Doa só o galpão A = 1100 | R$ 1,1 milhão
: Doa os dois = 200 | R$ 200 mil

AD

O Gráfico 1 mostra o ponto de virada. Ao doar as quotas que correspondem ao galpão B, sobram R$ 1,7 milhão, mais do que a dívida, e a família tem uma defesa sólida. Ao doar o galpão A, faltam R$ 100 mil. A diferença entre os dois atos é de R$ 600 mil no valor doado, e ela separa o planejamento da fraude.

A premissa sensível é o preço. Se os galpões valem 30% menos em venda forçada, o B sai e restam R$ 1,05 milhão no A, mais R$ 200 mil aplicados. São R$ 1,25 milhão, apenas R$ 50 mil acima da dívida. Por isso o teste deve usar valor de venda rápida, com avaliação datada e guardada junto do contrato.

## O que o STJ decidiu em quatro casos
As decisões ajudam a ver onde passa a linha.

**A falta de bens não basta para atingir outra pessoa.** Em 2026, a Segunda Seção fixou que a desconsideração exige prova de abuso. Não encontrar bens ou fechar a empresa de modo irregular é pouco (STJ, 2026a, Tema 1.210). Vale para proteger a holding que nunca se misturou com o dono.

**Doação a filhos, com usufruto para os pais, durante a execução é ineficaz.** A mesma Seção decidiu em 2025 que, nessa hipótese, o credor não depende de penhora já registrada no imóvel (STJ, 2025a). O argumento é que a família continuou usando o bem e só mudou o nome no registro.

**Os filhos que receberam bens não viram devedores.** No REsp 1.792.271, a Quarta Turma recusou a desconsideração contra filhos donatários que não eram sócios. O caminho correto era a ação que ataca a doação (STJ, 2025b). Lima e Cosentino (2025) estudaram o caso e mostram por que a escolha do instrumento importa. A decisão foi por maioria.

**A neta também não segura o imóvel.** Em março de 2026, a Quarta Turma tratou como fraude a doação de um imóvel à neta, com usufruto, feita depois da citação. A má-fé foi presumida pelo parentesco (STJ, 2026b). Contra um terceiro que havia trocado imóvel com o mesmo devedor, a exigência é maior: penhora registrada ou prova de má-fé.

Lidas em conjunto, elas mostram que o tribunal protege a separação entre pessoa e empresa e, ao mesmo tempo, desfaz a transferência gratuita feita com o processo aberto. Lemos os resultados em notícias, no informativo e no artigo citado, e não nos votos inteiros.

## Quando a holding vira carteira do dono
Mesmo uma holding antiga pode ser ignorada se o dia a dia a contradiz. O Código Civil chama de confusão patrimonial, entre outros sinais, a empresa que paga repetidamente contas do sócio e a transferência de bens sem contrapartida (Brasil, 2002, art. 50, § 2º). A regra vale nos dois sentidos: a holding pode responder pela dívida do sócio (art. 50, § 3º).

Três hábitos criam essa prova: morar no imóvel da holding sem contrato nem aluguel, pagar cartão pessoal pela conta dela e receber aluguel no CPF do dono. Pertencer ao mesmo grupo econômico, sozinho, não autoriza a medida (art. 50, § 4º).

## Nos Estados Unidos, a lei de alguns Estados vai pelo caminho contrário
Dezessete Estados americanos permitiam, em 2018, que a pessoa pusesse bens em um fundo fiduciário do qual ela mesma é beneficiária, com barreiras contra credores. O professor James White, da Universidade de Michigan, sustenta que essas transferências são, em essência, fraude contra credores com outro nome (White, 2018; lemos o resumo). O Brasil não tem figura equivalente. Aqui, o contrato que promete blindagem encontra os três caminhos da Tabela 1.

## Antes de transferir, faça a conta com data
A holding resiste quando nasce antes da dívida ou deixa bens de sobra, recebe o imóvel pelo valor correto e tem vida própria. No exemplo, o galpão B passaria no teste, e o A não.

Reúna, na semana da decisão, a lista de avais e fianças, as certidões de processos e de dívida ativa e uma avaliação dos imóveis. Se já existe execução, trate primeiro a dívida: veja [até onde o sócio responde por imposto](/artigos/execucao-fiscal-quando-o-socio-responde/) e [o que o aval põe em risco](/artigos/aval-e-fianca-o-que-o-socio-poe-em-risco/). Se não existe, compare os custos em [holding ou inventário](/artigos/holding-ou-inventario-comparacao-com-numeros/) e veja [o que a holding resolve](/artigos/holding-familiar-o-que-e-como-funciona/).
""",
 refs=["BRASIL. **Lei nº 5.172, de 25 de outubro de 1966**. Código Tributário Nacional. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l5172compilado.htm>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei nº 10.406, de 10 de janeiro de 2002**. Institui o Código Civil. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei nº 13.105, de 16 de março de 2015**. Código de Processo Civil. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13105.htm>. Acesso em: 31 dez. 2026.", "LIMA, V. C.; COSENTINO, M. E. M. Quando o planejamento sucessório confronta o credor: análise à luz do julgamento do REsp n. 1.792.271/SP. **Revista da FGV Direito SP (RJP)**, São Paulo, v. 4, n. 2, p. 82-97, 2025. Disponível em: <https://periodicos.fgv.br/rjp/article/download/94194/88267/220848>. Acesso em: 31 dez. 2026.", "STJ. SUPERIOR TRIBUNAL DE JUSTIÇA. EREsp 1.896.456. Segunda Seção. 2025a. Notícia: **STJ**: não é preciso penhora registrada para fraude à execução em doação. Migalhas, 5 mar. 2025. Disponível em: <https://www.migalhas.com.br/quentes/425684/stj-nao-e-preciso-penhora-registrada-para-fraude-a-execucao-em-doacao>. Acesso em: 31 dez. 2026.", "STJ. SUPERIOR TRIBUNAL DE JUSTIÇA. REsp 1.792.271/SP. Quarta Turma. Relator: Antonio Carlos Ferreira. Julgado em 1º abr. 2025. 2025b. Notícia: **STJ afasta IDPJ de filhos de empresário executado que receberam bens**. Migalhas, 2025. Disponível em: <https://www.migalhas.com.br/quentes/431700/stj-afasta-idpj-de-filhos-de-empresario-executado-que-receberam-bens>. Acesso em: 31 dez. 2026.", "STJ. SUPERIOR TRIBUNAL DE JUSTIÇA. Tema 1.210: REsp 1.873.187 e 1.873.811. Segunda Seção. Relator: Raul Araújo. 2026a. Notícia: **STJ afasta desconsideração automática por falta de bens da empresa**. Migalhas, 7 maio 2026. Disponível em: <https://www.migalhas.com.br/quentes/455465/stj-afasta-desconsideracao-automatica-por-falta-de-bens-da-empresa>. Acesso em: 31 dez. 2026.", "STJ. SUPERIOR TRIBUNAL DE JUSTIÇA. AREsp 2.847.102/GO. Quarta Turma. Relator: Raul Araújo. Julgado em 16 mar. 2026. 2026b. **Informativo de jurisprudência**, reproduzido pelo CNB/SP. Disponível em: <https://cnbsp.org.br/2026/04/13/anoreg-sp-informativo-de-jurisprudencia-do-stj-reafirma-que-doacao-de-bens-a-descendentes-durante-processo-nao-impede-penhora/>. Acesso em: 31 dez. 2026.", "WHITE, J. J. Fraudulent conveyances masquerading as asset protection trusts. **Uniform Commercial Code Law Journal**, v. 47, n. 4, 2018. Resumo disponível em: <https://repository.law.umich.edu/articles/2540>. Acesso em: 31 dez. 2026."], pitch="", msg="", chamada="",
 faq=[("Bem que está na holding pode ser penhorado por dívida do sócio?", "O imóvel pertence à holding, e a dívida é do sócio. Em regra, o credor penhora as quotas dele, e o imóvel fica onde está (Brasil, 2015, art. 861). A sociedade apresenta balanço especial, oferece as quotas aos demais sócios e, sem comprador, paga o valor ao credor, o que pode obrigar a vender bens. O imóvel só é alcançado diretamente quando a transferência é tida por fraude ou quando se prova abuso, como contas misturadas. Uma holding em que o devedor tem 98% das quotas protege pouco: o credor chega a quase todo o valor pelo caminho das quotas."),
      ("Quanto tempo antes da dívida a holding precisa existir?", "A lei não fixa um tempo mínimo. A fraude contra credores protege quem já era credor na data do ato (Brasil, 2002, art. 158, § 2º). Se a dívida nasceu depois da transferência, esse credor, em princípio, não pode pedir a anulação. O cuidado está nas dívidas que já existem sem ter vencido, como o aval assinado e o imposto não declarado: elas contam. A ação para anular pode ser proposta em até quatro anos do negócio (art. 178, II). Guarde a avaliação dos bens e a lista de dívidas do dia da transferência. Elas provam que sobrou patrimônio."),
      ("Doar as quotas com cláusula de impenhorabilidade protege?", "Protege o bem contra dívidas de quem recebe. A cláusula impede, em regra, que o credor do filho penhore as quotas doadas. Ela não serve contra os credores de quem doou. Se o pai já devia e ficou sem bens, a doação pode ser anulada, com cláusula ou sem ela. No exemplo do artigo, a cláusula em nada mudaria o caso do galpão A, porque o problema está nos R$ 100 mil que faltam para cobrir a dívida do doador. Escreva a cláusula para proteger os filhos das dívidas deles e faça a conta de sobra para responder pelas suas."),
      ("A holding pode ser atingida por dívida trabalhista da empresa da família?", "Pode, em situações específicas. A holding que integra o mesmo grupo econômico responde quando há atuação conjunta e interesse comum, e a Justiça do Trabalho usa regras próprias para avaliar isso. Ter os mesmos sócios não basta. O risco cresce quando a holding paga salários, contrata para a operação, divide caixa ou usa o mesmo endereço e os mesmos empregados. Se a holding só tem imóveis e os aluga à operação, com contrato, preço de mercado e pagamento em conta, a separação fica demonstrada. Reveja esses quatro pontos uma vez por ano, com os extratos na mão."),
      ("Já transferi os bens e agora fui processado. O que fazer?", "Reúna a linha do tempo: data de cada dívida, data da transferência, data da citação e bens que ficaram no seu nome em cada uma. Se sobrava patrimônio na data do ato, a prova é documental e deve ser apresentada cedo. Se não sobrava, desfazer parte da doação ou oferecer outro bem em garantia pode evitar que tudo seja discutido. Quem recebeu o bem será intimado antes da decisão e tem 15 dias para se defender (Brasil, 2015, art. 792, § 4º). Não faça nova transferência depois da citação, porque ela piora a leitura das anteriores.")],
 fontes=[], leia=["aval-e-fianca-o-que-o-socio-poe-em-risco", "holding-familiar-o-que-e-como-funciona", "execucao-fiscal-quando-o-socio-responde"],
 casos=[("Tenho aval em banco e quero fazer holding", "Listamos avais, impostos e processos, aplicamos o teste do que sobra e dizemos quais bens podem ser transferidos agora e quais devem esperar.", "Olá! Li o artigo sobre holding e penhora. Tenho aval em banco e quero organizar os bens."),
  ("O credor pediu para atingir a holding", "Montamos a linha do tempo com dívidas, transferências e bens restantes, e reunimos os contratos e extratos que mostram a vida própria da empresa.", "Olá! Li o artigo sobre holding e penhora. Um credor quer atingir a nossa holding."),
  ("A holding paga contas pessoais", "Separamos as contas, escrevemos os contratos de aluguel e de empréstimo que faltam e ajustamos a contabilidade antes que a mistura vire prova.", "Olá! Li o artigo sobre holding e penhora. A nossa holding paga despesas da família.")],
 venda=dict(h="R$ 100 mil a menos separaram o planejamento da fraude no exemplo", abre="Doar um galpão deixava bens de sobra; doar o outro deixava o dono devendo mais do que tinha. O contrato da holding seria igual nos dois casos. A conta de quanto sobra, com data e avaliação, é o que muda o resultado, e nós a fazemos antes do registro:",
  faz=["levantamos dívidas, avais, processos e certidões na data da transferência;", "calculamos quanto sobra em venda rápida, bem por bem;", "organizamos contratos, contas e registros para a holding ter vida própria."],
  manda="Envie primeiro a lista de bens e de avais, mesmo incompleta. Depois do contato, marcamos a primeira reunião e mostramos o que pode ser transferido hoje.", prazo=None,
  msg="Olá! Li o artigo sobre holding e penhora. Quero saber o que posso transferir sem risco de fraude."))
TEMA = "socios-e-sucessao"
OUTROS_TEMAS = ["processos-e-cobranca"]
SUBTEMA = "holding"
AREA = "holding-e-sucessao"
ANCORA = "Holding e penhora: quando o juiz ignora a empresa"
CONVITE = ("Tem dívida, aval ou processo e pensa em holding? Envie a lista de bens, e dizemos o que pode ser transferido.", None)
CAPA = ("consult", lambda c: f'<g filter="url(#sh)"><polygon points="170,300 330,200 490,300" fill="{c.GOLD}"/><rect x="190" y="298" width="280" height="190" fill="{c.CREAM}"/><rect x="270" y="360" width="120" height="128" fill="{c.INK}" opacity=".85"/></g>{c.arrow(530, 350, 660, 350)}{c.doc(720, 140, 270, 370, 8)}{c.coin(1000, 440, 88, "R$")}')
