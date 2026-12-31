# -*- coding: utf-8 -*-
# contas: quatro grupos de 25 clientes (200,50) (170,110) (120,150) (95,170); custos 90 e 40; separados 170/150 = 9.500; só pacote 250 = 12.000; misto 200/170/270 = 13.000; empate com custo do segundo item em R$ 90
ARTIGO = dict(slug="combo-de-produtos-quando-aumenta-o-lucro", data="2027-01-04", chip=("preco", "Preço"), crumb="Combo e pacote",
 title="Combo de produtos: quando juntar aumenta o lucro",
 h1="Combo de produtos ou serviços: quando o pacote aumenta o lucro e quando só dá desconto",
 desc="O combo rende quando atrai quem compraria um item só. Na oficina do exemplo, o lucro foi de R$ 9.500 para R$ 13 mil; com custo alto, a conta se inverte.",
 alt="Dois produtos, seta e um pacote com moedas",
 llms="preço de combo e pacote de produtos ou serviços: exemplo de oficina com preços separados, só pacote e pacote misto, regra de decisão pelo número de clientes novos, custo a partir do qual o combo perde, venda casada no CDC e discriminação do valor de cada item na nota com CBS e IBS.",
 curta="o combo aumenta o lucro quando faz levar o segundo item quem compraria um só, e quando esse item custa pouco para você. Mantenha também a venda separada: ela rende mais do que o pacote sozinho e evita venda casada. Se a maioria dos clientes já compra os dois, o combo é só desconto.",
 corpo="""
## Quatro clientes, dois serviços, um balcão
Uma oficina oferece troca de óleo e alinhamento. O primeiro cliente do dia pagaria até R$ 200 pelo óleo, mas só R$ 50 pelo alinhamento. O segundo aceita R$ 170 e R$ 110. O terceiro valoriza menos o óleo, R$ 120, e mais o alinhamento, R$ 150. O quarto veio por causa do pneu gasto: R$ 95 pelo óleo, R$ 170 pelo alinhamento.

Qualquer preço único perde alguém. Cobrar R$ 170 pelo óleo afasta dois dos quatro. Baixar para R$ 95 atende todos e quase zera o ganho. O pacote funciona porque olha para outra coisa: a soma. Cada um desses clientes, tão diferentes, pagaria entre R$ 250 e R$ 280 pelos dois serviços juntos.

A mesma ideia vale para lanchonete, clínica, loja de cosméticos, escola e escritório que vende diagnóstico com acompanhamento. O que varia é a conta de cada um.

## Três jeitos de vender duas coisas
Na venda separada, cada item tem o próprio preço, e ninguém recebe desconto por levar mais.

No pacote puro, só existe o conjunto. Quem quer um item precisa levar o outro.

No pacote misto, os dois caminhos convivem. O cliente compra o óleo, o alinhamento ou o combo, que sai mais barato do que a soma.

Disposição a pagar é o máximo que uma pessoa aceitaria dar por algo. Você não a enxerga no caixa, mas ela deixa rastro: orçamento recusado, pergunta sobre desconto, item que o cliente deixou de levar.

## A lei limita o pacote obrigatório
O Código de Defesa do Consumidor proíbe condicionar a venda de um produto ou serviço à compra de outro (Brasil, 1990, art. 39, I). Combo com desconto é permitido enquanto cada item puder ser comprado sozinho, com preço à vista do cliente. Tirar o item avulso da tabela transforma a promoção em venda casada.

A reforma tributária acrescentou uma tarefa. Quando a nota reúne fornecimentos diferentes, CBS e IBS pedem que cada um apareça com o seu valor, salvo se todos tiverem o mesmo tratamento tributário ou se um for acessório do outro (Brasil, 2025, art. 7º). Sem essa divisão, o Fisco pode arbitrar os valores. Um combo de alimento da cesta básica com um utensílio de cozinha precisa dela.

## R$ 9.500, R$ 12 mil ou R$ 13 mil
Suponha 25 clientes em cada perfil, cem no mês. A troca de óleo custa R$ 90 à oficina, e o alinhamento, R$ 40. Testamos todos os preços de R$ 5 em R$ 5 e ficamos com o melhor resultado de cada formato.

TAB|Preço, clientes e lucro mensal da oficina em três formatos|elaboração própria, com cem clientes e custos de R$ 90 e R$ 40.
| Linha | Separado | Só pacote | Misto |
| Preço do óleo (R$) | 170 | não há | 200 |
| Preço do alinhamento (R$) | 150 | não há | 170 |
| Preço do pacote (R$) | não há | 250 | 270 |
| Clientes que levam um item | 100 | 0 | 50 |
| Clientes que levam os dois | 0 | 100 | 50 |
| Lucro (R$) | 9.500 | 12.000 | 13.000 |

O pacote misto rende R$ 3.500 a mais do que a venda separada, com os mesmos clientes, e ganha do pacote puro por um detalhe. Quem dá pouco valor ao segundo serviço não o leva, e a oficina deixa de gastar R$ 40 ou R$ 90 para entregar algo que o cliente quase não queria. Repare no preço avulso: ele subiu. É a distância entre os R$ 370 da soma e os R$ 270 do conjunto que empurra o cliente do meio para o combo.

{grafico}

AD

O Gráfico 1 altera uma premissa, o custo do alinhamento. Quando ele chega a R$ 90, vender separado e vender só o pacote empatam em R$ 7 mil. Acima disso, o pacote obrigatório perde, porque entrega serviço caro a quem pagaria pouco por ele.

## O teste com os seus números, sem adivinhar a cabeça do cliente
Ninguém tem a lista de quanto cada pessoa pagaria. Há um atalho com dados que o sistema já guarda. Compare o ganho com os clientes novos do segundo item e a perda com os que já compravam os dois.

Imagine a oficina cobrando R$ 170 e R$ 150, com combo de R$ 290, desconto de R$ 30. De cada cem clientes, 20 já fazem os dois serviços. Eles passam a pagar menos, e a oficina perde R$ 600. Cada cliente que faria só o óleo e aceita o combo deixa R$ 80 de margem a mais, os R$ 150 do alinhamento menos o desconto e o custo. Bastam oito desses clientes para compensar. Com sete, o combo piora o mês.

Se 60 dos cem já compram os dois, a perda é de R$ 1.800, e seriam necessários 23 clientes novos entre os 40 restantes. É difícil. Nesse caso, o desconto premia quem já compraria. "Meu concorrente faz combo" informa pouco, porque você não sabe quantos clientes dele já levavam os dois.

## O que o Game Boy ensinou sobre pacotes
Schmalensee (1981), ao retomar o modelo que Adams e Yellen haviam proposto cinco anos antes, estudou em que condições o formato misto rende mais. Bakos e Brynjolfsson (1996) acrescentaram o ponto do nosso gráfico: custo alto por unidade enfraquece o pacote. Por isso ele é tão comum em software e televisão, em que uma cópia a mais custa quase nada.

Derdenger e Kumar (2013) levaram a pergunta para os consoles portáteis da Nintendo nos Estados Unidos, de 2001 a 2005. Pelas estimativas deles, oferecer o aparelho sozinho e também em conjunto com jogo vendeu cerca de 100 mil consoles e mais de um milhão de jogos a mais. Se só houvesse o conjunto, a receita cairia mais de 20% em comparação com o formato misto. É um mercado de tecnologia, com cliente que espera o preço baixar. O setor de serviços brasileiro tem outra dinâmica, e o tamanho do efeito não se transporta. A ordem dos formatos coincide com a da oficina.

## Comece por um combo e 30 dias
Escolha um par em que o segundo item custe pouco, tenha hora ociosa ou estoque parado. Mantenha o avulso na tabela. Anote antes quantos clientes já compram os dois e quantos novos faltam para empatar. Depois de 30 dias, compare a margem total, e não a quantidade de combos vendidos.

O combo pode falhar por motivos que a conta ignora. O cliente pode adiar o alinhamento que faria no mês seguinte e apenas antecipar a compra. O desconto pode virar o preço que todos esperam. Se a dúvida for a tabela inteira, comece por [como precificar com CBS e IBS](/artigos/como-precificar-com-cbs-e-ibs/) e veja o efeito de um ponto de preço em [preço ou volume](/artigos/preco-ou-volume-1-por-cento-lucro-operacional/). Para ligar o combo ao resultado do mês, use a [meta de vendas pelo lucro](/artigos/como-definir-meta-de-vendas-pelo-lucro/).
""",
 graficos=[{
  "titulo": "O pacote perde força quando o segundo item custa caro", "sub": "Melhor lucro mensal possível, em R$",
  "x": "Custo do alinhamento para a oficina (R$)", "eixo_x": [0, 20, 40, 60, 80, 100, 120, 140], "eixo_y": [0, 4000, 8000, 12000, 16000], "esq": 62,
  "rot": ("custo de R$ {}", "R$ {}"), "fonte": "elaboração própria, com os quatro perfis de cliente do exemplo.",
  "linhas": [
   ("Só pacote", "r", [(0, 16000), (20, 14000), (40, 12000), (60, 10000), (80, 8000), (90, 7000), (100, 6000), (120, 4125), (140, 2625)], [(40, 12000, (8, -8, "start")), (120, 4125, (-4, 20, "end"))]),
   ("Venda separada", "l", [(0, 12250), (20, 10750), (40, 9500), (60, 8500), (80, 7500), (90, 7000), (100, 6500), (120, 5500), (140, 4750)], [(40, 9500, (-6, 20, "end")), (120, 5500, (0, -10, "start"))]),
  ]}],
 refs=["BAKOS, Y.; BRYNJOLFSSON, E. **Bundling information goods**: pricing, profits and efficiency. Nova York: New York University, 1996. Disponível em: <https://pages.stern.nyu.edu/~bakos/big/big.html>. Acesso em: 31 dez. 2026.",
  "BRASIL. **Lei Complementar nº 214, de 16 de janeiro de 2025**. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm>. Acesso em: 31 dez. 2026.",
  "BRASIL. **Lei nº 8.078, de 11 de setembro de 1990**. Código de Defesa do Consumidor. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm>. Acesso em: 31 dez. 2026.",
  "DERDENGER, T.; KUMAR, V. The dynamic effects of bundling as a product strategy. **Marketing Science**, v. 32, n. 6, p. 827-859, 2013. Resumo disponível em: <https://hbswk.hbs.edu/item/6814.html>. Acesso em: 31 dez. 2026.",
  "SCHMALENSEE, R. **Commodity bundling by single-product monopolies**. Cambridge, MA: Massachusetts Institute of Technology, 1981. Disponível em: <https://core.ac.uk/download/4379653.pdf>. Acesso em: 31 dez. 2026."],
 pitch="", msg="", chamada="",
 faq=[("Qual desconto dar em um combo?", "O menor que faça o cliente do primeiro item aceitar o segundo. Comece pelo limite: o desconto não pode passar da margem do item acrescentado, ou cada venda nova dá prejuízo. No exemplo, o alinhamento deixa R$ 110 de margem, e um desconto de R$ 30 ainda sobra R$ 80. Teste dois valores em semanas parecidas e compare a margem total. Desconto grande demais acostuma o cliente e reduz a venda do item avulso. Desconto pequeno demais só é percebido por quem já compraria os dois."),
      ("Combo é venda casada?", "Vira venda casada quando o cliente é obrigado a levar um item para ter o outro. Se os dois estão à venda separadamente, com preço visível, o desconto pelo conjunto é uma escolha dele. Cuidado com o avulso que existe só no papel: produto sempre em falta ou preço individual absurdo enfraquece a defesa. Deixe a tabela no balcão, no site e no atendimento por mensagem, e oriente a equipe a responder, quando perguntarem, que cada item pode ser comprado sozinho."),
      ("Como emitir a nota de um combo com itens diferentes?", "Liste cada produto ou serviço com o próprio valor e distribua o desconto entre eles por um critério fixo, como a proporção do preço avulso. Em um combo de R$ 290, com itens de R$ 170 e R$ 150, o óleo fica com R$ 154,06, e o alinhamento, com R$ 135,94. Se um item tem alíquota reduzida e o outro não, essa divisão define o imposto, e o Fisco pode contestar um valor artificial. Mantenha a memória do cálculo no cadastro do combo."),
      ("Vale a pena colocar produto parado no combo?", "Vale quando o custo já foi pago e a alternativa é vender com perda. Nesse caso, use o valor que o produto renderia em uma liquidação, em vez do custo de compra. Se um item de R$ 40 só sairia por R$ 15, incluí-lo em um combo que traz R$ 25 a mais é vantagem. Evite juntar ao campeão de vendas algo que o cliente rejeita, porque isso pode reduzir a procura pelos dois. Produto perto do vencimento exige aviso claro ao consumidor."),
      ("Pacote de serviços mensais segue a mesma conta?", "Segue, com um cuidado adicional: o custo aparece no uso. Em uma academia ou escritório, o cliente que usa tudo custa mais do que o que usa pouco. Calcule a média de uso por cliente e o custo da hora na época de maior movimento. Se o segundo serviço ocupa hora ociosa, o custo dele é baixo, e o pacote tende a render. Se disputa agenda com clientes que pagam o preço cheio, use como custo a margem que a empresa deixa de ganhar.")],
 fontes=[],
 leia=["preco-ou-volume-1-por-cento-lucro-operacional", "como-definir-meta-de-vendas-pelo-lucro", "como-precificar-com-cbs-e-ibs"],
 casos=[
  ("Meu combo vende bem e a margem caiu", "Muitos clientes já compravam os dois itens e agora pagam menos. Separamos, no histórico de vendas, quem é novo no segundo item e refazemos o desconto.", "Olá! Li o artigo sobre combos. O meu combo vende bem, mas a margem caiu, e quero refazer o preço."),
  ("Quero lançar pacotes na minha empresa", "Escolhemos os pares pelo custo e pela hora ociosa, calculamos quantos clientes novos empatam a promoção e definimos o teste de 30 dias.", "Olá! Li o artigo sobre combos. Quero lançar pacotes de produtos ou serviços e definir os preços."),
  ("Só vendo o pacote fechado", "Sem o item avulso, há risco de venda casada e, conforme o custo, lucro menor. Montamos a tabela com as três opções e revisamos contrato e anúncio.", "Olá! Li o artigo sobre combos. Só vendo o pacote fechado e quero saber se preciso oferecer os itens separados."),
 ],
 venda=dict(
  h="R$ 3.500 por mês entre vender separado e vender com o combo certo",
  abre="Na oficina do exemplo, os mesmos cem clientes renderam R$ 9.500 com preços separados e R$ 13 mil com o pacote misto. Com o desconto errado, o combo teria apenas barateado o que já saía. O contador vê a margem depois do mês fechado. Nós fazemos a conta antes de a promoção ir para a vitrine:",
  faz=["cruzamos o histórico de notas para saber quantos clientes já compram os dois itens;", "calculamos preço avulso, preço do pacote e o número de clientes novos que empata a promoção;", "revisamos oferta, contrato e divisão de valores na nota, para CDC, CBS e IBS."],
  manda="Envie primeiro a lista dos dez itens mais vendidos, com preço e custo. Na primeira reunião, dizemos quais pares merecem teste e qual desconto cada um suporta.",
  prazo=None,
  msg="Olá! Li o artigo sobre combos. Quero saber quais produtos juntar e com qual desconto."))
TEMA = "preco-e-margem"
AREA = "contabilidade-consultiva-e-financas"
ANCORA = "Combo de produtos: quando aumenta o lucro"
CONVITE = ("Seu combo traz venda nova ou só dá desconto? Traga preços e custos, e calculamos quantos clientes ele precisa atrair.", None)
CAPA = ("preco", lambda c: f'{c.coin(260, 330, 100, "R$", fs=72)}{c.coin(500, 330, 100, "R$", fill="url(#cream)", fs=72)}{c.arrow(640, 330, 770, 330)}{c._pilha(890, 450, 7, c.GOLD)}')
