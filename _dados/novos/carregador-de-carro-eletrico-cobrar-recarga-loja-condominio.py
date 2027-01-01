# -*- coding: utf-8 -*-
# contas: contas.py, bloco 1. Energia 885,15/MWh (MME, comercial, maio/2026); fixo 250/mês (12 mil em 60 meses + 50)
ARTIGO = dict(slug="carregador-de-carro-eletrico-cobrar-recarga-loja-condominio", data="2027-02-16", chip=("consult", "Energia"), crumb="Cobrança da recarga de carro elétrico",
 title="Carregador de carro elétrico: cobrar recarga é vender energia?",
 h1="Carregador de carro elétrico na loja ou no condomínio: cobrar pela recarga é vender energia?",
 desc="A Aneel deixa qualquer empresa cobrar pela recarga, com preço livre. O fisco pode ver venda de energia. Veja o custo por kWh e o aviso à distribuidora.",
 alt="Loja com um ponto de recarga e uma moeda ao lado",
 llms="Cobrança por recarga de veículo elétrico em loja e condomínio no Brasil: preço livre segundo a Aneel, comunicação prévia da REN 1.191/2026 com aplicação até 15/03/2027, lei paulista 18.403/2026, divergência entre ICMS e ISS, custo por kWh conforme o uso (R$ 2,14 a R$ 1,09), comparação com Califórnia e Reino Unido.",
 curta="para a Aneel, não. A recarga é um serviço que qualquer empresa pode oferecer e cobrar, com preço livre, sem virar distribuidora. Para o imposto, a resposta muda de endereço: São Paulo, Minas Gerais e Santa Catarina já trataram a recarga como venda de energia, sujeita ao ICMS, e o município de São Paulo a enquadrou como serviço, sujeito ao ISS.",
 corpo="""
## O cliente pergunta quanto custa carregar
Uma loja de materiais de construção instalou um carregador de 22 kW no estacionamento para atrair clientes. Nos dois primeiros meses, deixou a recarga aberta. No terceiro, um motorista de aplicativo passou a estacionar ali todas as noites, e a conta de luz mostrou. O dono quer cobrar, mas ouviu do eletricista que só a concessionária pode vender energia.

No condomínio ao lado, a discussão é parecida. Três moradores têm carro elétrico, a energia das vagas entra na conta comum, e os outros quarenta perguntam por que pagam por ela.

Cobrar pela recarga é vender energia? A resposta importa a lojas, hotéis, estacionamentos, síndicos e administradoras, porque dela dependem a autorização, o preço e o imposto.

## Três palavras para separar
Estação de recarga é o equipamento que liga o veículo à instalação elétrica do imóvel. Unidade consumidora é o imóvel com medidor próprio, que tem um titular perante a distribuidora. Distribuição é o serviço público de levar energia até o medidor, que depende de concessão.

O carregador fica depois do medidor. A loja compra a energia da distribuidora, já paga por ela e a usa em um equipamento seu. O que entrega ao motorista reúne energia, vaga, equipamento e tempo. Por isso a atividade não invade o serviço público, embora a energia seja a parte mais visível do que se cobra.

## O que a regra permite e o que passou a exigir
A agência reguladora admite a recarga por qualquer interessado, inclusive para fins comerciais, com preços livremente negociados (Aneel, 2026). Não há tabela, licença de distribuidora nem obrigação de cobrar o mesmo valor da conta de luz.

A novidade é o aviso. Uma resolução publicada em 15 de dezembro de 2026 determina que a instalação, a troca ou o aumento de potência de uma estação sejam comunicados antes à distribuidora. A comunicação informa a potência nominal e a máxima, o período de uso, se o ponto é público ou privado e qual é a unidade consumidora (Atlas Público, 2026). As distribuidoras têm até 15 de março de 2027 para aplicar a regra, e quem não avisa pode ser tratado como quem aumentou a carga sem autorização (Âmbar-e, 2026).

O motivo é físico. Um carregador de 22 kW puxa, sozinho, o que muitas lojas pequenas puxam inteiras. Se dez deles entram na mesma rua sem aviso, o transformador é que descobre.

TAB|Quem olha a recarga e o que pergunta|elaboração própria, com Aneel (2026), Atlas Público (2026), São Paulo (2026) e Sobral (2026).
| Quem olha | A pergunta | Resposta em fevereiro de 2027 |
| Aneel | Pode cobrar? | Sim, com preço livre |
| Distribuidora | Foi avisada? | Aviso antes de instalar ou aumentar a potência |
| Condomínio em São Paulo | Pode proibir? | Só com razão técnica ou de segurança documentada |
| Fisco estadual | É venda de energia? | SP, MG e SC já disseram que sim, com ICMS |
| Município de São Paulo | É serviço? | Sim, com ISS |

A Tabela 1 mostra por que a pergunta do título não tem uma resposta só. Cada órgão olha a mesma tomada com uma finalidade diferente, e a permissão da agência não resolve o imposto.

## Quanto custa cada kWh que sai do carregador
A loja precisa de um preço. Para a conta, usamos a tarifa média do comércio no país, de R$ 885,15 por MWh em maio de 2026 (Ministério de Minas e Energia, 2026), ou R$ 0,89 por kWh. O equipamento instalado custou R$ 12 mil, divididos em 60 meses, e a manutenção fica em R$ 50 por mês. São R$ 250 fixos, usados ou não. Os dois últimos valores são nossos, para o exemplo, e os tributos sobre a recarga ficam fora.

GRAF|Gráfico 1 – Custo de cada kWh vendido, em R$|Carregador com custo fixo de R$ 250 por mês|elaboração própria, com a tarifa média comercial do Ministério de Minas e Energia (2026).
: 200 kWh no mês = 2.14 | 2,14 | *
: 600 kWh no mês = 1.30 | 1,30
: 1.200 kWh no mês = 1.09 | 1,09
: Só a energia = 0.89 | 0,89

Com 200 kWh por mês, cerca de cinco recargas, cada kWh custa R$ 2,14, e a energia responde por menos da metade. Com 1.200 kWh, o custo cai para R$ 1,09. O Gráfico 1 explica o erro mais comum: repassar o preço da conta de luz. Quem cobra R$ 0,89 recupera a energia e paga o equipamento do próprio bolso.

AD

## Quando a resposta muda
Troque a loja por uma indústria atendida em média tensão. Ela paga também pela potência contratada, e 22 kW a mais podem custar perto de R$ 458 por mês em uma tarifa de R$ 20,82 por kW, antes de qualquer multa por ultrapassagem. Nesse caso, o horário da recarga pesa mais do que o preço. A conta está no artigo sobre [demanda contratada](/artigos/demanda-contratada-ultrapassagem-conta-de-luz-empresa/).

No condomínio, vender para terceiros deixa de ser o assunto, e o rateio ocupa o lugar. Se cada vaga tem medição, o morador reembolsa o que usou, mais uma parcela do equipamento comum. Se não tem, todos pagam pelo consumo de poucos, e a assembleia terá de escolher entre instalar medidores ou ligar cada vaga ao medidor do apartamento.

Em São Paulo, uma lei de fevereiro de 2026 dá ao condômino o direito de instalar o carregador na vaga privativa, por conta dele, com responsável técnico e comunicação ao condomínio, e só admite recusa com justificativa técnica ou de segurança documentada (São Paulo, 2026). Há quem questione se o estado podia legislar sobre condomínio, tema de direito civil reservado à União (Lima, 2026). Enquanto a dúvida não chega aos tribunais, recusar sem laudo é a posição mais fraca.

O imposto é o ponto menos estável. As respostas dos fiscos de São Paulo, Minas Gerais e Santa Catarina cobram ICMS sobre o valor da recarga, e a prefeitura paulistana a classifica como serviço (Sobral, 2026). Uma empresa na capital pode receber as duas cobranças pelo mesmo fato. Definir antes como a recarga aparece na nota fiscal custa menos do que discutir depois, e a escolha entra na conta de [como formar preço com CBS e IBS](/artigos/como-precificar-com-cbs-e-ibs/).

## Califórnia e Reino Unido já passaram por isso
Em 2010, a comissão que regula a energia na Califórnia decidiu que quem oferece recarga ao público não se torna concessionária (Califórnia, 2010). O regulador britânico chegou a resultado semelhante por um caminho curioso: fornecer energia, na lei de lá, é levá-la a um imóvel, e um carro não é imóvel. O operador do ponto não precisa de licença, e o teto de preço para revenda de energia não se aplica à recarga feita em equipamento próprio (Ofgem, 2022).

Os dois países liberaram a atividade cedo e mantiveram o controle sobre a rede. O Brasil está no mesmo caminho, com uma diferença que pesa no preço: aqui, o imposto ainda não escolheu entre mercadoria e serviço.

## Antes de ligar a cobrança
Cobrar é permitido, e o preço é livre. O que a empresa precisa decidir é se quer recuperar só a energia, recuperar o investimento ou ganhar com a recarga, porque cada objetivo leva a um valor diferente.

Três documentos resolvem a partida: o projeto elétrico com a potência do carregador e da entrada, o protocolo do aviso à distribuidora e a resposta do contador sobre ICMS ou ISS no seu endereço. Se o imóvel é alugado, acrescente a autorização do proprietário, porque a obra altera a instalação, e o [contrato de locação](/artigos/locacao-comercial-prazo-renovacao-multa/) costuma tratar de benfeitorias. Faça o aviso antes de ligar o equipamento, mesmo que a distribuidora ainda esteja preparando o formulário.
""",
 graficos=[],
 refs=["ÂMBAR-E. **Preciso avisar a distribuidora para instalar carregador de carro elétrico?** 29 dez. 2026. Disponível em: <https://ambare.com.br/preciso-avisar-a-distribuidora-para-instalar-carregador/>. Acesso em: 1 jan. 2027.","ANEEL. Agência Nacional de Energia Elétrica. **Veículos elétricos**. Brasília, DF, 2026. Disponível em: <https://www.gov.br/aneel/pt-br/assuntos/veiculos-eletricos>. Acesso em: 1 jan. 2027.","ATLAS PÚBLICO. **ANEEL cria mapa de disponibilidade de rede e exige comunicação prévia de estações de recarga de veículos elétricos**. 15 dez. 2026. Disponível em: <https://atlaspublico.com.br/noticias/aneel-cria-mapa-de-disponibilidade-de-rede-e-exige-110921>. Acesso em: 1 jan. 2027.","CALIFÓRNIA. Public Utilities Commission. **Decision 10-07-044**: electric vehicle service providers. San Francisco, 2010. Disponível em: <https://docs.cpuc.ca.gov/PUBLISHED/FINAL_DECISION/121450-03.htm>. Acesso em: 1 jan. 2027.","LIMA, L. B. A. Lei 18.403/26 de SP: recarga de veículos elétricos em condomínios. **Migalhas Edilícias**, Ribeirão Preto, 19 mar. 2026. Disponível em: <https://www.migalhas.com.br/coluna/migalhas-edilicias/452093/lei-18-403-26-de-sp-recarga-de-veiculos-eletricos-em-condominios>. Acesso em: 1 jan. 2027.","MINISTÉRIO DE MINAS E ENERGIA. **Informativo tarifário do setor elétrico**: 1º semestre de 2026. Brasília, DF, 2026. Disponível em: <https://www.gov.br/mme/pt-br/assuntos/secretarias/secretaria-nacional-energia-eletrica/informativo-tarifario-do-setor-eletrico/informativo-tarifario-do-setor-eletrico-semestral-ano-2026.pdf/@@download/file>. Acesso em: 1 jan. 2027.","OFGEM. **Taking charge**: selling electricity to electric vehicle drivers. Londres, 9 mar. 2022. Disponível em: <https://www.ofgem.gov.uk/sites/default/files/2022-03/Taking%20charge%20-%20selling%20electricity%20to%20EV%20drivers%20-%20accessible%201.4.pdf>. Acesso em: 1 jan. 2027.","SÃO PAULO (Estado). **Lei nº 18.403, de 18 de fevereiro de 2026**. Instalação de estações de recarga em condomínios. São Paulo: Assembleia Legislativa, 2026. Disponível em: <https://www.al.sp.gov.br/repositorio/legislacao/lei/2026/lei-18403-18.02.2026.html>. Acesso em: 1 jan. 2027.","SOBRAL, G. A. Eletropostos: ICMS ou ISS na recarga de veículos elétricos? **Migalhas de Peso**, Ribeirão Preto, 9 nov. 2026. Disponível em: <https://www.migalhas.com.br/depeso/467838/eletropostos-icms-ou-iss-na-recarga-de-veiculos-eletricos>. Acesso em: 1 jan. 2027."], pitch="", msg="", chamada="",
 faq=[("Já tenho carregador instalado. Preciso avisar a distribuidora?", "A regra nova fala em instalação, troca, alteração e aumento de potência, e manda as distribuidoras fazerem campanhas de regularização pelo menos a cada doze meses para as estações que nunca foram comunicadas (Atlas Público, 2026). Ou seja, os equipamentos antigos também serão procurados. Compensa avisar já, com a potência e a unidade consumidora, e guardar o protocolo. O motivo é prático: se a rede da rua tiver problema e o seu carregador não constar do cadastro, a distribuidora pode tratar o caso como aumento de carga sem autorização e exigir a correção da instalação."),
      ("Posso cobrar por hora em vez de cobrar por kWh?", "Pode. O preço é livre, e a empresa escolhe a medida: por kWh, por minuto, por sessão ou por mensalidade (Aneel, 2026). Cada uma incentiva um comportamento. Por kWh, paga quem consome, mas a vaga fica ocupada depois que o carro terminou. Por minuto, a vaga gira, e um carro que carrega devagar paga mais pela mesma energia. Muitos pontos combinam kWh com uma taxa de permanência após o fim da carga. Informe o preço antes do início, de forma visível, porque o motorista é consumidor e pode contestar um valor que só conheceu na saída."),
      ("O condomínio pode proibir o carregador na minha vaga?", "Depende do estado e da razão. Em São Paulo, a lei permite a instalação na vaga privativa, por conta do morador, e a proibição só vale com justificativa técnica ou de segurança documentada (São Paulo, 2026). Fora de São Paulo, prevalecem a convenção e a assembleia, e o argumento mais forte continua a ser o técnico: a capacidade da entrada de energia do prédio. Por isso, o pedido deve ir acompanhado de projeto, responsável técnico e cálculo de carga. Com esses papéis, a recusa genérica fica difícil de sustentar em qualquer lugar, e o síndico tem base para autorizar."),
      ("Oferecer recarga sem cobrar traz algum problema?", "Traz custo e regra, como qualquer cortesia. A energia continua na sua conta, e no exemplo 600 kWh por mês custam R$ 531. O aviso à distribuidora é devido do mesmo jeito, porque depende só do equipamento e da potência. Vale limitar o uso a clientes, com tempo máximo, e colocar a regra em placa visível. Se a loja deduz a despesa como propaganda ou atração de clientes, o contador precisa saber que a energia tem esse destino. Quando o uso crescer, a passagem da cortesia para a cobrança deve ser avisada com antecedência."),
      ("Quem responde se o carro pegar fogo durante a recarga?", "Responde quem deu causa, e a prova costuma estar na instalação. Se o defeito é do equipamento ou da fiação da loja, ela responde perante o cliente e pode cobrar do instalador ou do fabricante. Se o defeito é do veículo, a situação se inverte. Por isso guarde o projeto, o documento de responsabilidade técnica, as notas do equipamento e os registros de manutenção. Confira também a apólice: muitos seguros empresariais pedem que mudanças na instalação elétrica sejam informadas, e a falta do aviso pode dar margem a uma recusa. Em condomínio, a mesma pasta protege o síndico.")],
 fontes=[], leia=["demanda-contratada-ultrapassagem-conta-de-luz-empresa", "como-precificar-com-cbs-e-ibs", "locacao-comercial-prazo-renovacao-multa"],
 casos=[("Quero cobrar pela recarga na minha loja", "Calculamos o custo por kWh com o seu uso, definimos a forma de cobrança e verificamos se o seu endereço pede ICMS ou ISS.", "Olá! Li o artigo sobre carregador de carro elétrico. Quero cobrar pela recarga na minha loja."),
  ("Sou síndico e os moradores pediram carregador", "Redigimos a regra de uso e de rateio, listamos os documentos técnicos que o morador apresenta e preparamos a pauta da assembleia.", "Olá! Li o artigo sobre carregador de carro elétrico. Sou síndico e preciso de uma regra para as vagas."),
  ("Uma empresa quer instalar o ponto no meu terreno", "Lemos a proposta e ajustamos prazo, divisão da receita, conta de energia, seguro e retirada do equipamento ao final do contrato.", "Olá! Li o artigo sobre carregador de carro elétrico. Recebi proposta para instalar um ponto no meu imóvel.")],
 venda=dict(h="R$ 2,14 ou R$ 1,09: o custo do kWh muda com o uso", abre="A loja do exemplo cobraria R$ 0,89, o preço da conta de luz, e pagaria o equipamento sozinha. Com poucas recargas, o custo real passa do dobro. Antes de fixar o preço, a empresa precisa da conta e da resposta sobre o imposto do seu endereço. Nós fazemos as duas:",
  faz=["calculamos o custo por kWh em três níveis de uso e o preço que recupera o investimento;", "verificamos o enquadramento em ICMS ou ISS e como emitir a nota;", "redigimos a regra de uso, o contrato com o operador ou a ata do condomínio."],
  manda="Mande a última conta de luz e a proposta do carregador, com a potência em kW. Com esses dois papéis já dá para fazer a primeira conta.", prazo=None,
  msg="Olá! Li o artigo sobre carregador de carro elétrico. Quero definir como cobrar pela recarga."))
TEMA = "setores-regulados"
OUTROS_TEMAS = ["preco-e-margem"]
SUBTEMA = "ambiente-e-energia"
AREA = "contratos-empresariais"
ANCORA = "cobrar pela recarga de carro elétrico"
CONVITE = ("Vai instalar um carregador ou já tem um? Envie a potência e a última conta de luz, e calculamos o preço da recarga.", None)
CAPA = ("consult", lambda c: f'{c.store(150, 200, 1.4)}{c.arrow(540, 330, 640, 330)}<g filter="url(#sh)"><rect x="690" y="150" width="190" height="370" rx="22" fill="url(#cream)"/><path d="M800 200 l-62 110 h44 l-18 84 l76 -118 h-46 z" fill="{c.GOLD}"/><path d="M880 300 h40 q24 0 24 24 v110 q0 30 28 30 q28 0 28 -30 v-150" fill="none" stroke="{c.GOLD}" stroke-width="16"/></g>{c.coin(1040, 220, 64, "R$")}')
