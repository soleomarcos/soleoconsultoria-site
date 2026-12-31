# -*- coding: utf-8 -*-
# contas: mapa_mil/B042/contas.py, bloco 2. Taxa de 12% ao ano. Plano: 160 mil em 8 parcelas anuais a partir do 3º ano = 79.203; alternativa: 240 mil em 5 parcelas a partir do 2º ano = 154.490; falência: 48 mil no 9º ano = 17.309; empate = 45%
ARTIGO = dict(slug="voto-do-credor-na-assembleia-aprovar-ou-rejeitar-o-plano", data="2027-02-05", chip=("consult", "Dívidas e crédito"), crumb="Voto do credor na assembleia",
 title="Voto do credor na recuperação judicial: quando votar contra",
 h1="Voto do credor na assembleia: quando aprovar, quando votar contra e quando apresentar outro plano",
 desc="Um crédito de R$ 400 mil vale R$ 79 mil no plano, R$ 17 mil na falência e R$ 154 mil no plano dos credores. A conta que decide o voto na assembleia.",
 alt="Três documentos de proposta e um deles marcado como escolhido",
 llms="como o credor deve votar na assembleia de recuperação judicial: valor presente do plano, da falência e do plano alternativo, probabilidade de empate de 45%, quóruns por classe (Lei 11.101/2005, arts. 41, 45, 56 e 58), cram down, apoio de 25% ou 35% dos créditos para o plano dos credores, voto abusivo (art. 39, § 6º; STJ, REsp 1.880.358; TJSP, AI 2180329-07.2022.8.26.0000), dados da ABJ e teste do melhor interesse dos Estados Unidos.",
 curta="votar contra ajuda quando existe algo melhor do que a falência depois da rejeição: um plano dos próprios credores ou uma proposta nova do devedor. Sem isso, a rejeição tende a levar à falência, em que o credor sem garantia costuma receber menos. A decisão sai de três valores trazidos para hoje e da chance real de reunir apoio.",
 corpo="""
## Três valores para o mesmo crédito
Uma distribuidora de embalagens tem R$ 400 mil a receber de uma rede de lojas em recuperação judicial. O plano oferece 40% do valor, com dois anos sem pagar nada e oito parcelas anuais. Na mesa ao lado, um banco diz que votará contra e convida a distribuidora a fazer o mesmo.

Quando o voto contrário melhora a posição de quem vota? O dono da distribuidora tem poucos dias para responder, e a raiva de levar um corte de 60% costuma decidir por ele. Esta página troca a raiva por uma conta que cabe em meia folha.

O ponto de partida é o **valor presente**: quanto vale hoje um dinheiro que só chega depois. Usamos 12% ao ano. Trazido para hoje, o plano da rede vale R$ 79.203, ou 20% do crédito. O corte anunciado era de 60%; o corte de verdade, contada a espera, é de 80%.

## O que acontece se a maioria disser não
**Assembleia geral** é a reunião em que os credores decidem sobre o plano. **Classe** é o grupo em que cada um vota: trabalhistas, credores com garantia real, credores sem garantia e pequenas empresas. A distribuidora está na terceira.

Rejeitado o plano, há dois caminhos. O juiz pode aprová-lo mesmo assim, se o apoio foi quase suficiente. Ou o administrador judicial pergunta à assembleia se ela quer trinta dias para apresentar um **plano dos credores**. Se ninguém quiser, ou se esse segundo plano também cair, o juiz decreta a falência (Brasil, 2005, arts. 56 e 58-A).

O valor da falência precisa entrar na conta. Um estudo com processos brasileiros encontrou recuperação média de 12% do crédito, depois de nove anos (Jupetipe et al., 2017). Aplicada aos R$ 400 mil, a média dá R$ 48 mil no nono ano, ou R$ 17.309 hoje.

O plano dos credores, no exemplo, pagaria 60% em cinco parcelas anuais, com um ano de espera: R$ 154.490 hoje.

GRAF|Gráfico 1 – Quanto valem hoje R$ 400 mil em cada desfecho|em milhares de reais, a 12% ao ano|elaboração própria; falência com a média de Jupetipe et al. (2017), demais valores do exemplo.
: Plano dos credores = 154.49 | R$ 154,5 mil
: Plano do devedor = 79.203 | R$ 79,2 mil | *
: Falência = 17.309 | R$ 17,3 mil

## A chance que justifica o voto contrário
Votar contra troca R$ 79 mil quase certos por um sorteio entre R$ 154 mil e R$ 17 mil. O voto se paga quando a chance de sair o plano melhor passa de 45%. Abaixo disso, a média do sorteio perde para o que já está na mesa.

O número muda com a proposta. Se o plano original cortasse 90%, com os mesmos prazos, valeria R$ 19.801, quase o mesmo que a falência, e bastariam 2% de chance. Por isso, um corte extremo torna o voto contrário racional, e a decisão do STJ que veremos adiante parte desse raciocínio. A premissa mais frágil é a média de 12%: peça ao administrador judicial a lista de bens e a ordem de pagamento para estimar a falência desta empresa.

AD

## Quantos votos fazem diferença
Depois da conta, vem a força. O voto da distribuidora pesa de duas formas na classe dela: pelo valor, que é proporcional ao crédito, e por cabeça, que é igual para todos.

TAB|Quem decide na assembleia, em percentual dos presentes|elaboração própria, com base em Brasil (2005, arts. 37, 41, 45, 56 e 58).
| O que se vota | Exigência |
| Aprovar nas classes com garantia real e sem garantia | Mais da metade do valor e mais da metade das cabeças, em cada classe |
| Aprovar nas classes trabalhista e de pequenas empresas | Mais da metade das cabeças |
| Aprovação pelo juiz, apesar da rejeição | Mais da metade do valor total; 3 de 4 classes, 2 de 3 ou 1 de 2; mais de um terço na classe contrária |
| Abrir prazo para o plano dos credores | Mais da metade dos créditos presentes |
| Apresentar o plano dos credores | Apoio escrito de mais de 25% dos créditos totais ou de mais de 35% dos presentes |

A segunda linha de defesa do devedor é a terceira linha da tabela, que os advogados chamam de cram down. Se faltou pouco em uma classe só, a rejeição não segura o plano.

Reunir 35% parece muito para um fornecedor, e costuma depender de poucas ligações. Sacramone e Amaral (2023) examinaram dez assembleias paulistas de agosto de 2021: dois credores, em média, bastavam para alcançar 35% dos créditos presentes. O banco que procurou a distribuidora talvez seja um deles.

## O plano dos credores tem condições
O plano dos credores pode até trocar dívida por [participação na empresa](/artigos/conversao-de-divida-em-participacao-credor-vira-socio/), e a lei cerca essa alternativa. Ela só entra em votação se o plano do devedor não puder ser aprovado pelo juiz. Não pode criar obrigação nova para os sócios nem impor à empresa um sacrifício maior do que a falência imporia. E quem apoia abre mão das garantias pessoais dadas por pessoas físicas, como o aval do dono, para os créditos que apoiaram ou votaram a favor (Brasil, 2005, art. 56, § 6º).

Essa última condição inverte o conselho. Se a distribuidora tem um [aval](/artigos/aval-e-fianca-o-que-o-socio-poe-em-risco/) do sócio da rede sobre os R$ 400 mil, e o sócio tem casa e terreno, o plano dos credores custa mais do que rende. Nesse caso, compensa manter o aval, cobrar do avalista e gastar menos energia com a assembleia. Veja [o que a recuperação muda para o avalista](/artigos/fiador-e-avalista-da-empresa-em-recuperacao-judicial/).

## Voto contra pode ser anulado?
Pode, em um caso estreito. A lei permite que o credor vote conforme o próprio interesse, e o voto só é nulo quando busca vantagem ilícita (art. 39, § 6º). Os tribunais discutem onde fica essa linha.

O STJ manteve o voto de um banco com cerca de 95% da dívida contra um plano que cortava 90%, e lembrou que a aprovação forçada é medida excepcional (STJ, 2024). O Tribunal de Justiça de São Paulo foi em outra direção com um banco que rejeitou corte de 75% em treze anos: para os desembargadores, a falência seria pior para ele, faltou negociação e o voto parecia retaliação (TJSP, 2023). Em Goiás, um juiz afastou em 2026 o voto de um credor com 89% da classe (Consultor Jurídico, 2026).

O que separa os casos é a explicação. Quem leva à assembleia uma planilha com os três valores e uma contraproposta por escrito mostra interesse econômico. Quem vota contra em silêncio abre espaço para a tese do abuso.

## Como os americanos medem o "pior que a falência"
Nos Estados Unidos, o credor que vota contra recebe uma proteção individual: o plano precisa pagar a ele ao menos o que a liquidação pagaria, em valor da data do plano (Estados Unidos, 2026). O processo traz essa comparação pronta, e cada credor a confere. No Brasil, o teste aparece como limite do plano dos credores e nas decisões sobre abuso, sem uma planilha obrigatória. A lição que se aproveita é pedir a comparação antes de votar; a lei daqui não obriga o juiz a rejeitar o plano porque ela falta.

## Antes de votar
Na prática, 88,4% dos planos votados em São Paulo entre 2010 e 2017 foram aprovados, e um em cada cinco processos acompanhados terminou depois em falência (ABJ, 2022). Aprovar é o mais comum, e ainda assim o dinheiro pode não chegar.

Aprove se o plano superar a falência e não houver grupo para outra proposta. Vote contra com contraproposta se a diferença for grande e você tiver, por escrito, apoio perto de 35%. Procure o banco e os três maiores fornecedores até quinze dias antes da reunião. Mande a procuração do seu representante ao administrador judicial até 24 horas antes (Brasil, 2005, art. 37, § 4º). E verifique se o plano prevê tratamento melhor para quem [continuar fornecendo](/artigos/divida-com-fornecedor-como-negociar-sem-perder-abastecimento/), porque essa cláusula às vezes vale mais do que o desconto.
""",
 refs=["ABJ. ASSOCIAÇÃO BRASILEIRA DE JURIMETRIA. **Observatório da insolvência**: segunda fase, recuperações judiciais em São Paulo. São Paulo, 2022. Disponível em: <https://abjur.github.io/obsFase2/relatorio/obs_recuperacoes_abj.pdf>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei nº 11.101, de 9 de fevereiro de 2005**. Regula a recuperação judicial, a extrajudicial e a falência. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2005/lei/l11101.htm>. Acesso em: 31 dez. 2026.", "CONSULTOR JURÍDICO. **Recuperação judicial pode ser aprovada sem anuência de credor majoritário**. São Paulo, 17 mar. 2026. Disponível em: <https://www.conjur.com.br/2026-mar-17/recuperacao-judicial-pode-ser-aprovada-sem-anuencia-de-credor-majoritario/>. Acesso em: 31 dez. 2026.", "ESTADOS UNIDOS. United States Code. **Title 11, section 1129**: confirmation of plan. Ithaca: Cornell Law School, 2026. Disponível em: <https://www.law.cornell.edu/uscode/text/11/1129>. Acesso em: 31 dez. 2026.", "JUPETIPE, F. K. N. et al. Custos de falência no Brasil comparativamente aos estudos norte-americanos. **Revista Direito GV**, São Paulo, v. 13, n. 1, p. 20-48, 2017. Disponível em: <https://repositorio.ufmg.br/handle/1843/61560>. Acesso em: 31 dez. 2026.", "SACRAMONE, M. B.; AMARAL, F. L. do. A viabilidade do plano de recuperação judicial apresentado por credores. **Revista Semestral de Direito Empresarial**, Rio de Janeiro, n. 32, p. 23-42, 2023. Disponível em: <https://www.e-publicacoes.uerj.br/rsde/article/download/79069/48488/293601>. Acesso em: 31 dez. 2026.", "STJ. SUPERIOR TRIBUNAL DE JUSTIÇA. REsp 1.880.358. Quarta Turma. Relator: Antonio Carlos Ferreira. 2024. Notícia: **Quarta Turma não vê abuso em voto de banco contra plano que reduzia seu crédito em 90%**. Lex. Disponível em: <https://www.lex.com.br/quarta-turma-nao-ve-abuso-em-voto-de-banco-contra-plano-de-recuperacao-que-reduzia-seu-credito-em-90/>. Acesso em: 31 dez. 2026.", "TJSP. TRIBUNAL DE JUSTIÇA DE SÃO PAULO. AI 2180329-07.2022.8.26.0000. Relator: Azuma Nishi. 2023. Notícia: **Há abusividade em voto de credor contra recuperação judicial**. Migalhas, 24 nov. 2023. Disponível em: <https://www.migalhas.com.br/quentes/397571>. Acesso em: 31 dez. 2026."], pitch="", msg="", chamada="",
 faq=[("O credor é obrigado a comparecer à assembleia?", "Não. A ausência, porém, tem efeito: as contas de aprovação usam os créditos presentes, de modo que quem falta entrega a decisão a quem foi. Na primeira convocação, a reunião só começa com mais da metade dos créditos de cada classe; na segunda, com qualquer número. Se não puder ir, nomeie um procurador e envie o documento ao administrador judicial até 24 horas antes (Brasil, 2005, art. 37). Hoje muitas assembleias são por vídeo, com cadastro prévio, e o prazo do cadastro consta do edital. Leia o edital no dia em que ele sair e marque as duas datas."),
      ("Dá para votar a favor e continuar cobrando o avalista?", "Em regra, sim. A recuperação da empresa não impede a cobrança de quem deu aval ou fiança, e a aprovação do plano do devedor não significa desistir dessa garantia. Leia o plano com atenção: alguns trazem cláusula que libera os garantidores e tentam aplicá-la a quem votou a favor sem ressalva. Se houver essa cláusula, faça constar da ata que você não concorda com ela. A situação muda no plano apresentado pelos credores, em que a lei manda isentar as garantias pessoais de pessoas físicas para os créditos que o apoiaram ou votaram a favor."),
      ("Quem tem crédito pequeno consegue influenciar o resultado?", "Consegue mais do que imagina quando a contagem é por cabeça. Nas classes trabalhista e de pequenas empresas, cada credor vale um voto, qualquer que seja o valor. Nas outras duas, é preciso ganhar também em número de credores, e um grupo de fornecedores pode travar um plano apoiado só pelos bancos. O caminho é organizar os pequenos antes da reunião, com um representante comum e uma lista curta de pedidos: menos carência, correção das parcelas ou preferência para quem segue entregando. Um pedido objetivo, assinado por quinze credores, costuma ser negociado antes da votação."),
      ("Posso vender o meu crédito em vez de votar?", "Pode. A cessão transfere a outra pessoa o direito de receber e de votar, e precisa ser comunicada ao juízo assim que assinada (Brasil, 2005, art. 39, § 7º). O preço sai da mesma conta deste texto: se o plano vale 20% do crédito hoje e a falência, 4%, uma oferta de 15% pode ser boa para quem precisa de caixa e não quer esperar dez anos. Confira se o contrato original proíbe a cessão, defina quem responde se o crédito for reduzido na lista e trate o imposto sobre a perda com o contador antes de assinar."),
      ("O devedor pode mudar o plano durante a assembleia?", "Pode, e isso acontece com frequência. As alterações precisam da concordância do devedor e não podem prejudicar apenas credores ausentes (Brasil, 2005, art. 56, § 3º). É por isso que a contraproposta escrita vale mais do que o voto contrário calado: ela dá ao devedor algo concreto para aceitar ali mesmo. A reunião também pode ser suspensa para negociar, com encerramento em até noventa dias da instalação. Se a versão final chegar no próprio dia, peça tempo para refazer a conta do valor presente, porque uma carência maior costuma anular um desconto menor.")],
 fontes=[], leia=["plano-de-pagamento-a-credores-tabela-classes-prazo-desconto", "fiador-e-avalista-da-empresa-em-recuperacao-judicial", "recuperacao-judicial-o-que-e-como-funciona"],
 casos=[("Meu cliente pediu recuperação e a assembleia está marcada", "Trazemos o plano para valor de hoje, estimamos o que a falência pagaria e entregamos a recomendação de voto com a contraproposta.", "Olá! Li o artigo sobre voto do credor. Tenho uma assembleia marcada e quero avaliar o plano."),
  ("Quero juntar credores para propor outro plano", "Mapeamos quem soma 35% dos créditos, desenhamos as parcelas que a empresa aguenta e preparamos o material para os apoios.", "Olá! Li o artigo sobre voto do credor. Quero reunir credores para apresentar outro plano."),
  ("Tenho aval do sócio e não sei se apoio o plano", "Comparamos o valor do aval com o ganho de cada proposta e apontamos a ressalva que precisa constar da ata.", "Olá! Li o artigo sobre voto do credor. Tenho aval do sócio e preciso decidir o voto.")],
 venda=dict(h="O plano dizia 40%. Trazidos para hoje, eram R$ 79.203", abre="A distribuidora do exemplo levaria para casa um quinto do que vendeu, e só descobriria isso anos depois do voto. O administrador judicial informa a lista e as datas; a comparação entre as saídas fica por conta de cada credor. Nós fazemos essa conta antes da assembleia:",
  faz=["trazemos cada proposta para valor de hoje, com desconto, carência e correção;", "estimamos o que sobraria na falência, com os bens e a ordem de pagamento do processo;", "escrevemos a contraproposta e a justificativa do voto para constar da ata."],
  manda="Envie primeiro o plano e o valor do seu crédito na lista. Depois do contato, devolvemos os três valores e marcamos a conversa sobre o voto.", prazo=None,
  msg="Olá! Li o artigo sobre voto do credor. Quero avaliar um plano de recuperação judicial antes da assembleia."))
TEMA = "caixa-credito-e-dividas"
OUTROS_TEMAS = ["processos-e-cobranca"]
SUBTEMA = "recuperacao-e-crise"
AREA = "reestruturacao-e-credito"
ANCORA = "Voto do credor: quando dizer não ao plano"
CONVITE = ("Tem assembleia marcada? Mande o valor do crédito e as condições do plano, e mostramos quanto ele vale hoje.", None)
CAPA = ("consult", lambda c: f'{c.doc(170, 160, 230, 320, 7)}{c.doc(485, 160, 230, 320, 7)}{c.doc(800, 160, 230, 320, 7)}{c._check(715, 460, 62)}')
