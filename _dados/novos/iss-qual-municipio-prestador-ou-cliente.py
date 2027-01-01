# -*- coding: utf-8 -*-
# contas: mapa_mil/B098/contas.py, A4. Limpeza, R$ 50 mil por mês em outro município; 2% na sede e 5% no local do serviço
ARTIGO = dict(slug="iss-qual-municipio-prestador-ou-cliente", data="2027-03-08", chip=("consult", "ISS"), crumb="Município do ISS",
 title="ISS: em qual município a empresa de serviço paga",
 h1="O ISS é pago na cidade do prestador ou na do cliente?",
 desc="A regra é a cidade do prestador, e obra, limpeza e vigilância são exceções. Veja onde está o seu serviço e quanto custa pagar ao município errado.",
 alt="Duas cidades e uma nota de serviço entre elas",
 llms="LC 116, art. 3º: ISS no município do estabelecimento prestador (consultoria, software, contabilidade, engenharia consultiva). Exceções: local da execução (obra, demolição, limpeza, vigilância, jardinagem, eventos), e estabelecimento do tomador (mão de obra, item 17.05). Planos de saúde, cartões e leasing: o STF derrubou em 2023 a regra do domicílio do tomador. Estabelecimento é a unidade que executa, não o endereço formal (art. 4º). IBS segue outra regra (LC 214, art. 11).",
 curta="em regra, na cidade do prestador, entendida como a da unidade que de fato executa o serviço. A lei traz uma lista de exceções em que o imposto vai para outro lugar: obras, limpeza, vigilância e eventos pagam onde o serviço acontece; mão de obra, na cidade da unidade do cliente. O código do serviço na nota define o caminho.",
 corpo="""
## Um contrato na cidade vizinha
Uma empresa com sede em uma cidade que cobra 2% de ISS fecha um contrato de R$ 50 mil por mês em outra, que cobra 5%. Na hora de emitir a primeira nota, o sistema pergunta onde o serviço foi prestado. A resposta vale R$ 1.500 por mês.

Cidade do prestador ou do cliente? A dúvida é de todo negócio que atende fora do próprio endereço. Ela também é do cliente, que pode ser obrigado a reter o imposto.

## O endereço que conta para a lei
O ISS é o imposto municipal sobre serviços. A lei nacional diz que ele é devido no município do estabelecimento prestador (Brasil, 2003, art. 3º). Estabelecimento, aqui, é o local onde a empresa realmente presta o serviço e que forma uma unidade econômica, com gente e estrutura, mesmo que temporária. Os nomes de sede, filial ou escritório são irrelevantes (art. 4º).

Então há duas perguntas, nesta ordem. Meu serviço está na lista de exceções? Se estiver, a própria lista aponta a cidade. Se não estiver, onde fica a unidade que executa o trabalho?

## Encontre o seu serviço
TAB|Município do ISS por tipo de serviço|elaboração própria, com base em Brasil (2003, arts. 3º e 4º, e lista anexa) e CGNFS-e (2026, itens 7.3 e 8.2).
| Serviço | Onde paga | Cuidado |
| Consultoria, contabilidade, advocacia, software | Cidade do prestador | Vale a unidade que executa |
| Engenharia consultiva e projetos (7.01) | Cidade do prestador | Não confundir com a execução da obra |
| Construção, reforma e demolição (7.02, 7.04, 7.05) | Local da obra | Cada obra, uma cidade |
| Limpeza, jardinagem, coleta de lixo | Local do serviço | Um contrato pode ter várias cidades |
| Vigilância e estacionamento | Local do bem ou da pessoa vigiada | Monitoramento tem regra própria |
| Feiras, shows e eventos | Local do evento | Vale para um único dia |
| Fornecimento de mão de obra (17.05) | Cidade da unidade do cliente | Não é a matriz que assina |
| Planos de saúde, cartões e leasing | Cidade do prestador | O texto da lei diz outra coisa, e o STF o derrubou |

A Tabela 1 resolve a maioria dos casos. Repare nas linhas dois e três: quem projeta paga onde está, quem constrói paga onde constrói. Um contrato que junta as duas coisas precisa separar os valores, senão o município da obra cobra sobre tudo.

A última linha mostra por que não basta ler a lei. Em 2016 e 2020, o Congresso mandou recolher o ISS desses serviços na cidade de quem contrata. Em 2023, o Supremo invalidou a mudança, e as frases continuam impressas no texto oficial (Contábeis, 2023).

A linha da mão de obra traz outro engano frequente. Se a nota usa o CNPJ e o endereço da matriz do cliente, o sistema manda o imposto para a cidade da matriz, mesmo com a equipe trabalhando em outra (CGNFS-e, 2026, item 7.3). Informe o endereço da unidade que recebe as pessoas.

AD

## Pagar na cidade errada não quita a conta
Volte ao contrato de R$ 50 mil por mês e suponha que o serviço seja limpeza. O imposto é devido onde a equipe trabalha.

GRAF|Gráfico 1 – ISS de um ano de contrato, em R$ mil|Limpeza em outro município, R$ 50 mil por mês; 2% na sede e 5% no local; sem multa e juros|elaboração própria, com Brasil (2003).
: Pago na sede, por engano = 12 | 12
: Devido no local = 30 | 30
: Pago na sede e cobrado no local = 42 | 42 | *

O Gráfico 1 mostra por que o engano não sai barato. A empresa economizou R$ 18.000 na aparência. Quando a cidade do serviço cobra, deve R$ 30.000, e os R$ 12.000 pagos na sede não são transferidos de um cofre para outro. No ano, saem do caixa R$ 42 mil. É preciso pedir a devolução a um município e pagar ao outro. Além disso, a nota com local errado pode travar a certidão negativa (CGNFS-e, 2026, item 29.3).

Agora troque o serviço. Se o mesmo contrato for de consultoria, e a equipe trabalhar na sede, com reuniões na cidade do cliente, a conta correta é a primeira: R$ 1.000 por mês na cidade do prestador. Se o cliente insistir em reter 5%, estará recolhendo para quem não tem direito. O que inverte a resposta é a natureza do serviço e o lugar em que ele é feito, não a cidade de quem paga.

Existe um meio-termo que dá trabalho. Uma consultoria que mantém seis pessoas durante dez meses dentro do cliente, com mesa, equipamento e coordenação, pode ter criado ali uma unidade econômica temporária. Nesse caso, a cidade do cliente ganha um argumento.

## O que o STJ decidiu em 2026
Em maio, foi noticiada a decisão sobre uma empresa de Natal que fornecia mão de obra na área de saúde a outros municípios do Rio Grande do Norte. Natal cobrou o ISS por ser a cidade da empresa, e perdeu: o imposto era das cidades onde o serviço aconteceu (Rota da Jurisprudência, 2026). Em novembro, a ministra Regina Helena Costa manteve decisão contra Maceió, em ação de uma consultoria com sede ali e trabalho fora. Para ela, a competência é do município onde há uma unidade capaz de realizar o serviço e onde ele se completa (Superior Tribunal de Justiça, 2026).

São decisões individuais, e a segunda se apoiou nas provas aceitas pelo tribunal local. Não servem como autorização automática para escolher a cidade. Servem de aviso: o endereço do contrato social, sozinho, não decide. Se duas prefeituras já cobram o mesmo serviço, há caminhos próprios, como a consignação em pagamento, em que o juiz define quem recebe.

## Nos Estados Unidos, a briga foi a mesma
Lá, a discussão era sobre vendas pela internet. Em 2018, a Suprema Corte permitiu que os Estados cobrassem o imposto com base no destino, isto é, onde está o comprador. Depois disso, a arrecadação cresceu mais rápido em condados rurais do Tennessee e mais devagar nos de fronteira, segundo indícios de um estudo que lemos por resumo (Bruce; Fox; Shute, 2023). Mudar o lugar do imposto muda quem recebe e quem disputa empresas.

O Brasil caminha nessa direção. O IBS, que vai substituir o ISS até 2033, tem regra própria de local, mais ligada ao destinatário (Brasil, 2025, art. 11). Até lá, a empresa convive com dois critérios na mesma nota. Não use a cidade do ISS para preencher a do IBS sem conferir.

## Antes da próxima nota
Separe os contratos em duas listas: os que estão na exceção e os que seguem a regra. Para cada um da primeira, anote a cidade, a alíquota e se o cliente [retém o imposto na fonte](/artigos/retencao-na-fonte-nota-de-servico-ir-inss-iss/). Confira o código do serviço, porque é ele que faz o emissor escolher o município, e veja no texto sobre a [nota de serviço nacional](/artigos/nota-fiscal-de-servico-nacional-o-que-muda/) como o sistema preenche esse campo.

Guarde ordem de serviço, lista de presença e fotos do local, que provam onde o trabalho foi feito. E escreva no [contrato](/artigos/contrato-de-prestacao-de-servicos-modelo-e-clausulas/) onde o serviço será executado e quem recolhe. Se já houve pagamento para a cidade errada, aja antes de completar cinco anos do primeiro recolhimento.
""",
 graficos=[], refs=["BRASIL. **Lei Complementar nº 116, de 31 de julho de 2003**. Dispõe sobre o imposto sobre serviços de qualquer natureza. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp116.htm>. Acesso em: 1º jan. 2027.", "BRASIL. **Lei Complementar nº 214, de 16 de janeiro de 2025**. Institui o IBS, a CBS e o Imposto Seletivo. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm>. Acesso em: 1º jan. 2027.", "BRUCE, D.; FOX, W. F.; SHUTE, A. M. **Wayfair**: a step towards the destination, but sales tax competition remains. Cambridge, MA: National Bureau of Economic Research, 2023. (NBER Working Paper, 31074). Resumo disponível em: <https://www.nber.org/papers/w31074>. Acesso em: 1º jan. 2027.", "CGNFS-E. Comitê Gestor da Nota Fiscal de Serviço Eletrônica. **Perguntas frequentes**. Brasília, DF, 2026. Disponível em: <https://www.gov.br/nfse/pt-br/perguntas-frequentes>. Acesso em: 1º jan. 2027.", "CONTÁBEIS. **STF anula normas de ISS em saúde e atividades financeiras**. 13 jun. 2023. Disponível em: <https://www.contabeis.com.br/noticias/57401/stf-anula-normas-de-iss-em-saude-e-atividades-financeiras/>. Acesso em: 1º jan. 2027.", "ROTA DA JURISPRUDÊNCIA. **STJ reafirma que ISS é devido no local da efetiva prestação dos serviços**: AREsp 3.020.879/RN. 6 maio 2026. Disponível em: <https://rotadajurisprudencia.com.br/2026/05/stj-reafirma-que-iss-e-devido-no-local-da-efetiva-prestacao-dos-servicos/>. Acesso em: 1º jan. 2027.", "SUPERIOR TRIBUNAL DE JUSTIÇA. **Recurso Especial nº 2.305.154/AL**. Relatora: Ministra Regina Helena Costa. Decisão de 3 nov. 2026. Reprodução. Disponível em: <https://rotadajurisprudencia.com.br/wp-content/uploads/2026/11/202604682938.pdf>. Acesso em: 1º jan. 2027."], pitch="", msg="", chamada="",
 faq=[("Trabalho de casa para clientes de outra cidade. Onde pago?", "Em regra, na cidade onde a sua empresa está e onde você trabalha. Programação, design, consultoria, contabilidade e marketing seguem a regra geral, e a cidade do cliente não muda nada. O fato de ele estar em outro Estado também não. Alguns clientes, porém, têm sistema que retém ISS de todo prestador de fora. Mostre o código do serviço e o artigo da lei, e peça a correção antes do pagamento. O Supremo já decidiu que o município não pode obrigar o prestador de fora a se cadastrar ali, sob pena de retenção, quando o imposto não é dele."),
      ("Tenho uma obra em outra cidade. Preciso abrir filial?", "Para pagar o ISS, em geral não. O imposto é devido no município da obra, e o recolhimento pode ser feito por guia própria ou por retenção do contratante, conforme a lei local. Alguns municípios pedem cadastro simplificado da obra, e convém conferir antes de começar. Filial faz sentido quando a empresa terá estrutura permanente, equipe fixa e vários contratos no local. Ela traz outras obrigações, como alvará, contabilidade e declarações. A decisão deve sair do plano de negócios naquela cidade, e não do imposto de um único contrato."),
      ("O município do cliente pode exigir cadastro da minha empresa?", "Não com a penalidade de reter o ISS. No Tema 1020, o Supremo considerou inconstitucional a regra municipal que obriga o prestador de fora a se cadastrar e manda o cliente reter o imposto se ele não se cadastrar. O caso era de São Paulo, e a tese vale para todos. Isso não impede que o município cobre o que é realmente dele, nos serviços da lista de exceções. Se você sofreu retenção por falta desse cadastro, em serviço cujo imposto era da sua cidade, pode pedir a devolução dos últimos cinco anos."),
      ("E se o serviço for feito em várias cidades ao mesmo tempo?", "Nos serviços da lista de exceções, divida o valor por cidade. Um contrato de limpeza em quatro agências de quatro municípios gera quatro notas, ou uma nota com a parcela de cada local, conforme o sistema. Use um critério que se possa provar, como número de pessoas, horas ou metragem de cada unidade, e repita-o todo mês. Nos serviços da regra geral, não há divisão: paga-se na cidade da unidade que executa. Se a empresa tem duas filiais trabalhando no mesmo projeto, a divisão volta a ser necessária, agora entre as filiais."),
      ("Quem está no Simples também precisa olhar o município?", "Sim. O ISS é pago dentro do DAS, mas a empresa informa no PGDAS-D para qual município vai a parcela de cada receita. Se informar só o da sede, o dinheiro segue para o lugar errado, e a cidade da obra pode cobrar. Quando há retenção pelo cliente, a receita é marcada como ISS retido, para não pagar duas vezes. O percentual retido é o efetivo da empresa, que deve estar na nota. A alíquota do município do cliente não se aplica, porque no Simples o ISS segue a tabela da lei nacional.")],
 fontes=[], leia=["nota-fiscal-de-servico-nacional-o-que-muda", "retencao-na-fonte-nota-de-servico-ir-inss-iss", "exportacao-de-servicos-cbs-ibs-iss"],
 casos=[("Atendo clientes em várias cidades", "Classificamos cada contrato, indicamos município, alíquota e retenção e deixamos a regra escrita e pronta para quem emite a nota.", "Olá! Li o artigo sobre o município do ISS. Atendo clientes em várias cidades."),
  ("Paguei o ISS para a cidade errada", "Calculamos o que é devido em cada município, pedimos a devolução de um e acertamos com o outro na ordem que custa menos.", "Olá! Li o artigo sobre o município do ISS. Acho que paguei para a cidade errada."),
  ("O cliente reteve um ISS que não devia", "Conferimos o código do serviço e o local, preparamos o pedido de correção ao cliente e a devolução ao prestador.", "Olá! Li o artigo sobre o município do ISS. O cliente reteve ISS indevido.")],
 venda=dict(h="R$ 42 mil em um ano: o custo de recolher o ISS na cidade errada", abre="No contrato de limpeza do exemplo, um ano de notas com o local errado soma R$ 42 mil, antes de multa e juros. Corrigir no primeiro mês custa um cancelamento e uma nota nova. Nós classificamos os contratos antes que a diferença se acumule:",
  faz=["identificamos o código e a cidade certa de cada contrato;", "conferimos retenções e notas dos últimos cinco anos;", "pedimos a devolução e acertamos o que for devido, nessa ordem de prioridade."],
  manda="Conte que serviço presta, onde fica a empresa, onde a equipe trabalha e quem é o município do cliente. Uma nota recente ajuda.", prazo=None,
  msg="Olá! Li o artigo sobre o município do ISS. Presto serviço de "))
TEMA = "credito-e-nota-fiscal"
OUTROS_TEMAS = ["prestadores-de-servicos"]
SUBTEMA = "icms-iss-e-outros"
AREA = "consultoria-tributaria"
ANCORA = "município em que o ISS é devido"
CONVITE = ("Atende clientes em outra cidade? Diga o serviço e os municípios, e indicamos onde pagar.", None)
CAPA = ("consult", lambda c: f'{c.store(150, 215, 1.25)}{c.arrow(460, 310, 560, 310)}{c.doc(590, 150, 220, 320, 6)}{c.arrow(840, 310, 930, 310)}{c.coin(1040, 310, 75, "?", fs=54)}')
