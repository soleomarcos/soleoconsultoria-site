# -*- coding: utf-8 -*-
# contas: contas.py, bloco 3. Fatura 13.869,70; imposto 1.169,70; crédito 735,00; vedado por regra 319,20; sem documento 115,50; 10,5% do total = 1.456,32
ARTIGO = dict(slug="cartao-corporativo-credito-cbs-documento", data="2027-02-16", chip=("consult", "Tributário"), crumb="Cartão corporativo e crédito",
 title="Cartão corporativo: qual documento dá crédito de CBS?",
 h1="Despesa no cartão da empresa: que documento sustenta o crédito de CBS?",
 desc="Em uma fatura de R$ 13.869,70, o crédito foi de R$ 735. Veja oito despesas resolvidas uma a uma: nota com CNPJ, cupom sem dados, hotel, restaurante e anuidade.",
 alt="Documento fiscal ao lado de uma moeda com ponto de interrogação",
 llms="crédito de CBS e IBS em compras no cartão corporativo: a fatura não é documento fiscal; é preciso documento eletrônico idôneo com o CNPJ da empresa (LC 214/2025, art. 47); NFC-e com CNPJ serve, após a revogação da vedação (Ajuste SINIEF 12/2026); hotel e restaurante têm crédito vedado (arts. 276 e 283); anuidade do cartão segue a regra geral (Decreto 12.955, art. 310, § 2º); caso de R$ 13.869,70; Reino Unido, Notice 701/48.",
 curta="a nota fiscal eletrônica com o CNPJ da empresa. Pode ser a nota comum, a de serviço ou a do caixa do supermercado, desde que o comprador esteja identificado. A fatura do cartão e o comprovante da maquininha provam o pagamento, mas não dão crédito. Hotel e restaurante ficam de fora, mesmo com nota correta.",
 corpo="""
## Uma fatura, oito compras e R$ 1.169,70 de imposto
O gerente comercial de uma distribuidora usa o cartão da empresa por um mês. A fatura fecha em R$ 13.869,70. Dentro dela há R$ 1.169,70 de CBS e IBS. O financeiro paga, arquiva o PDF do banco e lança tudo como despesa comercial.

Na apuração aparecem R$ 735 de crédito. Para onde foram os outros R$ 434,70? E que papel, apresentado a tempo, teria mudado o resultado? Quem entrega cartão a vendedor, comprador ou sócio tem esse problema todo mês, em valores pequenos que ninguém soma.

## Pagamento, documento e direito são três provas
A **fatura** mostra quanto foi pago, a quem e quando. A **nota fiscal eletrônica** mostra o que foi comprado, por quem e com que imposto. O **direito ao crédito** depende ainda do tipo da despesa, porque a lei veta algumas.

A confusão nasce porque o cartão junta tudo em uma linha. "Posto Avenida, R$ 320" não diz se foram pneus, lanche ou cigarro. O governo também não enxerga isso. Ele enxerga a nota, que chega pronta ao sistema que calcula o imposto da empresa.

## O que a lei pede
A apropriação do crédito está condicionada à comprovação da operação por documento fiscal eletrônico idôneo, e o valor é o do imposto destacado nele e quitado pelo fornecedor (Brasil, 2025, art. 47, §§ 1º e 2º). Quem compra é obrigado a exigir o documento (Brasil, 2026, art. 112, § 1º).

Daí saem três perguntas, nesta ordem:

**Há nota eletrônica com o CNPJ da empresa?** Sem identificação, ou com o CPF do funcionário, a compra não aparece como sendo da empresa.

**A despesa é das que dão crédito?** Bares, restaurantes e hotéis têm regime próprio, e quem compra deles não se credita (Brasil, 2025, arts. 276 e 283). Bebida alcoólica e itens de uso pessoal também ficam fora (art. 57).

**O imposto foi quitado?** Essa etapa não depende do portador do cartão, mas pode atrasar o crédito.

A nota do caixa, chamada NFC-e, gerou dúvida. Uma norma de 2025 proibia emiti-la para CNPJ. A proibição foi revogada em abril de 2026 (Amorim, 2026), e a compra no varejo com o CNPJ informado dá crédito (Costa, 2026). Basta pedir antes de o operador fechar a venda.

## As oito compras, resolvidas
Todos os preços abaixo estão sem imposto. A alíquota cheia de 2027 é de 10,5%, somando 10,4% de CBS e 0,1% de IBS. Hotel e restaurante pagam 40% menos.

TAB|Fatura do cartão corporativo, item por item|elaboração própria, caso hipotético, com os arts. 47, 57, 275, 276, 281 e 283 da LC 214/2025 e o art. 310, § 2º, do Decreto nº 12.955/2026.
| Compra | Preço | Imposto | Crédito | Motivo |
| Pneus, nota com CNPJ | R$ 4.200 | R$ 441,00 | R$ 441,00 | Documento e uso corretos |
| Papelaria, nota do caixa com CNPJ | R$ 900 | R$ 94,50 | R$ 94,50 | NFC-e identificada serve |
| Programa de computador nacional, nota com CNPJ | R$ 1.500 | R$ 157,50 | R$ 157,50 | Serviço usado na atividade |
| Hotel em viagem, nota com CNPJ | R$ 2.600 | R$ 163,80 | R$ 0 | Crédito vedado na hotelaria |
| Almoços com clientes | R$ 1.300 | R$ 81,90 | R$ 0 | Crédito vedado em restaurantes |
| Ferramentas, cupom sem CNPJ | R$ 1.100 | R$ 115,50 | R$ 0 | Comprador não identificado |
| Vinho para presente | R$ 700 | R$ 73,50 | R$ 0 | Bebida alcoólica |
| Anuidade do cartão, documento do banco | R$ 400 | R$ 42,00 | R$ 42,00 | Relação com o emissor segue a regra geral |
= Total | R$ 12.700 | R$ 1.169,70 | R$ 735,00 | |

A última linha costuma passar despercebida. O regulamento coloca a relação entre o emissor e o portador do cartão nas regras gerais (Brasil, 2026, art. 310, § 2º). Anuidade e tarifa de um cartão da empresa podem dar crédito, com o documento emitido pelo banco.

GRAF|Gráfico 1 – Destino do imposto contido na fatura, em R$|Total de R$ 1.169,70 em oito compras|elaboração própria, com os valores da Tabela 1.
: Virou crédito = 735 | 735,00 | *
: A lei não permite = 319.2 | 319,20
: Faltou o CNPJ = 115.5 | 115,50

O Gráfico 1 separa o que é regra do que é falha. Dos R$ 434,70 perdidos, só R$ 115,50 voltariam com um pedido ao caixa. O restante não volta com documento nenhum. Essa separação evita dois exageros: achar que toda despesa dá crédito ou desistir de todas.

Há um terceiro erro, o de aplicar 10,5% sobre o total da fatura. Daria R$ 1.456,32, quase o dobro do correto, com imposto calculado sobre imposto e sobre despesa vetada.

AD

## E se o funcionário pagar no cartão dele?
Suponha que o gerente use o cartão pessoal e peça reembolso. O meio de pagamento não impede o crédito. Se a nota dos pneus saiu com o CNPJ da distribuidora, ela é a compradora, e o reembolso só acerta a conta com quem adiantou o dinheiro.

O inverso derruba o crédito. Cartão da empresa com nota no CPF do gerente não serve, porque o documento diz que o comprador foi outro. Manda o campo do comprador na nota. O nome impresso no plástico pouco importa.

Também existe a despesa em que correr atrás do CNPJ rende pouco. Para hotel e restaurante, a nota com CNPJ continua útil para comprovar a despesa na contabilidade, mas não altera a CBS. Concentre a cobrança em peças, materiais, equipamentos, programas e serviços técnicos.

## O que ainda depende de sistema
Na primeira etapa da separação automática do imposto, entram boleto, Pix e transferências. Cartões não estão nessa lista inicial (Brasil, 2026, art. 33, § 1º). Em compra no cartão, a quitação da CBS dependerá, por enquanto, do próprio fornecedor. É uma razão a mais para usar outro meio em compras altas, como explicamos em [fornecedor que não pagou a CBS](/artigos/fornecedor-nao-pagou-cbs-credito-do-comprador/).

Não há data oficial para os cartões entrarem. Trate isso como provisório.

## São Paulo premiou o CPF na nota; o Reino Unido recusa a fatura
Um programa paulista devolvia parte do imposto a quem informava o CPF na compra. As vendas declaradas pelo varejo subiram ao menos 21% em quatro anos (Naritomi, 2019; lemos o resumo). Comprador com motivo para pedir a nota muda o comportamento da loja. Com a CBS, a empresa compradora passa a ter esse motivo em cada compra.

No Reino Unido, o extrato comum de cartão não serve para recuperar o imposto. O fisco aceita, porém, o relatório de certos cartões de compra que trazem cada item, a alíquota e o número fiscal do vendedor (Reino Unido, 2026). Aqui não existe essa exceção: o cartão mais detalhado do mercado não substitui a nota eletrônica. Em compensação, a nota brasileira chega sozinha ao governo, sem digitação.

## Uma regra de uso que cabe em meia página
O crédito nasce da nota com CNPJ, em despesa permitida e com imposto quitado. A fatura serve para conferir se falta alguma nota.

Entregue ao portador do cartão três instruções: peça a nota com o CNPJ antes de pagar; fotografe ou encaminhe o arquivo no mesmo dia; não misture item pessoal na mesma compra. No fechamento, compare a fatura com as notas recebidas pelo sistema e cobre as que faltam enquanto o fornecedor ainda pode corrigir. Para despesas ligadas aos sócios, veja [o que acontece com gasto pessoal pago pela empresa](/artigos/despesa-pessoal-do-socio-paga-pela-empresa-cbs/). E, se o fornecedor resiste a emitir, leia [venda sem nota e CBS](/artigos/cpf-na-nota-venda-sem-nota-cbs-ibs/).
""",
 graficos=[], refs=["AMORIM, A. C. Fim da vedação de NFC-e para CNPJ. **Reforma Tributária NDD**, 27 abr. 2026. Disponível em: <https://reformatributaria.ndd.tech/despacho-confaz-18-2026-nfc-e-cnpj-mudancas/>. Acesso em: 1º jan. 2027.","BRASIL. **Decreto nº 12.955, de 29 de abril de 2026**. Regulamenta a CBS. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/D12955.htm>. Acesso em: 1º jan. 2027.","BRASIL. **Lei Complementar nº 214, de 16 de janeiro de 2025**. Institui o IBS, a CBS e o Imposto Seletivo. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm>. Acesso em: 1º jan. 2027.","COSTA, S. Empresa só terá crédito da CBS ao comprar no varejo com CNPJ na nota. **InvestNews**, São Paulo, 14 dez. 2026. Disponível em: <https://investnews.com.br/economia/empresa-credito-da-cbs-ao-compra-varejo/>. Acesso em: 1º jan. 2027.","NARITOMI, J. Consumers as tax auditors. **American Economic Review**, v. 109, n. 9, p. 3031-3072, 2019. Resumo disponível em: <https://econpapers.repec.org/RePEc:aea:aecrev:v:109:y:2019:i:9:p:3031-72>. Acesso em: 1º jan. 2027.","REINO UNIDO. HM Revenue & Customs. **VAT and corporate purchasing cards (Notice 701/48)**. Londres, 2026. Disponível em: <https://www.gov.uk/guidance/vat-and-corporate-purchasing-cards-notice-70148>. Acesso em: 1º jan. 2027."], pitch="", msg="", chamada="",
 faq=[("Recibo simples ou comprovante da maquininha serve?", "Para a CBS, não. O recibo prova que houve pagamento, e a lei pede documento fiscal eletrônico idôneo. O comprovante da maquininha tem ainda menos informação, porque não descreve o produto nem o imposto. Ele continua útil para a prestação de contas do funcionário e para a conciliação bancária. Se o fornecedor é pessoa física sem obrigação de emitir nota, a operação em regra não gerou CBS, e por isso não há o que recuperar. Quando é empresa e ela diz que só tem recibo, peça a nota por escrito e guarde a resposta."),
      ("Assinatura de programa estrangeiro no cartão dá crédito?", "Pode dar, por um caminho diferente. Na contratação de serviço ou programa de fornecedor do exterior, a empresa brasileira é a contribuinte da CBS e do IBS na importação (Brasil, 2025, art. 64, § 5º, V). Ela deve o imposto e, se estiver no regime regular e usar o programa na atividade, recupera o que recolheu. Quem ignora a compra, porque veio só na fatura em dólar, deixa de pagar um tributo devido. Alguns fornecedores e plataformas estrangeiras recolhem por conta própria. Separe as assinaturas internacionais em uma lista e confira cada uma."),
      ("E o combustível pago no cartão?", "Combustível usado na atividade dá crédito, com uma facilidade: a lei dispensa a prova de que o fornecedor quitou o imposto, e vale o montante registrado no documento fiscal (Brasil, 2025, art. 47, §§ 4º e 5º). O documento, porém, continua obrigatório, com o CNPJ da empresa. Abasteça por placa, com o veículo identificado na nota, para mostrar que o uso foi profissional. Carro cedido a sócio para uso particular muda a resposta, e o combustível segue o mesmo destino do carro. Vale separar os veículos em dois grupos já na política do cartão."),
      ("Esqueci de pedir o CNPJ. Dá para corrigir depois?", "Depende do fornecedor e do prazo. A nota do caixa tem prazo curto de cancelamento, e a loja pode cancelar e emitir outra com o CNPJ enquanto o sistema permitir. Depois disso, a correção fica difícil, porque a identificação do comprador não se altera por simples carta de correção. Ligue no mesmo dia. Em compra de valor alto, peça nota fiscal comum, e não a do caixa, pois ela traz os dados completos do comprador. Se o prazo passou, aceite a perda do crédito e mantenha o comprovante para a contabilidade."),
      ("Empresa do Simples ou prestador pequeno precisa se preocupar com isso?", "Quem está no Simples e recolhe tudo no DAS não toma crédito de CBS e IBS (Brasil, 2025, art. 47, § 9º). Para essa empresa, a nota com CNPJ serve à contabilidade e à prova da despesa, e não ao crédito. A situação muda se ela optar por recolher CBS e IBS pelo regime regular. Por outro lado, quando a empresa do Simples é a fornecedora, o cliente dela vai pedir a nota com CNPJ com mais insistência, porque terá crédito do valor recolhido no DAS. Emitir certo na primeira vez ajuda a manter o cliente.")],
 fontes=[], leia=["despesa-pessoal-do-socio-paga-pela-empresa-cbs", "cpf-na-nota-venda-sem-nota-cbs-ibs", "credito-de-cbs-e-ibs-como-funciona"],
 casos=[("Minha equipe só entrega a fatura do cartão", "Criamos uma regra curta de uso e uma conferência mensal entre fatura e notas, para cobrar o documento enquanto ainda dá tempo.", "Olá! Li o artigo sobre cartão corporativo e CBS. Minha equipe só entrega a fatura."),
  ("Não sei quais despesas dão crédito", "Classificamos as despesas da sua última fatura em três grupos: com crédito, sem crédito por regra e sem crédito por falta de nota.", "Olá! Li o artigo sobre cartão corporativo e CBS. Quero classificar minhas despesas."),
  ("Pagamos assinaturas do exterior no cartão", "Listamos as assinaturas, verificamos quem recolheu o imposto da importação e mostramos o que é devido e o que volta como crédito.", "Olá! Li o artigo sobre cartão corporativo e CBS. Tenho assinaturas do exterior.")],
 venda=dict(h="De R$ 1.169,70 de imposto na fatura, R$ 735 voltaram", abre="O restante se dividiu entre o que a lei não permite e o que faltou pedir no caixa. Sem separar os dois, a empresa cobra a equipe pelo motivo errado. Analisamos uma fatura real do seu cartão corporativo e devolvemos a conta pronta:",
  faz=["separamos as despesas com crédito, sem crédito e com documento a corrigir;", "escrevemos a regra de uso do cartão em uma página, para o portador assinar;", "montamos a conferência mensal entre a fatura e as notas recebidas."],
  manda="Envie uma fatura recente, com dados bancários cobertos, e diga o regime tributário da empresa. Uma só já mostra o padrão.", prazo=None,
  msg="Olá! Li o artigo sobre cartão corporativo e crédito de CBS. Quero analisar uma fatura."))
TEMA = "credito-e-nota-fiscal"
OUTROS_TEMAS = []
SUBTEMA = "credito-de-imposto"
AREA = "consultoria-tributaria"
ANCORA = "crédito de CBS no cartão corporativo"
CONVITE = ("Quantas notas faltam na sua última fatura? Conte a quantidade de cartões da empresa, e mostramos por onde começar.", None)
CAPA = ("consult", lambda c: f'{c.doc(210, 140, 270, 370, 9)}{c.arrow(530, 330, 670, 330)}{c.coin(820, 330, 104, "?", fill="url(#cream)", fs=112)}{c._check(1040, 330, 56)}')
