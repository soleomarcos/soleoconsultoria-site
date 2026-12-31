# -*- coding: utf-8 -*-
ARTIGO = dict(slug="simulacao-de-regime-tributario-dados-que-mudam-o-resultado", data="2027-01-08", chip=("consult", "Escritórios contábeis"), crumb="Simulação de regime",
 title="Simulação de regime: os dados que mudam o resultado",
 h1="Simulação de regime tributário: os dados que mudam o resultado",
 desc="Um campo da folha inverteu a resposta em R$ 185.540. Veja a conferência que o escritório faz antes de entregar a comparação entre Simples, presumido e real.",
 alt="Figura de um documento, uma seta e uma moeda",
 llms="simulação de regime tributário feita pelo escritório contábil: LC 123/2006, art. 18, §§ 5º-J, 5º-M e 24 a 26 (fator r de 28%); Lei 9.249; LC 224/2025 e LC 239/2026 (presumido acima de R$ 5 milhões); exemplo de serviço com receita de R$ 3 milhões: Anexo V R$ 627.900, presumido R$ 610.900, Anexo III R$ 504.360; Afonso e Biasoto Jr. (2023); UK flat rate scheme.",
 curta="os dados que mais mudam a resposta são a folha completa dos últimos 12 meses, com pró-labore e FGTS, a atividade exata de cada receita, o ISS do município e quem são os clientes. No exemplo, esquecer o pró-labore fez a simulação indicar o regime errado, com diferença de R$ 168.540 por ano.",
 corpo="""
## Duas planilhas, duas respostas
Dois analistas do mesmo escritório simularam a mesma empresa de serviços. Um recomendou o lucro presumido. O outro recomendou o Simples. As fórmulas estavam certas nas duas planilhas.

Qual dado estava diferente? É essa a pergunta que o dono do escritório deve fazer antes de entregar qualquer comparação. O cliente já pode ler sobre [presumido ou real](/artigos/lucro-presumido-ou-lucro-real-2027/) no site. Do contador ele espera a conta com os números dele, e que ela resista à conferência.

## Quatro palavras que a planilha precisa separar
**Receita bruta** é o faturamento sem descontos incondicionais e devoluções. **Folha de salários**, para o Simples, inclui mais do que salário: soma pró-labore, contribuição patronal e FGTS dos 12 meses anteriores (Brasil, Lei Complementar nº 123, art. 18, § 24). **Fator r** é a divisão da folha pela receita do mesmo período. **Presunção** é o percentual da receita que o lucro presumido trata como lucro.

A relação entre elas decide o resultado. Várias atividades de serviço são tributadas pelo Anexo III quando o fator r chega a 28% e pelo Anexo V quando fica abaixo (art. 18, §§ 5º-J e 5º-M). A regra existe para cobrar menos de quem emprega mais. Por isso o campo da folha vale tanto quanto o da receita, e só entram valores informados ao governo: sem declaração, a remuneração não conta (art. 18, § 25).

## A empresa de R$ 3 milhões
A empresa presta serviço, faturou R$ 3 milhões em 12 meses e paga ISS de 2%. Os salários somam R$ 500 mil. Os sócios recebem R$ 310 mil de pró-labore, e o FGTS foi de R$ 40 mil.

TAB|Três totais para a mesma empresa, por ano, em R$|elaboração própria, com base em Brasil (1995; 2006). Presumido sem o acréscimo da receita acima de R$ 5 milhões.
| Item | Simples, Anexo V | Simples, Anexo III | Lucro presumido |
| Guia única | 627.900 | 504.360 | – |
| IRPJ e adicional | na guia | na guia | 216.000 |
| CSLL | na guia | na guia | 86.400 |
| PIS e Cofins (3,65%) | na guia | na guia | 109.500 |
| ISS (2%) | na guia | na guia | 60.000 |
| INSS da empresa: salários, 27,8% | na guia | na guia | 139.000 |
| INSS da empresa: pró-labore, 20% | na guia | na guia | 62.000 |
| Total | 627.900 | 504.360 | 672.900 |

O primeiro analista digitou apenas os salários. A divisão de R$ 500 mil por R$ 3 milhões deu 16,7%, e a planilha usou o Anexo V. Como o pró-labore ficou de fora também no presumido, este apareceu com R$ 610.900. Resultado: presumido mais barato em R$ 17.000.

O segundo digitou a folha inteira: R$ 850 mil, ou 28,3% da receita. A empresa foi para o Anexo III. O presumido, agora completo, subiu para R$ 672.900. Resultado: Simples mais barato em R$ 168.540.

O FGTS não aparece como custo na tabela porque é igual nos três casos. O INSS do presumido usa 27,8% sobre salários, soma da parte patronal, do risco de acidente e das contribuições a terceiros. Esse percentual varia com a atividade, e copiá-lo de outro cliente é um erro comum. O mesmo vale para o ISS: com 5% no lugar de 2%, o presumido ficaria R$ 90 mil mais caro.

GRAF|Gráfico 1 – O que cada analista viu|Custo anual por regime, em R$|elaboração própria, com base em Brasil (1995; 2006)
: Folha incompleta: Simples = 627900 | R$ 627.900
: Folha incompleta: presumido = 610900 | R$ 610.900 | *
: Folha completa: Simples = 504360 | R$ 504.360 | *
: Folha completa: presumido = 672900 | R$ 672.900

AD

As barras marcadas são a recomendação de cada analista. A soma das duas diferenças, R$ 185.540, é o quanto um único campo deslocou a comparação. E o ponto de mudança está perto: a folha mínima para 28% seria de R$ 840 mil, só R$ 10 mil abaixo da real. Se um sócio reduzir o pró-labore em R$ 1 mil por mês, a empresa volta ao Anexo V, e a guia do Simples sobe R$ 123.540 por ano.

## O que mais inverte a resposta em 2027
**A receita.** Acima de R$ 5 milhões por ano, a presunção sobe para a parte que excede, por força da Lei Complementar nº 224 (Brasil, 2025, art. 4º), com percentual ajustado para 2027 pela Lei Complementar nº 239 (Brasil, 2026). Empresa que cresce precisa de simulação por trimestre.

**O cliente do cliente.** A CBS substitui PIS e Cofins a partir de março de 2027, e a empresa do Simples pode recolhê-la [por dentro ou por fora da guia](/artigos/cbs-e-ibs-fora-do-das-simples-nacional/). A escolha depende de quem compra. Um comprador no lucro real já descontava 9,25% de PIS e Cofins sobre insumos, então o efeito para ele pode ser menor do que se anuncia. Já o consumidor final não desconta nada.

**A margem.** O lucro real não entrou na tabela porque falta um dado: a despesa comprovada. Com margem abaixo dos 32% da presunção, ele merece uma coluna própria.

Um estudo com dados da Receita de 2019 encontrou carga federal sobre a receita de 6,98% no lucro real, 9,20% no presumido e 7,64% no Simples (Afonso; Biasoto Jr., 2023). A média sugere que o real pode custar menos, mas mistura setores e portes, e não serve para escolher por um cliente.

O Reino Unido teve um problema parecido com o fator r. No regime simplificado de imposto sobre consumo, a empresa que gasta pouco com mercadorias, menos de 2% da receita ou menos de 1.000 libras por ano, paga 16,5% (Reino Unido, 2026). Lá, como aqui, um único dado de custo muda a alíquota. A diferença é que o regime britânico trata só do imposto sobre consumo, enquanto o Simples reúne até oito tributos.

## Antes de entregar ao cliente
Falta ainda o tempo. A opção pelo lucro presumido ou real vale para o ano inteiro, e a saída do Simples segue prazo próprio. Um erro descoberto em abril custa os meses seguintes até dezembro. No exemplo, a diferença de R$ 168.540 equivale a R$ 14.045 por mês, valor que o cliente compara com facilidade ao próprio pró-labore.

A simulação está pronta quando outra pessoa, com os mesmos documentos, chega ao mesmo número. Exija cinco: extrato do PGDAS-D dos últimos 12 meses, folha com pró-labore e FGTS, balancete, notas por atividade e a lei do ISS local.

Anexe uma página com as premissas e com o ponto em que a resposta muda. No exemplo, ela diria: "vale enquanto a folha ficar acima de R$ 840 mil". Peça a assinatura do cliente nessa página. A opção pelo Simples para o ano seguinte tem data própria, tratada no texto sobre [prazo para sair do Simples](/artigos/sair-do-simples-nacional-2027-prazo/); a escolha entre presumido e real se confirma no primeiro pagamento do ano.

Se a empresa tem perdas antigas, some o [prejuízo fiscal comprovado](/artigos/prejuizo-fiscal-antigo-como-provar-o-saldo-no-e-lalur/) à coluna do lucro real. A comparação entre regimes está entre os mais de 200 serviços da área [para contadores](/para-contadores/).
""",
 refs=["AFONSO, J. R. R.; BIASOTO JR., G. Tributos sobre receita das empresas: o inverso do avesso. **Conjuntura Econômica**, mar. 2023. Disponível em: <https://periodicos.fgv.br/rce/article/download/89669/84213/198391>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei nº 9.249, de 26 de dezembro de 1995**. Imposto de renda das pessoas jurídicas e CSLL. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l9249.htm>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei Complementar nº 123, de 14 de dezembro de 2006**. Estatuto da Microempresa e da Empresa de Pequeno Porte. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei Complementar nº 224, de 26 de dezembro de 2025**. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp224.htm>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei Complementar nº 239, de 24 de novembro de 2026**. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp239.htm>. Acesso em: 31 dez. 2026.", "REINO UNIDO. HM Revenue & Customs. **VAT flat rate scheme**: how much you pay. [2026]. Disponível em: <https://www.gov.uk/vat-flat-rate-scheme/how-much-you-pay>. Acesso em: 31 dez. 2026."],
 casos=[("Preciso revisar as simulações da carteira", "Conferimos os cinco documentos de cada empresa, refazemos a conta com folha e atividade corretas e devolvemos a lista de clientes em que a resposta mudou.", "Olá! Sou contador e quero revisar as simulações de regime dos meus clientes."),
  ("O fator r do cliente fica perto de 28%", "Projetamos folha e receita mês a mês, mostramos quando a empresa muda de anexo e quanto custa manter o pró-labore no nível necessário.", "Olá! Sou contador e tenho um cliente com fator r perto de 28%."),
  ("O cliente cresce e pode passar de R$ 5 milhões", "Simulamos trimestre a trimestre, com a presunção aumentada e a CBS, e indicamos o mês em que vale rever o regime.", "Olá! Sou contador e quero simular o regime de um cliente que está crescendo.")],
 venda=dict(h="Um campo da folha mudou a resposta em R$ 185.540",
  abre="No exemplo, a planilha estava certa e a recomendação errada, porque faltou o pró-labore. Uma segunda conferência acha esse tipo de falha antes que o cliente assine a opção do ano. Ela também dá ao escritório uma página de premissas para mostrar se a empresa mudar. Nós fazemos essa conferência com você:",
  faz=["conferência dos cinco documentos de origem e da atividade de cada receita;", "comparação entre Simples, presumido e real, com o ponto em que a resposta muda;", "página de premissas para o cliente assinar, com a data da próxima revisão."],
  manda="Você envia o extrato do PGDAS-D, a folha de 12 meses, o balancete e as notas por atividade.",
  prazo=None, msg="Olá! Sou contador, li o artigo sobre simulação de regime e quero revisar a conta de um cliente."),
 pitch="Conferimos os dados de origem e refazemos a comparação entre os regimes, com o ponto em que a resposta muda.",
 msg="Olá! Sou contador, li o artigo sobre simulação de regime e quero revisar a conta de um cliente.",
 chamada="Informe a atividade, a receita de 12 meses, a folha com pró-labore e o regime atual da empresa.",
 faq=[("Aumentar o pró-labore só para atingir 28% é permitido?", "A lei considera a remuneração efetivamente paga e declarada, então o aumento precisa ser real, com recibo, contribuição e imposto do sócio. Dentro disso, a empresa pode definir quanto remunera quem trabalha nela. A conta deve incluir o custo desse aumento: contribuição previdenciária do sócio, até o teto, e imposto de renda na tabela. Às vezes a economia no Simples paga esse custo com folga; às vezes não paga. Compare os dois lados por 12 meses, porque o fator r olha o período anterior completo."),
  ("Qual mês usar como base da simulação?", "Use os 12 meses fechados mais recentes e projete os próximos 12. Só o passado esconde contratação, perda de cliente e reajuste. Só a projeção fica dependente do otimismo do dono. Entregue as duas colunas e explique a diferença entre elas. Empresa com receita concentrada em alguns meses precisa de apuração mês a mês, porque a alíquota do Simples é recalculada com a receita acumulada. No presumido, o adicional do imposto de renda é medido por trimestre, e a concentração pesa."),
  ("A simulação deve incluir IBS e CBS?", "Sim, para 2027, com cuidado. A CBS passa a ser cobrada em março, e o IBS tem alíquota pequena nesse período inicial. Monte uma coluna separada, com os clientes e as compras da empresa, porque o efeito depende de crédito dos dois lados. Evite somar tudo em um único percentual, o que esconde a hipótese usada. E marque a data da legislação consultada: o começo da cobrança mudou em dezembro de 2026, e uma planilha feita antes disso precisa ser refeita."),
  ("E se o cliente escolher um regime diferente do recomendado?", "A decisão é dele, e o escritório deve registrar isso. Guarde a comparação entregue, com data, documentos usados e premissas, e peça uma confirmação escrita da escolha. Não é preciso tom de advertência: basta dizer qual regime foi escolhido e qual diferença a conta mostrava. Se depois a empresa pagar mais, essa página mostra o que foi informado. Combine também uma revisão no meio do ano, quando já houver seis meses de dados reais para comparar com a projeção.")],
 fontes=[], leia=["prejuizo-fiscal-antigo-como-provar-o-saldo-no-e-lalur", "lucro-presumido-ou-lucro-real-2027", "cbs-e-ibs-fora-do-das-simples-nacional"])
TEMA = "simples-nacional-e-regimes"
OUTROS_TEMAS = ["contabilidade-e-resultados"]
SUBTEMA = "planejamento"
AREA = "consultoria-tributaria"
ANCORA = "Simulação de regime: dados que mudam o resultado"
CONVITE = ("Quer uma segunda conferência na simulação de um cliente? Envie a folha e a receita de 12 meses.", None)
CAPA = ("consult", lambda c: f'{c.doc(230, 140, 290, 390, 9)}{c.arrow(580, 330, 710, 330)}{c.coin(880, 330, 118, "R$", fs=120)}')
