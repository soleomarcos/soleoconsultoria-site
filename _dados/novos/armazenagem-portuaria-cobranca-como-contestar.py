# -*- coding: utf-8 -*-
# contas: mapa_mil/B086/contas.py, bloco 1. CIF R$ 567.680; até o dia 5, 2.384; 6 a 11, 4.541; 12 a 17, 8.288; 18 a 23, 10.672
ARTIGO = dict(slug="armazenagem-portuaria-cobranca-como-contestar", data="2027-03-02", chip=("contratos", "Importação"), crumb="Armazenagem no porto",
 title="Armazenagem portuária: como conferir e contestar a cobrança",
 h1="Armazenagem no porto: como a cobrança por período funciona, quando o THC2 é devido e o que dá para contestar",
 desc="A conta do terminal sobe em degraus e um dia pode custar R$ 8.288. Veja como conferir período, base e taxas, e em que pé está o THC2 nos tribunais.",
 alt="Quatro colunas que crescem em degraus e uma moeda de real",
 llms="armazenagem portuária: cobrança em percentual do valor CIF por período, com preço livre e tabela pública (Resolução Antaq 72/2022, art. 5º); na tabela do Rio Brasil Terminal para 2027, carga de US$ 100 mil paga R$ 6.926 até o dia 11 e R$ 15.214 a partir do dia 12; THC2 ou SSE: o STF restabeleceu a norma da Antaq em 2026, a Primeira Turma do STJ já declarou a cobrança ilegal e a Segunda Turma está dividida; terminais mantêm o item suspenso em tabela.",
 curta="a armazenagem costuma ser devida, porque o terminal guardou a carga. O valor é que se contesta: período contado errado, base inflada, mínimo aplicado sem necessidade e serviço que ninguém pediu. Quanto ao THC2, cobrado quando a carga segue para outro recinto alfandegado, a norma da Antaq permite, mas o STJ está dividido e há terminais que mantêm a cobrança suspensa na própria tabela. Peça a tabela vigente antes de pagar.",
 corpo="""
## Um caminhão que atrasou uma tarde
A carga de uma loja de ferramentas estava liberada pela Receita no dia 11 depois da descarga. O caminhão chegou às 17h, a fila fechou às 18h, e a retirada ficou para a manhã seguinte. Na fatura do terminal apareceu uma linha nova, de R$ 8.288, chamada “segundo período”.

O importador quer saber duas coisas: se um dia pode custar tanto e se o THC2, que um concorrente disse ter deixado de pagar, também é devido por ele. A resposta serve a quem importa por qualquer porto, porque a lógica da conta se repete de terminal em terminal.

## As palavras da fatura
Armazenagem é o preço da guarda da mercadoria. Na importação ela quase sempre é um percentual do valor CIF, que soma mercadoria, frete e seguro internacional. Período é o bloco de dias que esse percentual compra: cinco, seis, oito ou dez, conforme o terminal. Quem usa um dia do bloco paga o bloco inteiro.

THC é a movimentação da carga entre o navio e o pátio. O armador costuma cobrá-la junto com o frete. Já o THC2, que a Antaq chama de serviço de segregação e entrega, ou SSE, remunera a separação do contêiner que sai logo para ser despachado em outro recinto alfandegado, como um porto seco. Quem nacionaliza a carga no próprio terminal não usa esse serviço.

## Preço livre, com tabela na parede
Nenhum órgão fixa o preço da armazenagem. A Antaq deixa o valor à negociação, com três limites: tabela pública, aviso de trinta dias antes de mudar e proibição de abuso, que ela pode arbitrar (Agência Nacional de Transportes Aquaviários, 2022, art. 5º). O motivo é prático. Depois que o navio atraca, o importador não troca de terminal, e só a tabela conhecida antes permite comparar.

Há também a força de quem guarda a coisa. O Código Civil deixa o depositário reter a mercadoria até receber o que lhe devem (Brasil, 2002, art. 644). Em 2024, uma sentença paulista considerou lícita a retenção por falta de pagamento de uma guarda de poucas horas no pátio, e disse que THC, SSE e guarda são serviços diferentes (Tribunal de Justiça de São Paulo, 2024). Por isso, brigar com a carga lá dentro é caro.

## Por que o dia 12 dobrou a conta
Usamos uma carga de US$ 100 mil CIF, ou R$ 567.680 pelo dólar de 31 de dezembro de 2026 (Banco Central do Brasil, 2026), em um contêiner de vinte pés. Os percentuais são os da tabela do Rio Brasil Terminal com vigência em 4 de janeiro de 2027 (Rio Brasil Terminal, 2026). Escolhemos essa por ser pública e recente.

TAB|A conta da loja de ferramentas em cada faixa de dias|Cálculo nosso com a tabela do Rio Brasil Terminal. Não inclui movimentação, pesagem e outros serviços.
| Dias após a descarga | Percentual da faixa | Valor da faixa | Total acumulado |
| 1 a 5 | 0,42% | R$ 2.384 | R$ 2.384 |
| 6 a 11 | 0,80% | R$ 4.541 | R$ 6.926 |
| 12 a 17 | 1,46% | R$ 8.288 | R$ 15.214 |
| 18 a 23 | 1,88% | R$ 10.672 | R$ 25.886 |

Retirar no dia 11 custaria R$ 6.926. No dia 12, a Tabela 1 mostra R$ 15.214. O atraso de uma tarde comprou seis dias de guarda, dos quais cinco não foram usados.

GRAF|A conta sobe em degraus, e cada degrau é maior|Total de armazenagem em R$ mil, pelo dia da retirada|Cálculo nosso, com os valores da Tabela 1
: Dia 5 = 2 | R$ 2,4 mil
: Dia 11 = 7 | R$ 6,9 mil
: Dia 12 = 15 | R$ 15,2 mil | *
: Dia 18 = 26 | R$ 25,9 mil

O Gráfico 1 orienta a agenda do caminhão. Entre o dia 12 e o 17, correr não economiza nada. Nos dias 5, 11 e 17, uma hora de antecedência vale milhares de reais.

AD

## Cinco linhas para conferir antes de pagar
A cobrança tem defeitos comuns, e cada um pede uma prova diferente.

TAB|O que olhar na fatura do terminal|Elaboração nossa, com base na Resolução Antaq nº 72 e nas tabelas dos terminais.
| Linha | O erro possível | O que pedir |
| Início da contagem | Dia da descarga contado quando a tabela manda começar no seguinte | Registro de entrada do contêiner |
| Base de cálculo | Percentual aplicado sobre CIF com tributos somados | Declaração de importação |
| Valor mínimo | Mínimo cobrado junto com o percentual | Tabela vigente na data da descarga |
| Período extra | Carga liberada e sem janela para retirar | Protocolo do pedido de agendamento |
| Serviços | Posicionamento, pesagem ou SSE sem solicitação | Ordem de serviço assinada |

Um exemplo do segundo erro da Tabela 2: se os tributos aumentarem a base em 30%, a conta até o dia 17 sobe R$ 4.564. No quarto, a loja só tem razão se provar que pediu a retirada até o dia 11 e o terminal não ofereceu horário. Se o atraso foi do caminhão dela, o período é devido.

## THC2: três respostas ao mesmo tempo
O Tribunal de Contas havia mandado suspender a cobrança. Em 2025, o Supremo anulou essa ordem e devolveu a validade à norma da Antaq. A decisão se tornou definitiva em 28 de outubro de 2026 (Bessa, 2026). O Supremo tratou de competência: disse quem pode regular. Não julgou se a taxa é justa em cada terminal.

Essa parte ficou com o STJ, que não fala a uma só voz. A Primeira Turma declarou a cobrança ilegal, por entender que o terminal encarece o serviço do concorrente que também armazena (Primeira..., 2025). Na Segunda Turma, dois ministros consideraram a taxa válida, uma ministra a considerou sempre indevida, e um pedido de vista parou o julgamento (Vital, 2026).

Na prática, olhe a tabela. A do Rio traz o SSE por R$ 2.433,46 com a nota de que a cobrança está “temporariamente suspensa”. A do Ecoporto, em Santos, lista R$ 428,40, também suspensos (Ecoporto Santos, 2025). Se o item vier em uma fatura desses terminais, peça o fundamento. Quem transfere cinco contêineres por mês para um porto seco, ao preço do Rio, discute R$ 146.008 por ano.

A conclusão se inverte se houver contrato. Empresa que aceitou o serviço e o preço por escrito tem menos espaço para pedir o dinheiro de volta do que aquela que recebeu a cobrança sem ter escolhido.

## O que os americanos perguntam primeiro
Nos Estados Unidos, a autoridade marítima avalia a cobrança por uma pergunta: ela serve de incentivo financeiro para a carga andar? Quando o importador não consegue retirar porque o terminal não deu acesso, ou a carga está em inspeção do governo, a cobrança perde parte do sentido (Estados Unidos, 2026). O argumento ajuda na negociação brasileira, embora não obrigue o terminal daqui.

O preço também depende de como o contrato reparte a folga. Um estudo com modelo matemático comparou contratos de dias livres e de espaço livre, e o segundo deu mais lucro a quem compra a folga do terminal (Yu; Tian; Yu, 2014). É um modelo, sem dados brasileiros. A lição aproveitável é que folga se negocia antes, e em mais de um formato.

## Pague o que é certo e discuta o resto
A loja deve pagar. O caminhão era dela, e o dia 12 abriu período novo. O THC2 não entra, porque a carga foi nacionalizada no terminal.

Se o erro for do terminal, mande a contestação por escrito em até dois dias, com o valor que você reconhece e o documento que derruba o restante. Carga presa por valor discutido permite depositar a quantia em juízo (Brasil, 2002, art. 335, V) e retirar a mercadoria enquanto o processo anda, se o juiz autorizar.

Na próxima compra, peça a tabela antes do embarque e marque no calendário o último dia de cada período. Compare também [o preço entre terminais privados e arrendados](/artigos/terminal-de-uso-privado-e-porto-organizado-preco/) e veja [quando levar a carga a um porto seco](/artigos/porto-seco-quando-compensa-importacao/). Se o atraso veio de prestador seu, [a multa do contrato](/artigos/multa-contratual-quanto-pode-cobrar/) pode cobrir o degrau.
""",
 refs=["AGÊNCIA NACIONAL DE TRANSPORTES AQUAVIÁRIOS. **Resolução nº 72, de 30 de março de 2022**. Serviços de movimentação e armazenagem de contêineres. Brasília, DF, 2022. Disponível em: <https://www.legisweb.com.br/legislacao/?id=429805>. Acesso em: 1 jan. 2027.","BANCO CENTRAL DO BRASIL. **Cotações e boletins**: dólar PTAX de 31 dez. 2026. Brasília, DF, 2026. Disponível em: <https://www.bcb.gov.br/estabilidadefinanceira/historicocotacoes>. Acesso em: 1 jan. 2027.","BESSA, C. THC2: o Supremo encerrou a disputa que importava? **Consultor Jurídico**, 5 nov. 2026. Sobre o Mandado de Segurança nº 40.087/DF. Disponível em: <https://www.conjur.com.br/2026-nov-05/thc2-o-supremo-encerrou-a-disputa-que-importava/>. Acesso em: 1 jan. 2027.","BRASIL. **Lei nº 10.406, de 10 de janeiro de 2002**. Institui o Código Civil. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm>. Acesso em: 1 jan. 2027.","ECOPORTO SANTOS. **Tabela geral de preços**: divulgação em 11 dez. 2025. Santos, 2025. Disponível em: <https://wappstorge.blob.core.windows.net/assets/ecoporto-santos/files/tarifas/TGP-Ecoporto-2025-2026.pdf>. Acesso em: 1 jan. 2027.","ESTADOS UNIDOS. **Code of Federal Regulations**, título 46, seção 545.5. Interpretation of Shipping Act of 1984: unjust and unreasonable practices with respect to demurrage and detention. Ithaca: Cornell Law School, 2026. Disponível em: <https://www.law.cornell.edu/cfr/text/46/545.5>. Acesso em: 1 jan. 2027.","PRIMEIRA Turma declara ilegal cobrança de tarifa para entrega de cargas em terminais retroportuários. **Lex Editora**, 29 jan. 2025. Sobre o Recurso Especial nº 1.899.040. Disponível em: <https://www.lex.com.br/primeira-turma-declara-ilegal-cobranca-de-tarifa-para-entrega-de-cargas-em-terminais-retroportuarios/>. Acesso em: 1 jan. 2027.","RIO BRASIL TERMINAL. **Tabela de preços**: vigência em 4 jan. 2027. Rio de Janeiro, 2026. Disponível em: <https://www.riobrasilterminal.com/tabeladeprecos>. Acesso em: 1 jan. 2027.","TRIBUNAL DE JUSTIÇA DE SÃO PAULO. **Núcleo Especializado em Direito Marítimo declara validade de cobrança de guarda provisória por terminal portuário**. São Paulo, 26 jun. 2024. Processos nº 1000018-11.2024.8.26.0536 e nº 1000304-23.2023.8.26.0536. Disponível em: <https://www.tjsp.jus.br/Noticias/Noticia?codigoNoticia=99692>. Acesso em: 1 jan. 2027.","VITAL, D. STJ diverge sobre legalidade de taxa de separação de contêineres. **Consultor Jurídico**, 20 dez. 2026. Sobre o Recurso Especial nº 1.886.501. Disponível em: <https://www.conjur.com.br/2026-dez-20/stj-diverge-sobre-legalidade-de-taxa-de-separacao-de-conteineres/>. Acesso em: 1 jan. 2027.","YU, M.; TIAN, L.; YU, L. Pricing scheme of ocean carrier for inbound container storage for assistance of container supply chain finance. **Discrete Dynamics in Nature and Society**, v. 2014, art. 216057, 2014. Disponível em: <https://core.ac.uk/download/206711244.pdf>. Acesso em: 1 jan. 2027."], pitch="", msg="", chamada="",
 faq=[("O terminal pode segurar minha carga até eu pagar?", "Em regra, sim. Quem guarda a mercadoria tem direito de retê-la até receber pela guarda (Brasil, 2002, art. 644), e a Justiça paulista já aplicou essa regra a terminal portuário (Tribunal de Justiça de São Paulo, 2024). O direito vale para o que é devido, não para qualquer número escrito na fatura. Se você discorda de uma parte, pague ou ofereça a parte certa por escrito e explique a diferença. Mantida a recusa, o caminho é depositar o valor em juízo e pedir a entrega. Compare antes o custo da ação com o do próximo período, porque a diferença pode não pagar a briga."),
      ("Posso pedir de volta o THC2 que já paguei?", "Depende de como pagou. Junte as faturas, a tabela da época, o contrato com o recinto que recebeu a carga e qualquer ressalva feita no pagamento. Se quem pagou foi o porto seco e repassou o valor a você, é preciso ver quem tem o direito de pedir. A Primeira Turma do STJ já considerou a cobrança ilegal (Primeira..., 2025), mas a Segunda Turma ainda não decidiu (Vital, 2026). Com a questão aberta, a ação tem chance e tem custo se for perdida. Some o valor dos últimos anos e compare com a despesa do processo antes de escolher."),
      ("Existem dias sem cobrança de armazenagem na importação?", "Alguns terminais dão, outros não. Na tabela do Rio que usamos, não há franquia: os primeiros cinco dias já custam 0,42% do valor CIF, e a armazenagem propriamente dita começa no sexto (Rio Brasil Terminal, 2026). Os dias livres que aparecem na proposta de frete costumam ser outra coisa: referem-se ao uso do contêiner, que pertence ao armador. São dois relógios diferentes, com credores diferentes. Pergunte ao agente de carga a qual deles a folga se refere e peça a resposta por escrito, com o número de dias e a data em que a contagem começa."),
      ("A tabela do terminal pode ser negociada?", "Pode. O preço é livre, e a tabela pública funciona como teto para quem não negociou. Empresa com embarques frequentes consegue desconto no percentual, período maior, dias sem cobrança ou teto por contêiner. Leve ao terminal três números: contêineres por ano, valor médio da carga e dias médios de permanência. Quem retira rápido ocupa menos pátio e tem bom argumento. Registre o acordo em contrato, com prazo e forma de reajuste, porque uma condição combinada por telefone não aparece na fatura. Pergunte também se o acordo vale para carga que mudar de navio ou de despachante."),
      ("Reclamo na Antaq, no Cade ou na Justiça?", "Cada porta resolve um problema. A Antaq recebe reclamação de preço abusivo, serviço não prestado e tabela que não foi publicada, e pode arbitrar o valor (Agência Nacional de Transportes Aquaviários, 2022, art. 5º). O Cade examina conduta que prejudica a concorrência, e raramente devolve dinheiro a um importador. A Justiça serve para liberar a carga, anular a cobrança ou reaver o que foi pago. Para uma fatura isolada, comece pelo terminal, com prazo curto. Para um valor que se repete todo mês, a reclamação à Antaq ajuda a formar prova para as outras duas.")],
 fontes=[], leia=["terminal-de-uso-privado-e-porto-organizado-preco", "porto-seco-quando-compensa-importacao", "multa-contratual-quanto-pode-cobrar"],
 casos=[("A fatura veio maior do que eu esperava", "Refazemos a conta com a tabela vigente na data da descarga, separamos o que é devido e escrevemos a contestação do restante.", "Olá! Li o artigo sobre armazenagem no porto. Quero conferir uma fatura de terminal."),
  ("Transfiro carga para porto seco e pago THC2", "Somamos o que foi cobrado, lemos o contrato com o recinto e avaliamos pedido de devolução, acordo ou espera pelo STJ.", "Olá! Li o artigo sobre THC2. Minha empresa paga essa taxa e quero avaliar."),
  ("O terminal não libera a carga", "Calculamos o próximo período, oferecemos a parte reconhecida e preparamos o depósito em juízo, se for o caminho mais barato.", "Olá! Li o artigo sobre armazenagem. O terminal está retendo minha carga por causa do pagamento.")],
 venda=dict(h="Um dia custou R$ 8.288 no exemplo. Quantos períodos você pagou no ano?", abre="A fatura do terminal mistura o que é devido com o que pode ser discutido, e quase ninguém refaz a soma. Com a tabela, a declaração e as datas, a conferência leva pouco tempo e mostra se vale contestar, negociar desconto ou mudar de terminal. Fazemos essa leitura com você:",
  faz=["refazemos as faturas dos últimos embarques, período por período;", "escrevemos a contestação ao terminal com o valor reconhecido e as provas;", "negociamos percentual, período e teto para os próximos contêineres."],
  manda="Envie as faturas do terminal, a declaração de importação e o comprovante de retirada.",
  prazo="A contestação feita nos primeiros dias evita que outro período comece com a carga parada.", msg="Olá! Li o artigo sobre armazenagem no porto e quero conferir as faturas da minha empresa."))
TEMA = "comercio-exterior"; OUTROS_TEMAS = ["contratos"]; SUBTEMA = "porto-e-frete"
AREA = "contratos-empresariais"
ANCORA = "Conferir a armazenagem do porto"
CONVITE = ("Recebeu fatura de terminal? Diga o dia da descarga e o da retirada, e conferimos os períodos.", None)
CAPA = ("contratos", lambda c: f'{c._barras(240, 480, [60, 130, 230, 330], (2,), 90, 26)}{c.arrow(720, 330, 800, 330)}{c.coin(910, 330, 96, "R$", fs=66)}')
