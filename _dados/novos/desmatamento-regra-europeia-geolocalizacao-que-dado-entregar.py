# -*- coding: utf-8 -*-
ARTIGO = dict(slug="desmatamento-regra-europeia-geolocalizacao-que-dado-entregar", data="2027-02-24", chip=("consult", "Comércio exterior"), crumb="Regra europeia do desmatamento",
 title="Regra europeia do desmatamento: que dado o comprador vai pedir",
 h1="Desmatamento e a regra europeia: que dado de localização o comprador vai pedir à sua fazenda",
 desc="Desde 30/12/2026, soja, café e carne só entram na União Europeia com a localização da área. Veja o arquivo a entregar, a data de corte e o risco do silo.",
 alt="Mapa de fazenda com um marcador de localização, ligado por uma seta a um globo",
 llms="Regulamento (UE) 2023/1115 (EUDR) para produtor e exportador brasileiro: aplicação desde 30/12/2026 (30/06/2027 para micro e pequenas), corte em 31/12/2020, polígono acima de 4 ha e ponto com seis casas decimais, regra do silo (200%), proibição de balanço de massa, Brasil em risco padrão (3% de checagem), multa de ao menos 4% do faturamento na UE; contrato e CAR.",
 curta="o arquivo com o contorno de cada área de produção acima de 4 hectares, com seis casas decimais, a quantidade, a data ou o período da colheita e a prova de que ali não houve desmatamento depois de 31 de dezembro de 2020. Para áreas menores e para gado, basta um ponto. A licença brasileira para desmatar não resolve: a data de corte europeia vale mesmo para desmate autorizado.",
 corpo="""
## Por que o pedido chegou agora
A cooperativa ligou pedindo “o polígono dos talhões”. O pedido tem data de origem: desde 30 de dezembro de 2026, soja, café, carne bovina, cacau, borracha, óleo de palma e madeira só entram na União Europeia com prova de que não vieram de área desmatada após 31 de dezembro de 2020. Micro e pequenas empresas têm até 30 de junho de 2027 (Efficienza, 2026).

A obrigação é da empresa europeia que põe o produto no mercado. Ela assina uma declaração e responde por ela (União Europeia, 2023, art. 3). Como não tem como saber onde a soja nasceu, pergunta à trading, que pergunta à cooperativa, que pergunta a você. Que dado entregar, em que formato e com que cuidado? A resposta interessa a quem planta, a quem armazena e a quem exporta.

## O que a regra chama de desmatamento
Floresta, ali, é área de mais de meio hectare com árvores acima de 5 metros e copa cobrindo mais de 10% do solo. Desmatamento é converter essa área para uso agrícola (União Europeia, 2023, art. 2). A definição não pergunta se o desmate foi permitido.

Aí está a diferença para a nossa lei. Um produtor pode ter aberto 40 hectares em 2022 com autorização estadual, dentro do limite de reserva, e estar regular no Brasil. A soja desses 40 hectares não entra na Europa. A do restante da fazenda entra, se for separada. E há uma segunda exigência: a produção precisa cumprir as leis do país de origem, como as ambientais, as trabalhistas e as de posse da terra (União Europeia, 2023, arts. 3 e 9).

## O arquivo, campo por campo
TAB|O que o comprador vai pedir e de onde tirar|elaboração própria, com base em União Europeia (2023, arts. 2 e 9), European Forest Institute (2026) e Comissão Europeia (2026)
| Dado | Formato | Onde está |
| Área plantada acima de 4 hectares | Polígono, com todos os vértices | Projeto do agrônomo ou do piloto automático |
| Área de até 4 hectares | Um ponto | Celular com GPS |
| Gado | Um ponto por estabelecimento onde o animal esteve | Guias de trânsito animal |
| Precisão | Latitude e longitude com seis casas decimais | Exportação em GeoJSON |
| Produção | Quantidade e data ou período da colheita | Romaneio e nota |
| Situação da terra | Matrícula, contrato de arrendamento, cadastro ambiental | Cartório e órgão ambiental |

Seis casas decimais parecem capricho, mas têm sentido. A sexta casa de um grau vale cerca de 11 centímetros no terreno; a quarta vale 11 metros, o bastante para pôr a linha do talhão dentro da mata do vizinho.

Mande o contorno do **talhão**, e não o da matrícula. O cadastro ambiental mostra a fazenda inteira, com reserva e áreas abertas em datas diferentes. Se o arquivo inclui um canto desmatado em 2023, o sistema do comprador acusa a fazenda toda.

AD

## Trezentas toneladas contaminam dez mil
A regra proíbe o balanço de massa, prática em que se mistura produto com e sem comprovação e se vende a proporção “limpa” (Comissão Europeia, 2026). Ou o lote inteiro comprova, ou nenhuma parte dele entra.

Imagine um navio com 10 mil toneladas de farelo, das quais 300 vieram de um talhão irregular. São 3% da carga. Suponha um prêmio de 5% para produto comprovado, sobre R$ 400 por tonelada apenas para a conta: o lote inteiro perde R$ 200 mil, enquanto o prêmio das 300 toneladas era de R$ 6 mil. Por isso a trading prefere recusar um fornecedor duvidoso a discutir com ele.

No silo, a lógica continua. Grão a granel não guarda nome. O armazém deve declarar todas as origens que entraram desde a última vez em que foi esvaziado. Se nunca esvazia, declara as entradas até somar 200% da capacidade (Comissão Europeia, 2026). Um silo de 6 mil toneladas responde pelas últimas 12 mil. Quem quer vender para a Europa precisa de silo separado ou esvaziado e registrado.

E se a sua soja fica no mercado interno ou segue para a Ásia? A lei europeia não se aplica. Mas a trading que não sabe o destino no dia da compra tende a pedir o dado de todos. Aí a discussão é de contrato, e não de lei.

## Quanto disso vai para a Europa
GRAF|Gráfico 1 – Parte da exportação brasileira comprada pela União Europeia|Percentual; no grão, a fonte indica de 13% a 14%|elaboração própria, com CNN Brasil (2026)
: Farelo de soja = 46 | 46% | *
: Soja em grão = 14 | 14%

O farelo sente muito mais do que o grão. Quem entrega a uma esmagadora que exporta farelo deve esperar cobrança do dado antes de quem vende grão para o porto.

O Brasil foi classificado como risco padrão: as autoridades checam 3% dos operadores por ano. Nos países de risco baixo, 1%; nos de risco alto, 9% (Linklaters, 2025). A chance de checagem é pequena, mas a multa para empresa pode chegar a pelo menos 4% do faturamento anual na União Europeia (União Europeia, 2023, art. 25). É essa conta que o comprador faz quando pede mais papel do que a regra exige.

Há um dado a favor de quem está em ordem. Um estudo publicado na *Science* mostrou que 2% das propriedades na Amazônia e no Cerrado concentravam 62% do desmatamento potencialmente ilegal (Rajão et al., 2020). A maioria não tem o que esconder; falta o documento. Em Minas, a plataforma pública SeloVerde emite relatório gratuito pelo cadastro ambiental, com embargos e sobreposições (Minas Gerais, 2026).

## O que ainda pode mudar
A Comissão apresentou em maio de 2026 um pacote de simplificação. Ele tira o couro da lista e inclui, a partir de 30 de dezembro de 2027, café solúvel e alguns derivados de palma (Hogan Lovells, 2026). A aplicação já foi adiada duas vezes, e a lista de países será revista. Não conte com novo adiamento para deixar o arquivo por fazer: o comprador já o pede.

## O contrato que acompanha o dado
O contorno do talhão revela quanto você planta, onde e quanto colhe. Antes de enviar:

- **Limite o uso.** Uma cláusula deve dizer que o dado serve à declaração europeia e não pode ser vendido nem usado para formar preço.
- **Limite a promessa.** Declare o que você sabe: área, datas, documentos. Não assine que o lote inteiro da cooperativa está conforme.
- **Combine o prêmio.** Se o produto comprovado vale mais no porto, parte disso paga o seu trabalho de separar.
- **Guarde cópia datada** do arquivo e do relatório ambiental. A empresa europeia guarda os dela por cinco anos.

Em terra arrendada, o [contrato de arrendamento](/artigos/contrato-de-arrendamento-rural-modelo-e-regras/) deve obrigar o dono a entregar matrícula e cadastro. E confira se a [nota fiscal do produtor](/artigos/nota-fiscal-produtor-rural-2027/) identifica a fazenda de origem, porque o romaneio e a nota precisam contar a mesma história.

Comece pelo talhão que abriu por último. Se a imagem de satélite de dezembro de 2020 já mostra lavoura ali, o resto é organizar arquivo.
""",
 refs=["CNN BRASIL. **Lei da UE cria duas sojas e ameaça prêmio no porto, alerta setor**. São Paulo, 16 dez. 2026. Disponível em: <https://cnnbrasil.com.br/agro/lei-da-ue-cria-duas-sojas-e-ameaca-premio-no-porto-alerta-setor>. Acesso em: 1 jan. 2027.", "COMISSÃO EUROPEIA. **Frequently asked questions**: implementation of the EU Deforestation Regulation. 5. versão. Bruxelas, ago. 2026. Disponível em: <https://transition-pathways.europa.eu/system/files/media/document/2026-08/FAQ-UPDATE-5th-Iteration-EN.pdf>. Acesso em: 1 jan. 2027.", "EFFICIENZA. **EUDR**: a lei antidesmatamento da UE já vale para exportadores. Caxias do Sul, 31 dez. 2026. Disponível em: <https://efficienza.com.br/eudr-lei-antidesmatamento-ue-vale-exportadores/>. Acesso em: 1 jan. 2027.", "EUROPEAN FOREST INSTITUTE. **Geolocation fact sheet**. Joensuu, 2026. Disponível em: <https://efi.int/sites/default/files/files/flegtredd/Sustainable-cocoa-programme/Factsheets/Geolocation_FactSheet-2026.pdf>. Acesso em: 1 jan. 2027.", "HOGAN LOVELLS. **EU Deforestation Regulation**: Commission publishes simplification package ahead of December 2026. 2026. Disponível em: <https://www.hoganlovells.com/en/publications/eu-deforestation-regulation-commission-publishes-simplification-package-ahead-of-december-2026>. Acesso em: 1 jan. 2027.", "LINKLATERS. **EU Deforestation Regulation**: country risk classification adopted by the Commission. Londres, 23 maio 2025. Disponível em: <https://sustainablefutures.linklaters.com/post/102kcd4/eu-deforestation-regulation-country-risk-classification-adopted-by-the-commissio>. Acesso em: 1 jan. 2027.", "MINAS GERAIS. Governo do Estado. **SeloVerde MG**: assessing legality, EUDR guide. Belo Horizonte, 2026. Disponível em: <https://www.mg.gov.br/system/files/media/agricultura/documento_detalhado/2026/seloverde_mg_acessing_legality_eudr_guide_2026-en.pdf>. Acesso em: 1 jan. 2027.", "RAJÃO, R. et al. The rotten apples of Brazil's agribusiness. **Science**, v. 369, n. 6501, p. 246-248, 2020. Resumo. Disponível em: <https://www.sei.org/publications/rotten-apples-brazil-agribusiness/>. Acesso em: 1 jan. 2027.", "UNIÃO EUROPEIA. **Regulamento (UE) 2023/1115, de 31 de maio de 2023**. Artigos 2, 3, 9 e 25. Bruxelas, 2023. Disponível em: <https://lawplayer.com/eu/act/32023R1115>. Acesso em: 1 jan. 2027."],
 casos=[
  ("A trading pediu o polígono da fazenda", "Conferimos o arquivo com o cadastro ambiental e a matrícula, apontamos áreas abertas depois de 2020 e revemos a declaração.", "Olá! Meu comprador pediu a geolocalização da fazenda por causa da regra europeia."),
  ("Armazeno grão de muitos produtores", "Montamos o registro de entradas do silo, a regra de separação da carga e o contrato com cada produtor que entrega.", "Olá! Tenho armazém e preciso me adequar à regra europeia do desmatamento."),
  ("Exporto para a União Europeia", "Revemos contratos com importador e fornecedores e definimos quem declara, quem guarda o documento e quem paga se o lote for recusado.", "Olá! Exporto para a União Europeia e quero rever contratos e documentos."),
 ],
 venda=dict(h="300 toneladas irregulares derrubam um lote de 10 mil",
  abre="Por isso o comprador pede mais documento do que a regra exige, e o produtor assina mais do que sabe. Nós conferimos a área, limitamos a promessa e pomos o prêmio no contrato. Entregamos:",
  faz=["conferência do talhão com cadastro, matrícula e data de corte;", "cláusulas de uso do dado, responsabilidade e prêmio;", "rotina de guarda de documentos para fazenda, armazém ou exportador."],
  manda="Você envia o pedido do comprador, o cadastro ambiental e o mapa dos talhões.",
  prazo="Responda antes de fechar a venda da safra, quando ainda dá para negociar o prêmio.", msg="Olá! Recebi pedido de geolocalização por causa da regra europeia e quero orientação."),
 pitch="Conferimos a área, os documentos e o contrato antes de você assinar a declaração.",
 msg="Olá! Recebi pedido de geolocalização por causa da regra europeia e quero orientação.",
 chamada="Informe o produto, o município e o que o comprador pediu.",
 faq=[
  ("O cadastro ambiental rural serve como geolocalização?", "Serve de apoio, mas costuma não bastar. Ele mostra o perímetro do imóvel, com reserva e mata, e a regra pede a área onde o produto nasceu (União Europeia, 2023, art. 2). Se a fazenda tem um canto aberto depois de 2020, enviar o perímetro inteiro mistura o que está certo com o que não está. Use o cadastro para conferir nome, município e sobreposição, e faça um arquivo só com os talhões que abasteceram aquele contrato. Se o cadastro está pendente de análise, anexe o recibo e explique a situação por escrito."),
  ("Desmatei com licença depois de 2020. Perdi o mercado europeu?", "Perdeu para o produto daquela área, e não para a fazenda. A data de corte vale mesmo com autorização brasileira. Separe o talhão no mapa, colha em outro dia, guarde em outro silo ou entregue direto, com romaneio próprio, e venda a parte aberta depois de 2020 ao mercado interno ou a outros destinos. Diga isso no contrato. Misturar e omitir é o pior caminho: imagens de satélite antigas são públicas, e a recusa do lote inteiro volta como cobrança para quem declarou errado."),
  ("Sou pequeno produtor. Também preciso entregar?", "A obrigação legal é de quem põe o produto no mercado europeu, mas o dado nasce com você. Para área de até 4 hectares, um ponto com latitude e longitude resolve, tirado do celular e escrito com seis casas decimais (European Forest Institute, 2026). Cooperativas e programas estaduais podem fazer isso em grupo. O que o pequeno não deve fazer é assinar declaração ampla sobre desmatamento, trabalho e posse da terra sem ler. Peça que o texto se limite à sua área e aos documentos que você entregou."),
  ("O comprador pode descontar preço se eu não enviar o arquivo?", "Depende do que foi assinado. Em contrato fechado sem essa exigência, criar desconto depois é mudar o preço sozinho, e cabe recusa. Em contrato novo, ele pode oferecer dois preços, com e sem comprovação. Peça que a diferença apareça como prêmio, com percentual e forma de cálculo, e pergunte quanto o produto comprovado recebe no porto. Se o destino da carga não for a Europa, peça que isso conste. Para saber o que o contrato permite, leia as cláusulas de qualidade, documentos e penalidade juntas."),
 ],
 fontes=[], leia=["nota-fiscal-produtor-rural-2027", "contrato-de-arrendamento-rural-modelo-e-regras", "imposto-de-pigou-o-que-a-suecia-mostra"])
TEMA = "comercio-exterior"
OUTROS_TEMAS = ["campo-e-agronegocio", "setores-regulados"]
SUBTEMA = "exportar-e-receber"
AREA = "direito-rural-e-agronegocio"
ANCORA = "Regra europeia do desmatamento: que dado entregar"
CONVITE = ("O comprador pediu o mapa da fazenda? Envie o pedido para dizermos o que entregar e o que limitar.", None)
CAPA = ("consult", lambda c: f'<g filter="url(#sh)"><g transform="translate(140 170)"><rect width="360" height="330" rx="10" fill="url(#cream)"/><path d="M0 10 a10 10 0 0 1 10 -10 H150 L110 330 H10 a10 10 0 0 1 -10 -10 z" fill="#4f7a5a"/><path d="M150 0 H350 a10 10 0 0 1 10 10 V150 L132 170 z" fill="#c9a24b"/><path d="M170 40 H340 M164 80 H344 M158 120 H346" stroke="#0d1f45" stroke-width="6"/></g></g><g filter="url(#sh)"><g transform="translate(320 350)"><path d="M0 0 q-76 -100 -76 -156 a76 76 0 0 1 152 0 q0 56 -76 156 z" fill="url(#gold)"/><circle cy="-156" r="30" fill="#0d1f45"/></g></g>{c.arrow(560, 335, 670, 335)}<g filter="url(#sh)"><g transform="translate(880 335)" stroke="#0d1f45" stroke-width="8" fill="none"><circle r="140" fill="url(#cream)"/><ellipse rx="63" ry="140"/><path d="M-140 0 H140 M0 -140 V140 M-120 -70 H120 M-120 70 H120"/></g></g>')
