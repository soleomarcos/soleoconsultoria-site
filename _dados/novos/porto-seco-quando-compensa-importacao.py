# -*- coding: utf-8 -*-
# contas: mapa_mil/B086/contas.py, bloco 3. Parcela fixa 2.435,43 + 1.500 + 852,80 = 4.788; 16 dias: porto 18.733, seco 7.400 (0,23%) ou 16.142 (1,00%)
ARTIGO = dict(slug="porto-seco-quando-compensa-importacao", data="2027-03-02", chip=("contratos", "Logística"), crumb="Quando usar porto seco",
 title="Porto seco: quando compensa tirar a carga do litoral",
 h1="Porto seco e recinto alfandegado: quando vale desviar a importação do litoral para o interior",
 desc="Levar a carga a um porto seco tem custo fixo e diária menor. Veja a conta com tarifas de edital de 2026 e a partir de que dia o desvio compensa.",
 alt="Coluna alta, seta e coluna baixa com uma moeda de real",
 llms="porto seco: recinto alfandegado de uso público fora da zona primária, por permissão ou concessão (Decreto 6.759/2009, arts. 11 e 12); a carga segue do porto em trânsito aduaneiro e é nacionalizada no interior; tarifas máximas de editais de 2026 por dez dias: Sorocaba 0,23%, Barueri 0,32%, Bauru 1,00%; exemplo de carga de US$ 100 mil por 16 dias: R$ 18.733 no porto e R$ 7.400 no porto seco, já com custo fixo de R$ 4.788.",
 curta="o porto seco compensa quando a carga vai demorar para ser liberada ou quando a empresa quer retirá-la aos poucos, e quando o recinto fica no caminho da fábrica. O desvio tem custo fixo: o pátio de saída no porto, o trânsito aduaneiro e a movimentação na chegada. Em troca, a guarda sai mais barata. No nosso exemplo, com retirada em 16 dias, a economia foi de R$ 11.334 com a tarifa mais baixa e de R$ 2.592 com a mais alta.",
 corpo="""
## A fábrica fica a oitenta quilômetros da aduana do interior
Uma indústria de embalagens importa US$ 100 mil em filmes plásticos por contêiner. A carga desce em Santos, e a fábrica fica perto de Sorocaba. O despacho costuma levar duas semanas, porque o produto depende de laudo e porque o financeiro prefere pagar os tributos quando a produção chama.

O dono ouviu que existe alfândega no interior e perguntou: qual conta fecha, a de Santos ou a do porto seco? A dúvida serve a quem importa para longe do litoral, e também a quem paga todo mês por dias de porto que não usa.

## O que muda de nome e o que muda de lugar
Recinto alfandegado é qualquer local em que a Receita autoriza guardar mercadoria que ainda não foi nacionalizada. O terminal do porto é um deles. Porto seco é o recinto que fica fora da área de portos e aeroportos, aberto ao público, com operação por permissão ou concessão (Brasil, 2009, arts. 11 e 12). O CLIA, centro logístico e industrial aduaneiro, faz trabalho parecido com outro tipo de licença.

Trânsito aduaneiro é a viagem entre os dois sem pagamento de tributo. A carga sai do porto com o imposto suspenso e só é despachada no destino. O país tem 25 portos secos e 37 CLIAs, segundo levantamento de dezembro de 2026 (Instituto de Pesquisas em Direito Aduaneiro, 2026).

## Por que a licitação baixa a diária
O porto seco nasce de licitação da Receita, e vence quem oferece o maior desconto sobre uma tarifa máxima. O desconto vale para a guarda e para a movimentação durante todo o contrato (Brasil, 2026). O terminal marítimo não passa por isso: a tabela dele é livre. Essa é uma das razões de a diária no interior ser menor. A outra é o terreno, mais barato do que cais.

Há também mais tempo antes de a carga ser considerada abandonada. No porto, são noventa dias da descarga. No porto seco, contam-se quarenta e cinco dias depois de vencido o prazo de permanência no recinto (Brasil, 2009, art. 642), e a soma costuma chegar a cento e vinte (Instituto de Pesquisas em Direito Aduaneiro, 2026).

GRAF|No interior, a tarifa máxima varia mais de quatro vezes|Tarifa máxima de armazenagem em editais de 2026, em % do valor, por dez dias|Instituto de Pesquisas em Direito Aduaneiro (2026). O Ecoporto, para comparação, cobra 1,20% pelos primeiros oito dias.
: Sorocaba = 23 | 0,23%
: Barueri = 32 | 0,32%
: Bauru = 100 | 1,00% | *

O Gráfico 1 já avisa que não existe “o preço do porto seco”. Um recinto com pouca carga precisa de tarifa maior para se pagar.

## A conta da fábrica de embalagens
Calculamos com a tabela pública do Ecoporto, em Santos (Ecoporto Santos, 2025), e com as tarifas máximas do edital de Sorocaba, antes do desconto. O dólar é de R$ 5,6768 (Banco Central do Brasil, 2026), e a carga vale R$ 567.680 em um contêiner de vinte pés com vinte toneladas.

O desvio tem uma parte fixa. São R$ 2.435 pelo pátio de saída em trânsito, R$ 853 de movimentação na chegada, a R$ 42,64 por tonelada, e R$ 1.500 de transporte e documentação a mais, valor que supusemos. Total: R$ 4.788. Depois disso, cada dez dias custam R$ 1.306 em Sorocaba.

TAB|Santos ou interior, conforme os dias até a liberação|Cálculo nosso. Ecoporto sem o adicional por período. Porto seco com a parcela fixa de R$ 4.788 e sem desconto de licitação.
| Dias até retirar | No porto | Porto seco a 0,23% | Porto seco a 1,00% |
| 8 | R$ 6.812 | R$ 6.094 | R$ 10.465 |
| 16 | R$ 18.733 | R$ 7.400 | R$ 16.142 |
| 24 | R$ 40.873 | R$ 8.705 | R$ 21.819 |

Com oito dias, há empate técnico na tarifa baixa e prejuízo na alta. Com dezesseis, o interior ganha nas duas colunas da Tabela 1, por R$ 11.334 ou por R$ 2.592. A indústria demora duas semanas, e por isso o desvio fecha para ela.

AD

## O que derruba a vantagem
O caminhão é o primeiro suspeito. O frete até a fábrica seria pago de qualquer modo, então só conta o que for desvio. Se o porto seco ficar fora da rota, o custo extra pode subir até R$ 12.834 antes de anular o ganho de dezesseis dias com a tarifa baixa. Com a tarifa de Bauru, o limite cai para R$ 4.092.

O segundo é o terminal de origem. A mesma carga, no Rio, pagaria R$ 15.214 por dezesseis dias, R$ 3.519 a menos do que em Santos. O terceiro é a pressa. Carga em canal verde, com documento pronto e caminhão marcado, sai do porto em poucos dias, e nesse caso o trânsito só acrescenta etapas.

O quarto é a taxa de segregação, o THC2, que alguns terminais cobram para entregar a carga a outro recinto. Na tabela que usamos ela estava suspensa. Se voltar, entra na parcela fixa. Explicamos a disputa no texto sobre [armazenagem no porto](/artigos/armazenagem-portuaria-cobranca-como-contestar/).

## Em Minas, quem decidiu foi o ICMS
Em 2015, pesquisadores ouviram cinco clientes do porto seco de Varginha. Quatro disseram que levar a carga para lá reduz a armazenagem. Uma fabricante de autopeças discordou, porque gasta mais com caminhão. E duas explicaram que mantinham a operação por causa do benefício de ICMS de Minas, mesmo com transporte mais caro (Cazelato et al., 2016). São cinco empresas, sem valores publicados. Ainda assim, o recado é útil: a conta logística pode perder para a tributária.

Esse motivo tem data para enfraquecer. Os benefícios de ICMS diminuem entre 2029 e 2032 e acabam com o imposto em 2033 (Brasil, 2023). Quem assina contrato longo no interior por causa do estado precisa refazer a soma sem ele.

Na Europa, o porto seco foi pensado com trem. O estudo mais citado sobre o conceito, da universidade sueca Chalmers, separa recintos distantes, médios e próximos do mar, e vê o ganho maior na ferrovia, que tira caminhões da estrada e do pátio (Roso; Woxenius; Lumsden, 2009, por resumo). Aqui, a ligação é quase toda rodoviária, e a distância pesa mais.

## Teste com um contêiner
A indústria deve desviar a carga, desde que cote o recinto que já opera na região: o edital que usamos ainda é de um contrato futuro.

Comece pelos seus últimos seis embarques e anote o dia em que cada um saiu do porto. Se a maioria passou de dez dias, peça ao porto seco uma proposta com quatro números: percentual por período, movimentação, mínimo e seguro. Peça ao transportador o preço do trânsito aduaneiro. Com isso, monte a Tabela 1 da sua empresa.

O trânsito deve ser pedido antes da atracação. O Ecoporto, por exemplo, exige aviso de dois dias e cobra mais de quem perde o prazo. Combine a instrução com o despachante antes do embarque. Se a demora vem de falta de caixa para os tributos, compare também o custo de [financiamento ou capital de giro](/artigos/financiamento-ou-capital-de-giro-custo-total/). E veja [como o preço muda de um terminal para outro](/artigos/terminal-de-uso-privado-e-porto-organizado-preco/) antes de trocar o porto de chegada.
""",
 refs=["BANCO CENTRAL DO BRASIL. **Cotações e boletins**: dólar PTAX de 31 dez. 2026. Brasília, DF, 2026. Disponível em: <https://www.bcb.gov.br/estabilidadefinanceira/historicocotacoes>. Acesso em: 1 jan. 2027.","BRASIL. **Decreto nº 6.759, de 5 de fevereiro de 2009**. Regulamento Aduaneiro. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2009/decreto/d6759.htm>. Acesso em: 1 jan. 2027.","BRASIL. **Emenda Constitucional nº 132, de 20 de dezembro de 2023**. Altera o Sistema Tributário Nacional. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc/emc132.htm>. Acesso em: 1 jan. 2027.","BRASIL. Receita Federal. **Edital da Concorrência RFB/SRRF08 nº 90005/2026**: porto seco em Sorocaba. São Paulo, 2026. Disponível em: <https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/licitacoes-e-contratos/licitacoes/rfb/unidades-federativas-uf/sp/srrf08-uasg-170133/2026/conc-srrf08-no-90005-2026-uasg-170133-permissao-para-prestacao-dos-servicos-publicos-de-movimentacao-e-armazenagem-de-mercadorias-em-porto-seco-a-ser-instalado-no-municipio-de-sorocaba-sp/edital_conc-eletr-90005-2026.pdf>. Acesso em: 1 jan. 2027.","CAZELATO, L. et al. As motivações para a utilização dos portos secos: um estudo de caso do Porto Seco de Varginha-MG. In: SIMPÓSIO DE EXCELÊNCIA EM GESTÃO E TECNOLOGIA, 13., 2016, Resende. **Anais** [...]. Resende: AEDB, 2016. Disponível em: <https://www.aedb.br/seget/arquivos/artigos16/5024100.pdf>. Acesso em: 1 jan. 2027.","ECOPORTO SANTOS. **Tabela geral de preços**: divulgação em 11 dez. 2025. Santos, 2025. Disponível em: <https://wappstorge.blob.core.windows.net/assets/ecoporto-santos/files/tarifas/TGP-Ecoporto-2025-2026.pdf>. Acesso em: 1 jan. 2027.","INSTITUTO DE PESQUISAS EM DIREITO ADUANEIRO. **Porto seco e EADI**: mapa, custo, prazos e licitação. [S.l.], 25 dez. 2026. Disponível em: <https://institutoaduaneiro.com.br/atlas/porto-seco/>. Acesso em: 1 jan. 2027.","ROSO, V.; WOXENIUS, J.; LUMSDEN, K. The dry port concept: connecting container seaports with the hinterland. **Journal of Transport Geography**, v. 17, n. 5, p. 338-345, 2009. Resumo disponível em: <https://econpapers.repec.org/RePEc:eee:jotrge:v:17:y:2009:i:5:p:338-345>. Acesso em: 1 jan. 2027."], pitch="", msg="", chamada="",
 faq=[("Pago os tributos no porto ou no porto seco?", "No porto seco, quando a declaração de importação for registrada lá. Durante o trânsito aduaneiro, os tributos ficam suspensos, e a empresa transportadora assume um termo de responsabilidade. Isso permite deixar a mercadoria guardada e pagar perto do uso. Se a carga for grande, alguns recintos operam com entreposto, um regime em que a mercadoria pode ser nacionalizada em partes, conforme a venda. Pergunte se o recinto tem essa habilitação e quanto cobra por ela. Em março de 2027, CBS e IBS entram na conta da importação e passam a ser devidos até a entrega da mercadoria, o que aumenta o valor de adiar a saída."),
      ("O porto seco é mais rápido para liberar?", "Nem sempre. A Receita usa os mesmos canais de conferência em qualquer recinto, e o trânsito acrescenta a viagem e a agenda de duas pontas. O ganho de prazo aparece quando o recinto tem menos fila para inspeção e quando órgãos como Anvisa e Ministério da Agricultura atendem lá com agenda curta. Peça ao recinto o tempo médio entre a chegada e o desembaraço nos últimos três meses, separado por canal. Sem esse número, conte com prazo igual e decida pelo custo. Para carga com pressa, o melhor atalho costuma ser registrar a declaração antes da chegada ao porto."),
      ("Posso exportar pelo porto seco?", "Pode, se o recinto for autorizado a operar com exportação. A carga é conferida no interior, recebe o lacre e segue em trânsito até o navio, já liberada. Isso ajuda quem perde embarque por fila no porto e quem junta mercadoria de vários fornecedores. A tarifa da exportação costuma ser contada em períodos de trinta dias, mais longos do que os da importação. Compare com o custo de entregar direto no terminal e verifique o horário limite do armador. Se a sua carga já passa sem conferência na maioria das vezes, o benefício fica menor."),
      ("Quem responde se a carga sumir no caminho?", "No trânsito aduaneiro, o transportador responde perante a Receita pelos tributos suspensos, e perante você pelo valor da mercadoria. Depois da chegada, o porto seco vira o depositário e responde pela guarda. O risco está na passagem de uma mão para a outra. Exija que lacre, peso e avaria sejam anotados na saída do porto e na entrada do recinto. Confira também se a sua apólice de transporte internacional cobre o trecho até o porto seco ou termina no terminal marítimo, porque muitas param no primeiro. A extensão custa pouco perto do valor do contêiner."),
      ("E se não houver porto seco perto da fábrica?", "Então a comparação muda de forma. Primeiro, veja se existe um CLIA ou um recinto próximo ao porto, com diária menor e pouca estrada. Segundo, negocie com o terminal marítimo um período maior ou um teto por contêiner. Terceiro, ataque a causa da demora: documento, licença ou dinheiro para os tributos. No exemplo, reduzir a permanência de dezesseis para oito dias em Santos economizaria R$ 11.921, mais do que o desvio para o interior. Muitas vezes, arrumar o processo sai mais barato do que mudar o endereço da carga.")],
 fontes=[], leia=["armazenagem-portuaria-cobranca-como-contestar", "terminal-de-uso-privado-e-porto-organizado-preco", "financiamento-ou-capital-de-giro-custo-total"],
 casos=[("Minha carga passa de dez dias no porto", "Levantamos os últimos embarques, calculamos o ponto em que o desvio compensa e pedimos proposta aos recintos da sua rota.", "Olá! Li o artigo sobre porto seco. Minha carga demora no porto e quero comparar."),
  ("Uso porto seco por causa do ICMS", "Refazemos a conta com e sem o benefício do estado, ano a ano até 2033, e revisamos o prazo do contrato.", "Olá! Li o artigo sobre porto seco. Uso o benefício de ICMS e quero rever a conta."),
  ("Recebi proposta de um recinto do interior", "Lemos tarifa, valor mínimo, seguro e responsabilidade durante o trânsito, e apontamos o que negociar com o recinto antes da assinatura.", "Olá! Li o artigo sobre porto seco. Tenho uma proposta de recinto alfandegado para avaliar.")],
 venda=dict(h="O desvio economizou R$ 11.334 no exemplo. E nos seus embarques?", abre="A conta do porto seco fecha para uns e dá prejuízo a outros com a mesma tarifa. O que decide é o número de dias, a rota do caminhão e o imposto do estado. Com seis embarques passados, dá para saber de que lado a sua empresa está. Fazemos a comparação com você:",
  faz=["calculamos o dia a partir do qual o desvio compensa na sua rota;", "pedimos e comparamos propostas de recintos e transportadores;", "revisamos o contrato de armazenagem e a cobertura do seguro no trajeto."],
  manda="Envie as faturas de terminal dos últimos seis embarques e o endereço da fábrica.",
  prazo="O pedido de trânsito é feito antes da atracação: decida enquanto o navio está no mar.", msg="Olá! Li o artigo sobre porto seco e quero saber se compensa para a minha importação."))
TEMA = "comercio-exterior"; OUTROS_TEMAS = ["preco-e-margem"]; SUBTEMA = "porto-e-frete"
AREA = "gestao-administrativa-e-processos"
ANCORA = "Porto ou porto seco: a conta"
CONVITE = ("Sua carga vai para o interior? Diga quantos dias ela fica no porto, e calculamos o desvio.", None)
CAPA = ("contratos", lambda c: f'{c._barras(250, 480, [310], (), 130, 30)}{c.arrow(440, 330, 660, 330)}{c._barras(720, 480, [120], (0,), 130, 30)}{c.coin(980, 300, 76, "R$", fs=54)}')
