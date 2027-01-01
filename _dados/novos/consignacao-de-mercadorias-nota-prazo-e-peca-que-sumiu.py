# -*- coding: utf-8 -*-
# contas: B099/contas.py, bloco 4
ARTIGO = dict(slug="consignacao-de-mercadorias-nota-prazo-e-peca-que-sumiu", data="2027-03-08", chip=("contratos", "Contratos"), crumb="Consignação de mercadorias",
 title="Consignação de mercadorias: quem paga a peça que sumiu?",
 h1="Consignação de mercadorias: nota, prazo, devolução e quem paga a peça que sumiu",
 desc="Na consignação, a loja paga o que não devolve, mesmo sem culpa. Acompanhe 200 bolsas do envio ao acerto, com a nota de cada etapa e a cláusula de perda.",
 alt="Prateleira com duas bolsas e o contorno de uma terceira, ao lado de uma nota fiscal",
 llms="Consignação de mercadorias (contrato estimatório) no Brasil: CC arts. 534 a 537. A loja paga o preço ou devolve, e responde pela peça perdida mesmo sem culpa (art. 535). STJ, REsp 1.934.930: na recuperação judicial da loja, o crédito nasce na entrega. SEFAZ-SP, RC 34002/2026: CFOP 5.917, 5.919 e 5.113. LC 214, art. 47, § 6º: estorno do crédito em furto ou perda. Conta: 200 bolsas de R$ 90, 120 vendidas, 70 devolvidas e 10 sumidas; a loja paga R$ 11.700. Comparação com os Estados Unidos.",
 curta="a loja. Pelo Código Civil, quem recebe em consignação tem duas saídas no fim do prazo: pagar o preço combinado ou devolver a mercadoria. Se a peça sumiu, quebrou ou foi furtada, sobra só a primeira, ainda que a loja não tenha tido culpa. O contrato pode dividir esse risco, e vale dividir. Em troca, enquanto a loja não paga, os credores dela não podem penhorar a mercadoria.",
 corpo="""
## Dia 1: duzentas bolsas saem da fábrica
Uma fábrica entrega 200 bolsas a uma loja. Preço para a loja: R$ 90 cada. Prazo: 60 dias. A loja vende pelo valor que quiser, paga as vendidas e devolve o resto. São R$ 18 mil em mercadoria na prateleira alheia.

O Código Civil chama isso de **contrato estimatório** (Brasil, 2002, art. 534). O preço estimado na entrega é o centro de tudo. Por isso, o primeiro documento é uma lista com código, quantidade, estado e valor de cada peça, assinada por quem conferiu. Sem ela, a discussão do dia 60 não tem número.

A mercadoria ainda é da fábrica, com duas consequências. Os credores da loja não podem penhorá-la enquanto o preço não for pago (art. 536). E a fábrica também fica presa: não pode vender as bolsas a outro antes que elas voltem (art. 537).

## Dias 2 a 59: vender, repor, contar
A loja vende 120 unidades. A cada acerto, informa o que saiu, e a fábrica fatura. O fisco paulista explicou a sequência em outubro de 2026, na resposta a uma consulta de indústria (Rota da Jurisprudência, 2026). Em outros Estados, a lógica é a mesma, e convém conferir o regulamento local.

TAB|A nota de cada etapa, no ICMS de São Paulo|elaboração própria, com base em Rota da Jurisprudência (2026) e Rotina Fiscal ([2026])
| Etapa | Quem emite | Código | Destaque de ICMS |
| Envio das 200 bolsas | Fábrica | 5.917 | Sim |
| Venda ao cliente final | Loja | 5.115 | Sim |
| Devolução simbólica das vendidas | Loja | 5.919 | Não |
| Faturamento das vendidas | Fábrica | 5.113 | Não |
| Devolução física das que sobraram | Loja | Nota de devolução | Sim, igual ao do envio |

A Tabela 1 mostra por que tantos erram. A devolução simbólica é de mercadoria que nunca vai voltar: serve só para baixar o envio e dar lugar à fatura. Se ela não for emitida, as 120 bolsas vendidas continuam, no papel, na loja. A resposta paulista não tratou de peça perdida ou furtada.

Para vendas a outro Estado, os códigos mudam de 5 para 6 no primeiro dígito.

## Dia 60: faltam dez
Na contagem, há 70 bolsas. Vendidas, 120. Dez sumiram. Quem paga por elas? A loja diz que não tem culpa: pode ter sido furto de cliente, erro na entrega ou uma troca mal registrada.

A lei já respondeu. O consignatário paga o preço mesmo que a devolução fique impossível por fato que não lhe pode ser atribuído (art. 535). O risco mora onde a mercadoria está.

A conta do acerto fica assim. Vendidas: 120 × R$ 90 = R$ 10.800. Sumidas: 10 × R$ 90 = R$ 900. A loja paga R$ 11.700 e devolve 70 bolsas, que valem R$ 6.300. A soma volta aos R$ 18 mil do primeiro dia.

Nas dez sumidas, a loja paga R$ 90, o preço combinado com a fábrica. O preço da etiqueta não entra. E há imposto: na CBS e no IBS, quem comprou precisa estornar o crédito do bem que foi furtado, extraviado ou se perdeu (Brasil, 2025, art. 47, § 6º). Trate com o contador a peça sumida como compra seguida de perda, com boletim de ocorrência quando houver furto.

## A cláusula que divide a perda
A regra da lei pode ser ajustada. Um arranjo comum é a fábrica assumir até 2% do lote, porque alguma perda é normal, e a loja pagar o excedente.

{grafico}

No Gráfico 1, a linha de cima é a lei: cada peça a menos custa R$ 90 à loja, e vinte peças custam R$ 1.800. Na de baixo, as quatro primeiras ficam com a fábrica. Com dez sumidas, a loja paga R$ 540 em vez de R$ 900. A diferença é pequena no lote e evita a briga em todo acerto.

Por que a fábrica não deve assumir tudo? Pesquisadores da Universidade Estadual do Arizona acompanharam um fornecedor de pães que trabalhava com um modelo em que a mercadoria é dele até passar no caixa. O relatório atribui a esses contratos 10,2% de perda de estoque em relação aos outros (Choi et al., 2019). Quem não paga pela falta vigia menos. É um estudo de um setor e de outro país, e combina com a escolha do legislador brasileiro.

Uma redação possível: “A fábrica assume perdas de até 2% das peças de cada remessa. O que exceder será pago pela loja ao preço da lista, em dez dias. As partes contam o estoque juntas no dia 30 de cada mês.”

AD

## Se a loja quebrar no meio do caminho
Em um caso julgado pelo Superior Tribunal de Justiça, uma editora tinha cerca de R$ 5 milhões a receber por revistas entregues em consignação, e a distribuidora entrou em recuperação judicial. A editora queria ficar fora da recuperação quanto às vendas posteriores ao pedido. Para o tribunal, o crédito nasce no dia em que a mercadoria é entregue, ainda que a venda venha depois. O que foi entregue antes do pedido entra na fila dos credores (Lex Editora, 2024).

A mercadoria não vendida é outra história, porque ainda pertence a quem enviou. A distinção orienta a conduta: ao primeiro sinal de crise da loja, conte o estoque, recolha o que sobrou e acerte as vendidas. Quem espera o fim do prazo troca bolsas por um lugar na fila.

Nos Estados Unidos, a proteção depende de registro. Quando a rede Sports Authority pediu recuperação, em 2016, um fornecedor com cerca de US$ 5,4 milhões em roupas consignadas não tinha registrado sua posição. O banco, com garantia sobre todo o estoque, disputou o valor. Fornecedores na mesma situação fizeram acordo por 25% a 50% do que tinham (Nathan, 2018). Aqui, a lei protege sem registro, desde que se prove qual peça é de quem. Etiqueta com código próprio e lista assinada fazem esse papel.

## Quando a consignação não é a melhor escolha
Ela funciona para produto novo, de giro incerto ou caro para a loja comprar. Com produto que vende sempre, a fábrica financia o estoque sem motivo: R$ 18 mil parados por 60 dias custam, a 2% ao mês, R$ 720. Melhor vender com direito de devolução limitado.

O prazo também engana. Sem data de fim, a fábrica não sabe quando cobrar, e a loja não sabe quando a opção de devolver acaba. Escreva que a peça não devolvida até o quinto dia depois do prazo é considerada comprada.

Nesta semana, conte o que há em cada loja, compare com as notas de envio e faça a devolução simbólica que estiver faltando. Se a mercadoria é veículo, há regras próprias na [venda de carro em consignação](/artigos/venda-de-carro-em-consignacao-contrato-nota-e-responsabilidade/). Para a nota da volta física, veja [devolução e imposto](/artigos/nota-fiscal-de-devolucao-cbs-ibs-icms/). Se a marca terá vendedora e balcão próprios dentro da loja, o contrato passa a ser de [cessão de espaço](/artigos/contrato-de-cessao-de-espaco-quiosque-direito-de-renovar/).
""",
 graficos=[{'titulo': 'Dividir os primeiros 2% reduz a conta da loja', 'sub': 'Quanto a loja paga pelas peças que sumiram, em reais', 'x': 'Peças que faltam em um lote de 200', 'esq': 52, 'eixo_x': [0, 4, 10, 15, 20], 'eixo_y': [0, 600, 1200, 1800], 'rot': ('{}', 'R$ {}'), 'fonte': 'elaboração própria, com base em Brasil (2002, art. 535). Preço de R$ 90 por peça.', 'linhas': [('Regra da lei', 'l', [(0, 0), (20, 1800)], [(10, 900, (-6, -10, 'end')), (20, 1800, (-10, 4, 'end'))]), ('Fábrica assume até 2%', 'r', [(0, 0), (4, 0), (20, 1440)], [(10, 540, (8, 16, 'start')), (20, 1440, (2, 38, 'end'))])]}],
 refs=["BRASIL. **Lei nº 10.406, de 10 de janeiro de 2002**. Institui o Código Civil. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm>. Acesso em: 1 jan. 2027.","BRASIL. **Lei Complementar nº 214, de 16 de janeiro de 2025**. Institui o IBS, a CBS e o Imposto Seletivo. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm>. Acesso em: 1 jan. 2027.","CHOI, M. et al. **Scan-based trading**: opportunities for enhancing supply chain efficiency. Washington, DC: National Institute of Food and Agriculture, 2019. Relatório de projeto. Disponível em: <https://portal.nifa.usda.gov/web/crisprojectpages/1011923-scan-based-trading-opportunities-for-enhancing-supply-chain-efficiency.html>. Acesso em: 1 jan. 2027.","LEX EDITORA. **Momento da entrega dos bens em consignação define natureza do crédito na recuperação do consignatário** (STJ, REsp nº 1.934.930). Porto Alegre, 3 maio 2024. Disponível em: <https://www.lex.com.br/momento-da-entrega-dos-bens-em-consignacao-define-natureza-do-credito-na-recuperacao-do-consignatario/>. Acesso em: 1 jan. 2027.","NATHAN, B. Consignment the wrong way: recovery still possible. **Business Credit**, jun. 2018. Disponível em: <https://www.lowenstein.com/media/4420/bc-jun18-nathan.pdf>. Acesso em: 1 jan. 2027.","ROTA DA JURISPRUDÊNCIA. **SEFAZ/SP esclarece regras para emissão de notas fiscais em operações de consignação mercantil** (Resposta à Consulta nº 34002/2026). 9 out. 2026. Disponível em: <https://rotadajurisprudencia.com.br/2026/10/sefaz-sp-esclarece-regras-para-emissao-de-notas-fiscais-em-operacoes-de-consignacao-mercantil/>. Acesso em: 1 jan. 2027.","ROTINA FISCAL. **Consignação mercantil**. [2026]. Disponível em: <https://www.rotinafiscal.com.br/operacoes-fiscais/consignacao-mercantil>. Acesso em: 1 jan. 2027."], pitch="Entrega ou recebe mercadoria em consignação? Escrevemos o contrato com lista, prazo, regra de perda e a nota de cada etapa.",
 msg="Olá! Li o artigo sobre consignação de mercadorias e quero organizar o contrato e as notas.",
 chamada="Você envia o contrato ou a última remessa e as notas emitidas. Recebe a lista do que falta e a minuta corrigida.",
 faq=[("Qual o prazo máximo de uma consignação?", "O Código Civil não fixa máximo. Ele só diz que a loja deve pagar o preço, salvo se preferir, no prazo combinado, devolver a mercadoria (Brasil, 2002, art. 534). O prazo é das partes, e precisa estar escrito, porque é ele que encerra a opção de devolver. Alguns regulamentos estaduais de ICMS e regras de exportação trazem prazos próprios para a nota, e convém conferir o do seu Estado. Na prática, use um período igual ao giro do produto, com acerto mensal. Peças de coleção pedem prazo que acabe antes da liquidação, para que a fábrica ainda consiga vender o que voltar."),
      ("A fábrica pode tomar a mercadoria de volta antes do prazo?", "Não livremente. Durante o prazo, quem consignou não pode dispor da mercadoria antes que ela seja devolvida ou que a devolução lhe seja comunicada (Brasil, 2002, art. 537). O contrato pode prever exceções, e vale incluí-las: atraso no acerto, falta de contagem, fechamento da loja, protesto ou pedido de recuperação judicial. Com essa cláusula, a fábrica avisa e recolhe. Sem ela, resta negociar ou pedir ao juiz. Retirar as peças à força, por mais clara que seja a propriedade, cria outro problema. Combine também quem paga o frete da volta e em que estado a peça deve retornar."),
      ("Peça devolvida com defeito: a loja paga?", "Depende de onde nasceu o defeito. Se a peça já veio com falha de fabricação, a loja devolve e não paga, desde que consiga mostrar isso. Por essa razão a conferência na chegada importa: anote o defeito na lista, com foto, no mesmo dia. Se o dano ocorreu na loja, por manuseio, sol ou mostruário, a devolução deixa de ser completa, e a loja responde pelo preço ou pela diferença de valor, conforme o contrato. Escreva um critério simples: peça que não pode ser vendida como nova é tratada como vendida. Para mostruário, combine um desconto fixo desde o início."),
      ("Quem é do Simples pode trabalhar com consignação?", "Pode, dos dois lados. A receita da loja é a venda ao cliente, e a da fábrica é o que ela fatura depois das vendas. O simples envio das peças ainda não é receita de ninguém. O cuidado está nas notas: a empresa do Simples também emite a remessa, a devolução simbólica e o faturamento, com os códigos próprios do regime. Quando falta uma dessas notas, o estoque do sistema fica maior que o da prateleira, e o cruzamento de dados aponta diferença. Peça ao contador um modelo de cada nota antes da primeira remessa e faça o acerto sempre no mesmo dia do mês."),
      ("Preciso de contrato escrito para consignar?", "A lei não exige, e a nota de remessa em consignação já prova parte do negócio. Ela não conta, porém, o prazo para devolver, quem paga o frete, o que fazer com a peça perdida e quando a fábrica pode recolher tudo. Sem contrato, a peça que sumiu é da loja, pela regra do artigo 535, e a discussão passa a ser sobre quantas foram entregues. Um documento de duas páginas resolve, acompanhado da lista de cada remessa. Envie a lista por e-mail e peça confirmação em dois dias. Se a loja não responder, a entrega assinada pelo recebedor ajuda a provar a quantidade.")],
 fontes=[], leia=["venda-de-carro-em-consignacao-contrato-nota-e-responsabilidade","nota-fiscal-de-devolucao-cbs-ibs-icms","contrato-de-cessao-de-espaco-quiosque-direito-de-renovar"],
 casos=[("Faltam peças no acerto e ninguém assume", "Comparamos remessa, vendas e devoluções, calculamos o que é devido pelo preço da lista e escrevemos a regra de perda para as próximas entregas.", "Olá! Li o artigo sobre consignação. Faltam peças no acerto e preciso resolver."),
        ("A loja que tem minha mercadoria está em crise", "Separamos o que foi vendido do que ainda é seu, preparamos a contagem e a retirada do estoque e cuidamos da cobrança do restante.", "Olá! Li o artigo sobre consignação. A loja que tem minha mercadoria está em dificuldade."),
        ("Nunca emiti a devolução simbólica", "Levantamos as remessas em aberto com o seu contador, indicamos as notas que faltam e organizamos o calendário de acerto para não repetir o problema.", "Olá! Li o artigo sobre consignação. Não emiti as notas de devolução simbólica.")],
 venda=dict(h="Dez bolsas sumidas: R$ 900 que o contrato podia ter dividido", abre="No lote do exemplo, o valor é pequeno e a discussão se repete a cada mês, em cada loja. Com dezenas de pontos de venda, ela vira perda de estoque e de cliente. Montamos o sistema de consignação da sua empresa:", faz=["escrevemos o contrato com prazo, lista, contagem conjunta e divisão da perda;","definimos com o contador a nota de cada etapa, inclusive a da peça que não volta;","criamos a regra de retirada do estoque quando a loja atrasa ou entra em crise."], manda="Você envia a última remessa, as notas e o contrato, se houver. Devolvemos a minuta e a lista do que precisa ser corrigido.", prazo=None, msg="Olá! Li o artigo sobre consignação e quero montar o contrato da minha empresa."),
)
TEMA = "contratos"
OUTROS_TEMAS = ["credito-e-nota-fiscal"]
SUBTEMA = "fornecimento-e-representacao"
AREA = "contratos-empresariais"
ANCORA = "Consignação: a nota de cada etapa e quem paga o que sumiu"
CONVITE = ("Trabalha com mercadoria consignada? Escrevemos o contrato com a regra da peça perdida.", None)
CAPA = ("consult", lambda c: f'<g filter="url(#sh)"><g transform="translate(230 410)"><path d="M-40 -90 q0 -60 40 -60 q40 0 40 60" fill="none" stroke="#f4ead6" stroke-width="10" /><path d="M-62 -92 H62 L76 0 H-76 z" fill="url(#gold)" stroke="#c9a24b" stroke-width="6" /></g></g><g filter="url(#sh)"><g transform="translate(430 410)"><path d="M-40 -90 q0 -60 40 -60 q40 0 40 60" fill="none" stroke="#f4ead6" stroke-width="10" /><path d="M-62 -92 H62 L76 0 H-76 z" fill="url(#gold)" stroke="#c9a24b" stroke-width="6" /></g></g><g filter="url(#sh)"><g transform="translate(630 410)"><path d="M-40 -90 q0 -60 40 -60 q40 0 40 60" fill="none" stroke="#f4ead6" stroke-width="10" stroke-dasharray="14 12"/><path d="M-62 -92 H62 L76 0 H-76 z" fill="none" stroke="#c9a24b" stroke-width="6" stroke-dasharray="14 12"/></g></g><g filter="url(#sh)"><rect x="130" y="412" width="600" height="18" rx="4" fill="url(#cream)"/></g>{c.doc(820, 150, 240, 350, 8)}')
