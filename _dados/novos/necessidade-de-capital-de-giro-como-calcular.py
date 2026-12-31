# -*- coding: utf-8 -*-
ARTIGO = dict(slug="necessidade-de-capital-de-giro-como-calcular", data="2027-01-29", chip=("credito", "Caixa"), crumb="Necessidade de capital de giro",
 title="Capital de giro: como calcular a necessidade da empresa",
 h1="Capital de giro para a empresa: calcule a necessidade em dias antes de ir ao banco",
 desc="Uma distribuidora que vende R$ 300 mil por mês precisa de R$ 502 mil para girar. Veja a conta em três prazos e quanto cada dia cortado libera.",
 alt="Caixas de estoque, calendário e pilha de moedas ligados por setas",
 llms="necessidade de capital de giro (NCG) = contas a receber + estoques − fornecedores; exemplo de distribuidora com vendas de R$ 300 mil por mês, prazo de 40 dias, estoque de 45 dias e fornecedor de 28 dias: NCG de R$ 502 mil; efeito de cada dia cortado; crescimento de 20% exige mais R$ 100.400.",
 curta="some o que os clientes devem e o que está no estoque e tire o que a empresa deve aos fornecedores. O resultado é o dinheiro que a operação prende. Em uma distribuidora que vende R$ 300 mil por mês, ele chega a R$ 502 mil. Antes de tomar empréstimo, mexa nos prazos: dez dias a menos de estoque, cinco a menos do cliente e sete a mais do fornecedor liberam R$ 152 mil.",
 corpo="""
## A empresa dá lucro e o dinheiro não aparece
Uma distribuidora de embalagens vende R$ 300 mil por mês e tem lucro. Mesmo assim, no dia 20 o saldo acaba, e o dono usa o limite da conta. O gerente do banco sugeriu R$ 200 mil de capital de giro. O número veio do limite aprovado, e não de uma conta da empresa.

Quanto ela precisa de verdade, e quanto disso tem de vir do banco? A pergunta vale para comércio, indústria e serviço que vende a prazo. Quem a responde antes de assinar costuma descobrir que parte do dinheiro já está dentro da empresa, parada em estoque ou em boletos a vencer.

## Três prazos explicam o aperto
**Capital de giro** é o dinheiro que sustenta a operação entre pagar o fornecedor e receber do cliente. **Necessidade de capital de giro**, ou NCG, é o tamanho desse intervalo em reais. O Sebrae a calcula assim: contas a receber, mais estoques, menos contas a pagar da operação (Borges, 2026).

Cada parcela nasce de um prazo. O **prazo de recebimento** conta os dias entre vender e receber. O de **estoque** conta os dias em que a mercadoria fica na prateleira. O de **fornecedor** conta os dias que a empresa tem para pagar. Os dois primeiros prendem dinheiro, e o terceiro devolve.

Somados os dois primeiros e descontado o último, chega-se ao **ciclo financeiro**, que é o número de dias em que a empresa banca a operação com recursos próprios ou emprestados. Um lucro alto não encurta esse ciclo, e por isso a empresa lucrativa pode ficar sem saldo.

## Por que a necessidade não é igual à dívida
A teoria financeira separa duas perguntas. A primeira é quanto a operação exige. A segunda é de onde vem o dinheiro para cobrir. O modelo criado por Michel Fleuriet para empresas no Brasil reorganiza o balanço com essa separação: de um lado, a necessidade; de outro, os recursos de longo prazo que a financiam. Quando a necessidade cresce mais depressa do que esses recursos, a empresa passa a depender de crédito curto, e o risco de quebra aumenta (Cabral; Stachio, 2025).

Isso tem consequência na hora de contratar. A necessidade da operação é permanente: enquanto a empresa vender a prazo, o dinheiro continuará preso. Cobri-la com limite de conta, que vence todo mês, é pagar taxa de emergência por uma despesa fixa.

A quantia ideal não é zero. Um estudo com empresas do Reino Unido encontrou um formato de U invertido: investir em estoque e prazo ao cliente aumenta o resultado até certo ponto e o reduz depois dele. Nas empresas com dificuldade de crédito, esse ponto chega antes (Baños-Caballero; García-Teruel; Martínez-Solano, 2014). São companhias abertas e maiores do que a nossa distribuidora, então o número não serve aqui. A direção serve: cortar demais também custa vendas.

## A conta da distribuidora
Os dados saem do contas a receber, do inventário e do contas a pagar. O custo das mercadorias vendidas é de R$ 180 mil por mês.

1. **Clientes.** Vende R$ 10 mil por dia e recebe, em média, em 40 dias. São R$ 400 mil na rua.
2. **Estoque.** O custo diário é de R$ 6 mil, e a mercadoria fica 45 dias. São R$ 270 mil na prateleira.
3. **Fornecedores.** Compra os mesmos R$ 6 mil por dia e paga em 28 dias. São R$ 168 mil financiados por eles.

TAB|Necessidade de capital de giro da distribuidora (em R$)|elaboração própria, com vendas de R$ 300 mil e custo de R$ 180 mil por mês.
| Parcela | Dias | Valor por dia | Total |
| Contas a receber | 40 | 10.000 | 400.000 |
| Estoque | 45 | 6.000 | 270.000 |
| Fornecedores | 28 | 6.000 | −168.000 |
=| Necessidade | 57 |  | 502.000 |

A operação prende R$ 502 mil por 57 dias. A empresa tem R$ 380 mil de recursos próprios aplicados no giro. Faltam **R$ 122 mil**, e não os R$ 200 mil oferecidos. A diferença tem preço: à taxa média de 25,12% ao ano para capital de giro de até um ano (Banco Central do Brasil, 2026), tomar R$ 78 mil sem precisar custaria perto de R$ 19,6 mil por ano.

AD

## Cada dia tem um valor
A última coluna da conta é a mais útil. Um dia a menos no recebimento libera R$ 10 mil. Um dia a menos de estoque, ou a mais no fornecedor, libera R$ 6 mil.

GRAF|Gráfico 1 – Cortar dias reduz a necessidade sem contratar dívida|Necessidade de capital de giro da distribuidora, em milhares de reais|elaboração própria, com as premissas da Tabela 1.
: Hoje = 502 | 502
: Estoque: 10 dias a menos = 442 | 442
: Clientes: 5 dias a menos = 452 | 452
: Fornecedor: 7 dias a mais = 460 | 460
: As três medidas = 350 | 350 | *

Pelo Gráfico 1, as três medidas juntas liberam R$ 152 mil e baixam a necessidade para R$ 350 mil, menos do que os R$ 380 mil que a empresa já tem. O empréstimo deixa de ser necessário. Mantido o buraco de R$ 122 mil, os juros seriam de R$ 30.646 por ano, renovados todos os anos.

Cada medida cobra algo em troca. Reduzir o prazo do cliente pode exigir desconto. Oferecer 1% a quem paga cinco dias antes, sobre todas as vendas, custaria R$ 36 mil por ano, mais do que os juros do empréstimo inteiro. Nesse caso compensa cobrar melhor os atrasados, como em [cliente não pagou](/artigos/cliente-nao-pagou-como-cobrar-notificacao-extrajudicial/), e deixar o desconto para poucos. O estoque tende a ser o melhor começo, porque depende só da empresa. O fornecedor vem por último, com pedido feito antes do vencimento, conforme [a negociação que preserva o abastecimento](/artigos/divida-com-fornecedor-como-negociar-sem-perder-abastecimento/).

## O que muda se as vendas crescerem
Crescer aumenta a necessidade. Com os mesmos prazos e 20% a mais de vendas e compras, a distribuidora precisaria de mais R$ 100.400. O lucro da venda nova só chega depois de 57 dias, e o dinheiro para bancá-la sai antes. Por isso uma empresa pode ficar sem saldo no ano em que mais vendeu.

O sinal também pode se inverter. Um mercadinho que recebe à vista, mantém 15 dias de estoque e paga o fornecedor em 30 tem necessidade negativa. Com o mesmo custo de R$ 6 mil por dia, seriam R$ 90 mil a favor. Ele cresce com o dinheiro dos fornecedores e não precisa de empréstimo de giro. O perigo aparece na queda das vendas, quando os boletos antigos vencem sem entrada nova para cobri-los.

A conta tem duas limitações. Usa médias, e o mês de pico pode exigir bem mais. Em empresa sazonal, refaça com os dados do mês mais apertado. E ela não inclui salários, impostos e parcelas de dívida, que têm data certa e pedem uma reserva à parte. Nos Estados Unidos, um levantamento com 597 mil pequenas empresas mediu essa reserva: na metade delas, o saldo cobriria até 27 dias de saídas sem nenhuma entrada. Em restaurantes, 16 dias (Farrell; Wheat, 2016). O número americano serve como comparação, porque os prazos comerciais e o custo do crédito são outros.

## Leve ao banco uma conta sua
A distribuidora precisa de R$ 122 mil hoje, de nada se ajustar os três prazos e de R$ 222 mil se crescer 20% sem ajustar. O valor do limite aprovado não aparece em nenhuma dessas respostas. O roteiro para a sua empresa cabe em uma tarde:

1. Tire do sistema o saldo a receber, o estoque a preço de custo e o saldo de fornecedores no mesmo dia.
2. Divida cada saldo pelo valor diário para achar os dias.
3. Calcule quanto um dia vale em cada prazo e escolha onde cortar.
4. Recalcule com o plano de vendas do próximo semestre.
5. Só o que faltar depois disso vira pedido de crédito, com prazo longo se a necessidade for permanente.

Definido o valor, a escolha da linha e do custo está em [financiamento ou capital de giro](/artigos/financiamento-ou-capital-de-giro-custo-total/), e a forma de pagar, em [Price, SAC ou parcela única](/artigos/tabela-price-sac-ou-parcela-unica-juros-total/).
""",
 refs=["BANCO CENTRAL DO BRASIL. **Sistema Gerenciador de Séries Temporais**: séries 20722 e 20723. Brasília, DF, 2026. Disponível em: <https://www3.bcb.gov.br/sgspub/>. Acesso em: 31 dez. 2026.", "BAÑOS-CABALLERO, S.; GARCÍA-TERUEL, P. J.; MARTÍNEZ-SOLANO, P. Working capital management, corporate performance, and financial constraints. **Journal of Business Research**, v. 67, n. 3, p. 332-338, 2014. Disponível em: <https://econpapers.repec.org/RePEc:eee:jbrese:v:67:y:2014:i:3:p:332-338>. Acesso em: 31 dez. 2026.", "BORGES, J. A. **Capital de giro**: o que é, como calcular e qual a importância para sua empresa. Curitiba: Sebrae/PR, 3 dez. 2026. Disponível em: <https://sebraepr.com.br/capital-de-giro/>. Acesso em: 31 dez. 2026.", "CABRAL, M. G. F.; STACHIO, L. P. Planejamento financeiro e prevenção de falências em PMEs com base no modelo dinâmico de Fleuriet. **Anais da Semana do Economista da UEM**, Maringá, v. 1, 2025. Disponível em: <https://dco.uem.br/anais/arquivo/2025/a7465473.pdf>. Acesso em: 31 dez. 2026.", "FARRELL, D.; WHEAT, C. **Cash is king**: flows, balances, and buffer days: evidence from 600,000 small businesses. Nova York: JPMorgan Chase Institute, 2016. Disponível em: <https://www.jpmorganchase.com/institute/all-topics/business-growth-and-entrepreneurship/report-cash-flows-balances-and-buffer-days>. Acesso em: 31 dez. 2026."],
 casos=[
  ("O limite da conta é usado todo mês", "Calculamos quanto a operação prende, separamos o que é permanente do que é pico e trocamos o limite por uma linha com prazo adequado.", "Olá! Minha empresa usa o limite da conta todo mês e quero calcular o capital de giro."),
  ("As vendas cresceram e o caixa piorou", "Projetamos a necessidade para os próximos seis meses de vendas e mostramos quais prazos ajustar antes de aceitar novos pedidos.", "Olá! As vendas cresceram e o caixa da empresa piorou. Quero entender o motivo."),
  ("O banco ofereceu um valor e a empresa vai aceitar", "Comparamos a oferta com a necessidade real, medimos o custo do excesso e preparamos o pedido com valor, prazo e garantia definidos por você.", "Olá! O banco ofereceu capital de giro e quero saber quanto a empresa precisa mesmo."),
 ],
 venda=dict(h="R$ 152 mil estavam nos prazos da distribuidora",
  abre="Esse dinheiro não dependia de aprovação de crédito. Estava em dez dias de estoque, cinco de clientes e sete de fornecedores. Na sua empresa os dias serão outros, e a conta mostra onde começar. Nós cuidamos de:",
  faz=["calcular a necessidade com os dados do seu sistema;", "medir quanto vale cada dia e montar o plano de ajuste dos prazos;", "preparar o pedido ao banco só com o que faltar."],
  manda="Você envia os relatórios de contas a receber, estoque e contas a pagar da mesma data.",
  prazo=None, msg="Olá! Li o artigo sobre capital de giro e quero calcular a necessidade da minha empresa."),
 pitch="Calculamos quanto a sua operação prende e onde liberar dinheiro antes de contratar crédito.",
 msg="Olá! Li o artigo sobre capital de giro e quero calcular a necessidade da minha empresa.",
 chamada="Informe a venda mensal, o prazo médio dos clientes, os dias de estoque e o prazo dos fornecedores.",
 faq=[
  ("Empresa de serviço também precisa de capital de giro?", "Precisa, embora quase não tenha estoque. O lugar dele é ocupado pelo trabalho feito e ainda não faturado. Uma empresa de manutenção que paga a equipe no quinto dia útil, fatura no fim do mês e recebe em 30 dias financia perto de dois meses de folha. A conta é a mesma: valor a receber, mais serviço executado sem nota, menos o que deve a fornecedores. Para diminuir a necessidade, o caminho costuma ser cobrar por etapa ou pedir entrada, em vez de alongar prazo com fornecedor."),
  ("Qual é o valor ideal de capital de giro?", "Não há percentual que sirva a todos. Regras como “20% do faturamento” ignoram os prazos, que são a causa da necessidade. Duas empresas com a mesma venda podem precisar de valores opostos: a distribuidora do exemplo prende R$ 502 mil, e um mercadinho com o mesmo custo diário teria sobra. Calcule a sua necessidade em três momentos do ano, inclusive no mês mais fraco. O valor adequado cobre o pior deles e ainda deixa uma reserva para salários e impostos, que não podem esperar."),
  ("Antecipar recebíveis substitui o empréstimo?", "Resolve o mesmo problema por outro caminho. Ao antecipar boletos ou vendas no cartão, a empresa encurta o prazo de recebimento e paga um desconto por isso. Funciona bem para picos, porque o custo acaba quando a operação acaba. Usada todos os meses, vira uma redução permanente da margem. Compare a taxa efetiva da antecipação com a do capital de giro, no mesmo prazo, e verifique se o contrato permite que o banco cobre da empresa quando o cliente não paga. Esse risco também tem preço."),
  ("De quanto em quanto tempo devo refazer a conta?", "Todo mês, se a empresa usa crédito para girar, e a cada trimestre nas demais. Os prazos mudam sem aviso: um cliente grande passa a pagar em 60 dias, uma compra de oportunidade enche o depósito. Acompanhe os três números em dias, porque o valor em reais também sobe com as vendas e esconde a causa. Se o prazo de estoque aumentou cinco dias em dois meses seguidos, há compra acima da venda. Refaça também antes de aceitar um pedido grande ou abrir uma filial."),
 ],
 fontes=[], leia=["financiamento-ou-capital-de-giro-custo-total", "tabela-price-sac-ou-parcela-unica-juros-total", "divida-com-fornecedor-como-negociar-sem-perder-abastecimento"])
TEMA = "caixa-credito-e-dividas"
OUTROS_TEMAS = []
SUBTEMA = "caixa-e-negociacao"
AREA = "contabilidade-consultiva-e-financas"
ANCORA = "Capital de giro: a conta em dias"
CONVITE = ("O caixa aperta mesmo com lucro? Envie os três prazos da empresa, e calculamos quanto a operação prende.", None)
CAPA = ("credito", lambda c: f'{c._cal(180, 170, "dias", "57")}{c.arrow(490, 330, 610, 330)}{c.store(640, 210, 1.25)}<g filter="url(#sh)">{c._pilha(1030, 480, 6, c.GOLD)}</g>')
