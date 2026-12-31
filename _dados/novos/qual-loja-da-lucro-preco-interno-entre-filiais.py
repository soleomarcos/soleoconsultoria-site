# -*- coding: utf-8 -*-
# contas: Centro 2.500 x (80 - 8 - p) - 75.000; Shopping 1.500 x (95 - 9,50 - p) - 72.000; Fábrica 4.000 x (p - 30) - 40.000; p = 30, 40, 46; soma sempre 1.250
ARTIGO = dict(slug="qual-loja-da-lucro-preco-interno-entre-filiais", data="2027-01-04", chip=("preco", "Finanças"), crumb="Preço interno entre filiais",
 title="Qual loja dá lucro? O preço interno entre filiais",
 h1="Qual loja dá lucro? Como o preço interno entre fábrica e filiais muda a resposta",
 desc="A mesma loja pode ganhar R$ 11 mil ou perder R$ 13 mil conforme o preço interno da mercadoria. Veja qual preço usar para cobrar gerente e decidir fechar.",
 alt="Loja, setas e moedas entre dois estabelecimentos",
 llms="preço interno (preço de transferência gerencial) entre fábrica e lojas da mesma empresa: como medir o lucro de cada filial, preço pelo custo variável, custo cheio ou mercado, quando fechar uma loja, efeito de CBS e IBS e diferença entre filial e empresa separada.",
 curta="depende do preço pelo qual a mercadoria passa da fábrica ou do depósito para a loja. Se a peça não tem comprador fora da empresa, avalie a loja pelo custo variável. Se tem, use o preço de mercado. O lucro da empresa inteira é igual nos dois casos; o que muda é a loja que parece culpada.",
 corpo="""
## O relatório que quase fechou a loja do shopping
Uma confecção tem fábrica própria e duas lojas. No relatório do mês, a Loja Centro ganhou R$ 5 mil, a fábrica empatou e a Loja Shopping perdeu R$ 3.750. A decisão parece pronta: devolver o ponto do shopping. Feita a conta inteira, a devolução transformaria o pequeno lucro da empresa, de R$ 1.250, em prejuízo de R$ 10 mil por mês.

O relatório somou certo. O problema está em um número escolhido dentro de casa, o valor cobrado das lojas por peça recebida. Com R$ 40 por peça, o shopping perde. Com R$ 30, ganha R$ 11.250. Nenhum cliente comprou a mais ou a menos entre uma versão e outra.

A pergunta interessa a quem tem fábrica e lojas, centro de distribuição e filiais, matriz que compra para todas ou cozinha central que abastece restaurantes. Também interessa ao gerente cujo prêmio depende desse resultado.

## O que cada palavra mede
Preço interno, ou preço de transferência gerencial, é o valor atribuído à mercadoria quando ela passa de uma unidade para outra da mesma empresa. Ninguém paga esse valor a ninguém. Ele existe para repartir o lucro no relatório.

Custo variável é o que cresce a cada peça: tecido, linha, comissão. Custo fixo é o que chega igual no fim do mês, como aluguel e salário administrativo. Custo cheio é a soma dos dois, dividida pelas peças produzidas.

Contribuição é o que sobra da venda depois dos custos variáveis. Ela paga primeiro os custos fixos e, depois deles, forma o lucro. Uma loja com contribuição maior do que os próprios custos fixos ajuda a empresa, mesmo que o relatório a mostre no vermelho.

## O imposto e a contabilidade não aceitam qualquer valor
A transferência entre estabelecimentos do mesmo contribuinte não paga CBS nem IBS, os dois tributos sobre o consumo criados pela reforma, embora a nota fiscal continue obrigatória (Brasil, 2025, arts. 6º, II, e 60, § 2º). O ICMS da passagem entre estados tem regra própria, explicada em [transferência entre filiais](/artigos/transferencia-entre-filiais-icms-cbs-ibs/).

No balanço, o estoque permanece pelo custo de aquisição e de transformação, sem o lucro interno (CPC, 2009, item 10). A consequência é prática: o preço interno acima do custo mora em um relatório separado, usado para administrar. Levar esse acréscimo para o estoque contábil criaria um lucro que nenhum cliente pagou.

Com CNPJs de empresas diferentes, a história muda. Aí existe venda de verdade, com tributo. Se o mesmo sócio tem 20% ou mais de cada uma, a lei as trata como partes relacionadas e manda tributar pelo valor de mercado o que for vendido abaixo dele (Brasil, 2025, arts. 5º, IV, e § 3º, V, e 12, § 4º, IV).

## A mesma peça, três donos do lucro
A fábrica do exemplo faz 4 mil peças por mês. Cada uma leva R$ 30 de custo variável, e a fábrica custa R$ 40 mil fixos, o que dá R$ 40 de custo cheio. Um lojista de fora pagaria R$ 46. A Loja Centro vende 2.500 peças a R$ 80, e a Shopping, 1.500 a R$ 95. Comissão e cartão levam 10% da venda. Os custos fixos são de R$ 75 mil e R$ 72 mil.

TAB|Resultado mensal de cada unidade conforme o preço interno (em R$)|elaboração própria, com os dados do exemplo.
| Unidade | Custo variável (30) | Custo cheio (40) | Mercado (46) |
| Loja Centro | 30.000 | 5.000 | −10.000 |
| Loja Shopping | 11.250 | −3.750 | −12.750 |
| Fábrica | −40.000 | 0 | 24.000 |
| Empresa inteira | 1.250 | 1.250 | 1.250 |

A última linha não se move. As de cima contam três histórias, e em cada uma há um culpado diferente. Pelo custo cheio, a loja do centro fica no zero quando a peça chega a R$ 42; a do shopping, a R$ 37,50.

{grafico}

AD

## Um preço para cada decisão
Volte à devolução do ponto. Sem a Loja Shopping, a empresa perde R$ 83.250 de contribuição e economiza R$ 72 mil de custo fixo. Fica R$ 11.250 pior. É exatamente o resultado que a loja mostra na primeira coluna, a do custo variável. Quando a peça que sobra não tem outro comprador, essa é a coluna que responde se a loja deve continuar.

Agora mude uma premissa. O lojista de fora aceita levar as 1.500 peças a R$ 46. A fábrica ganha R$ 24 mil de contribuição com ele, e fechar a loja leva o lucro da empresa de R$ 1.250 para R$ 14 mil. A melhora é de R$ 12.750, o prejuízo que o shopping exibe na coluna do mercado. Havendo comprador, o preço de mercado acerta a decisão.

O custo cheio, o mais usado por parecer justo, erra nos dois casos do exemplo. Aponta perda de R$ 3.750, quando o efeito real de fechar é de −R$ 11.250 ou de +R$ 12.750. Ele ajuda a conferir se o preço de venda cobre a fábrica no longo prazo, e só.

## O que os pesquisadores acharam, e onde a conta para
Baldenius, Melumad e Reichelstein (2003), das universidades Columbia e Stanford, modelaram empresas que transferem produtos entre divisões. Com preço de mercado cheio, a divisão que recebe compra menos do que interessa à empresa, e um desconto interno melhora o resultado do grupo. Eles citam um levantamento da Price Waterhouse, de 1984, nos Estados Unidos: 17% das empresas usavam o preço de mercado corrente, e 27%, o preço de mercado ajustado. O trabalho é teórico, e a pesquisa citada é antiga e americana. Não encontramos levantamento brasileiro equivalente. A direção serve: o valor interno pode ficar entre o custo variável e o mercado, e deve ser escrito antes de virar meta.

O exemplo supõe que os custos fixos da loja somem com o fechamento. Multa de contrato de aluguel, rescisões e obra de devolução adiam essa economia. Supõe também que o cliente do shopping não procure a loja do centro. Se parte dele migrar, fechar fica menos ruim.

## Duas colunas no mesmo relatório
Mantenha o relatório de cada loja com duas linhas finais: a contribuição menos os custos fixos próprios, para decidir abrir e fechar, e o resultado pelo preço interno combinado, para cobrar o gerente. Rateio do escritório central vem depois das duas, porque a loja não o controla.

"O contador já me manda o resultado por filial." Peça a ele uma informação a mais: por qual valor a mercadoria entrou em cada uma. Se a resposta for custo cheio, refaça a coluna antes de assinar qualquer distrato. O preço ao cliente é outra conta, tratada em [como precificar com CBS e IBS](/artigos/como-precificar-com-cbs-e-ibs/), e a escolha entre margem e quantidade está em [preço ou volume](/artigos/preco-ou-volume-1-por-cento-lucro-operacional/).
""",
 graficos=[{
  "titulo": "O preço interno decide quem aparece no vermelho", "sub": "Resultado mensal, em R$",
  "x": "Preço interno da peça (R$)", "eixo_x": [30, 34, 38, 42, 46], "eixo_y": [-20000, -10000, 0, 10000, 20000, 30000], "esq": 62,
  "rot": ("peça a R$ {}", "R$ {}"), "fonte": "elaboração própria, com os dados da Tabela 1.",
  "linhas": [
   ("Loja Centro", "r", [(30, 30000), (46, -10000)], [(30, 30000, (12, 2, "start")), (42, 0, (8, -8, "start"))]),
   ("Loja Shopping", "l", [(30, 11250), (46, -12750)], [(30, 11250, (0, 26, "start")), (46, -12750, (-8, 18, "end"))]),
  ]}],
 refs=["BALDENIUS, T.; MELUMAD, N.; REICHELSTEIN, S. **Integrating managerial and tax objectives in transfer pricing**. Nova York: Columbia Business School, 2003. Disponível em: <https://business.columbia.edu/sites/default/files-efs/pubfiles/1035/Baldenius_Melumad.pdf>. Acesso em: 31 dez. 2026.",
  "BRASIL. **Lei Complementar nº 214, de 16 de janeiro de 2025**. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm>. Acesso em: 31 dez. 2026.",
  "CPC. COMITÊ DE PRONUNCIAMENTOS CONTÁBEIS. **Pronunciamento técnico CPC 16 (R1)**: estoques. Brasília, DF: CPC, 2009. Texto anexo à Deliberação CVM nº 575. Disponível em: <https://conteudo.cvm.gov.br/export/sites/cvm/legislacao/deliberacoes/anexos/0500/deli575.pdf>. Acesso em: 31 dez. 2026."],
 pitch="", msg="", chamada="",
 faq=[("Posso transferir mercadoria para a filial pelo preço de venda?", "No relatório gerencial, pode, desde que o valor esteja escrito e seja igual para todas as unidades. Na nota e na contabilidade, há limites. O estoque contábil continua pelo custo, e o ICMS entre estados segue a regra do imposto. Se a nota sair pelo preço de venda, confira com o contador o efeito no crédito do ICMS e no estoque da filial antes de repetir a prática. O mais simples é manter o documento fiscal dentro da regra e guardar o preço interno em uma planilha ou no sistema de gestão, em campo separado."),
      ("Como dividir as despesas do escritório entre as lojas?", "Só divida o que ajuda a decidir. Frete próprio, energia e sistema cobrados por loja podem ser atribuídos pelo uso. Diretoria, contabilidade e marketing da marca não mudam se uma loja fechar, e o rateio por faturamento apenas pune quem vende mais. Mostre primeiro o resultado sem rateio. Abaixo dele, em linha separada, apresente a parte de cada loja nas despesas centrais, para que todos saibam quanto a rede precisa gerar. Avalie o gerente pela primeira linha, a que ele consegue mudar com escala, desconto, perda e estoque."),
      ("Quando uma loja com prejuízo deve ser fechada?", "Quando a contribuição dela é menor do que os custos fixos que realmente desaparecem com o fechamento, e a comparação se mantém por vários meses. No exemplo, a contribuição do shopping era de R$ 83.250, e os custos fixos, de R$ 72 mil. A loja ajudava. Se a venda caísse a menos de 1.298 peças, com a peça a R$ 30, deixaria de ajudar. Some à conta a multa do aluguel, as rescisões, a liquidação do estoque e a parte dos clientes que pode migrar para outra unidade."),
      ("Lojas em CNPJs diferentes podem usar esse preço interno?", "O relatório pode, mas a operação entre elas é venda. A nota sai com o tributo, e o valor precisa ser defensável. Para CBS e IBS, empresas em que o mesmo sócio tem 20% ou mais do capital de cada uma são partes relacionadas, e o fornecimento abaixo do mercado é tributado pelo valor de mercado (Brasil, 2025, arts. 5º e 12). Guarde uma tabela de preços praticada com terceiros ou cotações de fornecedores parecidos. Contrato escrito entre as empresas, com critério e revisão anual, evita que o preço mude conforme o caixa do mês."),
      ("Restaurante com cozinha central entra nessa regra?", "Entra, com a mesma lógica. A cozinha equivale à fábrica, e a porção pronta equivale à peça. Calcule o custo variável por porção, com ingrediente, embalagem e perda, e some à parte o aluguel e a equipe da cozinha. Se a cozinha tem capacidade ociosa e não vende para fora, avalie a loja pelo custo variável. Se recebe pedidos de terceiros que precisa recusar, o preço que eles pagariam passa a ser a referência. Cuidado com a perda no transporte: ela deve ficar com a unidade que consegue reduzi-la.")],
 fontes=[],
 leia=["preco-ou-volume-1-por-cento-lucro-operacional", "transferencia-entre-filiais-icms-cbs-ibs", "como-definir-meta-de-vendas-pelo-lucro"],
 casos=[
  ("Uma loja só dá prejuízo e penso em fechar", "Antes do distrato, refazemos o resultado pela contribuição da loja, com multa do aluguel e rescisões. A loja no vermelho pode estar pagando parte da fábrica.", "Olá! Li o artigo sobre preço interno entre filiais. Tenho uma loja no prejuízo e quero saber se fechar melhora o resultado da empresa."),
  ("O gerente reclama do valor da mercadoria", "Com comissão ou prêmio ligado ao lucro da loja, cada real no preço interno muda o salário de alguém. Escrevemos o critério e a data de revisão antes da próxima meta.", "Olá! Li o artigo sobre preço interno entre filiais. O prêmio do gerente depende do lucro da loja e preciso definir um critério para o custo da mercadoria."),
  ("Minhas lojas estão em empresas separadas", "Entre CNPJs de empresas diferentes há venda, tributo e regra de valor de mercado para sócios em comum. Conferimos a tabela de preços e o contrato entre elas.", "Olá! Li o artigo sobre preço interno entre filiais. Minhas lojas são empresas separadas com os mesmos sócios e quero conferir o preço entre elas."),
 ],
 venda=dict(
  h="R$ 11.250 por mês: o custo de fechar a loja errada",
  abre="No exemplo, o relatório mostrava prejuízo de R$ 3.750 e o fechamento pioraria a empresa em R$ 11.250 por mês. Quem assina o distrato olhando só a última linha descobre isso quando a fábrica fica sem volume. O contador fecha os números oficiais. Nós montamos, com ele, o relatório que serve para decidir:",
  faz=["separamos custo variável, custo fixo próprio e rateio de cada unidade, com os dados dos últimos meses;", "calculamos o efeito de manter, reduzir ou fechar cada loja, com multa de aluguel e rescisões;", "redigimos a regra do preço interno, com critério, responsável e data de revisão, para usar nas metas."],
  manda="Envie primeiro o resultado por loja do último mês e a quantidade transferida para cada uma. Na primeira reunião, dizemos por qual valor a mercadoria está entrando e o que muda ao trocá-lo.",
  prazo=None,
  msg="Olá! Li o artigo sobre preço interno entre filiais. Quero saber qual das minhas lojas dá lucro de verdade."))
TEMA = "preco-e-margem"
AREA = "contabilidade-consultiva-e-financas"
ANCORA = "Qual loja dá lucro: o preço interno entre filiais"
CONVITE = ("Pensa em fechar uma loja? Traga o resultado por filial, e calculamos o que acontece com a empresa inteira.", None)
CAPA = ("preco", lambda c: f'{c.store(200, 200, 1.4)}{c.arrow(530, 330, 690, 330)}{c._pilha(800, 450, 4, c.GOLD)}{c._pilha(1000, 450, 7, c.CREAM)}')
