# -*- coding: utf-8 -*-
# contas: 3.000 x 10,5% = 315; ICMS 18% de 3.000 = 540; 500.000 x 5% x 10,5% = 2.625/mes; x 12 = 31.500
ARTIGO = dict(slug="nota-fiscal-de-devolucao-cbs-ibs-icms", data="2026-12-31", chip=("credito", "Tributário"), crumb="Nota de devolução",
 title="Nota fiscal de devolução: quem emite e o imposto volta?",
 h1="Devolução de mercadoria: quem emite a nota e quando CBS, IBS e ICMS da venda voltam?",
 desc="O cliente que emite nota faz a devolução; nos demais casos, a loja. O imposto volta em até 3 dias úteis, vira crédito ou some, conforme o caminho.",
 alt="Loja, seta de retorno e nota fiscal",
 llms="nota fiscal de devolução a partir de março de 2027: quem emite, diferença entre devolução e cancelamento, estorno de CBS e IBS conforme o pagamento por split payment, guia ou compensação, prazo de três dias úteis, alíquota da operação original, devolução por consumidor final e crédito de ICMS em São Paulo.",
 curta="quem emite é o cliente, se ele for obrigado a emitir nota fiscal. Se for consumidor, a própria loja emite a entrada. O imposto da venda volta depois dessa nota, por um de três caminhos: transferência em dinheiro em até três dias úteis, crédito novo ou crédito restabelecido. Tudo depende de como ele foi pago. Sem a nota ligada à venda original, não há o que recuperar.",
 corpo="""
## Segunda-feira, uma caixa no recebimento
A transportadora devolve parte de um pedido de R$ 10 mil. O lojista diz que trinta peças vieram com a cor errada. O estoque dá entrada, o financeiro desconta R$ 3 mil do boleto, e alguém pergunta pela nota. O cliente responde que "é o fornecedor que faz". Enquanto ninguém emite, a empresa paga imposto sobre uma venda que encolheu.

Quem emite a nota de devolução e quando o imposto da venda volta? A pergunta aparece todos os dias no comércio eletrônico, na indústria que vende para lojas e no atacado. A partir de março de 2027, ela passa a envolver CBS, IBS e ICMS ao mesmo tempo, com regras de crédito diferentes. O artigo segue a devolução na ordem em que ela acontece.

## Devolver, cancelar e recusar
Devolução é desfazer a operação depois do fornecimento. Cancelamento é desfazer antes. A distinção está no regulamento da CBS e muda quem emite o documento (Brasil, 2026, art. 57, § 1º). Se o destinatário já confirmou que a operação existiu, a nota da venda não pode mais ser cancelada.

A recusa fica no meio do caminho: o caminhão chega, e o cliente não recebe. A nota técnica da nota fiscal eletrônica criou finalidades próprias para o retorno por recusa total e para a recusa parcial, separadas da devolução comum (Encat, 2026). Na devolução, a chave da nota original passou a ser informada em cada item. Quem devolve produtos de três compras precisa ligar cada um à sua nota. No caso das trinta peças, a nota do lojista cita, em cada item, a chave da venda de R$ 10 mil.

Dois termos do financeiro também entram aqui. Estorno é apagar o imposto registrado. Split payment é a separação automática do imposto no momento em que o cliente paga, antes de o dinheiro chegar à conta do vendedor.

## A nota certa para cada cliente
O regulamento resolve a autoria em duas linhas. Se o cliente emite documento fiscal, ele emite a devolução. Se não emite, o fornecedor faz a entrada (Brasil, 2026, art. 57, § 6º). A lojista do exemplo emite; a pessoa que comprou pelo site, não.

A base e a alíquota são as da venda original (Brasil, 2025, art. 12, § 7º). Mercadoria vendida em fevereiro, quando ainda não há cobrança, e devolvida em março não devolve CBS nem IBS, porque nada foi pago.

No ICMS, vale a regra do Estado. Em São Paulo, a loja que recebe produto de consumidor final emite a nota de entrada, cita a venda original e toma o crédito, com prova da devolução. O cancelamento de nota tem prazo de 24 horas (São Paulo, 2020). Outros Estados pedem documentos diferentes.

## Uma devolução de R$ 3 mil, passo a passo
A venda foi de R$ 10 mil, com 10,5% de CBS e IBS. A parte devolvida carrega R$ 315 desses tributos. A Tabela 1 mostra como eles voltam ao vendedor.

TAB|Como voltam os R$ 315 da devolução de R$ 3 mil|elaboração própria, com base no regulamento da CBS (Brasil, 2026, art. 57).
| Como o imposto da venda foi pago | O que o vendedor recebe | Valor |
| Ainda não foi pago | Débito apagado na apuração | R$ 315 |
| Separado no pagamento (split) | Dinheiro, em até três dias úteis | R$ 315 |
| Pago em guia | Crédito para usar ou pedir de volta | R$ 315 |
| Compensado com crédito | O crédito antigo volta, com a mesma data | R$ 315 |
| Nota de devolução não emitida | Nada | R$ 0 |

Do lado do cliente que tomou crédito, acontece o inverso: ele estorna os R$ 315. Se já usou o crédito, passa a dever esse valor, e o vendedor recebe à medida que ele quita. É um ponto de atrito, porque o dinheiro do fornecedor passa a depender do caixa do cliente.

O ICMS caminha à parte. Com alíquota de 18%, usada aqui como hipótese, os mesmos R$ 3 mil carregam R$ 540, recuperados como crédito na escrita estadual.

{grafico}

AD

O Gráfico 1 mostra o imposto preso em cada faixa de devolução. Uma loja virtual que vende R$ 500 mil por mês e recebe 5% de volta tem R$ 2.625 mensais só de CBS e IBS nessa situação, ou R$ 31.500 por ano.

## Onde a devolução emperra
O consumidor que compra fora da loja pode desistir em sete dias e recebe de volta tudo o que pagou (Brasil, 1990, art. 49). O reembolso é imediato, e o imposto depende da nota de entrada. Loja que devolve o dinheiro e deixa a nota para o fim do mês financia o tributo nesse intervalo.

Quando o cliente não tinha direito a crédito, o vendedor precisa mostrar que suportou o imposto ou que foi autorizado a recebê-lo. A fiscalização pode verificar isso depois (Brasil, 2026, arts. 38 e 57, § 8º). O comprovante do reembolso integral resolve a prova. O vale-compra exige mais cuidado, pois o cliente não recebeu dinheiro.

Mercadoria que estraga no transporte de volta traz outra conta: se ela retornou ao estoque e se perdeu, o crédito da compra original deve ser estornado (Brasil, 2025, art. 47, § 6º).

Facilitar a troca compensa? Uma revisão estatística de 21 artigos sobre políticas de devolução concluiu que regras mais flexíveis aumentam a compra mais do que a devolução. O efeito varia: dispensar taxa e burocracia estimula a compra, aceitar qualquer produto eleva as devoluções, e dar mais tempo as reduz (Janakiraman; Syrdal; Freling, 2016). Lemos o resumo do estudo, que reúne pesquisas sobre consumidores e não trata de tributos. Ele ajuda a decidir a política; a nota decide se o imposto acompanha.

## O roteiro para deixar pronto antes de março
A nota de devolução é do cliente que emite documento fiscal e, nos demais casos, da loja. Com ela, os R$ 315 voltam por um caminho conhecido. Sem ela, viram custo.

Escreva no pedido de venda que o cliente empresa deve emitir a devolução, com a chave da nota original, antes da coleta. Só libere o desconto no boleto com o documento em mãos. No site, ligue o reembolso à emissão da nota de entrada. Peça ao sistema um relatório mensal de mercadoria devolvida sem nota. Para os campos do documento, veja [CBS e IBS na nota fiscal](/artigos/cbs-e-ibs-na-nota-fiscal-campos-cst/). O artigo sobre [split payment](/artigos/split-payment-reforma-tributaria-quando-comeca/) explica a separação no pagamento, e o de [produto com defeito](/artigos/produto-com-defeito-quem-responde-loja-ou-fabricante/) mostra quem paga a troca.
""",
 graficos=[{
  "titulo": "Imposto a recuperar conforme a parte devolvida", "sub": "Em R$, venda de R$ 10 mil",
  "x": "Parte da venda devolvida, em %", "eixo_x": [0, 20, 40, 60, 80, 100], "eixo_y": [0, 300, 600, 900, 1200, 1500, 1800, 2100],
  "rot": ("{}% devolvidos", "R$ {}"), "fonte": "elaboração própria, com CBS e IBS de 10,5% e ICMS hipotético de 18%.",
  "linhas": [
   ("ICMS, com alíquota de 18%", "r", [(0, 0), (100, 1800)], [(30, 540, (-6, -10, "end")), (100, 1800, (-4, -12, "end"))]),
   ("CBS e IBS, com alíquota de 10,5%", "l", [(0, 0), (100, 1050)], [(30, 315, (8, 20, "start")), (100, 1050, (-4, 26, "end"))]),
  ]}],
 refs=["BRASIL. **Decreto nº 12.955, de 29 de abril de 2026**. Regulamenta a CBS. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/D12955.htm>. Acesso em: 31 dez. 2026.",
  "BRASIL. **Lei Complementar nº 214, de 16 de janeiro de 2025**. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm>. Acesso em: 31 dez. 2026.",
  "BRASIL. **Lei nº 8.078, de 11 de setembro de 1990**. Código de Defesa do Consumidor. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm>. Acesso em: 31 dez. 2026.",
  "ENCAT. **Nota Técnica 2025.002, versão 1.61**: reforma tributária do consumo na NF-e e na NFC-e. [S. l.], dez. 2026. Disponível em: <https://www.reformatributaria.com/wp-content/uploads/2026/12/NT_2025.002_v1.61_RTC.pdf>. Acesso em: 31 dez. 2026.",
  "JANAKIRAMAN, N.; SYRDAL, H. A.; FRELING, R. The effect of return policy leniency on consumer purchase and return decisions: a meta-analytic review. **Journal of Retailing**, v. 92, n. 2, p. 226-235, 2016. Resumo disponível em: <https://econpapers.repec.org/RePEc:eee:jouret:v:92:y:2016:i:2:p:226-235>. Acesso em: 31 dez. 2026.",
  "SÃO PAULO (Estado). Secretaria da Fazenda e Planejamento. **Resposta à Consulta Tributária nº 22079/2020**. São Paulo, 2020. Disponível em: <https://legislacao.fazenda.sp.gov.br/Paginas/RC22079_2020.aspx>. Acesso em: 31 dez. 2026."],
 pitch="", msg="", chamada="",
 faq=[("Cliente do Simples Nacional emite nota de devolução?", "Emite, se for obrigado a emitir documento fiscal. O critério do regulamento é a emissão de nota, e não o regime de tributação (Brasil, 2026, art. 57, § 6º). A diferença aparece no crédito. A empresa do Simples que paga CBS e IBS na guia única não descontou o imposto da compra e, por isso, não tem o que estornar. Para o fornecedor, a operação segue as regras da devolução sem crédito do cliente, e a própria nota emitida serve como autorização para ele recuperar o tributo. O MEI merece verificação caso a caso, conforme a obrigação de emitir nota."),
      ("Posso cancelar a nota em vez de fazer a devolução?", "Só se a mercadoria não tiver sido entregue e o prazo de cancelamento estiver aberto. Depois do fornecimento, o caminho é a devolução. O regulamento também proíbe o cancelamento quando o destinatário já atestou que a operação existiu (Brasil, 2026, art. 57, § 7º), e essa confirmação pode ser feita de forma eletrônica. Em São Paulo, o prazo comum para cancelar é de 24 horas (São Paulo, 2020). Cancelar uma venda entregue deixa mercadoria circulando sem documento e impede o cliente de comprovar a própria compra."),
      ("Troca por outro produto também precisa de nota?", "Precisa de duas. A troca reúne uma devolução e uma nova venda, mesmo que o valor seja igual e nenhum dinheiro mude de mãos. A primeira nota desfaz o imposto do item que voltou. A segunda registra o item que saiu, com a alíquota do dia da nova operação. Quando o preço do novo produto é maior, a diferença aparece na segunda nota, sem ajuste na primeira. Lojas que tratam a troca como simples acerto de estoque costumam perder a ligação entre as duas pontas e ficam sem prova para recuperar o tributo."),
      ("E se a venda foi feita antes de março de 2027?", "Vale o tributo da época. A base e a alíquota da devolução são as da operação original. Venda de 2026, de janeiro ou de fevereiro de 2027 não teve CBS e IBS cobrados, de modo que a devolução em março não gera valor desses tributos. PIS, Cofins e ICMS daquela venda seguem as regras próprias de cada um. Por isso, a nota de devolução precisa trazer a chave da nota de origem. Quem mantiver o sistema calculando 10,5% em toda entrada de mercadoria pode registrar um crédito que não existe."),
      ("O cliente se recusa a emitir a nota. O que fazer?", "Não dê baixa no valor antes do documento. Responda por escrito que a devolução depende da nota dele, informe a chave da venda e indique os itens, as quantidades e o imposto. Se o contrato ou o pedido já trouxer essa obrigação, a cobrança fica simples. Quando a mercadoria chegar sem nota, registre o recebimento, guarde o conhecimento de transporte e peça orientação ao contador antes de emitir uma entrada própria. A substituição indevida do emissor pode ser questionada, e o cliente que tomou crédito continuará com um valor que não é dele.")],
 fontes=[],
 leia=["cbs-e-ibs-na-nota-fiscal-campos-cst", "split-payment-reforma-tributaria-quando-comeca", "produto-com-defeito-quem-responde-loja-ou-fabricante"],
 casos=[
  ("Vendo para empresas que emitem nota", "A devolução é documento do cliente. Se ele já usou o crédito, o seu dinheiro volta conforme ele paga. Escrevemos no pedido e no contrato a obrigação de emitir a nota antes da coleta.", "Olá! Li o artigo sobre nota de devolução. Vendo para empresas e tenho clientes que devolvem sem emitir a nota."),
  ("Vendo para consumidor final ou pela internet", "A loja emite a entrada, com a chave da venda e a prova do reembolso. Montamos o roteiro de troca e desistência em sete dias, para o imposto voltar junto com o produto.", "Olá! Li o artigo sobre nota de devolução. Vendo ao consumidor e quero organizar as trocas e desistências."),
  ("Tenho mercadoria devolvida sem nota", "O imposto dessas vendas continua pago ou devido. Levantamos o que voltou, o que tem documento e o que ainda pode ser regularizado com o cliente e com o seu contador.", "Olá! Li o artigo sobre nota de devolução. Tenho mercadoria que voltou sem nota e quero regularizar."),
 ],
 venda=dict(
  h="R$ 31.500 por ano podem ficar parados em devoluções sem nota",
  abre="É a CBS e o IBS de uma loja que vende R$ 500 mil por mês e recebe 5% de volta. O valor é da empresa, mas só volta com o documento certo, emitido por quem deve emitir. O emissor de notas resolve o preenchimento. A discussão com o cliente e a prova do reembolso ficam fora dele, e é nelas que atuamos:",
  faz=["redigimos a cláusula de devolução do pedido e do contrato, com o prazo para o cliente emitir a nota;", "montamos o roteiro de troca, recusa e desistência, com o documento de cada etapa;", "levantamos as devoluções abertas e calculamos o imposto a recuperar em cada uma."],
  manda="Envie primeiro a lista de devoluções do último mês, com as notas de venda. Depois do contato, marcamos a primeira reunião e mostramos quais itens estão sem documento e quem deve emitir.",
  prazo="A cobrança de CBS e IBS começa em 1º de março de 2027.",
  msg="Olá! Li o artigo sobre nota de devolução. Quero saber quanto imposto está parado nas devoluções da minha empresa."))
TEMA = "credito-e-nota-fiscal"
AREA = "consultoria-tributaria"
ANCORA = "Nota de devolução: quem emite e quando o imposto volta"
CONVITE = ("Tem mercadoria devolvida e ninguém sabe quem emite a nota? Envie o caso e indicamos o documento e o emissor.", None)
CAPA = ("credito", lambda c: f'{c.doc(200, 140, 260, 360, 7)}{c.arrow(700, 330, 500, 330)}{c.store(740, 190, 1.4)}')
