# -*- coding: utf-8 -*-
# contas: lotes de 1.000 a 50, 56 e 62 = 168.000; vende 2.000 a 90 = 180.000; PEPS 106.000 / média 112.000 / UEPS 118.000; imposto 34%: 6.000 x 34% = 2.040; 12.000 x 34% = 4.080
ARTIGO = dict(slug="peps-ueps-custo-medio-qual-usar", data="2027-01-04", chip=("credito", "Finanças"), crumb="PEPS, UEPS e custo médio",
 title="PEPS, UEPS e custo médio: qual usar e o efeito no lucro",
 h1="PEPS, UEPS ou custo médio: qual método usar e quanto ele muda o lucro",
 desc="PEPS e custo médio são aceitos no Brasil; UEPS, não. No exemplo, a mesma venda dá lucro bruto de R$ 74 mil ou R$ 68 mil conforme o método do estoque.",
 alt="Três caixas de estoque, documento e moeda",
 llms="métodos de custo do estoque no Brasil: PEPS e custo médio aceitos, UEPS vedado pela norma contábil e pelo regulamento do imposto de renda; exemplo com três lotes, efeito no IRPJ e CSLL do lucro real, efeito no lucro presumido, Livro de Inventário, CBS fora do custo a partir de março de 2027.",
 curta="use PEPS ou custo médio, os dois aceitos pela norma contábil e pelo imposto de renda. UEPS está fora. Com preços de compra em alta, o PEPS mostra lucro maior e antecipa imposto no Lucro Real. O custo médio suaviza a oscilação e é mais simples para quem repõe muito.",
 corpo="""
## Três lotes do mesmo produto na prateleira
Uma distribuidora comprou mil caixas de um produto em outubro, mil em novembro e mil em dezembro. Pagou R$ 50, depois R$ 56, depois R$ 62. Vendeu duas mil, a R$ 90 cada. Quanto custaram as caixas vendidas?

O depósito não responde, porque as caixas são iguais. A resposta vem de uma convenção, e ela muda o lucro do trimestre em até R$ 12 mil sem que nada tenha mudado no caminhão, no preço ou no cliente. Quem fecha o inventário de 31 de dezembro está fazendo essa escolha agora, muitas vezes pelo padrão que veio no sistema.

## As siglas, em uma frase cada
PEPS quer dizer "primeiro que entra, primeiro que sai". A venda leva o custo mais antigo, e o estoque fica com o mais recente.

UEPS é o inverso, "último que entra, primeiro que sai". A venda leva o custo novo, e o antigo permanece na prateleira contábil, às vezes por anos.

O custo médio divide o valor total pela quantidade e recalcula a cada compra ou a cada mês. Todas as caixas valem o mesmo.

Há ainda a identificação específica, em que cada unidade carrega o próprio custo. Ela é obrigatória para itens que não se confundem, como um carro usado ou uma joia única (CPC, 2009, item 23). Para mercadoria igual e em quantidade, valem as convenções.

## O que a norma aceita e o que o Fisco aceita
A norma contábil brasileira permite PEPS ou custo médio, com o mesmo critério para estoques de natureza e uso semelhantes (CPC, 2009, item 25). UEPS não aparece entre as opções.

O regulamento do imposto de renda chega ao mesmo lugar por outro caminho. Ele manda avaliar o estoque final pelo custo médio ou pelo custo dos bens adquiridos mais recentemente (Brasil, 2018, art. 307). Ficar com os mais recentes na prateleira é o resultado do PEPS. No UEPS, sobrariam os antigos, e essa saída o texto não oferece.

Existe um teto. Se o produto vale menos do que custou, por moda, validade ou queda de preço, o estoque é reduzido ao valor que a venda deve render, descontadas as despesas para vender (CPC, 2009, itens 9 e 28). O fechamento do ano pede esse teste item a item.

## R$ 6 mil de lucro que aparecem ou somem
As três compras somam R$ 168 mil, e a venda, R$ 180 mil. A Tabela 1 aplica os três métodos. O lucro bruto é de R$ 74 mil pelo PEPS e de R$ 68 mil pela média. O UEPS entra só para comparação.

TAB|A mesma venda por três métodos, com o UEPS, vedado, para comparação (em R$)|elaboração própria, com três lotes de mil unidades e venda de duas mil a R$ 90.
| Item | PEPS | Custo médio | UEPS |
| Custo das caixas vendidas | 106.000 | 112.000 | 118.000 |
| Lucro bruto | 74.000 | 68.000 | 62.000 |
| Estoque que ficou | 62.000 | 56.000 | 50.000 |
| Imposto a mais que na média, a 34% | 2.040 | 0 | −2.040 |

No Lucro Real, regime em que o imposto incide sobre o resultado contábil ajustado, a diferença de R$ 6 mil entre PEPS e média custa R$ 2.040, se a empresa paga imposto de renda com adicional e contribuição social. O valor não é uma perda definitiva. Quando as últimas mil caixas forem vendidas, o PEPS registrará custo de R$ 62 mil, e a média, de R$ 56 mil. A conta se iguala. A empresa apenas pagou antes.

{grafico}

AD

## Quando o preço de compra cai, a ordem se inverte
O Gráfico 1 muda uma única premissa, o preço do último lote. Com compras em alta, o PEPS mostra o maior lucro. O encontro das linhas ocorre quando o lote de dezembro custa R$ 53, a média dos dois anteriores. Abaixo disso, a média passa à frente. Um importador com dólar em queda vive essa situação.

Quem escolhe pelo imposto do ano, portanto, aposta no preço do fornecedor. Nossa recomendação parte de outro critério. Produto com validade, lote ou preço que muda muito combina com PEPS, porque o estoque no balanço fica perto do custo de reposição. Item de giro alto e muitas compras pequenas combina com a média, que pede menos controle e oscila menos.

Trocar todo ano conforme a conveniência não funciona. A lei das sociedades anônimas, modelo da contabilidade das demais empresas, exige critérios uniformes no tempo e nota explicativa quando a mudança tiver efeito relevante (Brasil, 1976, art. 177).

## No Presumido, o método também conta
"Estou no Presumido, isso não me atinge." O imposto trimestral não muda mesmo, porque é calculado sobre a receita. Muda o lucro contábil, que define quanto os sócios podem retirar acima do limite presumido, tema de [distribuir lucro sem contabilidade](/artigos/distribuir-lucro-sem-contabilidade-limite-lucro-presumido/). O banco também lê o estoque quando analisa crédito. E o Livro Registro de Inventário é obrigatório no regime (Brasil, 1995, art. 45, II).

Quem não tem contabilidade de custos integrada ao resto da escrituração cai em regra mais dura. O produto acabado é avaliado por 70% do maior preço de venda do período (Brasil, 2018, art. 308). Para a indústria, é um bom motivo para arrumar o sistema antes de discutir PEPS.

A partir de março, há outra correção a fazer. Imposto que gera crédito não compõe o custo do estoque (Brasil, 2018, art. 301, § 3º). A CBS destacada na compra, recuperável por quem está no regime regular, deve sair do valor da caixa. Quem lançar a nota pelo total inflará o estoque e reduzirá a margem no relatório.

## Por que os Estados Unidos ainda discutem o UEPS
Lá, o método é permitido, e pagar menos imposto é o motivo mais citado para adotá-lo. O escritório de orçamento do Congresso calculou que proibi-lo, junto com outras duas formas de reduzir o valor do estoque, renderia US$ 94,8 bilhões entre 2027 e 2036 (CBO, 2026).

Carpenter, Boyle e Ren (2012) recalcularam os balanços de 30 empresas americanas que usavam UEPS. Pelo PEPS, o lucro antes do imposto de 2007 seria 11,97% maior. A amostra é pequena, de companhias grandes, em período de preços em alta. Para o leitor brasileiro, o estudo mostra outra coisa: ao comparar a margem da sua empresa com a de um concorrente americano, confira o método antes de concluir que ele compra melhor.

## A escolha de hoje, por escrito
Escolha entre PEPS e média por grupo de produto, registre o critério e aplique o mesmo no ano inteiro. Separe os itens parados e teste o valor de venda deles. Se a dúvida for o regime tributário, compare antes [Presumido e Real](/artigos/lucro-presumido-ou-lucro-real-2027/), porque o método do estoque pesa de forma diferente em cada um. Quem vende autopeças tem ainda um crédito ligado ao inventário de 31 de dezembro, explicado em [estoque de autopeças](/artigos/autopecas-estoque-monofasico-credito-2027/).
""",
 graficos=[{
  "titulo": "O lucro muda com o preço do último lote", "sub": "Lucro bruto da mesma venda, em R$ mil",
  "x": "Preço de compra do terceiro lote (R$)", "eixo_x": [44, 50, 56, 62, 68], "eixo_y": [50, 60, 70, 80, 90],
  "rot": ("lote a R$ {}", "R$ {} mil"), "fonte": "elaboração própria, com lotes anteriores de R$ 50 e R$ 56.",
  "linhas": [
   ("PEPS", "r", [(44, 74), (68, 74)], [(62, 74, (0, -10, "middle"))]),
   ("Custo médio", "l", [(44, 80), (68, 64)], [(44, 80, (8, -8, "start")), (62, 68, (6, -10, "start"))]),
  ]}],
 refs=["BRASIL. **Decreto nº 9.580, de 22 de novembro de 2018**. Regulamento do Imposto sobre a Renda. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/decreto/d9580.htm>. Acesso em: 31 dez. 2026.",
  "BRASIL. **Lei nº 6.404, de 15 de dezembro de 1976**. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l6404consol.htm>. Acesso em: 31 dez. 2026.",
  "BRASIL. **Lei nº 8.981, de 20 de janeiro de 1995**. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l8981.htm>. Acesso em: 31 dez. 2026.",
  "CARPENTER, B.; BOYLE, D.; REN, Y. Valuation impacts of the repeal of LIFO. **Journal of Applied Business Research**, v. 28, n. 4, 2012. Disponível em: <https://core.ac.uk/download/268104957.pdf>. Acesso em: 31 dez. 2026.",
  "CBO. CONGRESSIONAL BUDGET OFFICE. **Eliminate the “last in, first out” approach to inventory identification and other methods of inventory valuation**. Washington, DC, 10 dez. 2026. Disponível em: <https://www.cbo.gov/budget-options/63001>. Acesso em: 31 dez. 2026.",
  "CPC. COMITÊ DE PRONUNCIAMENTOS CONTÁBEIS. **Pronunciamento técnico CPC 16 (R1)**: estoques. Brasília, DF: CPC, 2009. Texto anexo à Deliberação CVM nº 575. Disponível em: <https://conteudo.cvm.gov.br/export/sites/cvm/legislacao/deliberacoes/anexos/0500/deli575.pdf>. Acesso em: 31 dez. 2026."],
 pitch="", msg="", chamada="",
 faq=[("Posso usar UEPS só no relatório interno?", "Pode, porque nenhuma lei regula o relatório que o dono usa para administrar. Muita empresa faz algo parecido quando define preço pelo custo da última compra, para não vender barato o que terá de repor caro. O cuidado é não misturar as duas informações. O balanço, a base do imposto e o Livro de Inventário seguem PEPS ou média. Se o sistema aceitar um só método, mantenha nele o oficial e calcule o custo de reposição em coluna separada na tabela de preços."),
      ("Custo médio é calculado por mês ou por compra?", "A norma aceita as duas formas, conforme as circunstâncias da empresa (CPC, 2009, item 27). A média móvel recalcula a cada entrada e combina com sistema integrado às notas. A média do período soma o estoque inicial e todas as compras do mês e só fecha no fim dele. Os resultados diferem quando há compra grande depois das vendas. Escolha uma, aplique o ano inteiro e verifique se o sistema trata devolução pelo custo original, erro que distorce as duas."),
      ("Frete e imposto entram no custo do estoque?", "Entram o frete até o seu estabelecimento, o seguro, a descarga e os impostos que a empresa não recupera. Ficam de fora os tributos que geram crédito, como o ICMS e, a partir de março de 2027, a CBS para quem está no regime regular. Frete de entrega ao cliente é despesa de venda e não compõe o estoque. Uma compra de R$ 50 mil com R$ 2 mil de frete, em mil unidades, custa R$ 52 por unidade antes do ajuste dos impostos. Esquecer o frete reduz o custo e mostra margem que não existe."),
      ("O que fazer com produto vencido ou parado?", "Separe em três listas: o que se vende pelo preço normal, o que só sai com desconto e o que será descartado. Para o segundo grupo, compare o custo com o preço provável menos as despesas de venda e reduza o estoque à diferença. Para o descarte, documente antes de jogar fora, com fotos, relação de itens e laudo ou comprovante quando houver. A baixa sem prova pode ser recusada como despesa. No Lucro Real, confira com o contador o momento em que a perda reduz o imposto."),
      ("Mudar de custo médio para PEPS exige autorização?", "Não há pedido prévio à Receita previsto nos dispositivos que consultamos. O que a lei cobra é coerência: critério uniforme no tempo e nota explicando a mudança e seus efeitos quando forem relevantes (Brasil, 1976, art. 177, § 1º). Planeje a troca para o início do ano, calcule o estoque inicial pelos dois métodos e guarde a comparação. Uma troca no meio do exercício, seguida de volta ao método antigo no ano seguinte, parece manobra e será difícil de justificar em fiscalização ou na venda da empresa.")],
 fontes=[],
 leia=["lucro-presumido-ou-lucro-real-2027", "distribuir-lucro-sem-contabilidade-limite-lucro-presumido", "autopecas-estoque-monofasico-credito-2027"],
 casos=[
  ("Estou no Lucro Real e meus custos sobem", "O PEPS antecipa imposto quando a compra encarece. Simulamos os dois métodos com as suas notas do ano e mostramos a diferença no caixa de cada trimestre.", "Olá! Li o artigo sobre PEPS e custo médio. Estou no Lucro Real e quero simular os dois métodos com o meu estoque."),
  ("Fechei o inventário e não sei o critério", "O sistema pode estar usando o último preço de compra, que não é PEPS nem média. Conferimos uma amostra de itens antes de o balanço ser assinado.", "Olá! Li o artigo sobre PEPS e custo médio. Fechei o inventário de 31 de dezembro e quero conferir o critério de custo."),
  ("Tenho muito produto parado ou vencendo", "Estoque acima do valor de venda mostra lucro que não existe. Fazemos o teste por item e a documentação da perda, para o balanço e para o imposto.", "Olá! Li o artigo sobre PEPS e custo médio. Tenho estoque parado e quero saber como ajustar o valor no balanço."),
 ],
 venda=dict(
  h="R$ 74 mil ou R$ 68 mil de lucro: confira antes de fechar o balanço",
  abre="A mesma venda deu lucro bruto de R$ 74 mil por um método e de R$ 68 mil por outro. No Lucro Real, isso muda o imposto do trimestre. No Presumido, muda o que os sócios podem retirar. O contador registra o que o sistema informa. Nós conferimos se o sistema informa certo:",
  faz=["recalculamos uma amostra do estoque por PEPS e por custo médio, com as notas de compra;", "testamos itens parados contra o preço de venda e preparamos os documentos da perda;", "escrevemos a política de custo do estoque, com critério por grupo e o ajuste da CBS a partir de março."],
  manda="Envie primeiro o relatório de inventário de 31 de dezembro, com quantidade e valor unitário. Na primeira reunião, dizemos qual método o sistema usou e onde o valor parece errado.",
  prazo=None,
  msg="Olá! Li o artigo sobre PEPS e custo médio. Quero conferir o custo do meu estoque antes de fechar o balanço."))
TEMA = "preco-e-margem"
AREA = "contabilidade-consultiva-e-financas"
ANCORA = "PEPS, UEPS e custo médio: qual usar"
CONVITE = ("Qual método o seu sistema usa? Traga o inventário, e conferimos o efeito no lucro e no imposto.", None)
CAPA = ("credito", lambda c: f'{c._barras(180, 460, [130, 200, 270], {2})}{c.arrow(560, 330, 700, 330)}{c.doc(780, 150, 280, 360, 8)}')
