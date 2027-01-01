# -*- coding: utf-8 -*-
# contas: contas.py, bloco 6. 30 + 14 (10 dias úteis) + 120 + 14 = 178 dias; atraso de 45 dias x R$ 1.000/dia; parte variável: log3/log2 = 1,585
ARTIGO = dict(slug="ligacao-nova-de-energia-atrasada-prazo-e-indenizacao", data="2027-02-16", chip=("consult", "Energia"), crumb="Ligação nova de energia atrasada",
 title="Ligação nova de energia atrasada: prazo e quem paga a espera",
 h1="Obra pronta e sem energia: que prazo a concessionária tem para ligar e o que ela paga se atrasar",
 desc="Clínica pronta, rede a fazer: até 178 dias pela regra. Veja o prazo de cada etapa, o que suspende a contagem e como cobrar os R$ 45 mil da espera.",
 alt="Imóvel pronto e calendário com o prazo de ligação da energia",
 llms="Prazos de ligação nova de energia para empresas na REN Aneel 1.000/2021: orçamento em 15, 30 ou 45 dias, obras em 60, 120 ou 365 dias, vistoria em 5, 10 ou 15 dias úteis, suspensão do art. 89, compensação dos arts. 439 e 440, devolução e lucros cessantes, decisão do TJBA de R$ 60.963, caso do Rio Grande do Norte, comparação com o Reino Unido.",
 curta="depende de haver obra na rede. Sem obra, o orçamento sai em 15 dias e a ligação em baixa tensão, em poucos dias úteis. Com obra, a execução leva 60 ou 120 dias na maioria dos casos. Se passar do prazo, a distribuidora credita uma compensação na fatura, e o prejuízo maior, com prova, se cobra na Justiça.",
 corpo="""
## Tudo pronto, menos a luz
A clínica terminou a reforma em março, contratou a equipe e marcou a inauguração. Falta a energia. O prédio precisa de ligação em média tensão, e a rede da rua tem de ser estendida por 300 metros. A distribuidora recebeu o pedido em outubro e responde, a cada telefonema, que a obra está programada.

Enquanto isso, correm aluguel, salários e parcela do equipamento. Que prazo a concessionária tem para ligar, e o que ela paga pela demora? A resposta serve a quem abre loja, galpão, clínica ou indústria, e também a construtoras, que dependem da ligação para entregar.

## Três relógios, e cada um começa de um jeito
Orçamento de conexão é o documento em que a distribuidora diz o que precisa ser feito, quanto custa e em quanto tempo. Obra de conexão é a extensão ou o reforço da rede até o imóvel. Vistoria é a conferência do padrão de entrada, seguida da instalação do medidor.

A confusão nasce de tratar os três como um prazo só. O relógio do orçamento começa no pedido. O da obra começa quando o cliente aprova o orçamento ou devolve o contrato assinado e pago. O da vistoria começa quando a rede está pronta ou, se não houve obra, com a aprovação. Quem conta tudo a partir do primeiro telefonema erra a data e perde a razão.

## O prazo de cada etapa
Os números estão em um anexo da resolução da Aneel (Aneel, 2021b).

TAB|Prazos da distribuidora para uma ligação nova|elaboração própria, com os arts. 64, 88 e 91 e o Anexo IV da REN Aneel nº 1.000/2021.
| Etapa | Baixa tensão | Média tensão, até 69 kV |
| Orçamento sem obra | 15 dias | 15 dias |
| Orçamento com obra | 30 dias | 30 dias |
| Obra na rede | 60 dias | 120 dias, com até 1 km de extensão; 365 acima disso |
| Vistoria e medidor | 5 dias úteis | 10 dias úteis |

Há ainda um prazo curto, criado por lei em 2021: 45 dias ao todo, para empresas com carga de até 140 kW, em área urbana, a até 150 metros da rede e sem necessidade de obra (Aneel, 2026). Muita loja de rua cabe nele e não sabe.

A distribuidora pode suspender a contagem em situações fechadas: quando falta informação ou obra do cliente, quando a licença não sai, quando o proprietário de um terreno não permite a passagem ou em caso de força maior. Precisa comunicar antes, por escrito, e provar que agiu com diligência. Se a reclamação do cliente for aceita, o tempo suspenso volta a contar como atraso (Aneel, 2021a, art. 89). Obter a licença da obra dela é tarefa dela (art. 87).

O motivo de tanto detalhe é que atraso sem etapa não gera nada. Cada prazo vencido é que abre o direito à compensação.

## O calendário da clínica
Somemos o caso. Orçamento com obra, 30 dias. Aprovação pelo cliente, até dez dias úteis, ou duas semanas. Obra de 300 metros em média tensão, 120 dias. Vistoria, mais dez dias úteis.

GRAF|Gráfico 1 – Dias de cada etapa, da solicitação à luz acesa|Clínica em média tensão, com 300 metros de rede nova|elaboração própria, com a REN Aneel nº 1.000/2021; dias úteis convertidos em duas semanas.
: Orçamento = 30 | 30
: Aprovação do cliente = 14 | 14
: Obra na rede = 120 | 120 | *
: Vistoria e medidor = 14 | 14

São 178 dias, perto de seis meses. O Gráfico 1 traz uma notícia ruim e uma boa. A ruim: dentro da regra, a clínica que pediu em 1º de outubro só teria direito à energia no fim de março. A boa: 120 dos 178 dias estão em uma única etapa, com data de início e fim, fácil de cobrar.

Com o pedido feito no início de uma reforma de seis meses, a luz chegaria junto com a pintura.

AD

## Quanto vale o atraso
Suponha que a obra da rede passe 45 dias do prazo. A clínica gasta R$ 30 mil por mês parada, entre aluguel, salários e financiamento, valor do exemplo. São R$ 1.000 por dia e R$ 45 mil no período, sem contar as consultas que deixou de atender.

A distribuidora deve uma compensação automática, lançada como crédito na fatura. A fórmula soma uma parte fixa a uma parte variável, que multiplica uma parcela da tarifa de uso da rede por um fator, 25 ou 30 nas ligações novas, e pelo logaritmo da relação entre o prazo gasto e o prazo devido (Starosta, 2022). O logaritmo cresce devagar. Em uma obra de 120 dias, dobrar o atraso de 120 para 240 dias aumenta a parte variável em 58%, enquanto o prejuízo da clínica dobra. A compensação, portanto, pune a demora e não a repara.

A diferença se busca na Justiça, com prova. O tribunal da Bahia manteve R$ 60.963 a título de lucros cessantes para um consumidor cuja usina solar esperou a ligação além dos prazos. Pesou um laudo técnico, apresentado com a petição inicial, que calculou a energia que deixou de ser gerada e que a distribuidora não contestou ponto por ponto. A defesa genérica, de ajuste técnico e força maior, foi rejeitada (Tribunal de Justiça da Bahia, 2026). No Rio Grande do Norte, um consumidor cujo prazo de 120 dias venceu em março de 2026 só teve a luz em junho, depois de uma ordem judicial, e recebeu R$ 5 mil (Diário das Leis, 2026). Entre os dois valores está a planilha que um apresentou.

## Quando a demora é do cliente
Mude um fato. Se o padrão de entrada foi reprovado na vistoria porque o poste do cliente não atendia à norma, o relógio para e recomeça depois da correção. Se a clínica demorou 20 dias para devolver o contrato, são 20 dias dela. E se a obra da rede depende de passar por terreno de terceiro, a discussão vira a diligência da distribuidora em obter a passagem.

Existe uma saída para quem tem pressa e dinheiro. O cliente pode antecipar o valor da obra, ou contratar ele mesmo a execução, com restituição pela distribuidora (Aneel, 2021a, art. 86). Compare com o custo de esperar: no exemplo, cada mês ganho vale R$ 30 mil. Uma incerteza permanece. A distribuidora precisa aprovar o projeto e receber a obra, e esse aceite também leva tempo.

## No Reino Unido, um valor por dia
O regulador britânico fixa uma quantia por dia útil de atraso na obra de conexão: £ 180 em baixa tensão e £ 265 em alta, desde abril de 2026 (Ofgem, 2026). Os mesmos 45 dias corridos, cerca de 32 úteis, renderiam £ 5.760 em baixa tensão. O modelo é mais simples de calcular e cresce na mesma proporção da espera. O brasileiro exige a fatura, a tarifa e uma calculadora, o que explica por que tanta empresa recebe o crédito sem saber se está certo.

## Peça a luz quando pedir o alvará
A concessionária tem prazos por etapa e paga um crédito se os descumpre. O que passa disso é da empresa que prova, com data e planilha.

Monte a pasta desde o pedido: protocolo, orçamento, data da aprovação, avisos de suspensão e fotos do padrão pronto. No primeiro dia de atraso, reclame na distribuidora e peça a data de conclusão por escrito. Sem solução, leve à ouvidoria e à Aneel, e prepare o cálculo do custo diário para um pedido de ordem judicial. Se o imóvel é alugado, negocie no [contrato de locação](/artigos/locacao-comercial-prazo-renovacao-multa/) que o aluguel só comece com a energia ligada. E antes de comprar terreno ou galpão, inclua a distância da rede na lista do que [conferir no imóvel](/artigos/compra-de-imovel-pela-empresa-o-que-conferir/). Ao pedir a ligação, defina com cuidado a [demanda contratada](/artigos/demanda-contratada-ultrapassagem-conta-de-luz-empresa/), porque ela entra na conta desde o primeiro mês.
""",
 graficos=[],
 refs=["ANEEL. Agência Nacional de Energia Elétrica. **Resolução Normativa nº 1.000, de 7 de dezembro de 2021**. Regras de prestação do serviço público de distribuição de energia elétrica. Brasília, DF, 2021a. Disponível em: <https://www.cemig.com.br/wp-content/uploads/2025/08/ren20211000.pdf>. Acesso em: 1 jan. 2027.","ANEEL. Agência Nacional de Energia Elétrica. **Resolução Normativa nº 1.000, de 7 de dezembro de 2021**: Anexo IV, prazos e compensação. Brasília, DF, 2021b. Disponível em: <https://www.enel.com.br/content/dam/enel-br/megamenu/para-você/prazos-e-taxas/Anexo-IV-REN-1000-21.pdf>. Acesso em: 1 jan. 2027.","ANEEL. Agência Nacional de Energia Elétrica. **Como resolver problemas com a distribuidora**. Brasília, DF, 2026. Disponível em: <https://www.gov.br/aneel/pt-br/consumidores/como-resolver>. Acesso em: 1 jan. 2027.","DIÁRIO DAS LEIS. **Cosern é condenada a indenizar consumidor após atraso de oito meses em ligação de energia**. São Paulo, 2026. Disponível em: <https://www.diariodasleis.com.br/blog/bdi/noticia/cosern-e-condenada-a-indenizar-consumidor-apos-atraso-de-oito-meses-em-ligacao-de-energia>. Acesso em: 1 jan. 2027.","OFGEM. **Guaranteed standards of performance**: payment update 2026. Londres, mar. 2026. Disponível em: <https://www.ofgem.gov.uk/sites/default/files/2026-03/Guaranteed%20Standards%20of%20Performance%20payment%20update%202026.pdf>. Acesso em: 1 jan. 2027.","STAROSTA, J. A Resolução 1000 da Aneel: parte 2. **O Setor Elétrico**, São Paulo, 18 out. 2022. Disponível em: <https://www.osetoreletrico.com.br/a-resolucao-1000-da-aneel-parte-2/>. Acesso em: 1 jan. 2027.","TRIBUNAL DE JUSTIÇA DA BAHIA. **Ementa 978.5256.8843.6957**: atraso na conexão e lucros cessantes. Repositório ADM Direito, 2026. Disponível em: <https://www.admdireito.com.br/jurisprudencia/eme/978.5256.8843.6957>. Acesso em: 1 jan. 2027."], pitch="", msg="", chamada="",
 faq=[("A distribuidora pode dizer que não tem data para a obra?", "Não. O orçamento deve trazer o prazo, e a norma fixa o máximo: 60 dias em baixa tensão e 120 em média tensão com até um quilômetro de rede nova (Aneel, 2021b). Obras maiores seguem prazos mais longos ou um cronograma informado ao cliente. A resposta de que a obra está programada não substitui a data. Peça por escrito o dia do início da contagem, o dia do término e, se houver suspensão, o motivo e o documento que a comunicou. Sem esse aviso, a suspensão não deveria valer, e o tempo conta como atraso para a compensação e para a ação."),
      ("Preciso reclamar para receber a compensação?", "O crédito deve ser lançado na fatura sem pedido, mas na prática vale conferir. Anote as datas de cada etapa e, na primeira conta depois da ligação, procure a linha da compensação por atraso. Se não estiver lá, reclame e guarde o protocolo; a distribuidora tem de cinco a dez dias úteis para responder, conforme o caso. O valor depende da sua tarifa de uso e da relação entre o prazo gasto e o devido (Starosta, 2022). Receber o crédito não impede a cobrança do prejuízo restante, que tem outra natureza e exige prova do que a empresa deixou de ganhar."),
      ("O que conta como prova do prejuízo?", "Documento com data e número. Servem contrato de aluguel, folha da equipe já contratada, parcelas de equipamentos, agenda de clientes remarcados, contratos perdidos e a comparação com o faturamento dos primeiros meses depois da abertura. Em um caso da Bahia, um laudo anexado desde o começo do processo sustentou R$ 60.963 em lucros cessantes (Tribunal de Justiça da Bahia, 2026). Evite projeções otimistas de faturamento, que o juiz corta com facilidade. Separe o que gastou do que deixou de ganhar, porque os dois pedidos têm provas diferentes. E desconte despesas que a empresa não teve por estar fechada."),
      ("Posso usar gerador e cobrar o aluguel dele?", "Pode pedir, desde que mostre que foi a medida razoável para reduzir o prejuízo. Alugar um gerador por R$ 15 mil para evitar R$ 45 mil de perda é uma decisão fácil de defender. Guarde o contrato, o combustível e a comunicação prévia à distribuidora de que o custo decorre do atraso dela. O pedido só alcança o período posterior ao vencimento do prazo. Antes dele, a despesa é da empresa, mesmo que a obra pareça lenta. Confira ainda se o imóvel tem autorização para o equipamento, por ruído e combustível, para que a solução não crie outra pendência com a prefeitura."),
      ("O proprietário do imóvel responde se a energia não chegar?", "Depende do que ele prometeu. Se o contrato diz que o galpão é entregue com energia em determinada potência, a falta é dele, e o inquilino pode pedir desconto, prazo ou rescisão. Se o inquilino vai instalar uma carga maior do que a existente, o pedido de aumento é dele, e o risco também. Muitos contratos silenciam, e a discussão fica cara. Escreva quem pede a ligação, quem paga a obra da rede e a partir de quando corre o aluguel. Em imóvel novo, peça ao proprietário o orçamento de conexão antes de assinar, porque ele mostra quanto falta.")],
 fontes=[], leia=["demanda-contratada-ultrapassagem-conta-de-luz-empresa", "locacao-comercial-prazo-renovacao-multa", "compra-de-imovel-pela-empresa-o-que-conferir"],
 casos=[("O prazo venceu e a inauguração parou", "Refazemos a contagem por etapa, notificamos a distribuidora com o custo diário e preparamos o pedido de ordem judicial, se for preciso.", "Olá! Li o artigo sobre ligação de energia atrasada. O prazo venceu e estou sem energia."),
  ("Vou abrir e ainda não pedi a ligação", "Montamos o calendário da obra com o da distribuidora e ajustamos o início do aluguel e das contratações ao prazo real.", "Olá! Li o artigo sobre ligação de energia atrasada. Vou abrir uma unidade e quero planejar o prazo."),
  ("A energia chegou, mas perdi dinheiro na espera", "Conferimos o crédito lançado na fatura e calculamos, com documentos, o prejuízo que ficou de fora, para cobrar da distribuidora.", "Olá! Li o artigo sobre ligação de energia atrasada. Quero cobrar o prejuízo da demora.")],
 venda=dict(h="R$ 45 mil de espera, e um crédito na fatura que não chega perto", abre="A compensação automática segue uma fórmula que cresce devagar. O aluguel e a folha correm todos os dias. Quem quer receber a diferença precisa mostrar quando cada prazo venceu e quanto custou cada dia. Nós organizamos essa prova desde o primeiro atraso:",
  faz=["montamos a linha do tempo por etapa, com o que foi da distribuidora e o que foi seu;", "calculamos o custo diário da espera com contratos, folha e notas;", "notificamos, levamos à ouvidoria e à Aneel e preparamos a ação com o laudo."],
  manda="Mande o orçamento de conexão e os protocolos que tiver. A data da sua aprovação é o ponto de partida da contagem.", prazo=None,
  msg="Olá! Li o artigo sobre ligação de energia atrasada. Quero conferir o meu prazo."))
TEMA = "setores-regulados"
OUTROS_TEMAS = ["clientes-e-responsabilidade"]
SUBTEMA = "ambiente-e-energia"
AREA = "responsabilidade-civil"
ANCORA = "ligação nova de energia atrasada"
CONVITE = ("Sua obra está pronta e sem energia? Envie o orçamento da distribuidora, e dizemos em que dia o prazo venceu.", None)
CAPA = ("consult", lambda c: f'{c.store(150, 195, 1.5)}<g filter="url(#sh)"><path d="M700 150 v370 M630 205 h140 M645 255 h110" stroke="url(#cream)" stroke-width="18" stroke-linecap="round" fill="none"/></g><path d="M540 300 q70 -50 104 -92" fill="none" stroke="{c.GOLD}" stroke-width="7" stroke-dasharray="16 12"/>{c._cal(840, 185, "DIAS", "178")}'.replace('font-size="120"', 'font-size="96"'))
