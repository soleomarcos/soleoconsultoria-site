# -*- coding: utf-8 -*-
"""Negócios em Dados: artigos sobre pesquisas, dados internacionais e história econômica, um por área.

Marcação do corpo: a de artigos_empresa.py e mais (convertido por _ferramentas/estudos.py):
GRAF|título|o que mede|fonte   seguido de linhas  ": rótulo = número | texto do valor | *"  (* destaca a barra)
FICHA                          seguido de linhas  ": campo = texto"
FOTO|arquivo|alt|legenda|crédito|url
CTAM|mensagem do WhatsApp|convite
[texto](https://...) vira link externo. Critérios editoriais em CRITERIOS.md.
"""
P = "https://www.planalto.gov.br/ccivil_03/"
CC = (P + "leis/2002/l10406compilada.htm", "Código Civil")
CPC = (P + "_ato2015-2018/2015/lei/l13105.htm", "Código de Processo Civil")
CLT = (P + "decreto-lei/del5452compilado.htm", "CLT")
INQ = (P + "leis/l8245.htm", "Lei 8.245/1991 (locações)")
LPI = (P + "leis/l9279.htm", "Lei 9.279/1996 (propriedade industrial)")
LC123 = (P + "leis/lcp/lcp123.htm", "LC 123/2006 (Simples Nacional)")
LGPD = (P + "_ato2015-2018/2018/lei/l13709.htm", "Lei 13.709/2018 (LGPD)")
RJ = (P + "_ato2004-2006/2005/lei/l11101.htm", "Lei 11.101/2005 (recuperação e falência)")
LIC = (P + "_ato2019-2022/2021/lei/l14133.htm", "Lei 14.133/2021 (licitações)")

ESTUDOS = [
dict(slug="imposto-das-janelas-limites-tributarios-empresa", area="consultoria-tributaria", tema="simples-nacional-e-regimes", chip=("consult", "Tributário"), crumb="Imposto das janelas",
 title="Imposto das janelas: quando o limite decide pela empresa",
 h1="O imposto das janelas e os limites tributários que decidem pela sua empresa",
 desc="Na Inglaterra do século 18, famílias fechavam janelas para pagar menos imposto. O estudo com 493 casas ajuda a decidir sobre faixas e limites no Brasil.",
 alt="Fachada de casa antiga com parte das janelas fechadas com tijolos", llms="estudo do Lincoln Institute sobre o imposto das janelas (1696 a 1851) e a leitura para limites do Simples e fator R.",
 curta="quando o imposto sobe em degrau, as pessoas param logo antes do degrau, mesmo que isso piore a vida delas. Foi assim com as janelas inglesas e é assim com o limite do Simples. Antes de segurar o crescimento para ficar numa faixa, calcule quanto custa passar dela e quanto custa ficar.",
 corpo="""
Em 1696, a Inglaterra criou um imposto sobre janelas. A ideia parecia razoável: casa com muitas janelas era casa de gente rica, e o fiscal podia contar da rua, sem entrar. Deveria durar três anos. Só foi revogado em 1851, depois de 155 anos.

FOTO|imposto-das-janelas

O que as famílias fizeram com esse imposto interessa a qualquer empresa que já pensou em faturar menos em dezembro para não mudar de faixa.

## O que as 493 casas mostram
Entre 1747 e 1757, a casa com menos de dez janelas não pagava a parcela por janela. Com dez, a família pagava seis pence por janela, por todas elas. Com 15, nove pence. Com 20, um xelim. Repare no detalhe: a décima janela fazia cobrar também as nove anteriores.

Os economistas Wallace Oates e Robert Schwab encontraram registros de 493 casas desse período. Se o imposto não influenciasse ninguém, o número de janelas se espalharia de forma suave. Ele se amontoa logo abaixo de cada limite.

GRAF|As casas paravam uma janela antes do imposto|Percentual das casas da amostra, por número de janelas (1747 a 1757)|Oates e Schwab, Lincoln Institute of Land Policy
: 8 janelas = 3.9 | 3,9%
: 9 janelas (última faixa isenta) = 18.4 | 18,4% | *
: 10 janelas = 4.6 | 4,6%
: 14 janelas (antes de subir para 9 pence) = 16.6 | 16,6% | *
: 19 janelas (antes de subir para 1 xelim) = 7.1 | 7,1% | *

Quando a isenção caiu para menos de oito janelas, na década de 1760, o amontoado mudou junto. Em outra amostra, com 170 casas, 28,2% tinham exatamente sete.

FICHA
: Quem fez = Wallace Oates e Robert Schwab, em estudo publicado pelo Lincoln Institute of Land Policy
: O que analisaram = Registros fiscais de 493 casas inglesas de 1747 a 1757 e de 170 casas de 1761 a 1765
: Resultado = Concentração de casas exatamente no último número antes de cada aumento
: Limite = Amostra pequena, de registros que sobreviveram; os autores estimam o custo por modelo econômico

## A parte cara do imposto não aparecia no carnê
A família que fechava uma janela economizava no imposto e passava a morar numa casa escura. Esse segundo custo não rendia nada ao governo nem a ela. É o que os economistas chamam de peso morto. Nas casas que estavam em cima do limite, os autores calculam uma perda de cerca de 62% do valor do imposto pago. Na média de todas, 14%.

Adam Smith já criticava o tributo por outro motivo. A casa de aluguel baixo no interior podia ter mais janelas que a casa cara em Londres, e o pobre acabava pagando mais que o rico.

CTAM|Olá! Li o artigo sobre limites tributários e quero saber em que faixa a minha empresa deve ficar.|Está perto de um limite de faturamento? Calculamos com você quanto custa passar e quanto custa ficar.

## As janelas da empresa brasileira
Nem todo limite funciona igual. Dentro da tabela do Simples, a passagem de uma faixa para outra é suave, porque há uma parcela a deduzir. Quem fatura um real a mais não perde dinheiro por isso. Os degraus de verdade estão em outros pontos:

- **Fator R.** Várias empresas de serviço pagam pelo Anexo III se a folha chega a 28% da receita e pelo Anexo V se fica abaixo.
- **Sublimite de R$ 3,6 milhões.** Acima dele, ICMS e ISS saem do Simples e passam a ser apurados à parte.
- **Teto de R$ 4,8 milhões.** Passou, a empresa sai do regime.
- **Limite do MEI.** Quem ultrapassa muda de enquadramento, e o excesso de mais de 20% tem efeito retroativo.

### Um exemplo com o fator R
Uma empresa de serviço fatura R$ 360 mil em 12 meses. Veja a diferença pelas tabelas de 2026:

| | Folha de 27% | Folha de 28% |
| Folha em 12 meses, com pró-labore | R$ 97.200 | R$ 100.800 |
| Anexo aplicado | V | III |
| Alíquota efetiva | 16,75% | 8,60% |
| Simples no ano | R$ 60.300 | R$ 30.960 |

Por falta de R$ 3.600 de folha, a empresa paga R$ 29.340 a mais. Aqui o degrau trabalha contra quem não olha. Um ajuste no pró-labore, pago de verdade e com os encargos na conta, resolve.

AD

## Quando segurar o crescimento custa mais que o imposto
O erro mais comum é o contrário do exemplo. O dono recusa pedido em novembro, adia nota ou abre uma segunda empresa no nome de um parente só para não sair do Simples. A janela foi fechada. O imposto ficou menor e a empresa também.

Na nossa leitura, segurar faturamento por mais de alguns meses quase nunca compensa. O limite serve para ajustar a data de uma decisão. Como plano de vida da empresa, ele é ruim. E dividir a operação entre empresas que têm o mesmo caixa, os mesmos empregados e o mesmo comando pode ser tratado como simulação pela fiscalização.

### A conta de quem recusa pedido
Imagine uma empresa que acumulou R$ 4,7 milhões no ano e recebe em dezembro um pedido de R$ 300 mil, com margem de 25%. Se recusar, deixa de ganhar R$ 75 mil, com certeza. Se aceitar, passa do teto e muda de regime. Quanto custa a mudança? Depende da folha, da atividade e do crédito que o cliente aproveita. Se a diferença de imposto no ano seguinte for de R$ 40 mil, aceitar foi melhor. Se for de R$ 120 mil, vale negociar a entrega para janeiro ou aumentar o preço.

Muita gente decide sem calcular o segundo número. Sabe quanto pagaria de imposto a mais e esquece quanto deixou de vender. A família inglesa fazia igual. Contava os pence economizados e não punha preço no quarto escuro.

## O que fazer antes de março
1. **Some os últimos 12 meses** Receita e folha, mês a mês, com projeção até junho.
2. **Marque a distância de cada limite** Fator R, sublimite e teto. Menos de 10% de distância pede conta detalhada.
3. **Calcule os dois lados** Imposto, encargos e margem da venda que você deixaria de fazer.
4. **Inclua a CBS e o IBS** Quem está no Simples decide de 1º a 31 de março de 2027 se recolhe os dois por fora no segundo semestre. Essa escolha muda o crédito do seu cliente e pode valer mais que a diferença de alíquota.

Se o resultado ficar perto do empate, prefira o caminho que deixa a empresa crescer. A comparação completa entre regimes está em [planejamento tributário para 2027](/artigos/planejamento-tributario-2027-empresas/), e a área de [consultoria tributária](/areas-de-atuacao/consultoria-tributaria/) mostra como conduzimos esse trabalho.
""",
 pitch="Analisamos receita, folha e contratos dos últimos 12 meses e dizemos, por escrito, em que regime e em que faixa a sua empresa deve ficar. O seu contador participa da conta.",
 msg="Olá! Li o artigo sobre o imposto das janelas e quero revisar o regime tributário da minha empresa.",
 chamada="Quer saber se a sua empresa está segurando crescimento por causa de imposto? A primeira conversa é gratuita.",
 faq=[("O imposto das janelas existiu mesmo?", "Sim. Foi criado na Inglaterra em 1696 e revogado em 1851. Ainda há prédios britânicos com janelas fechadas com tijolos, embora nem todas tenham sido fechadas por causa do imposto."),
      ("Faturar mais no Simples pode fazer a empresa ganhar menos?", "Dentro das faixas, não, porque a parcela a deduzir suaviza a passagem. O problema aparece no fator R, no sublimite de R$ 3,6 milhões e no teto de R$ 4,8 milhões."),
      ("Posso abrir outra empresa para não passar do teto?", "Só quando são negócios de fato separados, com atividade, caixa e gestão próprios. Se a divisão existe só no registro, a Receita pode somar tudo e cobrar a diferença com multa.")],
 fontes=[("https://www.lincolninst.edu/publications/articles/window-tax", "Lincoln Institute of Land Policy, The Window Tax"), ("https://www.lincolninst.edu/app/uploads/2024/04/2380_1720_Schwab_WP14RS1.pdf", "Oates e Schwab, estudo completo em PDF"), LC123],
 leia=["planejamento-tributario-2027-empresas", "reforma-tributaria-simples-nacional-o-que-muda", "preco-ou-volume-1-por-cento-lucro-operacional"]),

dict(slug="preco-ou-volume-1-por-cento-lucro-operacional", area="contabilidade-consultiva-e-financas", tema="preco-e-margem", chip=("preco", "Finanças"), crumb="Preço ou volume",
 title="Preço ou volume: o que 1% faz com o lucro da empresa",
 h1="Preço, volume ou custo: onde 1% rende mais lucro para a empresa",
 desc="Estudo com 2.463 empresas mostra que 1% no preço eleva o lucro operacional em 11,1%, contra 3,3% do volume. Veja a conta para descontos na sua empresa.",
 alt="Etiqueta de preço ao lado de uma pilha de moedas em crescimento", llms="estudo de Marn e Rosiello (Harvard Business Review) sobre preço, volume e lucro, com cálculo de desconto.",
 curta="em 2.463 empresas, 1% a mais no preço aumentava o lucro operacional em 11,1%, em média. O mesmo 1% em volume rendia 3,3%. O inverso vale para o desconto: 5% a menos no preço pode exigir 14% a mais de vendas só para empatar.",
 corpo="""
Quando o lucro aperta, a reação mais comum é vender mais. Contratar vendedor, aumentar anúncio, abrir promoção. Um estudo publicado na Harvard Business Review sugere olhar antes para outro lugar.

Em 1992, os consultores Michael Marn e Robert Rosiello, da McKinsey, usaram os números médios de 2.463 empresas para responder a uma pergunta simples. Se você melhora só uma coisa em 1%, e mantém o resto igual, quanto muda o lucro?

GRAF|O preço pesa mais que o volume|Aumento do lucro operacional para cada 1% de melhora, em média|Marn e Rosiello, Harvard Business Review, 1992
: Preço = 11.1 | 11,1% | *
: Custo variável = 7.8 | 7,8%
: Volume de vendas = 3.3 | 3,3%
: Custo fixo = 2.3 | 2,3%

A explicação cabe numa frase. O real a mais no preço chega quase inteiro ao lucro, enquanto o real a mais em vendas traz junto mercadoria, comissão e frete.

FICHA
: Quem fez = Michael Marn e Robert Rosiello, na Harvard Business Review de setembro e outubro de 1992
: Base = Economia média de 2.463 empresas
: Resultado = 1% no preço, sem perda de volume, eleva o lucro operacional em 11,1%
: Limite = É uma média de empresas grandes dos anos 1990 e supõe que o cliente não compra menos com o preço novo

## Refaça a conta com os seus números
A média americana não é a sua empresa. A proporção depende da sua margem, e dá para calcular em dez minutos. Suponha uma empresa que vende R$ 100 mil por mês, com R$ 60 mil de custo variável e R$ 32 mil de custo fixo. Sobram R$ 8 mil.

| Mudança de 1% | Efeito no mês | Novo lucro | Variação |
| Preço 1% maior | + R$ 1.000 | R$ 9.000 | 12,5% |
| Custo variável 1% menor | + R$ 600 | R$ 8.600 | 7,5% |
| Volume 1% maior | + R$ 400 | R$ 8.400 | 5,0% |
| Custo fixo 1% menor | + R$ 320 | R$ 8.320 | 4,0% |

O exemplo deixa de fora o imposto sobre a venda adicional, que reduz um pouco o ganho do preço. Quanto menor a margem, maior a diferença entre as linhas. Um distribuidor que ganha 3% sente cada ponto de desconto muito mais que um escritório que ganha 30%.

CTAM|Olá! Li o artigo sobre preço e lucro e quero revisar a margem da minha empresa.|Não sabe a margem de cada produto ou contrato? Montamos essa conta com você e com o seu contador.

## O desconto de 5% que ninguém anotou
Volte à mesma empresa. O vendedor dá 5% de desconto para fechar. O preço cai para R$ 95 mil, os custos continuam onde estavam e o lucro vai de R$ 8 mil para R$ 3 mil. Uma queda de 62,5%.

Para recuperar os R$ 5 mil só com volume, seria preciso vender 14,3% a mais. Se o cliente que recebeu o desconto não vai comprar 14% a mais, o desconto foi um presente.

GRAF|Quanto vender a mais para compensar o desconto|Aumento de volume necessário com margem de contribuição de 40%|Cálculo da Soléo Consultoria Empresarial
: Desconto de 3% = 8.1 | 8,1%
: Desconto de 5% = 14.3 | 14,3% | *
: Desconto de 10% = 33.3 | 33,3%
: Desconto de 15% = 60 | 60,0%

O próprio artigo de 1992 chama a atenção para os abatimentos que não aparecem na nota. Prazo maior, frete por conta da empresa, bonificação e taxa do cartão reduzem o preço final. Some tudo por cliente. É comum descobrir que o maior comprador é também o que menos deixa resultado.

AD

## Prazo também é desconto
Suponha que o cliente pediu 60 dias para pagar uma compra de R$ 100 mil, e que a sua empresa toma dinheiro no banco a 2% ao mês. Esperar custa perto de R$ 4 mil. Dar 60 dias sem cobrar equivale a um desconto de 4%, que ninguém chamou de desconto.

| Condição oferecida | Custo aproximado em R$ 100 mil |
| Pagamento à vista com 3% de desconto | R$ 3.000 |
| 30 dias sem acréscimo | R$ 2.000 |
| 60 dias sem acréscimo | R$ 4.040 |
| 90 dias sem acréscimo | R$ 6.120 |

Nesse exemplo, oferecer 3% à vista sai mais barato que dar 60 dias, e ainda elimina o risco de atraso. Com outra taxa de juros, o resultado muda. Por isso a tabela de prazos precisa ser refeita quando a taxa do banco muda.

## Aumentar preço sem perder cliente
O estudo parte de uma condição que a vida real não concede: volume constante. Você vai perder alguém. A pergunta útil é quantos clientes pode perder. Com a margem do exemplo, um aumento de 5% se paga mesmo que as vendas caiam até 11,1%.

1. **Comece por onde ninguém compara** Serviço sob medida, urgência, item de baixo valor. O produto que o cliente cota em três lugares fica para o fim.
2. **Troque desconto por contrapartida** Pagamento à vista, volume mínimo ou contrato mais longo. Desconto sem troca vira preço novo.
3. **Dê alçada ao vendedor** Até 3% sozinho. Acima disso, com aprovação e motivo registrado.
4. **Reveja os contratos longos** Sem cláusula de reajuste, o preço cai todo mês pela inflação. Veja como [organizar os contratos com clientes e fornecedores](/areas-de-atuacao/contratos-empresariais/).

## Por que 2027 é o ano dessa conta
A CBS substitui PIS e Cofins em 1º de março de 2027, e o imposto passa a ser cobrado por fora do preço. Quem apenas repetir a tabela antiga pode dar um desconto sem perceber, ou aumentar o preço sem querer. O método está em [como precificar com CBS e IBS](/artigos/como-precificar-com-cbs-e-ibs/).

Antes disso, faça um levantamento curto. Pegue as 20 maiores vendas de novembro e calcule a margem de cada uma depois de desconto, frete e prazo. A nossa aposta é que pelo menos uma vai surpreender.
""",
 pitch="Levantamos a margem por produto, cliente e contrato, mostramos onde o desconto consome o lucro e entregamos uma política de preços por escrito, já com CBS e IBS.",
 msg="Olá! Li o artigo sobre preço e volume e quero revisar os preços da minha empresa.",
 chamada="Quer saber quanto 1% no preço vale na sua empresa? Traga o faturamento e os custos do último mês para a primeira conversa, que é gratuita.",
 faq=[("Vale mais aumentar preço ou vender mais?", "No curto prazo, preço costuma render mais por ponto percentual, porque não traz custo variável junto. O limite é a perda de clientes: calcule antes quantos pode perder sem reduzir o lucro."),
      ("Como calcular quanto preciso vender a mais depois de um desconto?", "Divida o desconto pela margem de contribuição que sobra. Com margem de 40% e desconto de 5%, a conta é 5 dividido por 35, ou 14,3% a mais de volume."),
      ("O estudo de 1992 ainda serve?", "Serve pela lógica, não pelo número exato. A proporção de 11,1% é daquela amostra. Refaça a conta com a sua margem.")],
 fontes=[("https://pages.charlotte.edu/wp-content/uploads/sites/868/2014/12/ManagingPrice.pdf", "Marn e Rosiello, Managing Price, Gaining Profit (HBR, 1992)")],
 leia=["como-precificar-com-cbs-e-ibs", "financiamento-ou-capital-de-giro-custo-total", "pratica-de-gestao-produtividade-estudo-fabricas"]),

dict(slug="tempo-para-cobrar-contrato-na-justica-por-estado", area="contratos-empresariais", tema="contratos", chip=("contratos", "Contratos"), crumb="Contratos na Justiça por estado",
 title="Quanto demora cobrar um contrato na Justiça, por estado",
 h1="Cobrar um contrato leva 538 dias em Sergipe e 1.516 no Espírito Santo",
 desc="O Banco Mundial mediu quanto tempo e dinheiro custa cobrar um contrato em cada estado do Brasil. Veja o que escrever antes de assinar para não depender disso.",
 alt="Mapa simplificado com calendário e martelo de juiz", llms="Doing Business Subnacional Brasil 2021 e Justiça em Números 2026: prazo e custo para cobrar contrato, com cláusulas que encurtam o caminho.",
 curta="para uma cobrança comercial comum, o Banco Mundial estimou de 538 dias em Sergipe a 1.516 no Espírito Santo. A média do país ficou em torno de 32 meses. Boa parte desse tempo se evita antes da assinatura, com prova de entrega, documento que permita execução direta e uma etapa de acordo com prazo.",
 corpo="""
Uma empresa vende mercadoria sob encomenda, o comprador diz que veio com defeito e não paga. A vendedora entra na Justiça, há perícia, sai a sentença e começa a busca pelo dinheiro. Quanto tempo passa até o último passo?

O Banco Mundial fez essa pergunta para o mesmo caso padrão nos 26 estados e no Distrito Federal. A resposta depende do endereço.

GRAF|O mesmo contrato, quase três anos de diferença|Dias entre o início da cobrança e o pagamento, em caso padrão|Banco Mundial, Doing Business Subnacional Brasil 2021
: Sergipe, o mais rápido = 538 | 538 dias | *
: Média do Brasil, aproximada = 960 | 32 meses
: Espírito Santo, o mais lento = 1516 | 1.516 dias | *

Rio Grande do Sul e Paraná são vizinhos, com economias parecidas. O processo gaúcho levava cerca de cinco meses a mais.

FICHA
: Quem fez = Banco Mundial, relatório Doing Business Subnacional Brasil 2021
: O que mediu = Tempo, custo e qualidade do processo para cobrar uma venda contestada, com perícia
: Onde = Capitais dos 26 estados e Distrito Federal
: Limite = É um caso padrão estimado com especialistas locais, e os dados são de 2021

## O número mais recente do país
O retrato de 2021 ajuda a comparar estados. Para saber como está hoje, o dado é do Conselho Nacional de Justiça. Segundo o relatório Justiça em Números 2026, o país tem 75,5 milhões de processos em andamento e recebeu 40,9 milhões de casos novos. No primeiro grau, a fase de conhecimento, em que o juiz decide quem tem razão, leva em média 1 ano e 3 meses até a sentença. Na execução, que é a fase de receber, a média até a sentença sobe para 4 anos e 11 meses.

O relatório também mede há quanto tempo os processos ainda abertos estão na Justiça: 2 anos e 5 meses na fase de conhecimento e 4 anos e 9 meses na de execução. Essa é a idade dos processos em andamento, que não indica quanto falta para terminar. As médias reúnem todos os ramos da Justiça, e a de execução inclui a cobrança de impostos. Servem como referência do país, sem prever a duração de um caso.

Receber o dinheiro leva quase quatro vezes o tempo de obter a sentença. Por isso a pergunta mais útil antes de assinar é outra: se der errado, o que esse cliente tem que eu possa alcançar?

## Quanto custa esperar
O relatório do Banco Mundial também mediu custos. As despesas com o processo equivaliam a 3,7% do valor cobrado no Rio Grande do Norte e a 13,4% no Piauí, sem contar os honorários do advogado.

Falta somar o dinheiro parado. Uma nota de R$ 100 mil que demora 32 meses custa R$ 32 mil para uma empresa que paga 1% ao mês no banco, em juros simples. Com margem de 10%, é preciso vender mais R$ 320 mil para cobrir só essa espera.

CTAM|Olá! Li o artigo sobre o tempo de cobrança e quero revisar os contratos da minha empresa.|Seus contratos permitem cobrar direto, sem discutir primeiro se a dívida existe? Envie um modelo e verificamos.

## O que escrever antes de assinar
O tempo do tribunal você não controla. O ponto de partida, sim. O contrato que já nasce como título executivo dispensa a fase de conhecimento, que leva em média 1 ano e 3 meses até a sentença, e começa pela execução.

| Problema no processo | O que resolve no contrato |
| Discutir se a dívida existe | Assinatura do devedor e de duas testemunhas, ou assinatura eletrônica com integridade conferida por provedor |
| Discutir se a mercadoria chegou | Canhoto ou aceite eletrônico, com nome, data e prazo curto para reclamar |
| Discutir se havia defeito | Especificação técnica anexa e perito escolhido de comum acordo |
| Não achar bens | Garantia: aval, alienação fiduciária, seguro ou retenção |
| Processo longe da sede | Cláusula de foro ligada ao domicílio das partes ou ao local da obrigação |

A cláusula de foro mudou em 2024. Desde a Lei 14.879, escolher uma comarca sem ligação com o negócio pode ser tratado como prática abusiva, e o juiz pode enviar o processo para outro lugar. Não adianta copiar a cidade mais rápida da tabela.

AD

## A etapa que quase ninguém escreve
Uma cláusula de solução em etapas custa um parágrafo. Primeiro, reunião entre os responsáveis em dez dias. Depois, mediação em trinta. Só então a Justiça ou a arbitragem. A empresa que devia por desorganização costuma pagar na primeira etapa. A que não quer pagar fica identificada em 40 dias, e não no segundo ano.

Arbitragem é mais rápida, mas tem custo alto. Para contrato de valor pequeno, preferimos garantia boa e execução direta.

## Quanto exigir de cada cliente
Pedir fiador para uma venda de R$ 2 mil afasta comprador. Vender R$ 200 mil só com a proposta por e-mail é apostar. Uma régua por valor evita as duas coisas e tira do vendedor a decisão difícil.

| Valor em aberto por cliente | Exigência mínima sugerida |
| Até R$ 5 mil | Pedido aceito por escrito, nota e comprovante de entrega |
| De R$ 5 mil a R$ 50 mil | Contrato assinado e consulta de crédito antes da entrega |
| De R$ 50 mil a R$ 200 mil | Os itens acima, garantia pessoal e entrega em parcelas |
| Acima de R$ 200 mil | Garantia sobre bem ou recebível, seguro de crédito ou pagamento antecipado de parte |

Os valores são ponto de partida. Uma empresa que fatura R$ 80 mil por mês deve descer a régua, porque uma nota de R$ 30 mil sem pagamento já ameaça a folha. O critério é simples: quanto o caixa aguenta esperar 32 meses?

## Revise primeiro estes contratos
1. **Os cinco maiores clientes** É onde um atraso compromete o caixa.
2. **Os que não têm assinatura** Pedido por WhatsApp e proposta aceita por e-mail provam a relação, só que obrigam a discutir o valor.
3. **Os que passam de março de 2027** A CBS entra em vigor, e contrato sem regra de repasse vira outra disputa. Veja as [cláusulas para contratos longos](/artigos/contratos-longo-prazo-reforma-tributaria-clausulas/).

Se a dívida já existe, comece pela [notificação e pelo protesto](/artigos/cliente-nao-pagou-como-cobrar-notificacao-extrajudicial/). Para rever os modelos, veja como trabalhamos com [contratos empresariais](/areas-de-atuacao/contratos-empresariais/).
""",
 pitch="Revisamos o seu contrato padrão, a prova de entrega e as garantias, e entregamos o modelo pronto para uso, com instruções para a equipe comercial.",
 msg="Olá! Li o artigo sobre o tempo de cobrança na Justiça e quero revisar os contratos da minha empresa.",
 chamada="Prefere resolver no contrato o que levaria anos no processo? Fale conosco. A primeira conversa é gratuita.",
 faq=[("Posso escolher qualquer cidade como foro do contrato?", "Não. Desde a Lei 14.879/2024, o foro escolhido precisa ter ligação com o domicílio ou a residência de uma das partes, ou com o local da obrigação."),
      ("Contrato assinado eletronicamente precisa de testemunhas?", "Para valer como título executivo, o Código de Processo Civil dispensa as testemunhas quando a integridade da assinatura é conferida pelo provedor."),
      ("Os prazos de 2021 continuam iguais?", "Não necessariamente. Eles servem para comparar estados no mesmo caso. Para o quadro atual do país, use o relatório anual Justiça em Números, do CNJ.")],
 fontes=[("https://chinese.doingbusiness.org/content/dam/doingBusiness/media/Subnational/DB2021_SNDB_Brazil_Full-report_Portuguese.pdf", "Banco Mundial, Doing Business Subnacional Brasil 2021"), ("https://judit.io/blog/noticias/justica-numeros-2026-recorde-processos/", "Judit, dados do Justiça em Números 2026 (CNJ)"), ("https://bibliotecadigital.cnj.jus.br/jspui/handle/123456789/1126", "CNJ, Justiça em Números 2026"), ("https://www.projuris.com.br/blog/justica-em-numeros-2026/", "Projuris, tempos até a sentença no Justiça em Números 2026"), CPC],
 leia=["cliente-nao-pagou-como-cobrar-notificacao-extrajudicial", "contratos-longo-prazo-reforma-tributaria-clausulas", "lei-de-falencias-justica-lenta-custo-do-credito"]),

dict(slug="produtividade-agropecuaria-brasil-por-bioma", area="direito-rural-e-agronegocio", tema="imoveis", chip=("credito", "Agronegócio"), crumb="Produtividade no agro",
 title="Produtividade agropecuária no Brasil: o que explica o ganho",
 h1="Por que o Cerrado dobrou a produtividade e a Caatinga ficou parada",
 desc="Quatro censos e 32 anos de dados mostram onde a produtividade agropecuária do Brasil cresceu, quanto veio da pesquisa pública e o que isso muda na fazenda.",
 alt="Campo de lavoura com colheitadeira e linha de crescimento", llms="estudo do BID sobre produtividade total dos fatores na agropecuária brasileira (1985 a 2017), por bioma.",
 curta="entre 1985 e 2017, a produtividade da agropecuária brasileira cresceu 1,56% ao ano. No Cerrado foram 2,43%; na Caatinga, 0,07%. Pesquisa pública explica cerca de 42% do ganho do país. Para a fazenda, a diferença aparece em técnica adotada, contrato que permite investir e custo conhecido por talhão.",
 corpo="""
Produzir mais usando mais terra, mais adubo e mais máquina é aumento de escala. Produzir mais com os mesmos recursos é produtividade. Os economistas medem a segunda com a produtividade total dos fatores, que compara tudo o que sai da fazenda com tudo o que entra.

FOTO|cerrado

Um estudo do Banco Interamericano de Desenvolvimento fez essa conta para o Brasil inteiro com quatro censos agropecuários, de 1985 a 2017. A média nacional foi boa. As diferenças dentro do país chamam mais atenção.

GRAF|Cada bioma cresceu num ritmo|Crescimento anual da produtividade total dos fatores, 1985 a 2017|Banco Interamericano de Desenvolvimento
: Cerrado = 2.43 | 2,43% | *
: Brasil = 1.56 | 1,56%
: Mata Atlântica = 1.25 | 1,25%
: Amazônia = 1.02 | 1,02%
: Caatinga = 0.07 | 0,07%

Um ponto percentual por ano parece pouco. Em 32 anos, o Cerrado passou a produzir cerca de 2,2 vezes o que produzia com o mesmo conjunto de recursos. Na Caatinga, o ganho acumulado ficou perto de 2%.

FICHA
: Quem fez = Pesquisadores em estudo publicado pelo Banco Interamericano de Desenvolvimento
: Base = Censos agropecuários de 1985, 1995/96, 2006 e 2017, com cerca de 3.800 unidades territoriais
: Resultado = 1,56% ao ano, perto de 60% de todo o crescimento da produção
: Limite = É média por território; não mede uma fazenda nem uma cultura isolada

## De onde veio o ganho
Os autores separaram as causas. A pesquisa agropecuária pública, com a Embrapa à frente, respondeu por 0,67 ponto percentual ao ano, cerca de 42% do total. A escolaridade no campo somou 0,27 ponto. O clima tirou 0,56.

GRAF|Pesquisa somou, clima tirou|Efeito na produtividade, em pontos percentuais por ano|Banco Interamericano de Desenvolvimento
: Pesquisa pública (a favor) = 0.67 | + 0,67 | *
: Escolaridade (a favor) = 0.27 | + 0,27
: Clima (contra) = 0.56 | − 0,56

O dado do clima merece ser lido duas vezes. Sem a piora de chuva e temperatura, o país teria crescido mais de um terço além do que cresceu. Esse custo já está na conta de quem planta, com ou sem seguro.

## A distância entre a fazenda média e a melhor
Um trabalho anterior, do Departamento de Agricultura dos Estados Unidos, mediu a diferença entre produtores brasileiros. De 1985 a 2006, as fazendas mais eficientes ganharam 4,4% de produtividade por ano. A fazenda média ganhou 2,5%. Em 21 anos, a primeira multiplicou o resultado por 2,5. A segunda, por 1,7.

As duas tinham acesso à mesma pesquisa pública. A diferença esteve em adotar.

CTAM|Olá! Li o artigo sobre produtividade no agro e quero organizar os contratos e os custos da fazenda.|Investe em terra de terceiros? Verificamos se o seu contrato protege o que você colocou no solo.

## O contrato pode travar a produtividade
Correção de solo, irrigação e plantio direto levam anos para dar retorno. Quem arrenda por uma safra não corrige o solo, porque o ganho fica com o próximo. Aqui a produtividade deixa de ser assunto só do agrônomo.

Três pontos do contrato rural mudam a decisão de investir:

- **Prazo.** O Estatuto da Terra e o seu regulamento fixam prazos mínimos conforme a atividade. Um prazo compatível com o retorno do investimento vale mais que alguns sacos de desconto.
- **Benfeitorias.** Escreva quais o proprietário autoriza, quem paga e como se calcula a indenização na saída.
- **Preferência.** O arrendatário tem preferência na renovação e na compra, dentro dos prazos da lei. Perder a data é perder o direito.

O passo a passo está em [contrato de arrendamento rural](/artigos/contrato-de-arrendamento-rural-modelo-e-regras/).

AD

### A conta da correção do solo
Um arrendatário gasta R$ 3 mil por hectare para corrigir o solo, com efeito esperado de cinco safras. Em 200 hectares, são R$ 600 mil, ou R$ 120 mil por safra. Se o contrato termina depois da segunda, ele usou R$ 240 mil do investimento e deixou R$ 360 mil na terra do vizinho.

Com o contrato certo, há três saídas. O prazo pode ser de cinco safras. O arrendamento pode ter desconto nos primeiros anos. Ou o proprietário indeniza a parte não usada, com uma tabela que diminui a cada safra. Qualquer uma funciona. O que não funciona é descobrir o problema na hora de devolver a área.

## O que medir na próxima safra
A Conab estima a safra 2025/26 em 361,7 milhões de toneladas de grãos, um recorde. O recorde nacional não paga a conta de ninguém. O número que interessa é o seu custo por saca e por talhão.

1. **Separe o custo por área** Um talhão ruim escondido na média da fazenda consome o lucro dos outros.
2. **Compare com você mesmo** Três safras, mesma cultura, mesmo talhão. É a versão simples da conta do BID.
3. **Reserve um pedaço para testar** Uma área pequena com técnica nova e registro do resultado, antes de mudar a fazenda.
4. **Ponha o clima no orçamento** Seguro, Proagro ou caixa separado. Escolha antes do plantio.
5. **Revise a estrutura** Pessoa física, empresa ou condomínio mudam o imposto e, a partir de março de 2027, o crédito de CBS na compra de insumos.

A aula de 17 de fevereiro trata desse último ponto, com as decisões do produtor rural antes de 1º de março. A inscrição está na [página de aulas](/aulas/). Para a parte de contratos, sucessão e tributos da fazenda, veja a área de [direito rural e agronegócio](/areas-de-atuacao/direito-rural-e-agronegocio/).
""",
 pitch="Revisamos contratos de arrendamento e parceria, estrutura da fazenda e tributos do produtor, em conjunto com o seu contador e o seu agrônomo.",
 msg="Olá! Li o artigo sobre produtividade agropecuária e quero falar sobre a minha fazenda.",
 chamada="Quer investir na terra com o contrato e o imposto resolvidos? A primeira conversa é gratuita e pode ser online.",
 faq=[("O que é produtividade total dos fatores?", "É a comparação entre tudo o que a fazenda produz e tudo o que ela usa, como terra, trabalho, máquinas e insumos. Quando sobe, a fazenda produz mais com os mesmos recursos."),
      ("Quanto a pesquisa pública contribuiu?", "No estudo do BID, 0,67 ponto percentual ao ano entre 1985 e 2017, cerca de 42% do crescimento da produtividade."),
      ("Quem arrenda pode ser indenizado pela correção do solo?", "Depende do que foi autorizado e escrito. Registre no contrato a benfeitoria, o valor e a forma de cálculo na devolução da área.")],
 fontes=[("https://publications.iadb.org/publications/english/document/Total-Factor-Productivity-Growth-in-Brazilian-Agriculture-1985-2017--The-Roles-of-Climate-Change-and-Public-Policy.pdf", "BID, Total Factor Productivity Growth in Brazilian Agriculture 1985-2017"), ("https://ers.usda.gov/amber-waves/2012/september/brazil-s-agricultural-productivity", "USDA, produtividade agropecuária do Brasil"), ("https://www.cnnbrasil.com.br/agro/safra-2025-26-termina-com-colheita-recorde-aponta-conab/", "CNN Brasil, safra 2025/26 segundo a Conab"), (P + "leis/l4504.htm", "Lei 4.504/1964 (Estatuto da Terra)")],
 leia=["contrato-de-arrendamento-rural-modelo-e-regras", "holding-familiar-o-que-e-como-funciona", "sucessao-familiar-desempenho-da-empresa-estudo"]),

dict(slug="pratica-de-gestao-produtividade-estudo-fabricas", area="gestao-administrativa-e-processos", tema="abrir-e-organizar", chip=("tool", "Gestão"), crumb="Gestão e produtividade",
 title="Gestão e produtividade: o teste feito em 28 fábricas",
 h1="Gestão melhora resultado? O teste que comparou 28 fábricas na Índia",
 desc="Pesquisadores sortearam fábricas para receber consultoria de gestão. A produtividade subiu 17% no primeiro ano. Veja o que mudou e o que serve à sua empresa.",
 alt="Quadro de controle com itens marcados ao lado de uma engrenagem", llms="experimento de Bloom e coautores com consultoria de gestão em fábricas indianas: produtividade, defeitos e estoque.",
 curta="melhora, e há um teste com sorteio para mostrar. Em 28 fábricas indianas, as que receberam consultoria tiveram 17% mais produtividade no primeiro ano, com 43% menos defeitos. O que mudou foram rotinas simples: registrar, reunir e decidir com o número na mão.",
 corpo="""
É difícil provar que gestão dá resultado. Empresa bem administrada costuma ter também mais dinheiro, dono mais experiente e produto melhor. Quem compara as duas não sabe o que causou o quê.

Um grupo de economistas, com Nicholas Bloom, de Stanford, resolveu isso com um método comum na medicina. Escolheu fábricas têxteis familiares perto de Mumbai e sorteou quais receberiam cinco meses de consultoria. As outras ficaram para comparação.

GRAF|O que mudou nas fábricas com consultoria|Variação em relação às fábricas de comparação|Bloom, Eifert, Mahajan, McKenzie e Roberts
: Defeitos de qualidade = 43 | 43% menos | *
: Estoque = 21.7 | 21,7% menos
: Produtividade no 1º ano = 17 | 17% a mais | *

FICHA
: Quem fez = Nicholas Bloom, Benn Eifert, Aprajit Mahajan, David McKenzie e John Roberts
: Método = Sorteio de fábricas para receber consultoria, com grupo de comparação
: Onde = 28 fábricas de 17 empresas têxteis familiares na Índia
: Limite = Amostra pequena, de um setor e um país; a versão preliminar do estudo indicava ganho de 11%

## Nada de tecnologia cara
Os consultores não trouxeram máquina nova. Eles acompanharam 38 práticas de rotina, como registrar cada parada, medir defeito por turno, etiquetar o estoque e fazer uma reunião diária curta sobre os números do dia anterior. No começo, as fábricas usavam 25,6% dessas práticas. No fim, 63,4%.

GRAF|Práticas de gestão em uso|Percentual das 38 práticas adotadas nas fábricas com consultoria|Bloom e coautores
: Antes = 25.6 | 25,6%
: Depois = 63.4 | 63,4% | *

A pergunta óbvia é por que ninguém fazia isso antes. Os donos responderam aos pesquisadores que não conheciam a prática ou não acreditavam que valesse a pena. Muitos achavam que a fábrica já era boa.

## O dono costuma errar a própria nota
Esse último ponto aparece em outra pesquisa, ligada à London School of Economics. Quando os gestores deram uma nota para a própria administração, a nota não tinha relação com a produtividade da empresa. Quem ia mal se avaliava tão bem quanto quem ia bem.

É desconfortável, e é útil. A opinião do dono sobre a empresa pesa menos que três números medidos toda semana.

CTAM|Olá! Li o artigo sobre gestão e produtividade e quero organizar os processos da minha empresa.|Quer uma nota de fora? O diagnóstico inicial mostra onde a sua empresa perde tempo e dinheiro.

## Trazendo para uma empresa brasileira
Uma empresa de 15 pessoas não precisa de 38 práticas. Destas cinco, a maioria tem duas:

| Rotina | Como começar | O que ela mostra |
| Registro de falhas | Uma planilha com data, produto, causa e custo | O erro que se repete |
| Reunião diária de dez minutos | Três números: vendas, entregas atrasadas e caixa | O problema no dia, e não no fim do mês |
| Função escrita | Uma página por cargo, com o que decide sozinho | O que só anda com o dono |
| Estoque ou agenda contados | Conferência semanal por amostra | Dinheiro parado e horário vazio |
| Meta com prazo | Uma por área, revista a cada mês | Quem precisa de ajuda |

### Quanto isso vale em reais
Uma oficina com R$ 80 mil de custo mensal e 6% de retrabalho gasta R$ 4.800 por mês refazendo serviço. Se reduzisse os defeitos em 43%, como as fábricas do estudo, deixaria de gastar R$ 2.064 por mês. Em um ano, são quase R$ 25 mil. Talvez a sua redução seja metade disso. Ainda paga o trabalho de anotar.

AD

## Quanto custa a empresa que só anda com o dono
Os pesquisadores notaram que os donos indianos concentravam quase todas as decisões. No Brasil a cena é conhecida. O dono aprova desconto, compra papel, responde cliente e confere nota.

Faça este teste por uma semana. Anote cada interrupção e quanto tempo levou. Suponha que sejam 12 por dia, de 8 minutos. Dá 96 minutos diários e mais de 35 horas por mês. Se a hora dele vale R$ 150, são R$ 5.250 por mês gastos em decisões que uma regra de meia página resolveria.

- **Desconto:** até 5%, o vendedor decide.
- **Compra:** até R$ 500, o responsável da área decide.
- **Reclamação:** até R$ 300 de reparo, o atendimento resolve no dia.

Escreva os seus limites e revise em 60 dias. O valor exato importa menos que a existência da regra.

## O que o estudo não prova
São 17 empresas, de um único setor, em um país com realidade própria. O ganho no Brasil pode ser menor ou maior. Os próprios autores voltaram às fábricas em 2017 e viram que cerca de metade das práticas adotadas tinha sido abandonada. Os motivos mais citados foram a troca de gerente e a falta de tempo do dono. Por isso preferimos começar com poucas e mantê-las.

## Um plano de 90 dias
1. **Primeiro mês, medir** Escolha três números e registre todos os dias. Não corrija nada ainda.
2. **Segundo mês, uma causa** Pegue a falha mais cara e mude o processo que a produz. Escreva o jeito novo em uma página.
3. **Terceiro mês, delegar** Dê a rotina a alguém que não seja o dono, com data de revisão.

Quando a falha vem de função mal definida ou de contrato vago com fornecedor, a solução é jurídica e administrativa ao mesmo tempo. É esse encontro que tratamos em [gestão administrativa e processos](/areas-de-atuacao/gestao-administrativa-e-processos/). Se quiser uma primeira medida agora, responda ao [diagnóstico empresarial](/diagnostico-empresarial/), que tem 16 perguntas.
""",
 pitch="Mapeamos as rotinas da empresa, escolhemos as poucas que mudam o resultado e deixamos processo, função e contrato por escrito, com acompanhamento.",
 msg="Olá! Li o artigo sobre gestão e produtividade e quero organizar a minha empresa.",
 chamada="A sua empresa depende de você para tudo? Conte como é a semana. A primeira conversa é gratuita.",
 faq=[("Consultoria de gestão funciona para empresa pequena?", "O teste mais citado foi feito com empresas familiares de porte médio. Em empresas menores, vale o princípio: poucas rotinas, medidas toda semana, com um responsável."),
      ("Por onde começar a organizar a empresa?", "Pelo registro das falhas durante um mês. Ele mostra qual processo custa mais e evita mudar o que já funciona."),
      ("Quanto tempo leva para aparecer resultado?", "No estudo, as fábricas receberam cinco meses de consultoria, e o ganho de produtividade foi medido no primeiro ano.")],
 fontes=[("https://are.berkeley.edu/~aprajit/DMM.pdf", "Bloom e coautores, Does Management Matter? Evidence from India"), ("https://www.nber.org/papers/w24249", "Bloom e coautores, Do Management Interventions Last? (NBER 24249)"), ("https://cep.lse.ac.uk/pubs/download/occasional/op041.pdf", "Bloom e coautores, Management Practice and Productivity (LSE)")],
 leia=["preco-ou-volume-1-por-cento-lucro-operacional", "trabalho-hibrido-estudo-1612-funcionarios", "pro-labore-o-que-e-como-calcular"]),

dict(slug="sucessao-familiar-desempenho-da-empresa-estudo", area="holding-e-sucessao", tema="socios-e-sucessao", chip=("consult", "Sucessão"), crumb="Sucessão e desempenho",
 title="Sucessão familiar: o que 5.334 empresas mostram",
 h1="Filho ou executivo? O que 5.334 sucessões mostram sobre o resultado",
 desc="Na Dinamarca, a troca do fundador por um parente reduziu o retorno da empresa em ao menos 4 pontos. Entenda o estudo e como preparar a sua sucessão.",
 alt="Duas cadeiras de comando ligadas por uma chave que passa de uma para outra", llms="estudo de Bennedsen e coautores sobre 5.334 sucessões na Dinamarca e a leitura para holding, protocolo familiar e gestão.",
 curta="no estudo dinamarquês, passar o comando para um parente reduziu o retorno sobre os ativos em pelo menos 4 pontos percentuais. O resultado não condena o herdeiro. Ele condena a escolha feita só pelo sobrenome. Separe quem será dono de quem vai administrar e decida isso com critério escrito.",
 corpo="""
A empresa do pai vai bem e os filhos trabalham nela. Um deve assumir? A resposta costuma vir do coração, da ordem de nascimento ou de uma doença que ninguém esperava.

Quatro economistas quiseram saber o que acontece com o resultado depois da troca. O problema era o mesmo de sempre. Família pode entregar a empresa ao filho quando ela vai bem e chamar alguém de fora quando vai mal, ou o contrário. Comparar os dois grupos enganaria.

## A saída foi olhar o primeiro filho
Eles usaram um fato que a família não controla: o sexo do primeiro filho do dono que saía. Quando era homem, a chance de o comando ficar na família era de 39%. Quando era mulher, 29,4%. O dado diz bastante sobre os costumes da época. Para a estatística, funciona como um sorteio, porque o sexo do bebê não depende da saúde da empresa.

GRAF|A sucessão ficava na família conforme o primeiro filho|Percentual de sucessões familiares na Dinamarca, 1994 a 2002|Bennedsen, Nielsen, Pérez-González e Wolfenzon
: Primeiro filho homem = 39 | 39,0% | *
: Primeira filha mulher = 29.4 | 29,4%
: Todas as empresas = 33.3 | 33,3%

Com esse método, a passagem para um parente derrubou o retorno operacional sobre os ativos em pelo menos quatro pontos percentuais. A comparação simples, sem o sorteio natural, mostrava só 1,4 ponto. A comparação simples escondia boa parte do custo.

FICHA
: Quem fez = Morten Bennedsen, Kasper Nielsen, Francisco Pérez-González e Daniel Wolfenzon
: Base = 5.334 trocas de comando em empresas dinamarquesas, de 1994 a 2002
: Resultado = Queda de pelo menos 4 pontos no retorno sobre ativos após sucessão familiar
: Limite = Dinamarca, há mais de 20 anos; mostra a média, e há sucessores da família com ótimo resultado

## Onde a perda foi maior
A diferença cresceu em setores que mudavam rápido, com mão de obra qualificada e em empresas maiores. Faz sentido. Quanto mais o negócio depende de decisão técnica, mais caro fica escolher o comando entre três ou quatro pessoas.

Num comércio estável, com o filho dentro da loja há quinze anos, o risco é menor. O estudo fala da média, e a sua família não é a média de ninguém.

### Em dinheiro
Uma empresa com R$ 5 milhões em ativos e retorno de 12% gera R$ 600 mil por ano. Com quatro pontos a menos, gera R$ 400 mil. A diferença de R$ 200 mil por ano pagaria um bom diretor contratado.

CTAM|Olá! Li o artigo sobre sucessão familiar e quero conversar sobre a passagem de comando na minha empresa.|A sucessão ainda está só na cabeça do fundador? Ajudamos a transformá-la em regras escritas, com a família na mesma mesa.

## Dono e administrador são cargos diferentes
O herdeiro tem direito à herança. O cargo de administrador não faz parte dela. Boa parte dos conflitos nasce de tratar os dois como um pacote.

| Decisão | Pergunta | Onde se registra |
| Propriedade | Quem recebe quotas, quando e com que proteção? | Holding, doação com reserva de usufruto, testamento |
| Comando | Quem administra, com que metas e por quanto tempo? | Contrato social, contrato de gestão |
| Convivência | Quem da família pode trabalhar na empresa e com que salário? | Protocolo familiar |
| Saída | Como um herdeiro vende a parte dele? | Acordo de sócios, com fórmula de preço |

A [holding familiar](/artigos/holding-familiar-o-que-e-como-funciona/) resolve a primeira linha. Ela não escolhe um bom administrador. As outras três precisam de regra própria.

AD

## Três formas de organizar o comando
Entre entregar tudo ao filho e contratar alguém de fora, há um meio-termo que muita família não considera.

| Modelo | Quando costuma servir | O cuidado |
| Herdeiro na administração | Há alguém preparado, que quer o cargo e já foi testado | Meta e avaliação iguais às de um executivo |
| Executivo contratado | Ninguém da família tem o perfil ou há disputa entre irmãos | Limites de poder no contrato e família no conselho |
| Transição mista | O herdeiro promete, mas ainda não está pronto | Prazo definido e critério de saída do executivo |

O segundo modelo assusta por causa do salário. Compare com os R$ 200 mil por ano do exemplo. E o terceiro só dá certo se o fundador deixar de decidir por fora. Quando o funcionário aprende que basta ligar para o antigo dono, o novo comando acabou.

## Só 30% têm as regras escritas
A PwC ouviu 1.325 empresas familiares em 62 territórios entre abril e junho de 2025. Só 30% disseram ter protocolo familiar. As outras contam com a boa vontade de pessoas que, na hora da decisão, estarão de luto ou em disputa.

## Um roteiro de dois anos
1. **Nos primeiros três meses, descreva o cargo** O que o fundador faz, decide e assina. A lista costuma ser maior do que ele imagina.
2. **Até o sexto mês, defina o critério** Formação, experiência fora da empresa, resultado mínimo. O critério vale para parente e para quem vem do mercado.
3. **No primeiro ano, teste** O candidato assume uma unidade ou uma área, com meta. Avalie com alguém de fora da família.
4. **No segundo ano, transfira por etapas** Primeiro a operação, depois o banco, por último o voto de desempate.
5. **Escreva o plano para a emergência** Quem assina amanhã, se o fundador não puder? Essa resposta não pode esperar dois anos.

Um conselho com ao menos um membro de fora ajuda a dizer o que a família evita. Se a sua empresa ainda não tem acordo entre os sócios, comece por ele, em [holding e sucessão](/areas-de-atuacao/holding-e-sucessao/).
""",
 pitch="Organizamos a sucessão nas duas partes: a propriedade, com holding, doação e acordo de sócios, e o comando, com critérios, metas e etapas por escrito.",
 msg="Olá! Li o artigo sobre sucessão familiar e quero preparar a sucessão da minha empresa.",
 chamada="Prefere decidir a sucessão com calma, antes que alguém precise decidir às pressas? A primeira conversa é gratuita.",
 faq=[("O estudo prova que filho não deve assumir a empresa?", "Não. Ele mostra uma queda média quando a escolha fica restrita à família. Um herdeiro preparado e avaliado pelo mesmo critério de um executivo pode ser a melhor opção."),
      ("O que é protocolo familiar?", "É um documento em que a família define quem pode trabalhar na empresa, como se escolhe o comando, como se distribui lucro e como se resolve um conflito."),
      ("Holding resolve a sucessão?", "Resolve a transferência das quotas e parte dos impostos e do inventário. A escolha de quem administra precisa de regras próprias.")],
 fontes=[("https://www.nber.org/papers/w12356", "Bennedsen e coautores, Inside the Family Firm (NBER 12356)"), ("https://www.pwc.com.br/pt/estudos/setores-atividades/empresas-familiares/2026/fbs-2026_pesquisa-global-empresas-familiares.pdf", "PwC, Pesquisa Global de Empresas Familiares")],
 leia=["holding-familiar-o-que-e-como-funciona", "saida-de-socio-como-calcular-haveres", "origem-da-sociedade-limitada-ltda-no-brasil"]),

dict(slug="custo-de-vazamento-de-dados-brasil-2026", area="lgpd-e-compliance", tema="marca-software-e-dados", chip=("tool", "LGPD"), crumb="Custo do vazamento de dados",
 title="Custo de um vazamento de dados no Brasil em 2026",
 h1="Um vazamento de dados custa R$ 7,44 milhões no Brasil. E na sua empresa?",
 desc="A pesquisa da IBM calcula em R$ 7,44 milhões o custo médio de um vazamento no Brasil. Veja o que entra na conta e como estimar o valor na sua empresa.",
 alt="Cadeado aberto com documentos saindo e um cifrão", llms="relatório da IBM sobre custo de violação de dados no Brasil em 2026, por setor, e estimativa para empresas menores.",
 curta="a média de 2026 no Brasil foi de R$ 7,44 milhões por incidente, 3,5% acima de 2025. O número vem de 42 organizações e não serve direto para a pequena empresa. O que serve é a lista de gastos: parar de vender, descobrir o que vazou, avisar as pessoas e responder a reclamações.",
 corpo="""
R$ 7,44 milhões. É o custo médio de uma violação de dados no Brasil em 2026, segundo a pesquisa anual da IBM. O valor subiu 3,5% sobre os R$ 7,19 milhões do ano anterior.

Se a sua empresa fatura R$ 200 mil por mês, esse número parece de outro planeta. Em parte, é mesmo. Só que ele esconde uma informação útil para qualquer tamanho.

GRAF|Saúde paga a conta mais alta|Custo médio por violação no Brasil, em milhões de reais, 2026|IBM, Cost of a Data Breach, dados do Brasil
: Saúde = 12.55 | R$ 12,55 mi | *
: Tecnologia = 8.96 | R$ 8,96 mi
: Serviços = 8.63 | R$ 8,63 mi
: Média do Brasil = 7.44 | R$ 7,44 mi

FICHA
: Quem fez = IBM, relatório anual sobre o custo de violações de dados
: Base = 602 organizações no mundo, das quais 42 no Brasil
: Período = Incidentes de março de 2025 a fevereiro de 2026
: Limite = Amostra pequena no Brasil, formada por organizações que tiveram incidentes grandes; não representa a pequena empresa

## O que encarece e o que barateia
Dois achados da pesquisa interessam mais que a média. O primeiro é o sistema que ninguém autorizou. Quando a equipe usa programas e contas por fora do controle da empresa, o custo médio aumenta R$ 720,3 mil. É a planilha de clientes no e-mail pessoal ou o arquivo colado num site de inteligência artificial.

O segundo joga a favor. Organizações que usavam automação e inteligência artificial na segurança tiveram custo cerca de 30% menor. Elas descobriram antes.

## A conta da empresa pequena
A pequena empresa raramente recebe multa milionária. Ela perde dias. Tome uma clínica com R$ 200 mil de faturamento mensal, 22 dias úteis e um sistema bloqueado por quatro dias:

| Gasto | Como estimar | Valor no exemplo |
| Dias parados | 4 dias de faturamento | R$ 36.364 |
| Técnico para recuperar | 40 horas a R$ 250 | R$ 10.000 |
| Aviso e atendimento aos pacientes | 60 horas da equipe a R$ 40 | R$ 2.400 |
| Orientação jurídica e registro | Contratada às pressas | R$ 8.000 |
| Clientes que não voltam | 2% do faturamento de um ano | R$ 48.000 |
| Total | | R$ 104.764 |

Os valores são hipóteses nossas, para você trocar pelos seus. Repare que quase metade do prejuízo vem depois do conserto, quando o cliente escolhe outra clínica.

CTAM|Olá! Li o artigo sobre o custo de vazamento de dados e quero revisar a proteção de dados da minha empresa.|Sabe quem, na sua empresa, tem acesso ao cadastro inteiro de clientes? É a primeira pergunta do nosso levantamento.

## O prazo é de três dias úteis
Quando o incidente pode causar risco ou dano relevante às pessoas, a empresa avisa a Autoridade Nacional de Proteção de Dados e os titulares em três dias úteis. O prazo está na Resolução 15/2024 da ANPD e conta em dobro para agentes de pequeno porte.

Três dias passam depressa quando ninguém sabe onde estão os dados. O roteiro completo está em [vazamento de dados: o que fazer](/artigos/vazamento-de-dados-o-que-fazer-lgpd/).

AD

## Cinco medidas que cabem no mês
1. **Liste onde os dados estão** Sistema, planilha, WhatsApp, papel, contador, agência de marketing. Uma tarde resolve a primeira versão.
2. **Tire acessos** Quem saiu da empresa e quem mudou de função. É a medida mais barata da lista.
3. **Ative a verificação em duas etapas** Comece pelo e-mail e pelo banco.
4. **Teste a cópia de segurança** Cópia que nunca foi restaurada é uma esperança. Restaure um arquivo e marque quanto tempo levou.
5. **Escreva a regra da inteligência artificial** Quais ferramentas a equipe pode usar e que dado nunca entra nelas.

## Vale contratar seguro?
O seguro para riscos digitais pode pagar a investigação técnica, a recuperação do sistema, a defesa e parte da perda de faturamento. Para uma clínica, um escritório contábil ou uma loja virtual, merece ao menos uma cotação. Antes de assinar, leia quatro pontos:

- **Carência de interrupção.** Se a cobertura começa depois de 12 ou 24 horas de sistema parado, as primeiras horas são suas.
- **Franquia.** Uma franquia de R$ 30 mil cobre pouco num prejuízo de R$ 104 mil.
- **Condições de segurança.** A seguradora pode exigir cópia de segurança e verificação em duas etapas. Sem elas, pode negar o pagamento.
- **Golpe do pagamento.** Transferência feita por engano a um falso fornecedor nem sempre está coberta.

Adote primeiro as medidas da lista acima. Depois, cote a apólice.

## O contrato com quem guarda os dados por você
Boa parte dos vazamentos começa no fornecedor. O sistema de gestão, a agência e o escritório de cobrança guardam o cadastro dos seus clientes. A LGPD permite responsabilizar quem decide sobre os dados e também quem apenas os trata. Peça no contrato:

- aviso de incidente em 24 horas, para sobrar prazo para você;
- lista de quem mais recebe os dados;
- devolução ou exclusão no fim do contrato;
- divisão da responsabilidade e, se possível, seguro.

Na nossa avaliação, esse contrato protege mais a pequena empresa do que uma política de privacidade de vinte páginas que ninguém leu. Veja como tratamos o tema em [LGPD e compliance](/areas-de-atuacao/lgpd-e-compliance/).
""",
 pitch="Mapeamos os dados que a empresa guarda, revisamos os contratos com fornecedores e deixamos um plano de resposta com nomes, telefones e prazos.",
 msg="Olá! Li o artigo sobre o custo de um vazamento e quero organizar a LGPD na minha empresa.",
 chamada="Quer estimar quanto quatro dias parados custariam na sua empresa? Fazemos essa conta na primeira conversa, sem custo.",
 faq=[("Quanto custa um vazamento de dados no Brasil?", "A média foi de R$ 7,44 milhões em 2026, segundo a IBM, com 42 organizações brasileiras na amostra. Em empresas pequenas, os maiores gastos são os dias parados e a perda de clientes."),
      ("Toda empresa precisa avisar a ANPD?", "Precisa quando o incidente pode trazer risco ou dano relevante às pessoas. O prazo é de três dias úteis, em dobro para agentes de pequeno porte. O registro interno deve ser feito em qualquer caso."),
      ("Sou responsável se o vazamento foi no meu fornecedor?", "Pode ser. A LGPD alcança quem decide sobre o uso dos dados e quem os trata em nome dele. O contrato define como o prejuízo é dividido entre as empresas.")],
 fontes=[("https://www.ibm.com/br-pt/reports/data-breach?model=1", "IBM, Relatório do custo das violações de dados de 2026"), ("https://canaltech.com.br/seguranca/custo-de-violacao-de-dados-bate-recorde-no-brasil-e-chega-a-r-744-milhoes/", "Canaltech, resultados do Brasil"), LGPD, ("https://www.legisweb.com.br/legislacao/?id=458235", "Resolução CD/ANPD 15/2024")],
 leia=["vazamento-de-dados-o-que-fazer-lgpd", "assumir-o-erro-reduz-processos-estudo-michigan", "tempo-para-cobrar-contrato-na-justica-por-estado"]),

dict(slug="vender-para-o-governo-faz-empresa-crescer-estudo", area="licitacoes-e-contratos-publicos", tema="prestadores-de-servicos", chip=("tool", "Licitações"), crumb="Vender para o governo",
 title="Vender para o governo faz a empresa crescer? O estudo",
 h1="Vender para o governo faz a empresa crescer? O que 42 mil empresas mostram",
 desc="Pesquisa com pregões eletrônicos do Brasil mostra que a empresa vencedora cresce mais e volta a vencer. Veja os números e como disputar a primeira licitação.",
 alt="Prédio público, martelo de pregão e gráfico em alta", llms="estudo de Ferraz, Finan e Szerman (NBER) sobre o efeito de vencer pregões no crescimento de empresas brasileiras.",
 curta="sim, segundo o maior estudo já feito com pregões brasileiros. A empresa que vence cresce 2,2 pontos percentuais a mais em empregos no trimestre, e o efeito dura mais de dois anos. Quem vence uma vez também passa a disputar mais. O risco está no caixa, porque o governo paga depois.",
 corpo="""
Muita empresa pequena acha que licitação é assunto para gente grande ou para quem conhece alguém. Três economistas testaram o que acontece com quem vence, usando os registros de pregões eletrônicos do governo federal de 2004 a 2010.

A ideia deles foi esperta. No pregão, algumas disputas terminam com diferença de centavos. Quem ficou em primeiro e quem ficou em segundo eram, na prática, empresas iguais. O que acontece depois com uma e com outra mostra o efeito do contrato.

GRAF|Vencer quase dobra o ritmo de contratação|Crescimento do emprego no trimestre|Ferraz, Finan e Szerman, NBER
: Ritmo médio das empresas = 2.4 | 2,4%
: Com a vitória no pregão = 4.6 | 4,6% | *

O ganho é de 2,2 pontos percentuais sobre uma base de 2,4%. E não desaparece quando o contrato acaba. Os autores ainda encontraram efeito nove trimestres depois.

FICHA
: Quem fez = Claudio Ferraz, Frederico Finan e Dimitri Szerman, em trabalho do National Bureau of Economic Research
: Base = Cerca de 42.400 empresas em pregões eletrônicos federais, de 2004 a 2010
: Método = Comparação entre vencedores e segundos colocados em disputas apertadas
: Limite = Mede emprego, e não lucro; as regras de licitação mudaram desde então, com a Lei 14.133/2021

## Quem vence volta a disputar
Nos três meses seguintes, a empresa vencedora participa de cerca de 40% mais pregões que a segunda colocada. Um ano depois, a diferença ainda é de 20%. A primeira vitória ensina a ler edital, organiza as certidões e mostra que o sistema funciona.

Outro dado diz de onde vieram os contratados. Das novas vagas, 93% foram ocupadas por pessoas que estavam desempregadas, na informalidade ou fora do mercado. Quase todo o crescimento trouxe gente de fora do emprego formal.

## O mercado hoje
Micro e pequenas empresas venderam cerca de R$ 60 bilhões ao poder público em 2024. Em 2025, segundo o Sebrae, foram cerca de R$ 106 bilhões, 77% a mais.

GRAF|Compras públicas de micro e pequenas empresas|Valor contratado no ano, em bilhões de reais|Agência Sebrae
: 2024 = 60 | R$ 60 bi
: 2025 = 106 | R$ 106 bi | *

CTAM|Olá! Li o artigo sobre vender para o governo e quero avaliar se a minha empresa pode disputar licitações.|Quer saber quais compras públicas combinam com o que a sua empresa vende? Envie a sua atividade e a sua cidade.

## A conta que falta no estudo
O artigo mede emprego. Para o dono, a pergunta é se sobra dinheiro. Considere um contrato de R$ 50 mil por mês com margem de 12% e pagamento 45 dias depois da nota.

| Item | Valor |
| Lucro previsto por mês | R$ 6.000 |
| Capital parado, um mês e meio de custos | R$ 66.000 |
| Custo desse dinheiro a 2% ao mês | R$ 1.320 |
| Lucro que resta por mês | R$ 4.680 |

O contrato continua bom. Mas quem não tem R$ 66 mil disponíveis entrega o primeiro mês e trava no segundo. Se tivéssemos de escolher uma linha da tabela para conferir antes do lance, seria essa.

AD

## Como disputar a primeira
1. **Escolha uma compra pequena e perto** A dispensa eletrônica da prefeitura tem menos exigência e ensina o caminho.
2. **Leia o fim do edital antes do começo** Prazo de entrega, multa e forma de pagamento ficam nos anexos e decidem se o negócio presta.
3. **Calcule o preço mínimo e não passe dele** No calor da disputa, alguns centavos viram prejuízo de doze meses.
4. **Deixe as certidões em dia** Empresa pequena tem prazo extra para regularizar a parte fiscal e trabalhista, mas precisa apresentar o documento mesmo vencido.
5. **Use a preferência** A proposta da pequena empresa até 10% acima da melhor é considerada empate. No pregão, até 5%.
6. **Guarde prova de tudo** Entrega, ordem de serviço, mensagem do fiscal. O reajuste e a cobrança de atraso dependem disso.

O detalhe de cada etapa está em [como participar de licitação](/artigos/como-participar-de-licitacao-mei-pequena-empresa/).

## O contrato que perde valor no segundo ano
Um contrato de 24 meses assinado com margem de 12% não aguenta uma alta de 8% nos custos sem correção. A lei prevê dois remédios, e muita empresa confunde um com o outro.

| | Reajuste | Reequilíbrio |
| Para que serve | Repor a inflação | Corrigir um fato fora do previsto |
| Quando | A cada 12 meses, pelo índice do contrato | A qualquer tempo, quando o fato acontece |
| O que apresentar | Pedido com o índice | Planilha antes e depois, notas e a prova do fato |

No contrato do exemplo, com R$ 44 mil de custo mensal, 8% de alta tiram R$ 3.520 dos R$ 6 mil de lucro. Peça na data. Prorrogar o contrato sem ressalvar o reajuste pode levar o órgão a alegar que a empresa abriu mão dele.

## Quando recusar
Se o edital pede atestado que só uma empresa tem, se o preço estimado não cobre o seu custo ou se o órgão tem histórico de atraso, siga em frente. Também é possível impugnar o edital. O prazo é curto, até três dias úteis antes da abertura das propostas.

Contrato público também muda no meio do caminho. A entrada da CBS em março de 2027 pode dar direito a rever o preço, desde que a empresa peça e mostre a conta. Acompanhamos esse pedido em [licitações e contratos públicos](/areas-de-atuacao/licitacoes-e-contratos-publicos/).
""",
 pitch="Lemos o edital, calculamos o preço mínimo e o capital necessário, preparamos os documentos e acompanhamos recurso, execução e reajuste.",
 msg="Olá! Li o artigo sobre vender para o governo e quero preparar a minha empresa para licitações.",
 chamada="Encontrou um edital e está em dúvida? Envie o link. A primeira conversa é gratuita.",
 faq=[("Vencer licitação faz a empresa crescer?", "No estudo com pregões federais de 2004 a 2010, a vencedora cresceu 2,2 pontos percentuais a mais em emprego no trimestre, com efeito por pelo menos nove trimestres."),
      ("Empresa pequena tem vantagem?", "Tem. Há preferência no empate, prazo extra para regularizar certidão fiscal e trabalhista e compras exclusivas para micro e pequenas empresas."),
      ("Qual é o maior risco?", "O caixa. A empresa paga fornecedor e folha antes de receber. Calcule o capital necessário para pelo menos 45 dias de operação.")],
 fontes=[("https://www.nber.org/papers/w21219", "Ferraz, Finan e Szerman, Procuring Firm Growth (NBER 21219)"), ("https://agenciasebrae.com.br/?p=40406", "Agência Sebrae, compras públicas de pequenos negócios"), LIC, LC123],
 leia=["como-participar-de-licitacao-mei-pequena-empresa", "financiamento-ou-capital-de-giro-custo-total", "preco-ou-volume-1-por-cento-lucro-operacional"]),

dict(slug="primeira-marca-registrada-bass-valor-da-marca", area="marcas-e-propriedade-intelectual", tema="marca-software-e-dados", chip=("consult", "Marcas"), crumb="Valor da marca registrada",
 title="A marca nº 1 do Reino Unido e o valor do registro",
 h1="A marca registrada em 1876 que continua válida, e o que ela ensina",
 desc="O triângulo vermelho da cervejaria Bass foi a primeira marca registrada do Reino Unido, em 1876. Dados europeus mostram quanto vale ter marca registrada hoje.",
 alt="Selo com triângulo vermelho e a inscrição número 1", llms="história da marca Bass (1876) e estudo EPO/EUIPO 2025 sobre receita de empresas com propriedade intelectual.",
 curta="a marca nº 1 do Reino Unido, da cervejaria Bass, foi registrada em 1876 e ainda vale. Na Europa, pequenas e médias empresas com marca registrada têm receita por empregado 47% maior. Isso não prova que o registro causa a receita, mas mostra que quem cresce costuma registrar.",
 corpo="""
O registro de marcas do Reino Unido começou a funcionar em 1º de janeiro de 1876. Conta a tradição que um funcionário da cervejaria Bass passou a noite de Ano-Novo na porta da repartição para ser o primeiro da fila. O que está documentado é o resultado: o triângulo vermelho da Bass é a marca número 1.

Ela continua válida, 150 anos depois.

FOTO|bass

Em 1882, Édouard Manet pintou Um bar no Folies-Bergère, uma das telas mais conhecidas do século 19. No balcão, ao lado do champanhe, há garrafas com um triângulo vermelho no rótulo. Quem conhecia a cerveja reconhecia de longe, sem ler o nome. Uma marca boa faz exatamente isso.

## Quanto vale uma marca registrada
O Escritório Europeu de Patentes e o Escritório de Propriedade Intelectual da União Europeia compararam 119 mil empresas. O estudo, de 2025, cruza os registros de cada uma com a receita por empregado.

GRAF|Empresas com marca registrada faturam mais por pessoa|Receita anual por empregado, empresas de todos os portes, média de 2019 a 2022|EPO e EUIPO, 2025
: Com marca registrada = 181.56 | € 181,6 mil | *
: Sem nenhum registro = 147.23 | € 147,2 mil

FICHA
: Quem fez = Escritório Europeu de Patentes (EPO) e EUIPO, relatório de 2025
: Base = 119 mil empresas europeias
: Resultado = Receita por empregado 41% maior em quem tem algum registro; nas pequenas e médias com marca, 47%
: Limite = Mostra associação. Os autores não afirmam que o registro causa a receita maior. O gráfico traz a média simples; os percentuais já descontam país, setor e porte

A diferença é maior nas pequenas e médias do que nas grandes, em que ela fica em 16%. Mesmo assim, só 9,2% das pequenas e médias europeias tinham marca registrada.

Nossa leitura é modesta. Registrar não aumenta venda. Empresa que investe em nome, produto e cliente tem mais a perder, e por isso protege. Se você já investe em anúncio, fachada e embalagem, está no grupo que deveria registrar.

CTAM|Olá! Li o artigo sobre marcas e quero saber se o nome da minha empresa pode ser registrado.|Quer saber se o seu nome está livre? Fazemos a busca antes do pedido e dizemos qual é o risco.

## Quanto custa não ter
Imagine uma loja que usa o nome há seis anos, com 12 mil seguidores e duas unidades. Um concorrente de outra cidade registra o mesmo nome no INPI e envia uma notificação. Trocar significa:

| Item | Estimativa |
| Fachadas e letreiros de duas unidades | R$ 16.000 |
| Embalagens e uniformes | R$ 9.000 |
| Site, domínio e identidade visual | R$ 8.000 |
| Anúncios para avisar os clientes | R$ 12.000 |
| Total, sem contar as vendas perdidas | R$ 45.000 |

Os valores são hipótese nossa, para dar ordem de grandeza. Quem usava antes e de boa-fé pode ter direito de preferência, mas precisa provar o uso e agir no prazo. É mais caro e mais incerto que o registro.

AD

## Marca registrada pode gerar receita própria
Com o registro, a marca vira um bem que se vende, se licencia e se dá em garantia. É a parte que mais interessa a quem quer crescer sem abrir todas as lojas com dinheiro próprio.

Uma conta de exemplo: uma empresa licencia o nome para quatro lojas de terceiros, que faturam R$ 60 mil por mês cada uma. Com royalty de 5%, recebe R$ 12 mil por mês, ou R$ 144 mil por ano. Se o sistema inclui método, treinamento e uso da marca, provavelmente é franquia, e a lei exige entregar um documento de oferta antes de assinar.

Sem registro, ou ao menos sem o pedido, esse contrato nasce frágil. O licenciado pagaria pelo direito de usar um nome que outra pessoa pode tomar. Na venda da empresa ocorre o mesmo: o comprador desconta do preço aquilo que o vendedor não consegue provar que é dele.

## O que a história da Bass ensina sobre o pedido
O triângulo era simples, diferente e usado em todo barril. Esses três pontos ainda orientam uma boa marca.

- **Nome que descreve o produto protege pouco.** Expressões comuns do ramo, sozinhas, não ficam reservadas a uma empresa.
- **Símbolo ajuda.** Quando o nome é comum, a figura registrada junto dá mais força.
- **Uso constante conta.** No Brasil, a marca sem uso por cinco anos pode ser cancelada a pedido de um interessado. Guarde notas, fotos e anúncios com data.
- **O registro vence.** São dez anos, renováveis quantas vezes você quiser. Foi assim que a marca número 1 chegou até aqui.

## Antes de pedir
1. **Busque no INPI** O nome exato, a pronúncia parecida e a tradução.
2. **Defina a classe** A marca protege o ramo indicado. Quem vende roupa e abre um café precisa pensar nas duas.
3. **Escolha o titular** Pessoa física, empresa ou holding. Isso muda a sucessão, a venda e a entrada de sócio.
4. **Acompanhe as publicações** Perder o prazo de resposta arquiva o pedido.

O procedimento, com prazos e taxas, está em [registro de marca no INPI](/artigos/registro-de-marca-no-inpi-passo-a-passo/). Para franquia, software e contratos de licença, veja [marcas e propriedade intelectual](/areas-de-atuacao/marcas-e-propriedade-intelectual/).
""",
 pitch="Pesquisamos o nome, definimos classe e titular, fazemos o pedido e acompanhamos cada publicação até o certificado.",
 msg="Olá! Li o artigo sobre a primeira marca registrada e quero registrar a marca da minha empresa.",
 chamada="A sua marca ainda não está registrada? Envie o nome e o ramo. A primeira conversa é gratuita.",
 faq=[("Qual foi a primeira marca registrada do Reino Unido?", "O triângulo vermelho da cervejaria Bass, registrado em 1º de janeiro de 1876. O registro continua válido."),
      ("Registrar marca aumenta o faturamento?", "Não há prova disso. O estudo europeu mostra que empresas com marca registrada têm receita por empregado maior, mas as que crescem também registram mais."),
      ("Quanto tempo dura o registro no Brasil?", "Dez anos, contados da concessão, renováveis por períodos iguais.")],
 fontes=[("https://link.epo.org/web/publications/studies/en-ipr-performance-study-executive-summary.pdf", "EPO e EUIPO, direitos de propriedade intelectual e desempenho das empresas (2025)"), ("https://ipo.blog.gov.uk/2026/01/08/the-red-triangle-that-made-history-celebrating-150-years-of-uk-trade-mark-no-1", "UK Intellectual Property Office, 150 anos da marca nº 1"), LPI],
 leia=["registro-de-marca-no-inpi-passo-a-passo", "origem-da-sociedade-limitada-ltda-no-brasil", "custo-de-vazamento-de-dados-brasil-2026"]),

dict(slug="controle-de-aluguel-sao-francisco-efeitos", area="negocios-imobiliarios", tema="imoveis", chip=("preco", "Imobiliário"), crumb="Controle de aluguel",
 title="Controle de aluguel: o que São Francisco mostrou",
 h1="Controle de aluguel em São Francisco: quem ganhou e quem pagou a conta",
 desc="Uma lei de 1994 protegeu inquilinos em São Francisco e reduziu a oferta de imóveis em 15%. O estudo ajuda proprietários, imobiliárias e lojistas a decidir.",
 alt="Fila de casas vitorianas com placa de aluguel", llms="estudo de Diamond, McQuade e Qian sobre controle de aluguel em São Francisco e a leitura para contratos de locação no Brasil.",
 curta="a lei protegeu quem já morava no imóvel, que ganhou estabilidade. Os proprietários reagiram vendendo ou reformando, a oferta desses imóveis caiu 15% e o aluguel da cidade subiu 5,1%. No Brasil, o valor do aluguel é livre, e a segurança dos dois lados depende do contrato.",
 corpo="""
Em 1994, os eleitores de São Francisco estenderam o controle de aluguel a prédios pequenos, de até quatro unidades. Havia um corte por data: a regra valia para os construídos até 1979. O vizinho erguido em 1980 ficou de fora.

FOTO|sao-francisco

Para um economista, isso é um presente. Imóveis quase iguais, na mesma rua, com regras diferentes. Rebecca Diamond, Tim McQuade e Franklin Qian, então em Stanford, acompanharam os dois grupos por anos.

GRAF|O que mudou com a lei|Efeito medido nos imóveis alcançados e na cidade|Diamond, McQuade e Qian
: Chance maior de o inquilino permanecer = 20 | 20% | *
: Queda na oferta de imóveis alcançados = 15 | 15%
: Alta do aluguel na cidade = 5.1 | 5,1%

FICHA
: Quem fez = Rebecca Diamond, Tim McQuade e Franklin Qian, da Universidade Stanford
: Método = Comparação entre prédios pequenos construídos até 1979 e logo depois
: Onde = São Francisco, Estados Unidos, com a mudança de 1994
: Limite = Uma cidade com pouco terreno e renda alta; em outros mercados o efeito pode ser menor

## A lei funcionou para quem já estava dentro
O inquilino protegido ficou cerca de 20% mais no mesmo endereço. Para uma família com filho na escola do bairro ou para um idoso, isso tem um valor que a estatística capta mal. Os autores calculam o benefício em torno de US$ 2,9 bilhões.

A conta veio de outro lado. Parte dos proprietários transformou o prédio em condomínio, vendeu para quem ia morar ou demoliu e construiu de novo, porque o imóvel novo escapava da regra. Com menos unidades para alugar, o aluguel da cidade subiu 5,1%. O custo para os inquilinos seguintes foi quase igual ao ganho dos primeiros, também perto de US$ 2,9 bilhões.

Achamos o estudo honesto justamente por isso. Ele não diz que proteger inquilino é errado. Diz quem pagou, e foi quem ainda procurava casa.

CTAM|Olá! Li o artigo sobre controle de aluguel e quero revisar um contrato de locação.|Tem imóvel alugado ou depende de um ponto comercial? Revisamos o contrato antes da próxima renovação.

## Como é no Brasil
A Lei do Inquilinato deixa o valor do aluguel livre na contratação e permite reajuste anual por índice. A proteção vem por outros caminhos:

| Situação | O que a lei prevê |
| Aluguel fora do valor de mercado | Depois de três anos, locador ou locatário pode pedir revisão na Justiça |
| Moradia com contrato de 30 meses ou mais | O locador pode pedir o imóvel no fim do prazo, sem justificar |
| Moradia com prazo menor | A retomada fica restrita a hipóteses da lei até completar cinco anos |
| Loja com contrato escrito somando cinco anos | O lojista pode exigir a renovação, se explora o mesmo ramo há três |
| Contrato assinado e registrado | O comprador do imóvel respeita o prazo, se houver cláusula de vigência |

Repare na segunda linha. O contrato residencial de 12 meses, que muita gente assina por costume, prende o proprietário por muito mais tempo que o de 30.

AD

## Um exemplo para o lojista
Uma loja paga R$ 8 mil de aluguel e investiu R$ 180 mil em reforma. O contrato é de três anos, renovado uma vez. Somando, passa de cinco, e o direito à renovação existe. Mas a ação precisa ser proposta entre um ano e seis meses antes do fim do contrato. Quem procura ajuda a cinco meses do vencimento já perdeu o prazo, e a reforma fica com o dono do imóvel.

Para o proprietário, o caminho é parecido. Aluguel que ficou 25% abaixo do mercado custa, num contrato de R$ 6 mil, R$ 2 mil por mês. Em um ano, são R$ 24 mil. Uma proposta bem fundamentada, com três imóveis comparáveis, costuma resolver antes da revisional.

### E quando alguém sai antes do prazo
O inquilino pode devolver o imóvel antes do fim, pagando a multa combinada, proporcional ao tempo que falta. Num contrato de 30 meses com multa de três aluguéis, quem sai no 12º mês deve três multiplicado por 18 e dividido por 30. São 1,8 aluguel. Com aluguel de R$ 3 mil, a multa cai de R$ 9 mil para R$ 5.400.

O proprietário não tem a mesma liberdade. Durante o prazo contratado, ele em regra não pode pedir o imóvel de volta, salvo por acordo, infração ou falta de pagamento. O contrato protege o inquilino por um caminho diferente do de São Francisco. O prazo é escolhido pelas partes, e quem define o preço sabe por quanto tempo ele vale.

## O que conferir antes de março
1. **Datas** Fim do contrato, janela da renovatória, aniversário do reajuste. Coloque as três na agenda.
2. **Registro** Contrato comercial de valor alto merece registro na matrícula, para valer contra o comprador.
3. **Garantia** Uma só por contrato. Pedir fiador e caução ao mesmo tempo é proibido.
4. **Tributo** A CBS começa em 1º de março de 2027, e quem tem vários imóveis pode passar a pagar sobre o aluguel. Defina no contrato quem absorve o quê.

Esse último ponto é o tema da aula gratuita de 13 de janeiro, Impactos da Reforma Tributária nos Imóveis. A inscrição está na [página de aulas](/aulas/), e o guia está em [reforma tributária no aluguel e na venda](/artigos/reforma-tributaria-aluguel-venda-imoveis/). Para contratos, veja [negócios imobiliários](/areas-de-atuacao/negocios-imobiliarios/).
""",
 pitch="Revisamos contratos de locação para proprietários, imobiliárias e lojistas, controlamos os prazos de renovação e calculamos o efeito da Reforma Tributária no aluguel.",
 msg="Olá! Li o artigo sobre controle de aluguel e quero falar sobre um contrato de locação.",
 chamada="Contrato perto de vencer? Envie a data de início e o prazo. A primeira conversa é gratuita.",
 faq=[("O Brasil tem controle de aluguel?", "Hoje, não. A Lei do Inquilinato deixa o valor inicial livre, permite reajuste anual por índice e prevê revisão judicial depois de três anos."),
      ("O que é ação renovatória?", "É a ação em que o lojista exige a renovação do contrato. Pede contrato escrito, prazo somado de cinco anos e três anos no mesmo ramo, e deve ser proposta entre um ano e seis meses antes do fim."),
      ("Controle de aluguel sempre aumenta o preço?", "O estudo vale para São Francisco, em que a oferta caiu 15% e o aluguel da cidade subiu 5,1%. O efeito depende de quanto terreno há para construir e de como a regra é escrita.")],
 fontes=[("https://www.nber.org/papers/w24181", "Diamond, McQuade e Qian, The Effects of Rent Control Expansion (NBER 24181)"), INQ],
 leia=["reforma-tributaria-aluguel-venda-imoveis", "distrato-imovel-na-planta-quanto-devolver", "imposto-das-janelas-limites-tributarios-empresa"]),

dict(slug="lei-de-falencias-justica-lenta-custo-do-credito", area="reestruturacao-e-credito", tema="caixa-credito-e-dividas", chip=("credito", "Crédito"), crumb="Justiça e custo do crédito",
 title="Justiça lenta encarece o crédito? O caso do Brasil",
 h1="A mesma lei, duas comarcas: como a Justiça lenta reduz o crédito",
 desc="Estudo com 13 mil indústrias mostra que a Lei de Falências de 2005 aumentou o crédito e o investimento, mas só onde a Justiça andava. Veja como usar isso.",
 alt="Balança da Justiça com moedas de um lado e ampulheta do outro", llms="estudo de Ponticelli e Alencar (QJE, 2016) sobre a Lei de Falências, congestionamento judicial, crédito e investimento.",
 curta="sim. Depois da Lei de Falências de 2005, indústrias em comarcas menos congestionadas conseguiram mais empréstimo com garantia e investiram mais que as de comarcas lentas. A lei era igual para todas. Para a sua empresa, a lição é oferecer ao banco uma garantia que não dependa da velocidade do juiz.",
 corpo="""
Em 2005, o Brasil trocou a lei de falências. A antiga concordata deu lugar à recuperação judicial, e os credores com garantia passaram a receber antes. A expectativa era simples: banco que recupera mais empresta mais.

A lei nova valia no país todo. O juiz que a aplicava, não. Algumas varas acumulavam muito mais processos por juiz que outras. Jacopo Ponticelli e Leonardo Alencar viram aí uma chance de medir quanto o funcionamento da Justiça pesa na economia.

GRAF|Quanto voltava para o credor com garantia|Centavos recuperados por dólar emprestado, em falências no Brasil|Ponticelli e Alencar, Quarterly Journal of Economics, 2016
: Antes da lei, no máximo = 0.4 | 0,4 centavo
: Depois da lei = 12.1 | 12,1 centavos | *

O salto é enorme e o número final ainda é baixo. De cada dólar, voltavam doze centavos.

FICHA
: Quem fez = Jacopo Ponticelli e Leonardo Alencar, no Quarterly Journal of Economics, em 2016
: Base = 13.129 indústrias brasileiras, de 2003 a 2008
: Método = Comparação entre comarcas mais e menos congestionadas, antes e depois da lei
: Limite = Só indústrias, em período de crescimento da economia; a lei foi reformada em 2020

## Onde a Justiça andava, o dinheiro chegou
Os autores compararam indústrias parecidas em comarcas diferentes. Naquelas com congestionamento 28,3% menor, a reforma trouxe mais resultado:

GRAF|O efeito da mesma lei em comarcas menos congestionadas|Ganho adicional após 2005|Ponticelli e Alencar
: Empréstimos com garantia = 5 | 5%
: Produção = 2.3 | 2,3%

O investimento também cresceu, 0,46 ponto percentual a mais. São números que não aparecem em discurso sobre reforma. Uma lei boa numa vara lotada rende pouco.

CTAM|Olá! Li o artigo sobre crédito e Justiça e quero avaliar as dívidas e garantias da minha empresa.|Vai renovar crédito no começo do ano? Verificamos o contrato, o custo total e a garantia antes da assinatura.

## O que o banco pensa e não diz
O gerente fala em relacionamento. O comitê de crédito calcula duas coisas: a chance de você não pagar e quanto sobra se isso acontecer. A segunda depende da garantia e do tempo para alcançá-la.

É por isso que a alienação fiduciária ficou tão comum. Nela, o bem já está no nome do credor até a quitação, e a retomada é mais curta. Também por isso ela costuma ter juro menor e, na crise, fica de fora da recuperação judicial.

| Garantia | Para o banco | Para a empresa |
| Aval do sócio | Alcança o patrimônio pessoal | Mistura a casa com a empresa |
| Alienação fiduciária de veículo ou máquina | Retomada mais rápida | Juro menor, com risco de perder o bem que produz |
| Recebíveis de cartão ou duplicatas | Recebe direto da fonte | Preserva os bens, reduz o caixa do dia |
| Hipoteca | Depende mais do processo | Taxa pior, em geral |

### Quanto vale uma garantia melhor
Num empréstimo de R$ 300 mil por 36 meses, a parcela com juro de 2,2% ao mês é de cerca de R$ 12.150. Com 1,7%, cai para perto de R$ 11.200. São uns R$ 950 por mês, ou R$ 34 mil até o fim. Compare essa economia com o que você perderia se o bem fosse retomado.

AD

## Quatro cláusulas para ler antes de assinar
A garantia aparece na primeira página. O risco costuma estar nas seguintes.

- **Vencimento antecipado cruzado.** O atraso em um contrato permite cobrar todos os outros do mesmo banco. Peça que valha só acima de um valor e depois de um aviso.
- **Garantia acima da dívida.** Um imóvel de R$ 900 mil para um crédito de R$ 300 mil impede a empresa de usar o bem em outra operação. Negocie a liberação de parte conforme o saldo diminui.
- **Trava de recebíveis.** Se toda a venda no cartão passa pelo banco credor, o caixa do dia depende dele. Limite a trava ao valor da parcela.
- **Aval sem prazo.** O sócio que sai da empresa continua avalista até ser substituído. Leve a troca do aval para a negociação da saída.

O banco aceita mudar mais do que parece, principalmente quando há outra proposta na mesa. Leve duas.

## Se a dívida já apertou
O mesmo estudo ajuda a entender o outro lado da mesa. Se o credor sabe que vai recuperar pouco e tarde, aceita negociar antes. A melhor hora para propor um acordo é antes da primeira parcela atrasada, com números na mão.

1. **Liste as dívidas** Saldo, taxa, garantia e vencimento. Separe as que têm bem alienado.
2. **Mostre o caixa** Uma projeção de 13 semanas convence mais que uma promessa.
3. **Proponha carência com contrapartida** Reforço de garantia ou entrada, em troca de prazo.
4. **Compare o total** Parcela menor por mais tempo pode dobrar a dívida. Veja [como comparar pelo custo total](/artigos/financiamento-ou-capital-de-giro-custo-total/).
5. **Conheça o limite** Se a operação dá resultado e a dívida é o problema, a [recuperação judicial ou extrajudicial](/artigos/recuperacao-judicial-o-que-e-como-funciona/) pode entrar na conta. Se a operação dá prejuízo, ela só adia.

Nossa opinião é que a garantia merece o mesmo tempo de negociação que a taxa. A taxa pesa enquanto a empresa paga. A garantia pesa no dia em que não consegue. Trabalhamos essa etapa em [reestruturação e crédito](/areas-de-atuacao/reestruturacao-e-credito/).
""",
 pitch="Levantamos dívidas, garantias e caixa, comparamos o custo total e conduzimos a renegociação com bancos e fornecedores, com proposta escrita.",
 msg="Olá! Li o artigo sobre crédito e Justiça e quero reorganizar as dívidas da minha empresa.",
 chamada="Vai assinar um empréstimo ou renegociar? Envie o contrato antes. A primeira conversa é gratuita.",
 faq=[("Por que o crédito é caro no Brasil?", "Há vários motivos, entre eles a dificuldade de recuperar o dinheiro. No estudo, o credor com garantia recebia no máximo 0,4 centavo por dólar antes de 2005 e 12,1 centavos depois."),
      ("Alienação fiduciária entra na recuperação judicial?", "Em regra, não. O credor com alienação fiduciária fica fora do plano, embora a retomada de bens necessários à operação possa ser suspensa por um período."),
      ("Vale dar imóvel em garantia para reduzir o juro?", "Pode valer, se a parcela couber no caixa dos meses fracos. Compare a economia total com o valor do bem e com o risco de perdê-lo.")],
 fontes=[("https://www.kellogg.northwestern.edu/faculty/ponticelli/files/Ponticelli_07_CourtEnforcement_QJE.pdf", "Ponticelli e Alencar, Court Enforcement, Bank Loans, and Firm Investment (QJE, 2016)"), RJ],
 leia=["financiamento-ou-capital-de-giro-custo-total", "recuperacao-judicial-o-que-e-como-funciona", "tempo-para-cobrar-contrato-na-justica-por-estado"]),

dict(slug="assumir-o-erro-reduz-processos-estudo-michigan", area="responsabilidade-civil", tema="clientes-e-responsabilidade", chip=("contratos", "Responsabilidade"), crumb="Assumir o erro",
 title="Assumir o erro reduz processos? O caso de Michigan",
 h1="Assumir o erro diante do cliente reduz processos? O caso de Michigan",
 desc="Um hospital universitário passou a reconhecer falhas e oferecer acordo. As ações caíram de 2,13 para 0,75 por 100 mil atendimentos. Veja quando isso serve.",
 alt="Duas pessoas em conversa com um documento de acordo entre elas", llms="programa da Universidade de Michigan de reconhecer erros e oferecer acordo, resultados e cuidados para empresas brasileiras.",
 curta="em Michigan, reconhecer a falha, explicar e oferecer acordo veio junto com queda de 65% na taxa de processos. O que funcionou foi o conjunto. Só pedir desculpas, sem apurar nem reparar, não teve o mesmo efeito em outro estudo. Na empresa, apure em dias, fale dos fatos e faça o acordo por escrito.",
 corpo="""
O conselho mais antigo da defesa é não admitir nada. Um hospital universitário americano fez o contrário e publicou os números.

A Universidade de Michigan criou um programa com três passos. Quando havia uma falha, a equipe investigava logo, contava ao paciente o que aconteceu e, se o erro fosse do hospital, oferecia compensação sem esperar o processo. Se concluísse que o atendimento foi correto, explicava e se defendia até o fim.

GRAF|Processos por 100 mil atendimentos|Taxa mensal de ações judiciais, antes e depois do programa|Universidade de Michigan, Annals of Internal Medicine, 2010
: Antes = 2.13 | 2,13
: Depois = 0.75 | 0,75 | *

As reclamações formais também caíram, de 7,03 para 4,52 por 100 mil atendimentos. O tempo até resolver cada caso passou de 1,36 para 0,95 ano. O custo total com responsabilidade ficou em 41% do que era.

FICHA
: Quem fez = Pesquisadores ligados ao sistema de saúde da Universidade de Michigan
: Publicação = Annals of Internal Medicine, agosto de 2010
: Resultado = Menos reclamações, menos ações, solução mais rápida e custo menor
: Limite = Comparação entre antes e depois, sem grupo de controle. As ações também caíam em Michigan no fim do período, e o hospital tem seguradora própria

## O pedido de desculpas sozinho não bastou
Seria fácil concluir que basta pedir desculpas. Outro grupo, com autores da Universidade Vanderbilt, estudou estados americanos que criaram leis para proteger o médico que se desculpa. A expectativa era de menos processos. Não aconteceu. Para médicos que não eram cirurgiões, o risco de ação até aumentou.

Uma explicação possível é que a desculpa informa o paciente de um erro que ele não conhecia. Sem apuração e sem proposta de reparo, ele fica com o problema e com a prova.

A diferença entre os dois casos vale mais que cada um isolado. Reconhecer funciona quando vem com solução.

CTAM|Olá! Li o artigo sobre reconhecer o erro e tenho uma reclamação de cliente para resolver.|Recebeu uma reclamação séria esta semana? Fale conosco antes de responder ao cliente.

## Quanto custa brigar por orgulho
Uma empresa de móveis entrega um armário com defeito. O cliente pede R$ 4 mil. A empresa acha exagerado e deixa ir para a Justiça.

| | Acordo em 15 dias | Processo |
| Pagamento ao cliente | R$ 4.000 | R$ 4.000 mais R$ 3.000 de dano moral |
| Horas do dono e da equipe | 4 horas | 30 horas |
| Custo dessas horas, a R$ 80 | R$ 320 | R$ 2.400 |
| Defesa e despesas | R$ 0 | R$ 2.500 |
| Total | R$ 4.320 | R$ 11.900 |

É um exemplo nosso, com condenação provável. Se a reclamação não procede, a conta muda, e a empresa deve se defender. Michigan também se defendia.

AD

## Como fazer isso com segurança no Brasil
Reconhecer uma falha por escrito pode ser usado como prova. Isso não obriga ao silêncio. Obriga a ter ordem.

1. **Responda no mesmo dia** Diga que recebeu, quem cuida do caso e quando dará retorno. Sem opinião sobre culpa.
2. **Apure em até cinco dias** Fotos, nota, mensagens, quem atendeu. Guarde o produto, se for possível.
3. **Avise a seguradora** Antes de qualquer proposta. Fazer acordo sem consultar pode levar à perda da cobertura.
4. **Conte os fatos** "A peça foi montada com o parafuso errado" é um fato. Deixe a palavra culpa e a discussão jurídica para o documento.
5. **Ofereça reparo com prazo** Conserto, troca ou valor. O consumidor tem opções previstas em lei, e a empresa não pode escolher por ele depois de 30 dias.
6. **Assine o acordo** Valor, prazo e quitação do que foi tratado, com dados das partes e, se possível, duas testemunhas.

### Um modelo de primeira resposta
Serve para e-mail ou WhatsApp, e cabe em quatro frases:

"Recebemos a sua mensagem sobre o armário entregue em 12 de dezembro. Lamentamos o transtorno. A Carla, do atendimento, vai verificar o que aconteceu e ligar para você até quinta-feira, às 17h. Se puder, envie duas fotos da parte com defeito e guarde a embalagem."

Repare no que o texto faz. Mostra que alguém leu, dá um nome, marca um prazo e pede prova. E no que ele evita: não diz de quem foi a culpa nem promete valor. Se a promessa era quinta às 17h, ligue às 16h, mesmo que seja para dizer que ainda falta uma informação. Prazo de resposta descumprido transforma uma reclamação em processo com mais facilidade que o próprio defeito.

## Quando não assumir
Quando a causa ainda é desconhecida, quando houve ferimento grave ou quando o fornecedor pode ser o responsável, fale pouco e apure mais. Nesses casos, preste assistência à pessoa, registre tudo e busque orientação antes de assinar.

E use a falha. Em Michigan, cada caso voltava para a equipe corrigir o procedimento. Empresa que paga o mesmo tipo de acordo três vezes tem um problema no processo. Quem responde por produto com defeito está explicado em [loja ou fabricante](/artigos/produto-com-defeito-quem-responde-loja-ou-fabricante/), e a prevenção, em [responsabilidade civil](/areas-de-atuacao/responsabilidade-civil/).
""",
 pitch="Montamos o roteiro de resposta a reclamações, conduzimos acordos e defendemos a empresa quando a cobrança não procede. Também revisamos contratos e apólices.",
 msg="Olá! Li o artigo sobre assumir o erro e quero organizar a resposta a reclamações na minha empresa.",
 chamada="Tem uma reclamação em aberto? Conte o que houve antes de responder. A primeira conversa é gratuita.",
 faq=[("Pedir desculpas ao cliente pode ser usado contra a empresa?", "Pode, se o texto reconhecer culpa. Relate fatos, mostre cuidado com a pessoa e deixe valor, responsabilidade e quitação para o acordo escrito."),
      ("O programa de Michigan prova que admitir o erro reduz processos?", "Não prova sozinho. O estudo compara antes e depois, e as ações já diminuíam no estado. O resultado é compatível com a ideia, com essa ressalva."),
      ("Posso fazer acordo sem avisar a seguradora?", "É arriscado. Muitas apólices exigem aviso e concordância prévia, e o acordo sem consulta pode comprometer o reembolso.")],
 fontes=[("https://immattersacp.org/weekly/archives/2010/08/17/4.htm", "American College of Physicians, resumo do estudo de Michigan"), ("https://scholarship.law.vanderbilt.edu/faculty-publications/1086/", "Vanderbilt Law School, estudo sobre leis de desculpas"), CC],
 leia=["produto-com-defeito-quem-responde-loja-ou-fabricante", "custo-de-vazamento-de-dados-brasil-2026", "tempo-para-cobrar-contrato-na-justica-por-estado"]),

dict(slug="origem-da-sociedade-limitada-ltda-no-brasil", area="societario-e-governanca", tema="socios-e-sucessao", chip=("contratos", "Societário"), crumb="Origem da Ltda",
 title="Por que as empresas são Ltda: a origem no Brasil em 1919",
 h1="Por que quase toda empresa brasileira é Ltda: a história de um decreto",
 desc="A sociedade limitada chegou ao Brasil em 1919, com 19 artigos. Entenda de onde veio, o que ela protege e o que ainda faz o sócio pagar com os próprios bens.",
 alt="Documento antigo com selo e a sigla Ltda", llms="origem da sociedade limitada na Alemanha (1892) e no Brasil (Decreto 3.708/1919) e limites da proteção ao sócio hoje.",
 curta="a sociedade limitada nasceu na Alemanha em 1892 e chegou ao Brasil em 10 de janeiro de 1919, pelo Decreto 3.708. Ela separa o patrimônio do sócio do da empresa. A proteção continua valendo, mas acaba quando se misturam as contas, falta capital a integralizar ou o sócio dá aval.",
 corpo="""
Antes de 1919, quem abria uma empresa pequena com um sócio no Brasil tinha duas opções ruins. Ou respondia por todas as dívidas com os próprios bens, ou montava uma sociedade anônima, cara e pensada para grandes companhias.

A solução já existia na Alemanha. Em 20 de abril de 1892, o país criou a GmbH, uma sociedade menor em que cada sócio arrisca só o que se comprometeu a colocar. Portugal adotou o modelo em 1901.

FOTO|delfim-moreira

## Um decreto curto, assinado por um presidente interino
No Brasil, o jurista Inglês de Souza incluiu a ideia num projeto de Código Comercial, em 1912. O projeto não andou. Em 1918, o deputado gaúcho Joaquim Luis Osório tirou dali a parte que interessava e apresentou o Projeto de Lei 287.

Passou depressa. Em 10 de janeiro de 1919, o Decreto 3.708 foi assinado por Delfim Moreira, vice-presidente que ocupava o cargo porque Rodrigues Alves, eleito, estava doente. O texto tinha poucos artigos e deixava quase tudo para o contrato entre os sócios.

| Ano | O que aconteceu |
| 1892 | A Alemanha cria a GmbH |
| 1901 | Portugal adota a sociedade por quotas |
| 1912 | Inglês de Souza propõe o modelo no Brasil |
| 1918 | Joaquim Luis Osório apresenta o PL 287 |
| 1919 | Decreto 3.708 cria a limitada brasileira |
| 2002 | O Código Civil substitui o decreto |
| 2019 | A lei passa a permitir limitada com um único sócio |

FICHA
: Fontes = Texto do Decreto 3.708/1919 e artigo acadêmico da revista Quaestio Iuris, da Uerj
: O que mostram = Origem estrangeira do modelo e aprovação rápida de um texto curto
: Limite = História legislativa; não mede quanto a limitada contribuiu para a economia

## A sigla que valia dinheiro
O decreto tinha uma exigência que explica por que ainda se escreve Ltda na placa. O nome precisava trazer a palavra limitada. Se faltasse, os sócios que administravam respondiam sem limite. Quem vendia a prazo tinha o direito de saber com quem negociava.

A regra continua no Código Civil. Omitir a palavra no uso do nome da empresa pode levar o administrador a responder pessoalmente. Confira contrato, proposta e assinatura de e-mail.

CTAM|Olá! Li o artigo sobre a origem da Ltda e quero revisar o contrato social da minha empresa.|O seu contrato social ainda é o modelo da abertura? Verificamos o que falta para ele proteger os sócios de verdade.

## Onde a proteção termina
Cem anos depois, a promessa é a mesma: cada sócio responde pelo valor das suas quotas, e todos respondem juntos pelo capital que ainda não foi colocado. As exceções são mais frequentes do que se pensa.

- **Aval.** O banco pede, o sócio assina, e a limitada deixa de proteger naquela dívida. É a exceção mais comum.
- **Capital prometido e não pago.** Se o contrato diz R$ 100 mil e entraram R$ 20 mil, faltam R$ 80 mil. Qualquer um dos sócios pode ser cobrado por eles.
- **Contas misturadas.** O artigo 50 do Código Civil permite alcançar os bens do sócio em caso de desvio de finalidade ou confusão entre patrimônios.
- **Dívida trabalhista, tributária e de consumo.** Têm regras próprias, em geral mais duras com o sócio que administra.

### Um exemplo
Dois sócios abrem uma distribuidora com capital de R$ 100 mil, metade de cada um. Ana colocou os R$ 50 mil. Bruno colocou R$ 10 mil e ficou de pagar o resto. A empresa fecha devendo R$ 90 mil a fornecedores, sem bens. Os credores podem cobrar os R$ 40 mil que faltam de qualquer um dos dois, inclusive de Ana, que cumpriu a parte dela. Depois ela cobra de Bruno.

AD

## Limitada, sociedade anônima ou sozinho
A limitada venceu porque é barata e flexível. Ela não serve para tudo.

| | Limitada com sócios | Limitada de um só sócio | Sociedade anônima fechada |
| Quem usa | A maior parte das empresas | Quem atua sozinho e quer separar bens | Quem recebe investidor ou tem muitos sócios |
| Custo de manter | Baixo | Baixo | Maior, com livros e assembleias |
| Entrada de investidor | Exige alterar o contrato social | Deixa de ser de um só sócio | Mais simples, com emissão de ações |
| Conflito entre sócios | Depende do que o contrato prevê | Não se aplica | Regras mais detalhadas na lei |

Mudar de tipo é possível, e não exige fechar a empresa. O momento certo costuma ser a chegada de um investidor ou de um herdeiro. Para quem abriu com um amigo há dez anos e continua do mesmo tamanho, revisar o contrato da limitada resolve mais que trocar de modelo.

## O silêncio do contrato
Os autores do decreto confiavam no contrato entre os sócios. Essa confiança hoje é o ponto fraco. A maioria das empresas usa um modelo de abertura que não diz como se resolve um empate, como sai um sócio nem quanto vale a parte dele.

Nossa opinião é que a cláusula mais importante de uma limitada é a de saída, e é justamente a que mais falta. O cálculo está em [saída de sócio e haveres](/artigos/saida-de-socio-como-calcular-haveres/).

## Revisão em cinco perguntas
1. **O capital foi todo pago?** Tenha os comprovantes de depósito.
2. **Quem assina o quê?** Acima de determinado valor, duas assinaturas.
3. **E se der empate?** Em 50% a 50%, escreva quem decide ou como se compra a parte do outro.
4. **O que acontece na morte de um sócio?** Herdeiros entram ou recebem em dinheiro.
5. **Que avais estão ativos?** Faça a lista. Sócio que sai costuma esquecer de pedir a liberação.

Uma tarde responde às cinco. Para o que faltar, veja [societário e governança](/areas-de-atuacao/societario-e-governanca/).
""",
 pitch="Revisamos contrato social, capital, avais e regras de saída, e redigimos o acordo de sócios que o modelo de abertura não trouxe.",
 msg="Olá! Li o artigo sobre a origem da Ltda e quero revisar a sociedade da minha empresa.",
 chamada="Quer saber se a sua limitada limita mesmo? Envie o contrato social. A primeira conversa é gratuita.",
 faq=[("O que significa Ltda?", "É a abreviação de limitada. Indica que a responsabilidade dos sócios se limita, em regra, ao valor das quotas, com todos respondendo pelo capital ainda não integralizado."),
      ("Quando a sociedade limitada surgiu no Brasil?", "Em 10 de janeiro de 1919, com o Decreto 3.708. Desde 2003, a matéria está no Código Civil, nos artigos 1.052 a 1.087."),
      ("O sócio de Ltda pode perder bens pessoais?", "Pode, se deu aval, se o capital não foi integralizado, se houve abuso ou confusão patrimonial e em algumas dívidas com regras próprias.")],
 fontes=[("https://www.e-publicacoes.uerj.br/quaestioiuris/article/download/11750/9197/40358", "Revista Quaestio Iuris (Uerj), história da sociedade limitada"), (P + "decreto/Historicos/DPL/DPL3708-1919.htm", "Decreto 3.708/1919"), CC],
 leia=["saida-de-socio-como-calcular-haveres", "sucessao-familiar-desempenho-da-empresa-estudo", "primeira-marca-registrada-bass-valor-da-marca"]),

dict(slug="trabalho-hibrido-estudo-1612-funcionarios", area="trabalhista-preventivo", tema="equipe-e-trabalho", chip=("consult", "Trabalhista"), crumb="Trabalho híbrido",
 title="Trabalho híbrido funciona? O teste com 1.612 pessoas",
 h1="Trabalho híbrido funciona? O que um teste com 1.612 funcionários mostrou",
 desc="Dois dias em casa por semana reduziram em um terço os pedidos de demissão, sem afetar o desempenho. Veja o estudo da Nature e as regras da CLT para adotar.",
 alt="Mesa dividida entre escritório e casa com um calendário", llms="experimento da Trip.com publicado na Nature em 2024 sobre trabalho híbrido, demissões e desempenho, com regras da CLT.",
 curta="no teste da Trip.com, publicado na Nature, dois dias de trabalho em casa reduziram as saídas em um terço, de 7,20% para 4,80%, sem piorar avaliação nem promoção. No Brasil, o modelo precisa estar escrito no contrato de trabalho, e o controle de jornada continua necessário na maioria dos casos.",
 corpo="""
Em 2021, a agência de viagens chinesa Trip.com tinha a mesma dúvida de muita empresa brasileira. Deixar a equipe trabalhar de casa parte da semana derruba o resultado?

Em vez de discutir, a empresa sorteou. Dos 1.612 funcionários do teste, quem nasceu em dia ímpar podia trabalhar de casa às quartas e às sextas. Quem nasceu em dia par ia ao escritório todos os dias. Durou seis meses, e as avaliações foram acompanhadas por até dois anos.

GRAF|Um terço a menos de saídas|Percentual de funcionários que deixaram a empresa em seis meses|Bloom, Han e Liang, Nature, 2024
: Presencial = 7.2 | 7,20%
: Híbrido = 4.8 | 4,80% | *

Nas avaliações e nas promoções, não houve diferença. A satisfação subiu de 7,84 para 8,19, numa escala até 10.

FICHA
: Quem fez = Nicholas Bloom, Ruobing Han e James Liang, na revista Nature, em 2024
: Método = Sorteio por data de nascimento, com 1.612 funcionários, por seis meses
: Resultado = Saídas um terço menores e desempenho igual
: Limite = Uma empresa de tecnologia e viagens na China, com funcionários formados. Um dos autores é cofundador da Trip.com

## Quem mais se beneficiou
Entre as mulheres, a saída caiu de 9,19% para 4,18%. Também foi maior o efeito para quem não tinha cargo de chefia e para quem gastava mais tempo no trajeto. Entre gestores, a mudança não apareceu.

GRAF|Entre as mulheres, a saída caiu mais da metade|Percentual que deixou a empresa em seis meses|Bloom, Han e Liang
: Mulheres, presencial = 9.19 | 9,19%
: Mulheres, híbrido = 4.18 | 4,18% | *

A opinião dos chefes também mudou. Antes do teste, esperavam perda de 2,6% de produtividade. No fim, estimavam ganho de 1,0%. A experiência convenceu mais que a apresentação de slides.

CTAM|Olá! Li o artigo sobre trabalho híbrido e quero definir as regras na minha empresa.|A sua equipe já trabalha de casa sem nada assinado? Regularizamos com aditivo e política interna.

## Quanto vale reter uma pessoa
Uma empresa tem 40 funcionários e perde 8 por ano. Repor cada um custa rescisão, seleção e três meses até a pessoa render. Se isso der R$ 9 mil por saída, a conta anual é de R$ 72 mil. Com um terço a menos, economizaria perto de R$ 24 mil. Troque os números pelos seus e desconte a ajuda com internet e equipamento.

O teste serve para trabalho que se faz no computador. Loja, obra e fábrica pedem outra resposta, como escala previsível ou troca de folga. No Brasil, 7,9% dos ocupados trabalhavam em casa em 2025, segundo o IBGE. É uma parte pequena, concentrada em serviços.

AD

## O que a CLT exige
A lei trata o híbrido como teletrabalho, mesmo quando a pessoa vai à empresa alguns dias. Isso traz obrigações:

| Ponto | Regra |
| Contrato | O teletrabalho precisa constar no contrato individual ou em aditivo |
| Mudança para casa | Por acordo entre as partes, com aditivo |
| Volta ao presencial | A empresa pode determinar, com pelo menos 15 dias de transição |
| Equipamento e despesas | O contrato diz quem fornece e o que é reembolsado |
| Jornada | O controle é dispensado só para quem trabalha por produção ou tarefa |
| Saúde | A empresa orienta por escrito, e o empregado assina termo |

A linha da jornada é a que mais gera processo. Muita gente acredita que teletrabalho dispensa ponto. Só dispensa quando o pagamento é por produção ou tarefa. Quem contrata por hora precisa registrar, e mensagem às dez da noite pode virar hora extra.

### Quanto custa a hora que ninguém registrou
Um analista ganha R$ 4.200 por mês. Com o divisor 210, que vale desde 16 de dezembro de 2026, a hora vale R$ 20, e a hora extra, com o adicional mínimo de 50%, R$ 30. Se ele responde mensagens por 30 minutos depois do expediente, em 22 dias, são 11 horas e R$ 330 por mês. Em cinco anos, R$ 19.800, sem contar os reflexos em férias, décimo terceiro e FGTS.

Com oito pessoas na mesma rotina, a conta passa de R$ 158 mil. A solução custa quase nada: ponto pelo celular, horário limite para mensagens e gestor que respeita os dois. A regra que o próprio chefe descumpre às nove da noite não protege a empresa.

## Um teste de 90 dias na sua empresa
1. **Escolha as funções** As que têm entrega que se mede. Comece com um grupo pequeno.
2. **Fixe os dias** Dois em casa, os mesmos para a equipe. Dia livre para cada um esvazia as reuniões presenciais.
3. **Assine o aditivo** Dias, jornada, equipamento, sigilo e regra de volta.
4. **Meça três coisas** Entrega no prazo, faltas e pedidos de demissão. Anote os 90 dias anteriores para comparar.
5. **Decida com data marcada** No fim, manter, ajustar ou encerrar. Avise desde o início que é um teste.

Também é preciso incluir o trabalho em casa na avaliação de riscos da NR-1, que passou a tratar dos [riscos psicossociais](/artigos/nr-1-riscos-psicossociais-o-que-a-empresa-precisa-fazer/). Para nós, dois dias fixos com aditivo assinado são o melhor começo para escritório, contabilidade, software e atendimento. A área [trabalhista preventiva](/areas-de-atuacao/trabalhista-preventivo/) mostra o que revisamos antes.
""",
 pitch="Preparamos aditivo, política de trabalho híbrido, controle de jornada e termo de saúde, e orientamos os gestores antes do início.",
 msg="Olá! Li o artigo sobre trabalho híbrido e quero implantar o modelo com segurança na minha empresa.",
 chamada="Quer testar o híbrido sem criar passivo trabalhista? A primeira conversa é gratuita.",
 faq=[("Trabalho híbrido reduz a produtividade?", "No teste da Trip.com, não. Avaliações e promoções ficaram iguais entre os grupos, com um terço a menos de saídas no híbrido."),
      ("Quem trabalha de casa precisa bater ponto?", "Precisa, se o contrato é por jornada. A CLT dispensa o controle só para quem está em teletrabalho por produção ou tarefa."),
      ("A empresa pode exigir a volta ao presencial?", "Pode, com aviso e transição de pelo menos 15 dias, registrada em aditivo. Confira antes a convenção coletiva.")],
 fontes=[("https://pmc.ncbi.nlm.nih.gov/articles/PMC11208135/", "Bloom, Han e Liang, Hybrid working from home improves retention (Nature, 2024)"), ("https://www.jornaldocomercio.com/economia/2026/09/1264355-trabalho-home-office-se-manteve-acima-do-nivel-pre-pandemia-em-2025-mostra-ibge.html", "Jornal do Comércio, trabalho em casa em 2025 (IBGE)"), CLT],
 leia=["nr-1-riscos-psicossociais-o-que-a-empresa-precisa-fazer", "pratica-de-gestao-produtividade-estudo-fabricas", "assumir-o-erro-reduz-processos-estudo-michigan"]),
]
