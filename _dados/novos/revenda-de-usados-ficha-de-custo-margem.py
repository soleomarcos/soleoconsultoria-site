# -*- coding: utf-8 -*-
ARTIGO = dict(slug="revenda-de-usados-ficha-de-custo-margem", data="2027-01-11", chip=("consult", "Escritórios contábeis"), crumb="Ficha do usado",
 title="Revenda de usados: a ficha de custo que prova a margem",
 h1="Revenda de carros usados: a ficha de custo por veículo que prova a margem na CBS e no imposto de renda",
 desc="Um carro comprado por R$ 40 mil e vendido por R$ 48 mil rende R$ 4.939 com ficha e R$ 739 sem ela. Veja o modelo, comentado campo a campo.",
 alt="Ficha de papel com uma seta para uma pilha de moedas",
 llms="ficha de custo por veículo para revenda de usados: nota de entrada com sete dados (Decreto 12.955, art. 258), Renavam nas duas notas, crédito presumido de 10,5% sobre a compra de pessoa física (LC 214, art. 171), base de IRPJ pela diferença (Lei 9.716, art. 5º), exemplo de R$ 40.000 para R$ 48.000 com CBS e IBS de R$ 77,59, e regra britânica do livro de estoque.",
 curta="uma ficha por carro, aberta na compra e fechada na venda, com o Renavam, os dois documentos fiscais, o comprovante de pagamento ao dono anterior e cada gasto de preparação. Ela prova quanto a loja pagou, e é esse valor que reduz a CBS, o IBS, o IRPJ e a CSLL. Sem a prova da compra, o imposto passa a ser cobrado sobre o preço cheio.",
 corpo="""
## Sessenta carros por ano, uma pasta de recibos
A loja vende cinco carros por mês e guarda os papéis em uma pasta por ano. Quando o contador precisa saber quanto custou o prata que saiu em março, liga para o vendedor. O valor da compra está no contrato, o da funilaria está no celular de alguém, e o pneu foi pago em dinheiro. A margem existe, e não há onde lê-la.

Que controle, carro por carro, sustenta o imposto sobre a margem se a Receita pedir a prova? A resposta serve ao escritório que atende revenda no lucro presumido ou no lucro real. Quem ainda compara regimes deve começar pelos [impostos na revenda de usados](/artigos/impostos-revenda-de-veiculos-usados/).

## Margem tem três definições, e a ficha atende às três
Para o lojista, **margem** é o que sobra depois da compra e da preparação. Para o IRPJ e a CSLL, é a diferença entre venda e compra, porque a lei trata a revenda do usado como se fosse consignação (Brasil, 1998, art. 5º). A preparação não entra nessa conta.

Para a CBS e o IBS, a palavra nem aparece na lei. O imposto incide sobre a venda inteira, e a loja desconta um **crédito presumido**, calculado sobre o que pagou à pessoa física (Brasil, 2025, art. 171). O efeito se parece com o de tributar a margem, com uma exigência a mais: o crédito só serve para a revenda daquele mesmo carro. Uma lista geral de compras não prova isso. A ficha por veículo prova.

## Os sete dados que o decreto pede
A loja emite uma nota na compra. Ela deve trazer quem vendeu, o valor pago, a descrição do carro, a natureza da operação, a declaração de que o vendedor não é contribuinte ou é MEI, a data e o valor do crédito (Brasil, 2026, art. 258, § 2º). O Renavam precisa constar dessa nota e da nota de venda, porque é ele que liga uma à outra (Brasil, 2026, art. 258, § 5º).

A nota é da própria loja, e por isso o decreto pede provas de fora: contrato, recibo de pagamento, registros contábeis e laudos, se houver (Brasil, 2026, art. 258, § 3º). A norma contábil diz o mesmo para qualquer lançamento, que deve se apoiar em documento capaz de mostrar o fato (CFC, 2014). A lógica é simples: quem ganha com um valor alto de compra é quem escreveu o valor.

## A ficha preenchida, com o motivo de cada campo
O carro do exemplo foi comprado de uma pessoa física em março de 2027, primeiro mês de cobrança da CBS, por R$ 40.000. A preparação custou R$ 2.700, mais R$ 283,50 de CBS e IBS destacados nas notas de pneus e funilaria. Foi vendido em abril por R$ 48.000. A soma de CBS e IBS usada é de 10,5%.

TAB|Modelo de ficha por veículo|elaboração própria, com base em Brasil (1998; 2025; 2026); dados de exemplo.
| Campo | Exemplo | Por que está na ficha |
| Número da ficha | 2027-014 | Sequência sem falhas mostra que nenhum carro ficou fora |
| Renavam, placa e chassi | Conferidos no documento | Liga a compra à venda |
| Vendedor | Pessoa física, com CPF | Define se há crédito presumido |
| Declaração do vendedor | Assinada em 12/03/2027 | Condição da nota de entrada |
| Nota de entrada | R$ 40.000,00 | Valor sobre o qual se calcula o crédito |
| Pagamento | Transferência à conta do vendedor | Prova de fora da loja |
| Preparação | R$ 2.700,00 mais R$ 283,50 | Custo, com crédito da nota de cada fornecedor |
| Nota de saída | R$ 48.000,00, em abril | Venda e data do imposto |
| CBS e IBS da venda | R$ 4.561,09 | 48.000 ÷ 1,105 × 10,5% |
| Créditos | R$ 4.483,50 | 4.200,00 da compra e 283,50 da preparação |
= A recolher neste carro | R$ 77,59 | Diferença entre as duas linhas acima |

O resultado do carro sai da mesma folha. De R$ 48.000, tire R$ 40.000 da compra, R$ 2.983,50 da preparação e R$ 77,59 de imposto. Restam R$ 4.938,91 para as despesas da loja, o IRPJ e a CSLL.

GRAF|Gráfico 1 – O que cada documento vale neste carro|Resultado do carro antes das despesas da loja, em R$|elaboração própria, com base em Brasil (2025; 2026); dados de exemplo
: Ficha completa = 4939 | R$ 4.939
: Sem as notas da preparação = 4655 | R$ 4.655
: Sem a prova da compra = 739 | R$ 739 | *

AD

As notas da preparação valem R$ 283,50. A prova da compra vale R$ 4.200, quase quinze vezes mais. Se o escritório só puder conferir uma coisa por carro, confira a nota de entrada com o comprovante de pagamento ao lado.

## Quando a ficha muda de formato
**Carro comprado de empresa.** Se a vendedora emitiu nota com CBS e IBS, o crédito é o da nota, e não o presumido. A ficha precisa de um campo para dizer qual dos dois se aplica.

**Carro comprado até 31 de dezembro de 2026.** O crédito da compra de pessoa física usa a alíquota da data da revenda. Nas compras feitas a partir de 2027, usa a da data da compra (Brasil, 2025, art. 171, § 1º). Marque as fichas do estoque da virada, porque a diferença aparece quando a alíquota mudar. Para as compras de janeiro e fevereiro de 2027, meses de teste, não localizamos orientação sobre o percentual: separe essas fichas até a Receita responder.

**Carro desmontado para peças.** O crédito presumido não existe nesse caso (Brasil, 2026, art. 258, § 8º). A ficha deve ser baixada por outro motivo.

**Carro recebido na troca.** São duas fichas. O valor de avaliação do usado vira a compra da segunda, e precisa ser o mesmo da nota de venda do outro carro.

**Carro que continua no nome do dono.** Sem compra, a receita da loja é a comissão, e o documento é o [contrato de consignação](/artigos/venda-de-carro-em-consignacao-contrato-nota-e-responsabilidade/).

O ponto em que a ficha deixa de compensar quase não existe. Com quinze minutos por carro, são quinze horas por ano para sessenta carros. No exemplo, uma única compra sem prova custa R$ 4.200.

## Como os ingleses resolveram a prova
O Reino Unido cobra o imposto sobre a margem há décadas e exige um livro de estoque: número em sequência, data, nota, preço e vendedor na compra; data, nota, preço, comprador, margem e imposto na venda. Os registros ficam guardados por seis anos (Reino Unido, [2026f]). Se faltarem, o manual do fisco manda cobrar sobre o preço cheio. Quando os registros existem com falhas, o fiscal pode dar até três meses para a loja refazê-los (Reino Unido, [2026h]).

Lá, a conta usa direto a diferença entre compra e venda, sem crédito. Aqui, o crédito passa pela apuração mensal e aparece no saldo do mês da venda. Não encontramos no decreto brasileiro um prazo parecido para refazer registros, o que aumenta o valor de abrir a ficha no dia da compra.

## Abra as fichas pelo pátio
Comece pelos carros que estão na loja hoje. Fotografe o documento, copie o Renavam, junte a nota de entrada e o comprovante de pagamento. Depois faça a sequência de 2027 e combine com o cliente que carro sem ficha não recebe anúncio. Todo mês, some as fichas vendidas e compare com a apuração. As contas de custo e de crédito seguem o [plano de contas](/artigos/plano-de-contas-credito-cbs-conta-por-conta/), e a dúvida sobre [quem vende e gera crédito](/artigos/carro-comprado-de-pessoa-fisica-credito-cbs-ibs/) tem página própria.
""",
 refs=["BRASIL. **Lei nº 9.716, de 26 de novembro de 1998**. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l9716.htm>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei Complementar nº 214, de 16 de janeiro de 2025**. Institui o IBS, a CBS e o Imposto Seletivo. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm>. Acesso em: 31 dez. 2026.", "BRASIL. **Decreto nº 12.955, de 29 de abril de 2026**. Regulamenta a CBS. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/D12955.htm>. Acesso em: 31 dez. 2026.", "CFC. CONSELHO FEDERAL DE CONTABILIDADE. **ITG 2000 (R1)**: escrituração contábil. 2014. Disponível em: <https://www.normaslegais.com.br/legislacao/itg-2000-r1-escrituracao-contabil.htm>. Acesso em: 31 dez. 2026.", "REINO UNIDO. HM Revenue and Customs. **VAT margin schemes**: keeping records. [2026f]. Disponível em: <https://gov.uk/vat-margin-schemes/keeping-records>. Acesso em: 31 dez. 2026.", "REINO UNIDO. HM Revenue and Customs. **VAT margin schemes manual**: non-compliance by businesses using the schemes (VATMARG10000). [2026h]. Disponível em: <https://www.gov.uk/hmrc-internal-manuals/vat-margin-schemes/vatmarg10000>. Acesso em: 31 dez. 2026."],
 casos=[
  ("A loja do meu cliente não tem controle por carro", "Montamos a ficha, aplicamos aos carros do pátio e apontamos quais já têm prova e quais precisam de documento do vendedor.", "Olá! Atendo uma revenda de usados e quero implantar a ficha de custo por veículo."),
  ("Há compras antigas sem nota de entrada", "Levantamos contrato, transferência e histórico do carro e dizemos o que ainda pode ser comprovado e o efeito em cada imposto.", "Olá! Uma revenda cliente tem compras sem nota de entrada e quero avaliar o que fazer."),
  ("Ela mistura compra, troca e consignação", "Separamos os três tipos de operação, com contrato e nota para cada um, e registramos o tratamento tributário em parecer.", "Olá! Uma revenda cliente trabalha com troca e consignação e quero separar as operações."),
 ],
 venda=dict(h="A prova da compra vale R$ 4.200 em um único carro",
  abre="Esse valor depende de papéis que a loja produz no balcão, antes de o escritório ver qualquer coisa. Revemos documentos, conta e contratos da revenda e deixamos o modelo pronto para a rotina. O escritório recebe:",
  faz=["ficha adaptada à loja, com nota de entrada e declaração do vendedor;", "conferência de uma amostra de carros vendidos, com o imposto refeito;", "parecer sobre compra, troca e consignação, e contratos para cada uma."],
  manda="Você envia dez vendas recentes, com a nota de entrada e o comprovante de pagamento.",
  prazo=None, msg="Olá! Li o artigo sobre a ficha de custo da revenda de usados e quero rever uma loja que atendo."),
 pitch="Revemos documentos, conta e contratos da revenda e entregamos a ficha pronta para usar.",
 msg="Olá! Li o artigo sobre a ficha de custo da revenda de usados e quero rever uma loja que atendo.",
 chamada="Diga quantos carros a loja vende por mês e de quem ela costuma comprar.",
 faq=[
  ("A tabela de preços de mercado serve de prova da compra?", "Não substitui. Ela mostra quanto carros parecidos valem, e o crédito se calcula sobre o que foi pago por aquele carro (Brasil, 2026, art. 258). Mesmo assim, guarde na ficha o valor de referência da data. Se a loja pagou bem acima ou bem abaixo, uma linha com o motivo evita discussão: motor trocado, baixa quilometragem, pressa do dono. O valor de referência apoia o preço pago. O contrato e a transferência é que o demonstram."),
  ("O vendedor quer receber em nome da esposa. Pode?", "Pode ocorrer, e a ficha precisa explicar. A prova mais simples é o pagamento na conta de quem está no documento do carro. Se o dinheiro for para outra pessoa, junte autorização assinada pelo dono, com o CPF e a conta indicada, e mantenha a nota de entrada no nome do proprietário. Sem isso, a transferência prova que a loja pagou alguém, mas não que pagou a compra daquele carro. O mesmo cuidado vale para quitar financiamento direto com o banco."),
  ("A loja do Simples precisa da ficha?", "Para calcular o DAS, a base é o preço inteiro, e o custo não a reduz. O crédito presumido é de quem apura CBS e IBS no regime regular (Brasil, 2025, art. 171). A ficha continua útil por dois motivos: mostra o resultado de cada carro e permite comparar os regimes com números reais. Loja que pensa em sair do Simples deve começar a ficha alguns meses antes, porque o estoque da mudança vai precisar da prova da compra."),
  ("Moto, barco e máquina usada seguem o mesmo modelo?", "Para qualquer bem móvel usado, o crédito existe se ele foi vendido a consumo final e voltou ao comércio. O que muda é a identificação. Sem Renavam, usa-se número de fabricação ou registro que permita reconhecer o bem nas duas notas. Se não houver nenhum controle individual, o decreto presume que metade da receita de revenda corresponde à compra, salvo prova em contrário (Brasil, 2026, art. 258, § 6º). Em lojas de margem pequena, a ficha rende mais do que essa presunção."),
 ],
 fontes=[], leia=["impostos-revenda-de-veiculos-usados", "carro-comprado-de-pessoa-fisica-credito-cbs-ibs", "venda-de-carro-em-consignacao-contrato-nota-e-responsabilidade"])
TEMA = "contabilidade-e-resultados"
OUTROS_TEMAS = ["credito-e-nota-fiscal"]
SUBTEMA = "custos-e-estoque"
AREA = "consultoria-tributaria"
ANCORA = "Revenda de usados: a ficha de custo que prova a margem"
CONVITE = ("Atende revenda de usados? Envie a venda de um carro, e montamos a primeira ficha com você.", None)
CAPA = ("consult", lambda c: f'{c.doc(180, 140, 290, 390, 9)}{c.arrow(530, 330, 670, 330)}{c._pilha(820, 510, 4, c.GOLD)}{c._pilha(1025, 510, 7, c.GOLD)}')
