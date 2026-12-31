# -*- coding: utf-8 -*-
ARTIGO = dict(slug="chargeback-contabilidade-estorno-imposto", data="2027-01-18", chip=("consult", "Escritórios contábeis"), crumb="Chargeback na contabilidade",
 title="Chargeback: como lançar o estorno e corrigir o imposto",
 h1="A venda foi contestada no cartão: cancelamento, devolução ou perda, e o que fazer com a nota",
 desc="Três contestações iguais no extrato, três lançamentos diferentes. Veja a conta de uma venda de R$ 1.200, a nota que volta e o boletim que permite deduzir.",
 alt="Cartão representado por um documento, seta de retorno e moeda",
 llms="contabilização de chargeback: separar produto não entregue (cancelamento), produto devolvido (nota de devolução) e fraude com mercadoria perdida (perda, dedutível no lucro real com queixa policial, RIR, art. 376); NF-e cancelada só em 24 horas e sem circulação; STF, Tema 87; STJ, AREsp 2.455.757 (2026) e REsp 2.180.780 (2025).",
 curta="depende do que houve com a mercadoria. Se não saiu, é cancelamento. Se voltou, é devolução, com nota própria. Se saiu e não voltou, a venda permanece, e o prejuízo é perda operacional, dedutível no lucro real quando há queixa na polícia. O extrato da maquininha mostra a mesma palavra nos três casos, por isso a causa precisa ser anotada.",
 corpo="""
## Uma palavra no extrato, três fatos
**Chargeback** é a contestação da compra pelo titular do cartão, que faz a administradora retirar da loja o valor já pago ou agendado. No arquivo da maquininha, tudo aparece como "estorno". O contador que lança tudo como "cancelamento de venda" reduz imposto que era devido. O que lança tudo como despesa paga imposto sobre venda que não existiu.

Os casos vão crescer. A previsão encomendada pela Mastercard é de 324 milhões de contestações no mundo em 2028, 24% mais que em 2025, e os lojistas ouvidos, inclusive no Brasil, classificam 45% delas como fraude (Mastercard, 2025). A outra parte é produto que não chegou, defeito, cobrança repetida ou compra que o titular não reconheceu no extrato.

## Comece pela mercadoria

TAB|O fato define o lançamento|elaboração própria, com base em Brasil (2018, 2025, 2026) e SINDCONT-SP (2023).
| O que aconteceu | Natureza | Nota fiscal | Imposto da venda |
| Produto não saiu | Cancelamento da venda | Cancelar em até 24 horas; depois, regra do Estado | Sai da base |
| Produto voltou | Devolução | Nota de devolução, com referência à original | Ajustado pela devolução |
| Produto saiu e não voltou, por fraude | Perda | A nota da venda permanece | Continua devido, em regra |
| Serviço prestado e contestado | Crédito a cobrar do cliente | Permanece | Continua devido |

O cancelamento da nota de mercadoria só é livre nas primeiras 24 horas e se nada circulou. São Paulo aceita pedido até 480 horas depois, com multa (SINDCONT-SP, 2023). Como a contestação chega semanas mais tarde, a nota quase nunca pode ser cancelada. O regulamento da CBS segue a mesma divisão: cancelamento é antes do fornecimento, e devolução é depois (Brasil, 2026, art. 57).

## A conta de uma venda de R$ 1.200
Uma loja no lucro real vendeu um aparelho por R$ 1.200, com custo de R$ 700. A administradora cobra R$ 40 pela contestação. Para simplificar, vale o PIS e a Cofins de 9,25% ainda em vigor em janeiro, sem ICMS.

GRAF|Gráfico 1 – Quanto a loja perde em cada caso|Efeito antes do IRPJ e da CSLL, em R$ por venda contestada|elaboração própria. Fraude: custo líquido do crédito (R$ 635,25), mais PIS e Cofins da venda (R$ 111,00) e tarifa (R$ 40,00).
: Produto não saiu = 40 | R$ 40,00
: Produto voltou em bom estado = 40 | R$ 40,00
: Fraude, produto perdido = 786.25 | R$ 786,25 | *

Na fraude, a loja perde mais do que o custo do aparelho, porque o imposto da venda fica. O Supremo decidiu em 2011 que a venda não paga continua na base do PIS e da Cofins, ao contrário da venda cancelada (Brasil, 2011). A discussão sobre fraude ainda aparece nos tribunais, mas esse é o ponto de partida seguro.

Os lançamentos do terceiro caso são dois. Baixe o valor a receber da administradora, R$ 1.200, contra "perdas com fraude em cartão". Lance os R$ 40 em despesa com meios de pagamento. O custo da mercadoria já foi para o resultado no dia da venda e não se repete.

AD

## Um mês de fechamento, com números
Suponha que essa loja tenha 12 contestações em janeiro, todas de R$ 1.200. Três produtos não saíram, quatro voltaram e cinco se perderam em fraude. O extrato mostra um só total: R$ 14.400 de estornos.

Se o escritório lançar tudo como cancelamento, tira da base R$ 14.400. O correto seria tirar R$ 8.400, que são as sete vendas desfeitas. A diferença de R$ 6.000 deixa de recolher R$ 555 de PIS e Cofins em um único mês, com a nota fiscal provando que a venda existiu. No sentido inverso, quem lança tudo como despesa paga R$ 777 a mais. São erros pequenos por mês e iguais todos os meses, o tipo de diferença que o cruzamento de dados encontra com facilidade.

A mesma triagem mostra ao dono o tamanho do problema de verdade: cinco fraudes custaram R$ 3.931,25, e é esse valor que justifica investir em conferência de pedidos.

## O papel que falta para deduzir
No lucro real, prejuízo por furto, desfalque ou apropriação indébita praticado por terceiro só é dedutível quando há queixa à polícia (Brasil, 2018, art. 376). Entendemos que a compra com cartão alheio deve receber o mesmo cuidado. Sem o boletim de ocorrência, a perda de R$ 1.200 fica exposta à glosa, e o custo sobe em R$ 408 de IRPJ e CSLL.

Fazer um boletim por venda parece trabalho demais para uma loja virtual. Muitos Estados aceitam registro eletrônico, e um único boletim pode reunir várias ocorrências do mês, com lista anexa: data, pedido, valor, endereço de entrega e número da contestação. Crie o hábito no fechamento.

Quando o cliente recebeu e contestou de má-fé, trata-se de crédito a cobrar, e não de furto. A perda segue então a regra dos [créditos não recebidos](/artigos/cliente-nao-pagou-imposto-da-venda-recuperar/), que depende de valor e de tempo.

## A loja precisa aceitar todo estorno?
Muitos contratos de maquininha dizem que sim. Os tribunais vêm dizendo que depende. Em abril de 2026, a Quarta Turma do STJ não aceitou, de forma automática, a cláusula que joga no lojista a responsabilidade exclusiva. Ele responde quando descumpriu deveres do contrato e sua conduta contribuiu de modo decisivo para a fraude (Damásio, 2026). Um ano antes, a Terceira Turma havia mantido a cobrança de R$ 14.287,68 contra uma madeireira que vendeu por link sem conferir quem comprava (Migalhas, 2025).

Para o contador, isso tem um efeito prático. Enquanto a loja discute, com argumentos, o valor retido é um **crédito em disputa** contra a administradora. Fica no ativo só se a recuperação for praticamente certa; do contrário, vai para perda e aparece em nota. Uma planilha com data da contestação, motivo, defesa enviada e resultado mostra se vale brigar.

## O que pedir ao cliente todo mês
Peça o arquivo da administradora com o código do motivo de cada estorno. Peça a situação da mercadoria. Peça o boletim das fraudes. Com três colunas, o fechamento leva minutos, e a nota de [devolução](/artigos/nota-fiscal-de-devolucao-cbs-ibs-icms/) sai no mesmo mês em que o produto voltou.

Separe também a taxa. Se as contestações passam de 1% das vendas, a loja tem problema de anúncio, entrega ou conferência, e a administradora pode reter valores. O contrato da maquininha merece leitura antes que isso ocorra, junto com as [tarifas](/artigos/tarifas-bancarias-da-empresa-o-que-pode-ser-cobrado/) que ele traz. A Soléo Consultoria Empresarial contesta a retenção, negocia o contrato e organiza a prova da perda. É um dos mais de 200 serviços [para contadores](/para-contadores/).
""",
 refs=["BRASIL. **Lei Complementar nº 123, de 14 de dezembro de 2006**. Estatuto da Microempresa e da Empresa de Pequeno Porte. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm>. Acesso em: 31 dez. 2026.", "BRASIL. Supremo Tribunal Federal. **Tema 87**: vendas inadimplidas na base do PIS e da Cofins (RE 586.482). Relator: Min. Dias Toffoli, 23 nov. 2011. Disponível em: <https://www.tesesesumulas.com.br/tese/stf/87>. Acesso em: 31 dez. 2026.", "BRASIL. **Decreto nº 9.580, de 22 de novembro de 2018**. Regulamento do Imposto sobre a Renda. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/decreto/d9580.htm>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei Complementar nº 214, de 16 de janeiro de 2025**. Institui o IBS, a CBS e o Imposto Seletivo. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm>. Acesso em: 31 dez. 2026.", "BRASIL. **Decreto nº 12.955, de 2026**. Regulamenta a CBS. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/D12955.htm>. Acesso em: 31 dez. 2026.", "DAMÁSIO. **Chargeback e responsabilidade do lojista** (STJ, 4ª Turma, AREsp nº 2.455.757/SP, julgado em 14 abr. 2026). Informativo 885. Disponível em: <https://juris.damasio.com.br/jurisprudencia/julgado/885/chargeback-e-responsabilidade-do-lojista-impossibilidade-de-imputacao-exclusiva-em-toda-e-qualquer-circunstancia>. Acesso em: 31 dez. 2026.", "MASTERCARD. **2025 global chargebacks outlook**. 2025. Disponível em: <https://www.mastercard.com/za/en/news-and-trends/Insights/2025/2025-global-chargebacks-outlook.html>. Acesso em: 31 dez. 2026.", "MIGALHAS. **STJ valida transferência de risco de fraude a lojista em venda online** (REsp nº 2.180.780). 11 fev. 2025. Disponível em: <https://www.migalhas.com.br/quentes/424470/stj-valida-transferencia-de-risco-de-fraude-a-lojista-em-venda-online>. Acesso em: 31 dez. 2026.", "SINDCONT-SP. SINDICATO DOS CONTABILISTAS DE SÃO PAULO. **Cancelamento de NF-e**: Ajuste SINIEF 7/2005 e regras paulistas. 14 fev. 2023. Disponível em: <https://www.sindcontsp.org.br/wp-content/uploads/2023/02/GTO_14fev2023_NF-e_Canclto.pdf>. Acesso em: 31 dez. 2026."],
 casos=[
  ("A administradora reteve o saldo da loja inteiro", "Analisamos o contrato e os motivos informados, pedimos a liberação do que não está em disputa e, se preciso, levamos o caso ao Judiciário.", "Olá! A maquininha reteve valores de um cliente por contestação de compras."),
  ("As fraudes do ano foram lançadas como cancelamento", "Reclassificamos por fato, com a planilha de pedidos, e indicamos o que precisa de retificação antes que a diferença apareça no cruzamento de dados.", "Olá! Quero revisar como o escritório lançou chargebacks de um cliente neste ano."),
  ("O comprador recebeu e contestou assim mesmo", "Reunimos prova de entrega, conversa e assinatura, respondemos à contestação no prazo do contrato e cobramos o comprador quando o valor compensa.", "Olá! Um cliente entregou o produto e o comprador contestou a compra no cartão."),
 ],
 venda=dict(h="Na fraude, uma venda de R$ 1.200 custa R$ 786 à loja",
  abre="E custa mais R$ 408 de imposto se ninguém fez o boletim que sustenta a dedução. Some as contestações de um ano e o valor justifica uma rotina e, às vezes, uma ação contra a administradora. Trabalhamos com o escritório nas duas frentes:",
  faz=["triagem das contestações do ano por fato e por prova;", "defesa contra retenções e cláusulas de responsabilidade exclusiva;", "modelo de boletim mensal e de planilha para o fechamento."],
  manda="Você envia o arquivo de estornos da administradora, o contrato da maquininha e a lista de pedidos.",
  prazo=None, msg="Olá! Li o artigo sobre chargeback e quero revisar o caso de um cliente do escritório."),
 pitch="Separamos cancelamento, devolução e perda, e discutimos a retenção com a administradora.",
 msg="Olá! Li o artigo sobre chargeback e quero revisar o caso de um cliente do escritório.",
 chamada="Informe o volume mensal de estornos, o meio de pagamento e se há valores retidos.",
 faq=[
  ("Empresa do Simples pode excluir o chargeback da receita?", "Pode excluir a venda cancelada, porque a lei do Simples deixa fora da receita bruta as vendas canceladas (Brasil, 2006, art. 3º, § 1º). A venda contestada em que a mercadoria não saiu, ou voltou com nota de devolução, cabe nessa regra. A venda fraudada, com produto entregue e perdido, é mais difícil: ela aconteceu, e o que faltou foi o pagamento. Sem decisão que ampare a exclusão, mantenha na base. No Simples não há dedução de perda, e por isso o prejuízo é inteiro da empresa."),
  ("Em que data lanço o estorno: na contestação ou na decisão final?", "Na contestação, reclassifique o valor de contas a receber para uma conta de valores em disputa, para que o caixa previsto não conte com ele. A baixa definitiva ocorre quando a loja perde a defesa ou decide não se defender. Se a contestação chegar em dezembro e a resposta em fevereiro, avalie no encerramento a probabilidade de recuperar. Sendo mais provável perder do que ganhar, reconheça a perda já no balanço do ano, ainda que a dedução fiscal espere o documento."),
  ("A nota emitida no nome do titular do cartão fraudado causa problema?", "Pode causar. A pessoa pode encontrar no próprio CPF uma compra que não fez, reclamar e pedir reparação. Quando a loja confirmar a fraude, responda por escrito que reconhece o uso indevido dos dados, guarde o boletim e consulte a Secretaria da Fazenda sobre a correção do documento. O dado pessoal da vítima foi tratado pela empresa, e a forma como ela reage conta a seu favor. Não emita devolução fictícia para apagar a venda, porque a mercadoria não voltou."),
  ("O que muda com a CBS a partir de março de 2027?", "A lógica de cancelamento e devolução permanece, com regras próprias de ajuste do débito e do crédito. O regulamento trata como cancelamento o que ocorre antes do fornecimento e como devolução o que ocorre depois, com documento fiscal que a registre (Brasil, 2026, art. 57). Para a venda fraudada sem retorno do produto, o texto não traz exclusão automática. Continue separando os três fatos. Quem já tem a coluna \"situação da mercadoria\" preenchida em janeiro faz a passagem sem refazer o controle."),
 ],
 fontes=[], leia=["nota-fiscal-de-devolucao-cbs-ibs-icms", "cliente-nao-pagou-imposto-da-venda-recuperar", "vale-troca-cartao-presente-contabilizacao"])
TEMA = "contabilidade-e-resultados"
OUTROS_TEMAS = ["contratos"]
SUBTEMA = "caixa-e-controles"
AREA = "contabilidade-consultiva-e-financas"
ANCORA = "Chargeback: três fatos, três lançamentos e o imposto de cada um"
CONVITE = ("Quantos estornos seu cliente teve no mês? Envie o arquivo da administradora e mostramos como classificar.", None)
CAPA = ("consult", lambda c: f'{c.store(180, 215, 1.45)}{c.arrow(740, 340, 610, 340)}{c.coin(910, 335, 122, "R$", fs=100)}')
