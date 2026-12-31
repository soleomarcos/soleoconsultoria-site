# -*- coding: utf-8 -*-
"""Chamadas das páginas de setor: mesmos campos de chamadas.py, com números do exemplo da própria página.

meio   pergunta do meio do texto (só nos setores que ainda não têm a sua em convite_meio.py)
casos  (rótulo, texto, continuação da mensagem do WhatsApp; o começo "Olá! Li a página de <setor>." entra sozinho)
venda  h, abre, faz, manda, prazo e msg, esta também só com a continuação
"""
SIMPLES = "Quem está no Simples escolhe de 1º a 31 de março de 2027 entre manter tudo no DAS e recolher CBS e IBS por fora."
CBS = "A CBS começa em 1º de março de 2027."

SETORES_CH = {
"comercio-de-veiculos-usados": dict(
  casos=[
    ("Compro de pessoa física", "O crédito da compra depende da nota que a própria loja emite, com o valor pago, a declaração do vendedor e o Renavam. Revisamos o seu modelo de nota de entrada e a rotina da mesa de compra.", "Compro carros de pessoa física e quero conferir a minha nota de entrada."),
    ("Pego carro na troca ou de outra loja", "Carro de empresa segue outra regra de crédito, e cada origem pede um documento. Separamos o seu estoque por origem e mostramos quanto cada carro abate do imposto.", "Tenho carros de troca e de outras lojas e quero separar o crédito de cada um."),
    ("Estou no Simples", "O desconto da compra só existe para quem recolhe CBS e IBS fora da guia única. Fazemos a conta das duas opções com as suas vendas, antes da escolha de março.", "Minha loja está no Simples e quero comparar as duas opções de 2027."),
  ],
  venda=dict(
    h="R$ 147 ou R$ 7.287: quanto sai do mesmo carro?",
    abre="É o carro do exemplo, vendido por R$ 80.000. Com a compra comprovada, a loja recolhe R$ 147. Sem o documento, perde R$ 7.140 de crédito, e quase toda a sobra vai embora naquela venda. O valor se define no dia da compra, e é ali que trabalhamos:",
    faz=["conferimos a nota de entrada e a declaração do vendedor que a sua loja usa hoje;", "refazemos a conta com carros reais do seu estoque, um a um;", "montamos a tabela de compra, com o preço máximo que mantém a sua margem."],
    manda="Você manda o preço de compra e o de venda de um carro do estoque.", prazo=SIMPLES,
    msg="Quero fazer a conta com um carro do meu estoque.")),
"cartorios": dict(
  casos=[
    ("Meu Estado ainda não decidiu o repasse", "Sem ato do Estado ou da corregedoria, o imposto pode sair da parte do titular. Conferimos a lei de emolumentos do seu Estado e preparamos a consulta ou o pedido de acréscimo à tabela.", "Quero saber como fica o repasse no meu Estado."),
    ("Sou de MG, GO ou RJ", "Os três Estados têm lei ou projeto que trata da cobrança do imposto do usuário, cada um em uma fase. Explicamos o que já vale na sua serventia e o que ainda pode ser questionado.", "Sou de MG, GO ou RJ e quero saber o que já vale na minha serventia."),
    ("Sou interino ou assumi há pouco", "Quem responde pela serventia precisa separar emolumento, repasse e despesa desde a primeira apuração. Organizamos essa divisão e os créditos de sistemas, serviços e aluguel.", "Sou interino ou assumi a serventia há pouco e quero organizar a apuração."),
  ],
  venda=dict(
    h="R$ 125.000 ou R$ 105.045: quanto sobra para o titular?",
    abre="É a mesma serventia do exemplo, com os mesmos R$ 210.000 recebidos no mês. Os R$ 19.955 de diferença dependem de a tabela receber ou não o acréscimo do imposto. O titular que chega a março com a regra do seu Estado estudada sabe o que pedir e a quem. Nós fazemos esse caminho:",
    faz=["verificamos a lei de emolumentos e os atos da corregedoria do seu Estado;", "calculamos o imposto com e sem os repasses na base, com os números da serventia;", "redigimos a consulta, o pedido ou o parecer que sustenta a cobrança."],
    manda="Você diz o Estado e a atribuição da serventia. A receita e os repasses do mês podem ficar para depois.", prazo=CBS,
    msg="Quero saber quanto a minha serventia vai recolher e como fica o repasse.")),
"hoteis": dict(
  meio="Já tem tarifa vendida para 2027? Conferimos com você se ela cobre a CBS e o IBS.",
  casos=[
    ("Já vendo diárias para 2027", "A diária tem redução de 40%, e o preço fechado hoje precisa cobrir o imposto da data em que o hóspede chega. Calculamos a tarifa que mantém a sua margem, por tipo de quarto.", "Já vendo diárias para 2027 e quero conferir as tarifas."),
    ("Atendo muita empresa", "Quem hospeda funcionário não toma crédito da diária, então a tarifa corporativa volta a ser disputa por preço. Revisamos os acordos e a cláusula que trata de imposto novo.", "Atendo empresas e quero rever as tarifas corporativas."),
    ("Tenho restaurante, bar ou vou reformar", "Comida, vinho e diária seguem regras diferentes, e obra e enxoval geram crédito. Separamos as receitas na nota e colocamos a reforma no melhor mês para o caixa.", "Tenho restaurante ou obra no hotel e quero organizar receitas e créditos."),
  ],
  venda=dict(
    h="R$ 9.870 no mês: a sua diária de hoje já paga essa conta?",
    abre="O hotel do exemplo recolhe esse valor porque separa diária, comida e bebida e usa o crédito de R$ 90.000 em compras. Sem essas notas, seriam R$ 19.320. A tarifa que você vende agora para 2027 já deveria sair com esse número dentro. Nós colocamos:",
    faz=["calculamos a tarifa de 2027 com a ocupação e as compras do seu hotel;", "conferimos quais compras geram crédito, da lavanderia à comissão dos sites de reserva;", "revisamos os contratos com empresas, agências e sites de reserva."],
    manda="Você manda a receita aproximada de um mês, dividida entre diárias, restaurante e bebidas.", prazo=SIMPLES,
    msg="Quero saber se as minhas tarifas de 2027 cobrem o imposto novo.")),
"laticinios": dict(
  meio="Compra leite de pequeno produtor? Calculamos com você o crédito presumido e o saldo do mês.",
  casos=[
    ("Compro leite de pequeno produtor", "O leite de produtor não contribuinte, com receita anual abaixo de R$ 3,6 milhões, dá crédito presumido. Conferimos quem se enquadra e o documento que cada compra precisa ter.", "Compro leite de pequeno produtor e quero calcular o crédito presumido."),
    ("Vendo quase tudo com alíquota zero", "Leite, manteiga e os queijos da lista não geram imposto na venda, mas a embalagem, a energia e o frete geram crédito. Organizamos o saldo e o pedido de ressarcimento.", "Vendo produtos com alíquota zero e quero aproveitar o saldo de crédito."),
    ("Tenho bebida láctea, sobremesa ou queijo especial", "Cada item pode ter alíquota zero, redução de 60% ou alíquota padrão. Conferimos o seu catálogo pela NCM e pela descrição da lei, produto por produto.", "Quero conferir a alíquota de cada produto do meu catálogo."),
  ],
  venda=dict(
    h="R$ 7.350 de saldo por mês: o que fazer com esse crédito?",
    abre="O laticínio do exemplo vende R$ 800.000 e termina o mês com crédito sobrando, antes mesmo de contar o leite do produtor. Saldo parado é dinheiro da empresa com o Fisco. Para ele virar caixa, o cadastro dos produtos e as notas precisam estar certos. Nós cuidamos disso:",
    faz=["classificamos os produtos entre alíquota zero, redução de 60% e alíquota padrão;", "calculamos o crédito presumido do leite, por fornecedor;", "preparamos o caminho do ressarcimento, com os documentos que ele exige."],
    manda="Você manda a lista de produtos e diz de quantos produtores compra leite.", prazo=CBS,
    msg="Quero calcular o crédito do meu laticínio.")),
"estacionamentos": dict(
  meio="Sabe se o dono do terreno é contribuinte? A resposta muda o seu crédito. Conferimos com você.",
  casos=[
    ("Alugo o terreno de pessoa física", "O locador com até três imóveis ou até R$ 240 mil por ano em aluguéis não é contribuinte, e o aluguel não gera crédito. Verificamos a situação dele e revisamos o contrato.", "Alugo o terreno de pessoa física e quero saber se tenho crédito."),
    ("Tenho mensalistas empresas", "O mensalista do regime regular pode tomar crédito do imposto, e o avulso não. Montamos duas tabelas de preço e o texto para apresentar a mudança a cada cliente.", "Tenho mensalistas empresas e quero rever os preços."),
    ("Atendo loja, hospital ou aplicativo", "O convênio precisa dizer quem paga e quem recebe a nota, e a taxa do aplicativo gera crédito. Revisamos os contratos e a forma de emitir a nota.", "Tenho convênio ou aplicativo e quero rever contratos e notas."),
  ],
  venda=dict(
    h="R$ 5.040 por mês sobre R$ 60.000: a sua tarifa cobre?",
    abre="Hoje o estacionamento do exemplo paga R$ 2.190 de PIS e Cofins no lucro presumido. Em 2027, a conta mais que dobra, e o maior custo, o aluguel, devolve no máximo R$ 630. A tarifa e o contrato do terreno são os dois pontos em que você ainda decide. Trabalhamos nos dois:",
    faz=["calculamos a nova tarifa de avulso e de mensalista;", "conferimos se o locador é contribuinte e o que isso muda no aluguel;", "revisamos o contrato do terreno, com prazo, renovação e investimento feito por você."],
    manda="Você manda o faturamento do mês e o valor do aluguel do terreno.", prazo=CBS,
    msg="Quero calcular a tarifa do meu estacionamento em 2027.")),
"industria-de-bebidas": dict(
  meio="Quer ver o peso do Seletivo em cada rótulo? Fazemos a conta produto por produto.",
  casos=[
    ("Produzo cerveja, vinho ou destilado", "O Seletivo das bebidas alcoólicas combina percentual sobre o preço e valor por teor alcoólico. Calculamos o efeito por rótulo, embalagem e graduação, com a sua tabela de preços.", "Produzo bebida alcoólica e quero calcular o Seletivo por rótulo."),
    ("Produzo refrigerante ou bebida açucarada", "A cobrança alcança o código 2202.10.00 da NCM. Conferimos a classificação de cada produto e comparamos o custo de manter a fórmula com o de reformular.", "Produzo bebida açucarada e quero conferir a classificação."),
    ("Sou pequeno produtor", "A lei permite alíquota diferente para o pequeno produtor de bebida alcoólica. Verificamos se a sua empresa se enquadra e quais registros precisam estar em dia.", "Sou pequeno produtor e quero saber se tenho alíquota diferente."),
  ],
  venda=dict(
    h="Cada ponto do Seletivo tira R$ 10 mil por mês desta fábrica",
    abre="A conta é da indústria do exemplo, que vende R$ 1 milhão. O Seletivo sai uma única vez, na primeira venda, e se soma aos R$ 45.150 de CBS e IBS. Reajustar a linha inteira pelo mesmo percentual encarece o produto errado. Nós separamos rótulo por rótulo:",
    faz=["calculamos o Seletivo, a CBS e o IBS de cada produto;", "comparamos preço, embalagem e graduação para achar onde a margem resiste;", "revisamos os contratos de distribuição, com a regra de repasse do imposto."],
    manda="Você manda a lista de produtos com NCM, teor alcoólico e preço de venda.", prazo=CBS,
    msg="Quero calcular o Imposto Seletivo dos meus produtos.")),
"industria-de-calcados": dict(
  meio="Quer saber quais ateliês dão crédito para a sua fábrica? Conferimos a lista com você.",
  casos=[
    ("Trabalho com ateliês", "O ateliê no Simples transfere crédito pequeno, e o do regime regular transfere o imposto cheio. Comparamos o custo líquido de cada um antes de você renovar os contratos.", "Trabalho com ateliês e quero comparar o custo líquido de cada um."),
    ("Exporto parte da produção", "A venda ao exterior é imune e mantém o crédito das compras. Calculamos o saldo que sobra e organizamos o pedido de ressarcimento, com as notas e os registros de exportação.", "Exporto calçados e quero aproveitar os créditos."),
    ("Vendo para grandes redes", "A rede compara o preço sem o imposto, porque recupera o que vem destacado. Preparamos a sua tabela líquida e os argumentos para a próxima negociação.", "Vendo para grandes redes e quero montar o preço líquido."),
  ],
  venda=dict(
    h="R$ 12.600 por mês: quanto disso depende dos seus fornecedores?",
    abre="A fábrica do exemplo tem R$ 42.000 de imposto na venda interna e abate R$ 29.400 com couro, componentes, ateliês e frete. Fornecedor que não destaca imposto encolhe esse abatimento, e a diferença sai do seu preço. Mostramos onde está o crédito que falta:",
    faz=["separamos fornecedores e ateliês pelo crédito que cada um transfere;", "calculamos o preço líquido por linha, no mercado interno e na exportação;", "verificamos o benefício de ICMS da fábrica e o que ele vale até 2032."],
    manda="Você manda o faturamento do mês, a parte exportada e o número de ateliês.", prazo=SIMPLES,
    msg="Quero saber quanto crédito a minha fábrica pode aproveitar.")),
"limpeza-e-conservacao": dict(
  meio="Quais contratos aguentam o repasse? Separamos a sua carteira por tipo de cliente.",
  casos=[
    ("Atendo indústrias e empresas", "O cliente do regime regular recupera o imposto destacado e continua com o mesmo custo. Preparamos a planilha que mostra isso e o aditivo do contrato.", "Atendo empresas e quero preparar o repasse nos contratos."),
    ("Atendo condomínios", "O condomínio não recupera o imposto e sente o aumento inteiro. Calculamos o reajuste possível, o que cortar do custo e o texto para levar à assembleia.", "Atendo condomínios e quero calcular o reajuste."),
    ("Tenho contrato público", "O reequilíbrio é pedido durante a vigência e antes da prorrogação, com cálculo. Montamos a planilha e o requerimento de cada contrato.", "Tenho contrato público e quero pedir o reequilíbrio."),
  ],
  venda=dict(
    h="De R$ 10.950 para R$ 26.775 por mês: quem paga a diferença?",
    abre="Os valores são da empresa do exemplo, que fatura R$ 300.000 e hoje recolhe PIS e Cofins no lucro presumido. A folha não gera crédito, então o repasse decide se o contrato continua dando lucro. Cada cliente pede uma conversa diferente. Nós preparamos as três:",
    faz=["dividimos a carteira entre quem recupera o imposto e quem não recupera;", "calculamos o preço novo de cada contrato, com os créditos de produto, EPI e benefícios;", "redigimos aditivos, notificações e pedidos de reequilíbrio."],
    manda="Você manda a lista de contratos, com valor mensal e tipo de cliente.", prazo=CBS,
    msg="Quero saber quais contratos da minha empresa precisam de reajuste.")),
"marketing-e-publicidade": dict(
  meio="A mídia do cliente passa pelo CNPJ da agência? Conferimos o contrato e a nota com você.",
  casos=[
    ("Compro mídia para os clientes", "Só fica fora da base o que é pago por conta e em nome do cliente, com nota no nome dele. Revisamos o contrato, a autorização e o caminho da nota.", "Compro mídia para clientes e quero conferir contrato e nota."),
    ("Atendo órgão público", "Comunicação institucional vendida à administração tem redução de 60%. Conferimos quais serviços do contrato se enquadram e preparamos o pedido de reequilíbrio, quando houver base.", "Atendo órgão público e quero conferir a redução de 60%."),
    ("Trabalho com freelancers e influenciadores", "Quem emite nota com imposto gera crédito, e quem não emite encarece o projeto. Comparamos os custos e revisamos os contratos de cessão de direitos e de publicidade.", "Trabalho com freelancers e influenciadores e quero rever contratos."),
  ],
  venda=dict(
    h="R$ 150 mil de mídia no CNPJ da agência: o que isso custa?",
    abre="No exemplo, são R$ 15.750 a mais de débito no mês, em uma agência que fatura R$ 100.000. Basta a verba do cliente passar pela conta sem documento no nome dele. O contrato e a nota resolvem isso antes da campanha. Nós ajustamos os dois:",
    faz=["revisamos o contrato de agenciamento e a autorização de compra de mídia;", "separamos fee, produção, mídia e comunicação para governo na nota;", "calculamos o imposto do mês com e sem a verba dos clientes."],
    manda="Você manda o faturamento do mês e quanto de mídia passa pela agência.", prazo=SIMPLES,
    msg="Quero saber se a mídia dos meus clientes entra na minha base.")),
"material-de-construcao": dict(
  meio="Quanto do seu estoque gera crédito na virada? Conferimos o inventário com você.",
  casos=[
    ("Vendo para construtoras", "A construtora do regime regular compara o preço sem o imposto, porque recupera o que vem na nota. Montamos a sua tabela líquida para disputar essa venda.", "Vendo para construtoras e quero montar o preço líquido."),
    ("Meu cliente é quem reforma a casa", "A pessoa física olha o total e não recupera nada. Calculamos o preço de balcão com o ICMS antigo, a CBS nova e a sua margem, item por item.", "Vendo para pessoa física e quero calcular o preço de balcão."),
    ("Tenho estoque alto na virada", "A loja que estava no regime cumulativo pode ter crédito presumido de CBS sobre o estoque. Conferimos quais itens entram, as notas de compra e o inventário de 31 de dezembro.", "Tenho estoque alto e quero conferir o crédito da virada."),
  ],
  venda=dict(
    h="R$ 26.250 de débito, R$ 19.005 de crédito: suas notas provam?",
    abre="A loja do exemplo recolhe só R$ 7.245 porque cada compra trouxe imposto destacado. Mercadoria sem nota correta tira o abatimento e deixa a venda mais cara. E o balcão ainda precisa de dois preços, um para a construtora e outro para a reforma. Nós organizamos os dois lados:",
    faz=["conferimos as notas de entrada e os fornecedores que não geram crédito;", "calculamos o crédito do estoque de 31 de dezembro;", "montamos as duas tabelas de preço, com frete e venda a prazo."],
    manda="Você manda a venda do mês, a compra do mês e o valor do estoque.", prazo=SIMPLES,
    msg="Quero calcular o imposto e o crédito do estoque da minha loja.")),
"postos-de-combustiveis": dict(
  casos=[
    ("Tenho loja de conveniência", "O litro chega com o imposto pago, e o que o posto apura vem da loja e dos serviços. Conferimos os créditos de mercadoria, energia e aluguel que abatem essa parte.", "Tenho loja de conveniência e quero conferir os créditos."),
    ("Meu posto é quase só bomba", "Com loja pequena, o crédito das despesas pode passar do débito e sobrar. Calculamos o saldo e definimos como usar ou pedir de volta.", "Meu posto vende quase só combustível e quero calcular o saldo de crédito."),
    ("Tenho mais de um posto", "Cada unidade tem uma proporção diferente entre bomba, loja e troca de óleo. Fazemos a conta da rede e mostramos onde a energia, o aluguel e a taxa do cartão pesam mais.", "Tenho mais de um posto e quero a conta da rede."),
  ],
  venda=dict(
    h="R$ 1.785 ou R$ 3.519 por mês: qual conta o seu posto vai usar?",
    abre="A diferença do exemplo está na energia, na manutenção e no aluguel, que atendem à bomba e à loja. Com o crédito inteiro, o posto recolhe o valor menor. Em doze meses, são perto de R$ 20,8 mil. A posição precisa estar escrita e documentada antes da primeira apuração. Nós preparamos:",
    faz=["separamos as despesas da loja, dos serviços e as comuns ao posto;", "calculamos o mês nas duas leituras, com os seus litros e as suas vendas;", "escrevemos o parecer que sustenta o crédito adotado."],
    manda="Você manda a venda do mês em combustível, loja e serviços, e o valor da energia e do aluguel.", prazo=CBS,
    msg="Quero calcular o crédito das despesas do meu posto.")),
"locadoras-de-veiculos": dict(
  casos=[
    ("Vou renovar a frota em 2027", "O carro comprado em 2027 gera crédito integral no mês da compra. Montamos o calendário de renovação, com o imposto e o caixa de cada mês, antes de você fechar com a montadora.", "Vou renovar a frota em 2027 e quero planejar as compras."),
    ("Vou vender carros comprados até 2026", "A CBS é zero até o valor líquido de aquisição, com nota idônea e mais de doze meses de uso. Conferimos carro por carro e a origem de cada compra.", "Vou vender carros da frota antiga e quero conferir o imposto."),
    ("Alugo para empresas", "O cliente do regime regular pode recuperar o imposto da locação, e o contrato longo precisa prever o repasse. Preparamos o preço sem tributo e o aditivo.", "Alugo carros para empresas e quero rever os contratos."),
  ],
  venda=dict(
    h="R$ 19.635 ou R$ 10.185 no mês: a data da compra decide",
    abre="A locadora do exemplo cobra R$ 250.000 de locação nos dois casos. No segundo, comprou um carro de R$ 90.000 e abateu R$ 9.450. Parte desse crédito volta quando o carro é vendido, por isso compra e venda precisam do mesmo plano. Nós montamos esse plano:",
    faz=["calculamos o imposto mensal da locação, com os créditos de manutenção e pátio;", "definimos os meses de compra e de venda de cada grupo de carros;", "separamos a frota por data e origem da compra, com as notas de cada carro."],
    manda="Você manda o faturamento do mês, o tamanho da frota e quantos carros pretende trocar.", prazo=CBS,
    msg="Quero planejar a compra e a venda da minha frota.")),
"autopecas": dict(
  casos=[
    ("Compro direto da fábrica", "A peça tributada na fábrica pode gerar crédito de 9,25% sobre o custo do estoque de 31 de dezembro. Conferimos as notas, o inventário e as doze parcelas do crédito.", "Compro direto da fábrica e quero calcular o crédito do estoque."),
    ("Compro de distribuidor", "O distribuidor vende com alíquota zero, e há duas leituras sobre o crédito dessa peça. Mostramos o valor em jogo na sua loja e escrevemos a posição a adotar.", "Compro de distribuidor e quero saber se tenho crédito do estoque."),
    ("Estou no Simples", "Quem escolhe o regime regular em março só entra nele em julho, depois do prazo do crédito do estoque. Comparamos os dois caminhos com as suas vendas e compras.", "Minha loja está no Simples e quero comparar os caminhos."),
  ],
  venda=dict(
    h="R$ 5.030 ou R$ 2.139 por mês: a prateleira decide",
    abre="É a mesma loja, com o mesmo faturamento. O que muda é quanto do estoque de 31 de dezembro foi aceito como crédito. No exemplo, são R$ 34.688 para usar em doze parcelas. Peça sem nota de compra ou fora do inventário não entra na soma. Nós fazemos a conferência:",
    faz=["separamos o estoque por origem: fábrica, distribuidor e importação;", "conferimos as notas e o inventário, item por item;", "calculamos o preço novo de balcão a partir da tabela do fornecedor."],
    manda="Você manda o valor do estoque e diz de quem compra a maior parte das peças.", prazo="O crédito do estoque é apropriado até junho de 2027.",
    msg="Quero saber quanto do meu estoque gera crédito.")),
"call-center": dict(
  meio="Banco, plano de saúde ou governo? O repasse muda com o contratante. Vemos os contratos com você.",
  casos=[
    ("Atendo bancos e financeiras", "O setor financeiro tem regime próprio, e o crédito dele nem sempre acompanha o imposto da sua nota. Verificamos cada contrato e o argumento que cabe na negociação.", "Atendo bancos e financeiras e quero rever o repasse."),
    ("Atendo empresas de fora do país", "O atendimento consumido no exterior pode ser exportação, com imunidade e crédito mantido. Conferimos os contratos e as provas que sustentam esse tratamento.", "Atendo empresas de fora e quero saber se é exportação."),
    ("Estou trocando gente por sistema", "Salário não gera crédito, e licença, nuvem e telefonia geram. Comparamos o custo dos dois modelos, com rescisões, pausas da NR-17 e contratos de tecnologia.", "Quero comparar o custo de equipe e de automação."),
  ],
  venda=dict(
    h="De R$ 21.900 para R$ 50.190 por mês, com a mesma operação",
    abre="A operação do exemplo fatura R$ 600.000 e hoje recolhe PIS e Cofins no lucro presumido. Como quase todo o custo é gente, há pouco para abater. O contrato assinado sem cláusula de imposto deixa os R$ 28.290 de diferença com você. Nós levamos a conta para a negociação:",
    faz=["identificamos o regime de cada contratante e o que ele recupera;", "calculamos o preço por posição de atendimento, com os créditos de telefonia e licenças;", "redigimos o aditivo com a regra de repasse."],
    manda="Você manda a lista de contratos, com valor mensal e setor do cliente.", prazo=CBS,
    msg="Quero saber quais contratos permitem repassar o imposto.")),
"coworking-e-escritorios": dict(
  meio="Seu contrato separa espaço e serviço? A resposta muda a alíquota. Lemos o modelo com você.",
  casos=[
    ("Vendo sala privativa e posição de trabalho", "A cessão de espaço tem redução de 70%, e o serviço paga a alíquota padrão. Revisamos o contrato e a nota para que cada parte apareça como ela é.", "Vendo salas e posições e quero separar espaço e serviço."),
    ("Vendo endereço fiscal e eventos", "Endereço, recepção, impressão e evento são serviço, na regra geral. Calculamos o preço novo desses planos e o que muda para o cliente que toma crédito.", "Vendo endereço fiscal e eventos e quero calcular o preço."),
    ("Alugo o prédio e vou reformar", "O aluguel gera crédito reduzido, e só quando o dono é contribuinte. Verificamos a situação dele, o crédito da obra e o prazo do contrato que protege o investimento.", "Alugo o prédio do coworking e quero conferir aluguel e obra."),
  ],
  venda=dict(
    h="R$ 6.090 ou R$ 10.500 de débito: o contrato faz a diferença",
    abre="O coworking do exemplo fatura R$ 100.000 nos dois casos. No valor menor, espaço e serviço estão separados no contrato e na nota, conforme o que é entregue de fato. No maior, saiu tudo como serviço. Nós acertamos o documento e a cobrança:",
    faz=["lemos os seus planos e separamos o que é cessão de espaço e o que é serviço;", "redigimos o contrato de cessão, com prazo curto, uso compartilhado e retomada;", "calculamos o imposto do mês com os créditos do prédio, da energia e da limpeza."],
    manda="Você manda o contrato padrão e a lista de planos com preço.", prazo=SIMPLES,
    msg="Quero saber como faturar espaço e serviço no meu coworking.")),
"distribuidoras-de-bebidas": dict(
  meio="Quanto do aumento da indústria dá para repassar? Fazemos a conta por marca e por cliente.",
  casos=[
    ("Vendo para bares e restaurantes", "O bar do regime regular recupera a CBS e o IBS da sua nota, e o do Simples pode não recuperar. Montamos a tabela por tipo de cliente.", "Vendo para bares e restaurantes e quero montar a tabela por cliente."),
    ("Tenho estoque comprado antes da mudança", "O produto comprado antes e o comprado depois chegam com custos diferentes. Separamos os lotes e calculamos o preço que preserva a margem na virada.", "Tenho estoque da virada e quero calcular os preços."),
    ("Empresto freezer e chopeira", "O equipamento some quando o ponto fecha ou troca de fornecedor. Revisamos o contrato de comodato, o inventário e a cobrança do que não voltou.", "Empresto equipamentos e quero rever o comodato."),
  ],
  venda=dict(
    h="Cada 1% a mais na compra tira R$ 4.700 por mês da sua margem",
    abre="A distribuidora do exemplo compra R$ 470.000 em bebidas. O Seletivo é pago pela indústria, chega dentro do preço e não gera crédito. O que você não repassa sai da sua margem, e repassar igual para todo cliente custa volume. Nós achamos o ponto certo:",
    faz=["calculamos o custo novo por marca, com Seletivo, CBS, IBS e ICMS;", "montamos a tabela por tipo de cliente e por volume;", "revisamos os contratos de distribuição, comodato e prazo de pagamento."],
    manda="Você manda a compra do mês por marca e a divisão das vendas por tipo de cliente.", prazo=SIMPLES,
    msg="Quero calcular o repasse do Seletivo na minha distribuidora.")),
"eletroeletronicos": dict(
  meio="Vende parcelado? O imposto sai a cada recebimento. Calculamos o efeito no seu caixa.",
  casos=[
    ("Vendo muito parcelado", "O acréscimo cobrado pela loja entra na base, e o juro cobrado pelo banco é operação do banco. Conferimos o seu crediário e o efeito de cada formato no caixa.", "Vendo parcelado e quero conferir imposto e caixa."),
    ("Vendo garantia estendida e instalação", "Garantia estendida é seguro, e a loja recebe comissão. Instalação é serviço. Separamos cada receita na nota para você não pagar sobre o que não é seu.", "Vendo garantia estendida e instalação e quero separar as receitas."),
    ("Vendo pela internet", "A compra online tem sete dias de arrependimento, e a devolução precisa voltar também no imposto. Organizamos notas, política de troca e contratos com marketplaces.", "Vendo pela internet e quero organizar trocas e notas."),
  ],
  venda=dict(
    h="R$ 6.352 por mês, e a taxa da maquininha entra no desconto",
    abre="A loja do exemplo vende R$ 300.000 e abate mercadoria, energia, frete, aluguel e taxas. Hoje ela paga R$ 4.625 de PIS e Cofins no lucro real. Em 2027, cada despesa sem nota correta aumenta a conta. Nós passamos a operação inteira a limpo:",
    faz=["conferimos os créditos que a loja já pode usar e os que hoje deixa passar;", "separamos mercadoria, seguro, comissão e instalação na nota;", "calculamos o preço à vista e o parcelado com o imposto de cada recebimento."],
    manda="Você manda a venda do mês, a parte parcelada e a receita de garantia estendida.", prazo=CBS,
    msg="Quero calcular o imposto e os créditos da minha loja.")),
"fretamento-e-transporte-escolar": dict(
  meio="Seu cliente recupera o imposto? Montamos a tabela da empresa e a da família com você.",
  casos=[
    ("Levo funcionários de empresas", "A empresa do regime regular pode tomar crédito do fretamento. Preparamos a planilha que mostra o custo líquido dela e o aditivo para renovar o contrato.", "Faço fretamento para empresas e quero renovar os contratos."),
    ("Faço transporte escolar particular", "A família não recupera o imposto, então o reajuste aparece inteiro na mensalidade. Calculamos o valor para o próximo ano letivo e revisamos o contrato com os pais.", "Faço transporte escolar e quero calcular a mensalidade."),
    ("Tenho contrato com prefeitura", "O reequilíbrio é pedido durante a vigência, com cálculo. Montamos a planilha, o requerimento e os documentos de cada linha contratada.", "Tenho contrato com prefeitura e quero pedir o reequilíbrio."),
  ],
  venda=dict(
    h="De R$ 5.475 para R$ 9.135 por mês: em qual contrato isso cabe?",
    abre="A empresa do exemplo fatura R$ 150.000, e fretamento não entra na redução de 40% das linhas regulares. O cliente empresa recupera R$ 12.600 do imposto, e o pai do aluno não recupera nada. Uma tabela só erra com os dois. Nós fazemos as duas:",
    faz=["calculamos o preço por contrato, com diesel, pneus e manutenção no crédito;", "definimos o melhor mês para comprar ônibus ou van, que geram crédito integral;", "revisamos contratos, autorização e escala dos motoristas."],
    manda="Você manda a lista de contratos e a despesa mensal com diesel e manutenção.", prazo=SIMPLES,
    msg="Quero calcular o preço dos meus contratos de transporte.")),
"frigorificos": dict(
  meio="Tem crédito parado ou vai ter em 2027? Calculamos o saldo e o caminho do ressarcimento.",
  casos=[
    ("Compro gado de pessoa física", "O gado de produtor não contribuinte dá crédito presumido, com o valor da operação e o do crédito separados no documento. Conferimos cadastro, notas e contratos de compra.", "Compro gado de produtor pessoa física e quero calcular o crédito presumido."),
    ("Vendo embutidos e temperados", "Boa parte deles fica fora da alíquota zero. Conferimos cada item pela NCM e calculamos o preço dos que pagam a alíquota padrão.", "Vendo embutidos e temperados e quero conferir as alíquotas."),
    ("Acumulo crédito", "Carne com alíquota zero mantém o crédito de embalagem, energia e frete. Organizamos o saldo, os documentos e o pedido de ressarcimento.", "Acumulo crédito e quero transformar em caixa."),
  ],
  venda=dict(
    h="R$ 29.400 de crédito por mês: quanto dele chega ao seu caixa?",
    abre="É o crédito de embalagem, energia, frete e manutenção do frigorífico do exemplo, que recolhe só R$ 2.100. O gado do produtor não contribuinte ainda acrescenta crédito presumido, e o normal é o saldo ficar a receber. Dinheiro a receber depende de documento certo. Nós cuidamos dele:",
    faz=["classificamos cortes, embutidos, couro e subprodutos;", "calculamos o crédito presumido do gado, por fornecedor;", "preparamos o pedido de ressarcimento e a rotina de notas que o sustenta."],
    manda="Você manda a venda do mês por grupo de produto e diz de quem compra o gado.", prazo=CBS,
    msg="Quero calcular o saldo de crédito do meu frigorífico.")),
"hospitais": dict(
  meio="Seus contratos com operadoras tratam do imposto novo? Lemos as cláusulas com você.",
  casos=[
    ("Dependo dos contratos com operadoras", "O preço da tabela foi negociado com o imposto antigo, e o pagamento chega semanas depois. Revisamos reajuste, prazo e glosa e preparamos a proposta de aditivo.", "Quero rever os contratos do hospital com as operadoras."),
    ("Somos filantrópicos ou imunes", "O hospital imune não toma crédito como os demais, mas compra parte dos itens com alíquota zero. Conferimos os requisitos da imunidade e a lista de compras.", "Somos um hospital filantrópico e quero conferir a imunidade e as compras."),
    ("Terceirizo limpeza, nutrição ou segurança", "Esses contratos mudam de preço em 2027 e passam a trazer crédito cheio para o hospital do regime regular. Renegociamos com você, dos maiores para os menores.", "Terceirizo serviços no hospital e quero renegociar os contratos."),
  ],
  venda=dict(
    h="R$ 84.000 de débito, R$ 79.800 de crédito: tudo está nas notas",
    abre="O hospital do exemplo recolhe apenas R$ 4.200 no mês porque comprova cada compra. Medicamento, material, equipamento e serviço terceirizado têm alíquotas diferentes, e nota classificada errado reduz o crédito. Perder 10% desse crédito custa R$ 7.980 por mês. Nós fazemos a revisão:",
    faz=["conferimos a classificação de medicamentos, materiais e equipamentos;", "calculamos o débito e o crédito com as compras reais do hospital;", "revisamos os contratos com operadoras e terceirizados."],
    manda="Você manda a receita do mês e as cinco maiores despesas do hospital.", prazo=CBS,
    msg="Quero calcular o crédito das compras do hospital.")),
"industria-automotiva": dict(
  meio="Quanto do seu preço muda com o fim do sistema monofásico? Refazemos a tabela com você.",
  casos=[
    ("Forneço para montadoras", "A montadora vai olhar o preço sem o imposto e o prazo em que recupera o crédito. Montamos a sua tabela líquida e revisamos volume mínimo, ferramental e indenização.", "Forneço para montadoras e quero rever preço e contrato."),
    ("Vendo peças para reposição", "O PIS e a Cofins cobrados só na fábrica acabam em março de 2027, e cada elo passa a apurar o seu. Recalculamos a tabela para distribuidores e lojas.", "Vendo peças para reposição e quero recalcular a tabela."),
    ("Tenho incentivo regional", "O crédito presumido de CBS dos projetos habilitados vai até 2032 e exige investimento. Conferimos as condições, os prazos e o que a fábrica precisa comprovar.", "Tenho incentivo regional e quero conferir as condições."),
  ],
  venda=dict(
    h="R$ 126.000 de débito e R$ 90.300 de crédito no mesmo mês",
    abre="O fornecedor do exemplo recolhe a diferença, R$ 35.700. O imposto da venda sai no recebimento, e o crédito depende de o aço, a energia e o frete virem com nota certa. Quem negocia com a montadora sem esses números aceita o preço dela. Nós levamos a conta pronta:",
    faz=["calculamos o preço líquido por peça e por cliente;", "conferimos os créditos de insumos, ferramental, energia e terceiros;", "revisamos o contrato de fornecimento e o fluxo de caixa do imposto."],
    manda="Você manda a venda do mês, a compra de insumos e o prazo médio dos clientes.", prazo=CBS,
    msg="Quero calcular o preço das minhas peças com o imposto novo.")),
"industria-de-alimentos": dict(
  meio="Quer conferir em qual lista está cada produto seu? Fazemos isso pela NCM.",
  casos=[
    ("Tenho produto da cesta básica", "A venda sai com alíquota zero, e o crédito de embalagem, energia e frete continua. Conferimos o enquadramento e organizamos o pedido de ressarcimento do saldo.", "Tenho produtos da cesta básica e quero conferir o crédito."),
    ("Tenho produto fora das listas", "O pão de forma tem redução de 60%, e o biscoito não está na lista. Analisamos a NCM, a descrição e a receita, antes de você mudar a fórmula ou o preço.", "Tenho produtos fora das listas e quero analisar a classificação."),
    ("Compro direto do campo", "A matéria-prima de produtor não contribuinte gera crédito presumido. Conferimos os fornecedores, os documentos e o efeito no custo de cada produto.", "Compro do produtor rural e quero calcular o crédito presumido."),
  ],
  venda=dict(
    h="R$ 12.600 ou R$ 31.500 por mês: o código do produto decide",
    abre="A conta é sobre R$ 300.000 de venda, primeiro com redução de 60% e depois na alíquota padrão. A lei olha o código e a descrição, e o nome na embalagem não resolve. Cadastro errado faz a fábrica pagar a mais ou ficar devendo. Nós conferimos o catálogo:",
    faz=["classificamos cada produto entre alíquota zero, redução de 60% e padrão;", "calculamos preço e margem por linha, com os créditos de insumos;", "avaliamos mudanças de receita antes do desenvolvimento."],
    manda="Você manda a lista de produtos com NCM e a venda mensal de cada linha.", prazo=SIMPLES,
    msg="Quero conferir a classificação dos meus produtos.")),
"logistica-e-armazenagem": dict(
  meio="Seu armazém ainda faz sentido no endereço atual? Comparamos aluguel, frete e imposto com você.",
  casos=[
    ("Alugo o galpão", "A locação tem redução de 70%, então o aluguel gera crédito pequeno, e só quando o dono é contribuinte. Conferimos o locador, o contrato e o prazo.", "Alugo o galpão e quero conferir o crédito e o contrato."),
    ("Escolhi o local por causa do ICMS", "O imposto passa a ser do destino, e o benefício estadual cai de 2029 a 2032. Calculamos até quando o endereço atual compensa e o custo de mudar.", "Meu armazém depende de benefício de ICMS e quero avaliar a mudança."),
    ("Vou comprar equipamento ou sistema", "Empilhadeira, estrutura e sistema geram crédito integral e imediato, e a folha não gera. Montamos o plano de compra com o efeito mês a mês no caixa.", "Vou investir em equipamentos e quero planejar o crédito."),
  ],
  venda=dict(
    h="De R$ 12.775 para R$ 22.365 por mês: quanto o cliente absorve?",
    abre="O operador do exemplo fatura R$ 350.000 e hoje recolhe PIS e Cofins no lucro presumido. O cliente do regime regular recupera o imposto da sua nota, e por isso o repasse tem argumento. Falta mostrar a conta a ele antes da renovação. Nós montamos a apresentação:",
    faz=["calculamos o preço por serviço, com os créditos de frete, energia e equipamento;", "separamos armazenagem e cessão de espaço no contrato;", "revisamos seguro, inventário e limite de responsabilidade pela carga."],
    manda="Você manda o faturamento do mês, o aluguel do galpão e os três maiores contratos.", prazo=SIMPLES,
    msg="Quero calcular o repasse nos meus contratos de armazenagem.")),
"metalurgia": dict(
  meio="Vai comprar máquina em 2027? Calculamos o crédito e o melhor mês com você.",
  casos=[
    ("Tenho benefício de ICMS", "O benefício cai junto com o imposto, de 2029 a 2032, e parte deles pode ter compensação. Conferimos o ato que concedeu o seu e o que precisa ser habilitado.", "Tenho benefício de ICMS e quero saber até quando ele vale."),
    ("Vou comprar máquina", "A máquina nova gera crédito integral no mês da compra, em vez de parcelas. Colocamos a compra no mês em que ela mais ajuda o caixa e conferimos a NR-12.", "Vou comprar máquina e quero planejar o crédito."),
    ("Compro ou vendo sucata", "O resíduo tem regra própria, com crédito presumido na compra de coletores e diferimento. Conferimos notas, fornecedores e o tratamento de cada operação.", "Compro ou vendo sucata e quero conferir a regra."),
  ],
  venda=dict(
    h="Uma máquina de R$ 200 mil traz R$ 21 mil de crédito no mês",
    abre="A metalúrgica do exemplo recolhe R$ 12.600 por mês. No mês da compra da máquina, o crédito zera o imposto e ainda sobra saldo. Energia, ferramenta e frete, que hoje rendem disputa, também passam a abater. Só aproveita quem planeja a compra e guarda a nota certa. Nós fazemos o plano:",
    faz=["levantamos os créditos de aço, energia, ferramentas e terceiros;", "montamos o calendário de investimento, com o caixa de cada mês;", "revisamos os contratos de fornecimento, com preço líquido e sigilo do desenho."],
    manda="Você manda a venda e a compra do mês e diz se pretende comprar máquina.", prazo=SIMPLES,
    msg="Quero planejar os créditos da minha metalúrgica.")),
"motofrete-e-entregas": dict(
  meio="Trabalha com entregador parceiro? Vemos o contrato e o efeito no imposto com você.",
  casos=[
    ("Trabalho com entregadores parceiros", "O autônomo não destaca imposto, e escala, punição e exclusividade aproximam a relação de um emprego. Revisamos o contrato, a rotina e o custo de cada modelo.", "Trabalho com entregadores parceiros e quero rever o contrato."),
    ("Tenho frota própria", "Moto, combustível, manutenção e seguro geram mais crédito do que a rede de parceiros. Comparamos os dois custos com as suas rotas e entregas.", "Tenho frota própria e quero comparar os custos."),
    ("Tenho aplicativo ou plataforma", "A plataforma informa as operações ao Fisco e pode responder pelo imposto quando não informa. Conferimos as obrigações, os termos de uso e os repasses.", "Tenho plataforma de entregas e quero conferir as obrigações."),
  ],
  venda=dict(
    h="De R$ 2.920 para R$ 6.930 por mês: o seu frete já prevê isso?",
    abre="A empresa do exemplo fatura R$ 80.000 e hoje recolhe PIS e Cofins no lucro presumido. O lojista do regime regular recupera o imposto da sua nota, e o do Simples pode não recuperar. O preço por entrega precisa considerar os dois. Nós calculamos:",
    faz=["fazemos o preço por entrega, com frota própria e com parceiros;", "revisamos o contrato com entregadores e com lojistas;", "definimos valor declarado, seguro e prova da entrega."],
    manda="Você manda o faturamento do mês, o número de entregadores e a forma de contratação.", prazo=SIMPLES,
    msg="Quero calcular o preço das minhas entregas em 2027.")),
"produtoras-audiovisuais": dict(
  meio="Seu vídeo entra no anexo X? Conferimos contrato e créditos da obra com você.",
  casos=[
    ("Faço filme, série ou programa", "A produção nacional tem redução de 60% nas condições do anexo X. Conferimos o contrato, os créditos da obra e as provas que sustentam a alíquota menor.", "Faço filmes ou programas e quero conferir a redução."),
    ("Faço vídeo publicitário ou institucional", "A redução não é automática nesse caso. Analisamos o contrato e o destino da obra e calculamos o preço nas duas alíquotas, antes do orçamento.", "Faço vídeo publicitário e quero saber qual alíquota usar."),
    ("Filmo casamentos e eventos", "Em regra, vale a alíquota padrão, e o cliente pessoa física não recupera o imposto. Calculamos o pacote novo e revisamos cancelamento, diária e direito de imagem.", "Filmo eventos e quero calcular o preço dos pacotes."),
  ],
  venda=dict(
    h="R$ 3.360 ou R$ 8.400 de débito pela mesma produção",
    abre="São R$ 80.000 faturados, com a redução do anexo X no primeiro valor e a alíquota padrão no segundo. O contrato e os créditos da obra precisam provar que a produção se enquadra. Depois da nota emitida, corrigir dá mais trabalho. Nós conferimos antes:",
    faz=["analisamos os seus tipos de projeto e a alíquota de cada um;", "ajustamos contrato, nota e ficha de créditos da obra;", "revisamos cessão de imagem, autoria, diária e cancelamento."],
    manda="Você manda um contrato recente e descreve os tipos de vídeo que produz.", prazo=SIMPLES,
    msg="Quero saber se as minhas produções têm redução de 60%.")),
"provedores-de-internet": dict(
  meio="Vai expandir a rede em 2027? Calculamos o crédito de fibra e equipamento com você.",
  casos=[
    ("Separo SCM e SVA na fatura", "Para CBS e IBS a divisão perde o sentido, mas o ICMS cheio segue até 2028. Conferimos se a separação atual reflete o serviço e o que ajustar em cada fase.", "Separo SCM e SVA e quero conferir a fatura."),
    ("Vou expandir a rede", "Fibra, equipamento e veículo geram crédito integral no mês da compra. Montamos o calendário da obra com o efeito mês a mês no imposto e no caixa.", "Vou expandir a rede e quero planejar os créditos."),
    ("Tenho contratos e postes antigos", "O contrato antigo pode estar fora das regras da Anatel, e poste irregular pode acabar em rede cortada. Revisamos o contrato do assinante e o acordo com a distribuidora.", "Quero rever contratos de assinante e de postes."),
  ],
  venda=dict(
    h="R$ 14.700 no mês de obra, R$ 18.900 no mês sem obra",
    abre="O provedor do exemplo fatura R$ 250.000 e hoje paga R$ 9.125 de PIS e Cofins no lucro presumido. Os R$ 40.000 em cabos e equipamentos abatem R$ 4.200 no mês em que entram. O preço do plano precisa valer também nos meses sem obra. Nós fazemos essa conta:",
    faz=["calculamos o preço dos planos com CBS, IBS e o ICMS que continua;", "montamos o calendário de expansão com o crédito de cada compra;", "revisamos fatura, contrato do assinante e compartilhamento de postes."],
    manda="Você manda o faturamento do mês, o número de assinantes e o plano de expansão.", prazo=SIMPLES,
    msg="Quero calcular o preço dos planos e o crédito da expansão.")),
"terceirizacao-de-mao-de-obra": dict(
  meio="A sua folha vence antes de o cliente pagar? Calculamos o caixa com o imposto separado.",
  casos=[
    ("Atendo empresas do regime regular", "O cliente toma crédito do valor todo da fatura, com salários dentro. Preparamos a planilha do preço sem tributo e o aditivo para levar à negociação.", "Atendo empresas e quero negociar pelo preço sem tributo."),
    ("Tenho contrato público", "O reequilíbrio pede cálculo e precisa ser feito durante a vigência. Montamos a planilha de custos, o requerimento e a prova do aumento.", "Tenho contrato público e quero pedir o reequilíbrio."),
    ("Meu caixa depende do prazo do imposto", "O split payment separa o tributo no pagamento, e esse valor deixa de cobrir a folha. Projetamos o caixa dos próximos meses e negociamos prazo com os clientes.", "Uso o prazo do imposto no caixa e quero projetar 2027."),
  ],
  venda=dict(
    h="De R$ 14.600 para R$ 37.800 por mês sobre a mesma fatura",
    abre="A empresa do exemplo fatura R$ 400.000 e hoje recolhe PIS e Cofins no lucro presumido. Salário e encargo entram na base e não geram crédito. Com contrato sem regra de repasse, os R$ 23.200 de diferença ficam com você. Nós preparamos a renegociação:",
    faz=["separamos os clientes que recuperam o imposto dos que não recuperam;", "calculamos o preço novo por posto de trabalho;", "redigimos aditivos com repasse, prazo de pagamento e garantias."],
    manda="Você manda a lista de contratos, com valor, prazo de pagamento e tipo de cliente.", prazo=CBS,
    msg="Quero saber quanto repassar em cada contrato.")),
"incorporadoras": dict(
  meio="Qual regime custa menos no seu empreendimento? Comparamos os dois com o cronograma da obra.",
  casos=[
    ("Vou lançar empreendimento", "O regime novo dá redutores e crédito, e a opção de 2,08% da receita não dá nenhum dos dois. Simulamos a obra inteira nos dois caminhos antes do registro da incorporação.", "Vou lançar um empreendimento e quero comparar os regimes."),
    ("Tenho obra em andamento no RET", "A escolha vale para o empreendimento inteiro, e o melhor caminho muda conforme a fase da obra. Conferimos patrimônio de afetação, prazos e parcelas que ainda vão entrar.", "Tenho obra no RET e quero saber se vale mudar."),
    ("Vou comprar ou permutar terreno", "O custo do terreno reduz a base, e a permuta fica fora do imposto, exceto a torna. Revisamos o contrato para o redutor não se perder na escritura.", "Vou comprar ou permutar terreno e quero rever o contrato."),
  ],
  venda=dict(
    h="R$ 5.250 ou R$ 20.800 no mês: qual regime cabe na sua obra?",
    abre="São os dois caminhos do exemplo para a mesma receita de R$ 1 milhão. Em um mês sem compras, o regime novo cobra R$ 31.500 e a vantagem se inverte. Quem decide olhando um mês só escolhe no escuro, e a opção vale até o fim do empreendimento. Nós simulamos a obra inteira:",
    faz=["projetamos débitos e créditos mês a mês, do terreno às chaves;", "calculamos o redutor de ajuste e o redutor social por unidade;", "revisamos contrato de compra e venda, permuta e quadro-resumo."],
    manda="Você manda o valor geral de vendas, o custo do terreno e o cronograma da obra.", prazo="A opção pelo RET precisa ser feita antes de 2029.",
    msg="Quero comparar os dois regimes no meu empreendimento.")),
"compra-e-venda-de-imoveis-e-loteadoras": dict(
  meio="Quanto cada lote vai pagar? Calculamos com o custo da terra e da infraestrutura.",
  casos=[
    ("Tenho loteamento para registrar", "O pedido de registro efetivado antes de 2029 permite optar por 3,65% da receita bruta, sem crédito. Comparamos com o regime novo, do primeiro ao último lote.", "Tenho loteamento para registrar e quero comparar os regimes."),
    ("Já vendo lotes em parcelas", "O imposto acompanha cada pagamento, com o redutor aplicado na proporção. Conferimos a escrituração por loteamento e o contrato, inclusive a retomada em caso de atraso.", "Já vendo lotes em parcelas e quero conferir a apuração."),
    ("Compro e revendo imóveis usados", "Sem o redutor de ajuste, o imposto recai sobre o valor todo da venda. Levantamos o custo de aquisição de cada imóvel e os documentos que o comprovam.", "Compro e revendo imóveis e quero calcular o redutor."),
  ],
  venda=dict(
    h="R$ 9.240 ou R$ 18.250 no mês: o que o seu loteamento vai pagar?",
    abre="Os dois valores vêm da mesma receita de R$ 500.000 do exemplo. O menor é o do regime novo em 2027, com redutores de R$ 220.000 comprovados. Só que a alíquota dele sobe até 2033, e a da opção não. A resposta certa depende do prazo de venda dos lotes. Nós fazemos a conta completa:",
    faz=["comparamos os dois regimes ano a ano, até o último recebimento;", "levantamos terra, ITBI, contrapartidas e áreas doadas que entram no redutor;", "revisamos contratos, registro e regra de retomada."],
    manda="Você manda o número de lotes, o preço médio, o custo da terra e o prazo de venda.", prazo="O pedido de registro precisa ser efetivado antes de 2029 para permitir a opção.",
    msg="Quero calcular o imposto por lote do meu loteamento.")),
"construtoras": dict(
  meio="Tem obra que atravessa 2027? Lemos o contrato e refazemos o preço com você.",
  casos=[
    ("Tenho empreitada em andamento", "O contrato assinado com o imposto antigo precisa dizer quem paga a diferença. Lemos reajuste, medição e impostos e preparamos o aditivo antes da próxima medição.", "Tenho empreitada em andamento e quero rever o contrato."),
    ("Construo para pessoa física", "Quando a obra inclui material, o crédito dele para no débito da própria obra. Calculamos o preço com e sem material e mostramos qual contrato protege a margem.", "Construo para pessoa física e quero calcular o preço."),
    ("Subcontrato muito", "Subempreiteiro no Simples transfere crédito limitado, e a diferença entra no seu custo. Comparamos os orçamentos pelo valor líquido e revisamos os contratos.", "Trabalho com subempreiteiros e quero comparar o custo líquido."),
  ],
  venda=dict(
    h="R$ 31.500 de débito que o crédito zera, se cada nota estiver certa",
    abre="A construtora do exemplo mede R$ 600.000 e não recolhe nada no mês, porque comprova material, subempreiteiro e locação. Faltando 20% desses créditos, saem R$ 6.300 do caixa. Obra com compra feita na pressa e nota no nome errado perde esse dinheiro. Nós organizamos antes:",
    faz=["revisamos os contratos em andamento, do maior para o menor;", "conferimos os créditos de material, equipamento e subcontratação por obra;", "calculamos o preço novo para as próximas propostas."],
    manda="Você manda a lista de obras, com valor, tipo de cliente e previsão de término.", prazo=CBS,
    msg="Quero rever os contratos das minhas obras.")),
"vigilancia-e-seguranca": dict(
  meio="Qual contrato repactuar primeiro? Ordenamos a sua carteira por margem e prazo.",
  casos=[
    ("Tenho contratos públicos", "A administração decide o pedido de reequilíbrio em até 90 dias, prorrogáveis uma vez. Montamos a planilha de custos e o requerimento de cada contrato durante a vigência.", "Tenho contratos públicos e quero pedir o reequilíbrio."),
    ("Atendo empresas e condomínios", "No contrato privado vale o que está escrito. A empresa do regime regular recupera o imposto, e o condomínio não. Preparamos um aditivo e um argumento para cada um.", "Atendo empresas e condomínios e quero preparar os aditivos."),
    ("Ofereço monitoramento eletrônico", "O monitoramento tem mais equipamento e menos folha, então gera mais crédito. Separamos os dois serviços no preço e mostramos a margem de cada um.", "Ofereço monitoramento e quero separar preço e margem."),
  ],
  venda=dict(
    h="De R$ 18.250 para R$ 46.200 por mês, com os mesmos postos",
    abre="A empresa do exemplo fatura R$ 500.000 e hoje recolhe PIS e Cofins no lucro presumido. Salário não gera crédito, então os R$ 27.950 de diferença só saem do seu bolso ou do contrato. Cliente avisado com planilha negocia. Nós preparamos a planilha e a conversa:",
    faz=["calculamos o preço novo por posto, com os créditos de uniforme, armamento e frota;", "ordenamos os contratos por margem, vigência e tipo de cliente;", "redigimos os pedidos de reequilíbrio e os aditivos."],
    manda="Você manda a lista de contratos, com valor mensal, vigência e tipo de cliente.", prazo=CBS,
    msg="Quero repactuar os contratos da minha empresa de segurança.")),
"locacao-de-imoveis-proprios": dict(
  meio="Seu contrato antigo pode ficar nos 3,65%? Conferimos data, prazo e registro com você.",
  casos=[
    ("Tenho contratos comerciais antigos", "O contrato por prazo certo, firmado até a publicação da lei, em janeiro de 2025, pode ter opção própria. Conferimos a prova da data, o registro e qual regra custa menos.", "Tenho contratos comerciais antigos e quero conferir a opção."),
    ("Alugo imóveis residenciais", "O aluguel residencial abate R$ 600 por imóvel ao mês antes do imposto. Organizamos os contratos, os recibos e a apuração por unidade.", "Alugo imóveis residenciais e quero organizar a apuração."),
    ("Meu inquilino é empresa", "O inquilino do regime regular pode tomar crédito do imposto destacado, e isso ajuda na renovação. Preparamos o aditivo que trata do imposto por fora do aluguel.", "Meu inquilino é empresa e quero rever o contrato."),
  ],
  venda=dict(
    h="R$ 2.520 em vez de R$ 3.650 por mês, para quem se organiza",
    abre="É a carteira do exemplo, com R$ 100.000 de aluguéis em 2027, comparada com o PIS e a Cofins do presumido. A economia tem prazo, porque o IBS cresce a partir de 2029. O contrato assinado agora ainda vai estar valendo quando isso acontecer. Nós escrevemos a regra nele:",
    faz=["comparamos a opção de transição e o regime novo, contrato por contrato;", "calculamos o efeito do IBS nos aluguéis de 2029 em diante;", "redigimos aditivos com imposto, reajuste e garantia."],
    manda="Você manda a lista de imóveis, com valor do aluguel, tipo e data do contrato.", prazo=CBS,
    msg="Quero conferir os contratos de aluguel da minha empresa.")),
"holdings": dict(
  meio="Sua holding aluga, vende ou só recebe lucros? A resposta muda a conta. Fazemos com você.",
  casos=[
    ("Minha holding aluga imóveis", "A locação tem redução de 70%, com abatimento de R$ 600 por imóvel residencial ao mês. Comparamos a holding com a pessoa física e conferimos os contratos antigos.", "Minha holding aluga imóveis e quero comparar o custo."),
    ("Vamos vender imóvel da holding", "A venda tem redução de 50% e abate o valor do imóvel em 31 de dezembro de 2026 ou o custo de aquisição. Levantamos esse valor e os documentos que o provam.", "Vamos vender imóvel da holding e queremos calcular o imposto."),
    ("Recebo lucros de outras empresas", "A participação não paga CBS e IBS, mas dividendos acima de R$ 50 mil por mês passaram a ter retenção. Revisamos a distribuição e o acordo entre os sócios.", "Recebo lucros pela holding e quero rever a distribuição."),
  ],
  venda=dict(
    h="R$ 1.838 por mês em 2027. E em 2033, a sua holding compensa?",
    abre="A holding do exemplo recebe R$ 75.000 de aluguéis e paga menos do que os R$ 2.738 de hoje. O IBS cresce de 2029 em diante, e a sucessão ainda passa pelo ITCMD do seu Estado. Uma estrutura familiar dura décadas, e a conta de um ano não responde por ela. Nós olhamos o período inteiro:",
    faz=["comparamos holding e pessoa física, ano a ano, com os seus imóveis;", "conferimos contratos, valor dos bens e distribuição de lucros;", "revisamos doação de quotas, usufruto, voto e acordo de sócios."],
    manda="Você manda a lista de imóveis, o total de aluguéis e o número de sócios.", prazo=CBS,
    msg="Quero saber se a minha holding ainda compensa.")),
"software-e-saas": dict(
  meio="A assinatura de R$ 100 vai a R$ 110,50 ou a sua margem cai? Calculamos por tipo de cliente.",
  casos=[
    ("Vendo para empresas", "O cliente do regime regular recupera o imposto destacado. Preparamos a tabela com o imposto por fora, o aviso aos assinantes e a cláusula para os contratos em vigor.", "Vendo software para empresas e quero ajustar preço e contrato."),
    ("Vendo para consumidor final", "A pessoa física vê o preço cheio e não recupera nada. Simulamos quanto repassar, por plano, e o que muda na sua receita com cada opção.", "Vendo para consumidor final e quero simular o repasse."),
    ("Tenho cliente ou nuvem no exterior", "A exportação é imune, e o serviço importado paga CBS e IBS com crédito para o contribuinte regular. Conferimos contratos, cadastro e notas dos dois lados.", "Tenho cliente ou nuvem no exterior e quero conferir as regras."),
  ],
  venda=dict(
    h="De R$ 6.570 para R$ 12.600 por mês: quem absorve, você ou o plano?",
    abre="O SaaS do exemplo fatura R$ 200.000 e hoje recolhe PIS e Cofins no lucro presumido. O assinante empresa recupera o imposto, e o assinante pessoa física não. Reajustar todos igual faz perder um dos dois. Nós montamos a transição por carteira:",
    faz=["calculamos o preço de cada plano, com o crédito de nuvem, ferramentas e anúncios;", "verificamos se algum serviço de segurança da informação tem redução de 60%;", "revisamos termos de uso, contratos em vigor e cessão do código."],
    manda="Você manda a receita mensal por tipo de cliente e a despesa com nuvem e ferramentas.", prazo=SIMPLES,
    msg="Quero calcular o preço das minhas assinaturas em 2027.")),
"obras-de-infraestrutura": dict(
  meio="Tem contrato público assinado antes da reforma? Calculamos a carga e montamos o pedido.",
  casos=[
    ("Tenho contrato público em vigor", "O reequilíbrio pede cálculo da carga efetiva, durante a vigência e antes da prorrogação. Montamos o pedido e acompanhamos o prazo de 90 dias da resposta.", "Tenho contrato público em vigor e quero pedir o reequilíbrio."),
    ("Meu imposto pode cair", "A regra vale para os dois lados, e o órgão pode revisar o contrato de ofício. Calculamos o seu número antes, para você discutir com a conta na mão.", "Quero calcular a carga dos meus contratos antes do órgão."),
    ("Vou comprar máquinas ou disputar editais", "Máquina nova gera crédito integral no mês da compra. Colocamos esse efeito no caixa e no preço das próximas propostas.", "Vou comprar máquinas e quero planejar crédito e propostas."),
  ],
  venda=dict(
    h="R$ 42.000 de débito e R$ 39.900 de crédito na mesma medição",
    abre="A construtora do exemplo recolhe só R$ 2.100 sobre R$ 800.000 de obra privada. Na obra pública, o redutor das compras do governo muda a alíquota, e o contrato antigo pode ser revisto para mais ou para menos. Quem chega com a carga calculada conduz a revisão. Nós calculamos:",
    faz=["apuramos a carga de cada contrato, antes e depois da reforma;", "preparamos o pedido de reequilíbrio ou a defesa contra a revisão do órgão;", "conferimos créditos de insumos, frete, locação e máquinas."],
    manda="Você manda a lista de contratos, com órgão, valor, data de assinatura e saldo.", prazo=CBS,
    msg="Quero calcular o reequilíbrio dos meus contratos.")),
"consultoria-empresarial": dict(
  meio="A sua consultoria cumpre os requisitos dos 30%? Conferimos contrato social e registros.",
  casos=[
    ("Somos administradores ou economistas", "As duas profissões estão na lista da redução de 30%, com registro no conselho e regras para a sociedade. Conferimos quadro de sócios, atividade e contrato social.", "Somos administradores ou economistas e queremos conferir a redução."),
    ("Dou consultoria sem profissão da lista", "Marketing, vendas, processos e tecnologia ficam na regra geral. Calculamos o preço novo e preparamos a explicação do crédito para o cliente empresa.", "Dou consultoria fora da lista e quero calcular o preço."),
    ("Repasso viagens e terceiros", "A despesa paga em nome da consultoria entra no preço e na base. Ajustamos contrato, reembolso e nota para tributar só o que é seu.", "Repasso despesas ao cliente e quero ajustar contrato e nota."),
  ],
  venda=dict(
    h="R$ 7.350 ou R$ 10.500 de débito: o contrato social decide",
    abre="São os mesmos R$ 100.000 de receita do exemplo, com e sem a redução de 30%. Um sócio sem registro, uma empresa no quadro ou uma atividade a mais no objeto tira a sociedade da regra. A alteração leva tempo e precisa vir antes da nota. Nós conferimos:",
    faz=["analisamos contrato social, registros e atividades;", "calculamos o preço líquido para o cliente que recupera o imposto e para o que não recupera;", "revisamos o contrato de consultoria, com marcos, aceite e reembolso."],
    manda="Você manda o contrato social e o modelo de contrato que usa com clientes.", prazo=SIMPLES,
    msg="Quero saber se a minha consultoria tem redução de 30%.")),
"consultoria-em-ti": dict(
  meio="Contrata PJs? Comparamos o crédito e o risco de cada formato com você.",
  casos=[
    ("Minha equipe é de PJs", "O PJ no Simples transfere crédito limitado, e a subordinação aproxima a relação de um emprego. Comparamos o custo líquido e revisamos os contratos.", "Minha equipe é de PJs e quero comparar custo e contrato."),
    ("Aloco profissionais no cliente", "Quase todo o custo é gente e gera pouco crédito, mas o cliente empresa recupera o destaque. Preparamos o preço por profissional e o aditivo.", "Aloco profissionais e quero refazer o preço."),
    ("Revendo licenças ou faço segurança", "A licença revendida gera débito e crédito, e a comissão de parceiro é outra receita. Alguns serviços de segurança da informação podem ter redução de 60%. Conferimos cada linha.", "Revendo licenças ou faço segurança e quero conferir cada receita."),
  ],
  venda=dict(
    h="De R$ 5.475 para R$ 11.025 por mês: o contrato prevê o repasse?",
    abre="A consultoria do exemplo fatura R$ 150.000 e hoje recolhe PIS e Cofins no lucro presumido. A conta já supõe PJs que destacam o imposto cheio. Com a equipe no Simples, o crédito diminui e o valor sobe. Nós calculamos com a sua equipe real:",
    faz=["comparamos PJ no Simples, PJ no regime regular e empregado, por função;", "calculamos o preço de projeto, suporte e revenda;", "revisamos contratos com clientes e PJs, com escopo, aceite e acesso a sistemas."],
    manda="Você manda o faturamento por tipo de serviço e a lista de PJs com o regime de cada um.", prazo=SIMPLES,
    msg="Quero calcular o custo da minha equipe e o preço em 2027.")),
"escritorios-de-advocacia": dict(
  meio="A sua sociedade cumpre os requisitos do art. 127? Conferimos o contrato social com você.",
  casos=[
    ("Atendo empresas", "O cliente do regime regular recupera o imposto destacado nos honorários. Preparamos a cláusula, a proposta de renovação e a explicação para o financeiro dele.", "Atendo empresas e quero rever os contratos de honorários."),
    ("Atendo pessoas físicas", "O cliente não recupera o imposto, e o honorário precisa cobrir a diferença. Calculamos o valor por tipo de causa e o efeito no êxito que ainda vai entrar.", "Atendo pessoas físicas e quero calcular os honorários."),
    ("Pago custas e correspondentes", "A custa paga em nome do cliente sai da base quando o documento está no nome dele. Organizamos reembolso, nota e os créditos de sistemas e correspondentes.", "Pago custas e correspondentes e quero organizar os reembolsos."),
  ],
  venda=dict(
    h="R$ 8.820 ou R$ 12.600 de débito sobre os mesmos honorários",
    abre="O primeiro valor é o da sociedade do exemplo com a redução de 30%, sobre R$ 120.000 por mês. O segundo é o da sociedade que descumpre um requisito, como ter empresa entre os sócios. O escritório cuida do contrato de todo mundo e costuma deixar o próprio para depois. Nós revisamos com você:",
    faz=["conferimos contrato social, sócios e atividades diante do art. 127;", "comparamos Simples, lucro presumido e regime regular de CBS e IBS;", "ajustamos honorários, reembolso e o acordo de saída entre sócios."],
    manda="Você manda o contrato social e o faturamento médio do mês.", prazo=SIMPLES,
    msg="Quero conferir a situação da minha sociedade de advogados.")),
"representantes-comerciais": dict(
  meio="A sua comissão é com ou sem o imposto? Lemos o contrato de representação com você.",
  casos=[
    ("Meu contrato só fala em percentual", "Sem dizer se CBS e IBS estão dentro ou fora, a representada tende a pagar o mesmo total. Redigimos o aditivo e a carta que mostra o crédito dela.", "Meu contrato só traz o percentual e quero propor o aditivo."),
    ("Estou no Simples", "Manter tudo no DAS é mais simples, mas transfere menos crédito à representada. Comparamos os dois caminhos com as suas comissões e com o que ela pede.", "Estou no Simples e quero comparar os dois caminhos."),
    ("Querem trocar ou encerrar o contrato", "Na rescisão sem justa causa, a indenização mínima é de um doze avos do total recebido. Calculamos o valor e conferimos o aviso prévio antes de você assinar.", "Querem encerrar meu contrato e quero calcular a indenização."),
  ],
  venda=dict(
    h="De R$ 1.460 para R$ 3.360 por mês, sobre a mesma comissão",
    abre="O representante do exemplo recebe R$ 40.000 e hoje recolhe PIS e Cofins no lucro presumido. Com o imposto por fora, a representada do regime regular recupera os R$ 4.200 destacados e o seu líquido fica protegido. Com tudo dentro, a comissão encolhe. Nós preparamos a negociação:",
    faz=["calculamos a comissão líquida nas duas formas;", "redigimos o aditivo e a apresentação para a representada;", "conferimos estorno, exclusividade de zona e indenização de cada contrato."],
    manda="Você manda o contrato de representação e a média de comissões do mês.", prazo=SIMPLES,
    msg="Quero negociar o imposto da minha comissão.")),
"fornecimento-de-refeicoes": dict(
  meio="Seu contrato diz quem paga o imposto novo? Lemos a cláusula e refazemos o preço por refeição.",
  casos=[
    ("Atendo indústrias e hospitais", "O cliente do regime regular pode recuperar o imposto da refeição servida aos empregados. Preparamos o preço sem tributo e a planilha para o comprador.", "Atendo indústrias e hospitais e quero rever o preço."),
    ("Atendo escolas ou órgãos públicos", "Quem não toma crédito sente o aumento inteiro, e o contrato público tem rito de reequilíbrio. Montamos o cálculo e o pedido.", "Atendo escolas ou órgãos públicos e quero pedir revisão."),
    ("Também tenho restaurante aberto ao público", "O restaurante tem redução de 40%, e a refeição por contrato com empresa não tem. Separamos as duas operações na nota e no cadastro.", "Tenho restaurante e contratos e quero separar as operações."),
  ],
  venda=dict(
    h="De R$ 7.300 para R$ 16.863 por mês: quanto isso dá por refeição?",
    abre="A cozinha do exemplo fatura R$ 200.000 e hoje recolhe PIS e Cofins no lucro presumido. Arroz, feijão e carne entram com alíquota zero e não geram crédito, e a venda sai com a alíquota padrão. Sem ajuste de contrato, a diferença sai da sua margem. Nós fazemos a conta por prato:",
    faz=["calculamos o preço por refeição, com os créditos reais da cozinha;", "separamos os clientes que recuperam o imposto dos que não recuperam;", "redigimos o aditivo, com imposto, reajuste e responsabilidade pela cozinha."],
    manda="Você manda os contratos, com número de refeições e preço unitário.", prazo=SIMPLES,
    msg="Quero calcular o preço por refeição em 2027.")),
"engenharia": dict(
  meio="Seu contrato separa projeto, laudo e execução? Conferimos a alíquota de cada parte.",
  casos=[
    ("Faço projetos, laudos e consultoria", "A redução de 30% pede sócios habilitados, nenhuma empresa no quadro e objeto dentro da profissão. Conferimos contrato social e registros antes da virada.", "Faço projetos e laudos e quero conferir a redução de 30%."),
    ("Também executo obras", "A execução tem redução de 50%, e o projeto tem outra. Separamos as duas partes no contrato e na nota e avaliamos se convém uma empresa para cada.", "Faço projeto e execução e quero separar as duas partes."),
    ("Tenho contrato público ou edital em aberto", "A proposta apresentada antes da lei e assinada depois também entra na regra de ajuste. Montamos o cálculo e o pedido de reequilíbrio.", "Tenho contrato público e quero pedir o reequilíbrio."),
  ],
  venda=dict(
    h="R$ 13.230 ou R$ 18.900 de débito pelo mesmo projeto",
    abre="A empresa do exemplo fatura R$ 180.000, com a redução de 30% no primeiro valor e sem ela no segundo. O requisito que mais reprova está no contrato social, e não na obra. Corrigir a sociedade antes da nota evita discutir depois. Nós revisamos:",
    faz=["conferimos sócios, participações e objeto social;", "calculamos o preço líquido por tipo de serviço e de cliente;", "ajustamos contratos longos, com imposto, escopo e limite de responsabilidade."],
    manda="Você manda o contrato social e a lista de contratos que passam de março de 2027.", prazo=SIMPLES,
    msg="Quero conferir a redução e os contratos da minha empresa de engenharia.")),
"escritorios-de-contabilidade": dict(
  meio="Quer uma retaguarda técnica para os casos difíceis da carteira? O cliente continua sendo seu.",
  casos=[
    ("Tenho muitos clientes no Simples", "A escolha de recolher CBS e IBS fora do DAS passa a ser semestral. Montamos com você o critério e a planilha para decidir cliente por cliente.", "Tenho muitos clientes no Simples e quero organizar a escolha."),
    ("Preciso rever meus honorários", "Classificação fiscal, conferência de crédito e conciliação mensal são trabalho novo. Definimos o escopo, o preço e o aditivo que apresenta a mudança ao cliente.", "Quero rever honorários e contratos do escritório."),
    ("Apareceu um caso que foge da rotina", "Trabalhamos na retaguarda, com nota técnica por caso e reunião de atualização. O contato com o cliente continua com o seu escritório.", "Tenho um caso técnico e quero apoio de retaguarda."),
  ],
  venda=dict(
    h="Mais trabalho por cliente: o seu honorário já inclui a reforma?",
    abre="O escritório do exemplo recolhe R$ 5.481 no lugar de R$ 3.285 e ainda assume a conferência de crédito de toda a carteira. Sem aditivo, o cliente paga o mesmo e a responsabilidade cresce. Nós ajudamos a cobrar por isso e a entregar com segurança:",
    faz=["definimos o que entra no honorário e o que vira serviço à parte;", "redigimos o aditivo, com prazo de documentos e limite de responsabilidade;", "atendemos os casos difíceis na retaguarda, com nota técnica por caso."],
    manda="Você manda o número de clientes, quantos estão no Simples e o contrato que usa hoje.", prazo="A próxima escolha do Simples vai de 1º a 31 de março de 2027.",
    msg="Quero preparar a minha carteira de clientes para 2027.")),
"administradoras-de-imoveis-e-condominios": dict(
  meio="O aluguel dos clientes passa pela sua conta? Separamos o repasse da taxa com você.",
  casos=[
    ("Administro aluguéis", "O aluguel é do proprietário, e só a sua taxa entra na base, com redução de 50%. Conferimos conta, relatório e contrato para o repasse não virar receita sua.", "Administro aluguéis e quero separar repasse e taxa."),
    ("Administro condomínios", "O enquadramento na redução depende do código do serviço, e o condomínio, em regra, não recupera o imposto. Conferimos a classificação e calculamos a nova taxa.", "Administro condomínios e quero conferir a alíquota."),
    ("Vendo seguro, cobrança ou portaria junto", "Cada serviço acessório tem tratamento e nota próprios. Separamos as receitas e revisamos o contrato que hoje cobra tudo em um valor só.", "Vendo serviços acessórios e quero separar as receitas."),
  ],
  venda=dict(
    h="R$ 3.150 ou R$ 6.300 de débito sobre a mesma taxa",
    abre="São R$ 60.000 de taxas por mês, com e sem a redução de 50%. O código do serviço e o texto do contrato definem em qual dos dois você fica. E o dinheiro do proprietário misturado na conta da empresa abre uma discussão ainda maior. Nós acertamos os três pontos:",
    faz=["conferimos o código de cada serviço e a alíquota correspondente;", "separamos repasse, taxa e serviços acessórios na conta e na nota;", "revisamos o contrato de administração e a prestação de contas."],
    manda="Você manda o contrato padrão e a receita do mês por tipo de serviço.", prazo=SIMPLES,
    msg="Quero conferir a alíquota e os repasses da minha administradora.")),
"servicos-de-engenharia-ambiental-e-laudos": dict(
  meio="Há empresa no seu quadro de sócios? Isso muda a alíquota. Conferimos com você.",
  casos=[
    ("Somos engenheiros, químicos ou biólogos", "As três profissões podem atuar na mesma sociedade com redução de 30%, cada uma na sua habilitação. Conferimos registros, objeto e responsabilidade técnica.", "Somos profissionais da lista e queremos conferir a redução."),
    ("O laboratório tem investidor", "Pessoa jurídica entre os sócios impede a redução. Comparamos o custo de manter a estrutura com o de reorganizar a participação do investidor.", "O laboratório tem investidor e quero avaliar a estrutura."),
    ("Também vendo kits e treinamentos", "Uma atividade diferente pode derrubar a redução do laudo. Separamos os serviços e avaliamos uma segunda empresa, com o custo de cada opção.", "Vendo kits e treinamentos e quero separar as atividades."),
  ],
  venda=dict(
    h="R$ 6.615 ou R$ 9.450 de débito pelos mesmos laudos",
    abre="A empresa do exemplo fatura R$ 90.000 em análises, com a redução de 30% no primeiro valor e a alíquota padrão no segundo. Um kit vendido no mesmo CNPJ ou um sócio investidor pode levar você de um para o outro. Nós conferimos a estrutura antes:",
    faz=["analisamos quadro de sócios, objeto social e atividades;", "calculamos o imposto do mês com a estrutura atual e com a ajustada;", "revisamos contratos de laudo, com escopo, sigilo e responsabilidade técnica."],
    manda="Você manda o contrato social e a receita do mês por tipo de serviço.", prazo=SIMPLES,
    msg="Quero saber se o meu laboratório tem redução de 30%.")),
"seguradoras": dict(
  meio="Seus contratos com corretores e prestadores tratam do imposto novo? Revisamos com você.",
  casos=[
    ("Tenho muitos segurados empresas", "O segurado do regime regular passa a tomar crédito do imposto pago sobre o prêmio. Preparamos o texto das propostas e o documento que comprova esse valor.", "Tenho segurados empresas e quero tratar do crédito do prêmio."),
    ("Quero conferir as deduções", "A base considera prêmios recebidos menos as indenizações que a lei admite. Revisamos quais sinistros entram, por tipo de segurado, e a prova de cada um.", "Quero conferir as deduções de sinistros."),
    ("Preciso adequar contratos à nova lei do seguro", "A Lei 15.040/2024 fixou prazos para aceitar a proposta, regular e pagar o sinistro. Refazemos questionários, cartas e o fluxo de negativa.", "Quero adequar contratos e cartas à Lei 15.040/2024."),
  ],
  venda=dict(
    h="O prêmio passa a gerar crédito. O seu cliente já sabe disso?",
    abre="Para a empresa do regime regular, o seguro deixa de ser só despesa e passa a trazer um crédito que hoje não existe. Quem explicar primeiro chega à renovação com um argumento a mais. Para isso, base, dedução e documento precisam estar certos dentro da seguradora. Nós preparamos os dois lados:",
    faz=["revisamos a base de cálculo e as deduções por carteira;", "conferimos os créditos de tecnologia e de serviços contratados;", "ajustamos propostas, apólices e cartas ao segurado."],
    manda="Você descreve as carteiras e o modelo de proposta usado hoje.", prazo=CBS,
    msg="Quero preparar a seguradora para o regime novo.")),
"comercio-exterior": dict(
  meio="Quanto do seu caixa fica preso na entrada da carga? Calculamos por operação.",
  casos=[
    ("Importo por conta própria", "O imposto é pago na entrada e vira crédito, mas o dinheiro sai antes da venda. Calculamos o capital de giro por embarque e o prazo de estoque que cabe nele.", "Importo por conta própria e quero calcular o caixa."),
    ("Importo por conta e ordem ou encomenda", "Cada modelo tem um responsável diferente, e o real comprador precisa aparecer. Revisamos contratos, documentos e o fluxo do pagamento.", "Importo por conta e ordem ou encomenda e quero rever contratos."),
    ("Dependo de benefício de ICMS no porto", "O benefício perde força de 2029 a 2032 e acaba em 2033. Projetamos a margem sem ele e comparamos portos, regimes aduaneiros e modelos de operação.", "Dependo de benefício de ICMS e quero projetar a margem."),
  ],
  venda=dict(
    h="R$ 37.800 saem na entrada, antes de a mercadoria ser vendida",
    abre="É o imposto sobre os R$ 360.000 importados no mês do exemplo. Ele volta como crédito, e a empresa recolhe só R$ 8.400 no fim. Entre uma data e outra, quem financia é você. O contrato, o estoque e o regime aduaneiro decidem por quanto tempo. Nós trabalhamos nesses pontos:",
    faz=["calculamos o caixa e a margem por operação, com câmbio e prazo;", "conferimos drawback, entreposto e exportação indireta;", "revisamos contratos internacionais, com Incoterm, foro e moeda."],
    manda="Você manda o valor importado e exportado por mês e o prazo médio de estoque.", prazo=SIMPLES,
    msg="Quero calcular o efeito da reforma nas minhas importações.")),
"mineracao": dict(
  meio="Vende para construtora, prefeitura ou exterior? O preço muda em cada caso. Calculamos com você.",
  casos=[
    ("Extraio areia, brita, argila ou calcário", "Esses minerais estão fora da lista do Imposto Seletivo. A conta é de CBS e IBS, com crédito de diesel, explosivo, energia e máquina. Calculamos o preço por tonelada.", "Extraio areia, brita ou similar e quero calcular o preço."),
    ("Trabalho com minério de ferro ou carvão", "Os dois estão entre os alcançados pelo Seletivo, com teto de 0,25%. Calculamos o custo por contrato e conferimos a cláusula que define quem o suporta.", "Trabalho com minério de ferro ou carvão e quero calcular o Seletivo."),
    ("Exporto rocha ou minério", "A exportação é imune a CBS e IBS e mantém os créditos das compras. Calculamos o saldo e organizamos o pedido de ressarcimento.", "Exporto e quero aproveitar os créditos."),
  ],
  venda=dict(
    h="R$ 31.500 de débito, R$ 17.850 de crédito: falta alguma nota?",
    abre="A mineradora do exemplo recolhe a diferença, R$ 13.650, contra R$ 10.950 de PIS e Cofins no lucro presumido. O crédito vem de diesel, explosivo, peça, energia, frete e locação. Cada despesa sem documento encarece a tonelada. Nós revisamos a operação da frente de lavra à balança:",
    faz=["conferimos os créditos por tipo de despesa e de fornecedor;", "calculamos o preço para construtora, órgão público e exportação;", "conferimos os prazos do título na ANM e da licença ambiental."],
    manda="Você manda a produção do mês, o preço por tonelada e as maiores despesas.", prazo=SIMPLES,
    msg="Quero calcular o imposto e os créditos da minha mineradora.")),
"factoring-e-securitizadoras": dict(
  meio="O cliente vai comparar o seu desconto com o do banco. Fazemos essa conta com você.",
  casos=[
    ("Compro duplicatas de empresas", "O cliente do regime regular pode ter crédito na operação, e a nota precisa trazer os dados. Preparamos o documento e o argumento para a sua mesa comercial.", "Compro duplicatas e quero preparar nota e argumento."),
    ("Tenho perdas e custo de captação altos", "Captação, custos da securitização e perdas a valor de mercado podem reduzir a base, e o que sobra passa para os períodos seguintes. Conferimos o controle de cada item.", "Quero conferir as deduções de captação e perdas."),
    ("Meu contrato cobra o cedente", "Muitas decisões barram a cobrança do cedente só porque o devedor não pagou. Revisamos o contrato, a prova da venda e o registro da duplicata escritural.", "Quero rever o contrato com os cedentes."),
  ],
  venda=dict(
    h="Seu deságio é a base. O que você já pode descontar dele?",
    abre="A lei tributa o desconto cobrado e permite abater captação, custos e perdas. Análise e cobrança vendidas à parte seguem a regra geral: no exemplo, R$ 30.000 desses serviços geram R$ 1.890 de imposto no mês. Receita misturada dificulta provar a dedução. Nós separamos:",
    faz=["dividimos deságio, serviços e reembolsos na nota e na contabilidade;", "montamos o controle de captação, custos e perdas;", "revisamos contrato de cessão, lastro e cadastro de sacados."],
    manda="Você manda o volume comprado no mês, o deságio médio e o contrato de cessão.", prazo=CBS,
    msg="Quero calcular a base e as deduções da minha operação.")),
"industria-quimica-e-cosmeticos": dict(
  meio="Só sete itens de higiene têm redução. Conferimos a NCM da sua linha com você.",
  casos=[
    ("Fabrico higiene e limpeza", "Sabonete, pasta de dente, papel higiênico, água sanitária, sabão em barra, escova e fraldas têm redução de 60%. Conferimos código e descrição de cada produto.", "Fabrico higiene e limpeza e quero conferir as NCMs."),
    ("Fabrico cosméticos", "O PIS e a Cofins cobrados só na indústria acabam em março, e cada etapa passa a pagar a sua parte. Refazemos a tabela do distribuidor e a do salão.", "Fabrico cosméticos e quero refazer a tabela de preços."),
    ("Fabrico insumo agropecuário", "Defensivo e fertilizante têm redução de 60%, e parte das vendas tem o recolhimento adiado. Conferimos quais operações entram e o crédito do comprador.", "Fabrico insumo agropecuário e quero conferir as regras."),
  ],
  venda=dict(
    h="De R$ 25.550 para R$ 16.800 por mês: e o seu preço, muda?",
    abre="A indústria do exemplo recolhe menos porque deixa de pagar PIS e Cofins pela cadeia inteira. O distribuidor passa a pagar a parte dele e vai pedir desconto. Quem chega sem a tabela nova negocia com a conta do outro. Nós montamos a sua:",
    faz=["conferimos a NCM de cada item da linha;", "calculamos o preço líquido para distribuidor, varejo e salão;", "revisamos contratos de distribuição, marca e embalagem."],
    manda="Você manda a lista de produtos com NCM, preço e canal de venda.", prazo=CBS,
    msg="Quero refazer a tabela de preços da minha linha.")),
"planos-de-saude": dict(
  meio="Os contratos com a rede dizem se o preço inclui o imposto? Revisamos os maiores com você.",
  casos=[
    ("Tenho muitos planos empresariais", "A empresa que oferece plano por acordo ou convenção coletiva pode tomar crédito proporcional. Preparamos a orientação e o demonstrativo para esse cliente.", "Tenho planos empresariais e quero tratar do crédito do cliente."),
    ("Preciso rever a rede credenciada", "Hospital, clínica e laboratório mudam de preço líquido. Definimos em cada contrato se o valor é com ou sem tributo, junto com glosa e reajuste.", "Quero rever os contratos da rede credenciada."),
    ("Quero conferir a base de cálculo", "Entram os prêmios recebidos, menos os custos assistenciais, cancelamentos e intermediação que a lei admite. Conferimos cada dedução e a prova correspondente.", "Quero conferir a base e as deduções da operadora."),
  ],
  venda=dict(
    h="R$ 20.055 por mês, se todas as deduções forem aceitas",
    abre="A operadora do exemplo tem base de R$ 800.000 depois das deduções. Cada R$ 100.000 de despesa assistencial recusada acrescentam R$ 4.200 de imposto. A dedução depende de como o contrato da rede e a conta médica foram registrados. Nós conferimos o caminho todo:",
    faz=["revisamos as deduções por tipo de despesa;", "ajustamos os contratos da rede, com preço, glosa e reajuste;", "orientamos a corretagem e o material para os clientes empresariais."],
    manda="Você manda a receita, a sinistralidade e o número de contratos da rede.", prazo=CBS,
    msg="Quero conferir as deduções da minha operadora.")),
"transporte-de-cargas": dict(
  meio="Frota própria, autônomo ou subcontratada? Comparamos o custo por rota com você.",
  casos=[
    ("Contrato autônomos", "O frete do autônomo pessoa física ou MEI gera crédito presumido, e o contrato precisa mostrar autonomia de verdade. Conferimos documentos, pagamento e custo.", "Contrato autônomos e quero conferir crédito e contrato."),
    ("Tenho frota própria", "Diesel, pneu, peça e pedágio com documento geram crédito, e o caminhão novo gera crédito integral. Montamos o calendário de renovação da frota.", "Tenho frota própria e quero planejar os créditos."),
    ("Meu cliente pede desconto pelo crédito", "O embarcador do regime regular recupera o imposto do frete e vai negociar pelo preço líquido. Montamos a tabela por rota e a resposta para essa conversa.", "Meu cliente pede desconto e quero montar a tabela por rota."),
  ],
  venda=dict(
    h="R$ 42.000 de débito, R$ 25.200 de crédito: quem controla o diesel?",
    abre="A transportadora do exemplo recolhe R$ 16.800, contra R$ 14.600 de PIS e Cofins no lucro presumido. Só o diesel responde por R$ 11.550 do crédito, e cupom sem os dados da empresa não abate nada. Nós organizamos o abastecimento, a frota e a tabela de frete:",
    faz=["conferimos créditos de diesel, pneu, peça, pedágio e subcontratação;", "comparamos frota própria, autônomo e subcontratada por rota;", "revisamos contratos com embarcadores, com estadia, avaria e seguro."],
    manda="Você manda o faturamento, o gasto com diesel e a divisão entre frota e terceiros.", prazo=SIMPLES,
    msg="Quero calcular o frete e os créditos da minha transportadora.")),
"cursos-livres-e-treinamentos": dict(
  meio="Vende para empresa ou para aluno? O preço muda em cada caso. Calculamos os dois com você.",
  casos=[
    ("Vendo treinamento para empresas", "O cliente do regime regular recupera o imposto destacado. Preparamos a proposta com o valor por fora e a cláusula para os contratos anuais.", "Vendo treinamento para empresas e quero rever propostas."),
    ("Vendo curso para pessoa física", "O aluno não recupera o imposto, e o preço final muda ou a margem cai. Simulamos as duas saídas com os seus custos de anúncio e plataforma.", "Vendo curso para pessoa física e quero simular o preço."),
    ("Vendo e-book, comunidade ou mentoria", "O livro digital é imune, e o acesso à plataforma é serviço. Separamos cada produto do pacote e revisamos o contrato com coprodutores.", "Vendo produtos digitais e quero separar cada receita."),
  ],
  venda=dict(
    h="De R$ 3.650 para R$ 6.825 por mês, com a mesma turma",
    abre="A escola do exemplo fatura R$ 100.000 e hoje recolhe PIS e Cofins no lucro presumido. Curso livre fica fora da redução da educação, mas anúncio, plataforma e produção geram crédito. O próximo lançamento já pode sair com o preço certo. Nós preparamos:",
    faz=["calculamos o preço por produto e por tipo de aluno;", "conferimos os créditos de tráfego pago, plataforma e produção;", "revisamos contratos com professores, coprodutores e plataforma."],
    manda="Você manda a lista de produtos com preço e o gasto mensal com anúncios.", prazo=SIMPLES,
    msg="Quero calcular o preço dos meus cursos em 2027.")),
"cooperativas-agro": dict(
  meio="A opção pelo regime da cooperativa compensa? Simulamos com a sua operação.",
  casos=[
    ("Ainda não fizemos a opção", "O regime em que a operação com o associado tem alíquota zero é opcional e anual, escolhido no ano anterior. Simulamos os dois cenários para levar à diretoria.", "Queremos simular a opção pelo regime da cooperativa."),
    ("Temos loja agropecuária", "Cada item da loja pode ter redução, recolhimento adiado ou alíquota padrão, conforme o produto e o comprador. Conferimos o cadastro e a nota.", "Temos loja agropecuária e queremos conferir o cadastro."),
    ("Recebemos de pequenos produtores", "O produtor não contribuinte gera crédito presumido, e o associado do regime regular pode transferir créditos. Organizamos documentos e controle por associado.", "Recebemos de pequenos produtores e queremos organizar os créditos."),
  ],
  venda=dict(
    h="R$ 53.550 por mês antes do crédito presumido. Quanto falta abater?",
    abre="A cooperativa do exemplo tem R$ 105.000 de débito e comprova R$ 51.450 de crédito com frete, energia, armazém e mercadorias. O crédito das compras de pequenos produtores ainda não entrou nessa conta. Ele depende de documento por entrega. Nós levantamos o que falta:",
    faz=["simulamos a opção anual, com e sem o regime próprio;", "calculamos o crédito presumido e o transferido por associados;", "preparamos o material da assembleia e revisamos o estatuto."],
    manda="Você manda a receita por produto, o número de associados e quantos são contribuintes.", prazo="A opção é feita no ano anterior ao dos efeitos.",
    msg="Queremos simular a opção da cooperativa.")),
"atacado-em-geral": dict(
  meio="Seu centro de distribuição compensa sem o benefício de ICMS? Calculamos com você.",
  casos=[
    ("Tenho benefício de ICMS no centro de distribuição", "O benefício cai de 2029 a 2032, e o oneroso pode ter compensação para quem se habilita. Conferimos o ato, os prazos e o custo de ficar ou mudar.", "Tenho benefício de ICMS e quero saber até quando compensa."),
    ("Compro de fornecedor no Simples", "O crédito dele é limitado, e a mercadoria pode custar mais com o mesmo preço. Comparamos os fornecedores pelo valor líquido e preparamos a renegociação.", "Compro de fornecedor no Simples e quero comparar o custo."),
    ("Vendo com prazo longo", "O split payment separa o imposto no recebimento, e esse valor deixa de girar no caixa. Projetamos o capital de giro e revisamos limite, garantia e cobrança.", "Vendo a prazo e quero projetar o caixa."),
  ],
  venda=dict(
    h="R$ 94.500 de imposto passam pela venda. Quanto fica no seu caixa?",
    abre="O atacadista do exemplo recolhe só R$ 10.500 no mês, porque o crédito das compras cobre o resto. Mas o imposto da venda é separado no pagamento, e a margem fina sente o prazo. Fornecedor errado e cliente sem limite custam mais do que a alíquota. Nós refazemos a operação no papel:",
    faz=["comparamos fornecedores pelo custo líquido;", "projetamos o caixa com o imposto separado no recebimento;", "revisamos contratos com representantes, fornecedores e clientes a prazo."],
    manda="Você manda a venda e a compra do mês, os prazos médios e o Estado de cada depósito.", prazo=CBS,
    msg="Quero calcular custo e caixa do meu atacado.")),
"correspondentes-e-fintechs": dict(
  meio="Sua empresa entra no regime financeiro ou na regra geral? Conferimos receita por receita.",
  casos=[
    ("Sou correspondente bancário", "O correspondente registrado no Banco Central entra no regime financeiro. Conferimos o registro, a comissão e o contrato com o banco, inclusive a regra de descredenciamento.", "Sou correspondente bancário e quero conferir regime e contrato."),
    ("Tenho meio de pagamento ou maquininha", "A base é a remuneração cobrada do lojista, e ele pode tomar crédito dela. Ajustamos contrato, extrato e a informação que chega ao lojista.", "Tenho meio de pagamento e quero ajustar contrato e extrato."),
    ("Vou operar o split payment", "Separar o tributo na liquidação é obrigação com prazo e responsabilidade. Revisamos os contratos com bancos e lojistas e o que cada parte responde se falhar.", "Vou operar o split payment e quero rever responsabilidades."),
  ],
  venda=dict(
    h="Duas receitas, dois regimes: a sua fintech já separa?",
    abre="A receita financeira tem alíquota própria, e tecnologia, cadastro e análise seguem a regra geral. No exemplo, R$ 50.000 desses serviços passam de R$ 1.825 para R$ 3.150 por mês. Contrato que cobra tudo em uma tarifa só mistura os dois. Nós separamos:",
    faz=["classificamos cada receita e a base correspondente;", "conferimos os créditos de nuvem, antifraude e terceiros;", "revisamos contratos com bancos parceiros, lojistas e clientes."],
    manda="Você descreve os produtos, as tarifas e as autorizações que a empresa tem.", prazo=CBS,
    msg="Quero separar as receitas da minha fintech.")),
"supermercados": dict(
  meio="Quantos itens do seu cadastro estão na faixa errada? Começamos pelos mais vendidos.",
  casos=[
    ("Tenho milhares de itens no cadastro", "Cesta básica, redução de 60% e alíquota padrão dividem a mesma gôndola. Conferimos a NCM pela ordem de venda, para acertar primeiro o que pesa mais.", "Quero conferir o cadastro de itens do meu supermercado."),
    ("Tenho açougue, padaria e rotisseria", "Carne e pão francês têm alíquota zero, e o prato pronto pode ter outra regra. Definimos o tratamento de cada seção e a nota correspondente.", "Tenho açougue, padaria ou rotisseria e quero conferir as regras."),
    ("Negocio verba e bonificação", "Verba, bonificação e devolução passam a alterar a base e o crédito. Revisamos os acordos com a indústria e o documento de cada ação.", "Negocio verbas com a indústria e quero rever os acordos."),
  ],
  venda=dict(
    h="Dois por cento do cadastro errado custam R$ 840 por mês",
    abre="É a conta do supermercado do exemplo, que vende R$ 1 milhão. O valor aparece quando itens da alíquota padrão são lançados na faixa zero, e cresce com a venda. O erro contrário também existe, e nele a loja paga a mais. Nós conferimos os dois lados:",
    faz=["revisamos o cadastro, dos itens mais vendidos para os menos vendidos;", "conferimos os créditos de compras, energia e aluguel;", "ajustamos contratos com a indústria e a política de preço da gôndola."],
    manda="Você manda a lista dos 500 itens mais vendidos, com NCM.", prazo=CBS,
    msg="Quero conferir o cadastro do meu supermercado.")),
"atacado-de-alimentos": dict(
  meio="O seu cliente quer crédito ou preço? Montamos a tabela para cada um com você.",
  casos=[
    ("Vendo para mercados e restaurantes", "Item com alíquota zero não gera crédito ao cliente, e item com redução gera menos. Montamos a tabela que mostra o preço líquido de cada faixa.", "Vendo para mercados e restaurantes e quero montar a tabela."),
    ("Compro direto do produtor", "A compra do produtor não contribuinte gera crédito presumido. Conferimos cadastro, nota e o efeito no custo de cada produto.", "Compro do produtor rural e quero calcular o crédito."),
    ("Trabalho com substituição tributária", "Até 2032, o ICMS antigo convive com CBS e IBS por fora. Refazemos a formação de preço com os dois sistemas e conferimos o que já foi recolhido.", "Trabalho com substituição tributária e quero refazer o preço."),
  ],
  venda=dict(
    h="R$ 33.600 de débito e R$ 32.550 de crédito: a margem está ali",
    abre="O atacadista do exemplo vende R$ 1 milhão e recolhe R$ 1.050. Um item na faixa errada ou uma compra sem crédito muda o resultado do mês inteiro. Com margem fina, a conferência vale mais do que o desconto do fornecedor. Nós fazemos por grupo de produto:",
    faz=["classificamos os itens entre alíquota zero, redução de 60% e padrão;", "calculamos créditos de compra, frete, energia e produtor rural;", "montamos a tabela por tipo de cliente, com limite e prazo."],
    manda="Você manda a venda por grupo de produto e a lista dos maiores fornecedores.", prazo=SIMPLES,
    msg="Quero calcular preço e crédito do meu atacado de alimentos.")),
"energia-eletrica-e-gas": dict(
  meio="Seu contrato no mercado livre diz quem suporta o imposto? Lemos a cláusula com você.",
  casos=[
    ("Comercializo no mercado livre", "O vendedor recolhe no fornecimento para consumo, sobre o valor cheio. Calculamos capital de giro e garantias e revisamos a cláusula de tributos dos contratos longos.", "Comercializo energia e quero rever contratos e caixa."),
    ("Sou empresa consumidora", "A conta de luz inteira passa a gerar crédito para quem está no regime regular. Comparamos os contratos de energia pelo custo líquido.", "Minha empresa consome muita energia e quero comparar contratos."),
    ("Trabalho com geração própria", "A energia injetada e compensada até 1 MW sai da base, mas demanda, uso da rede e custo de disponibilidade não. Conferimos projeto e fatura.", "Trabalho com geração própria e quero conferir a base."),
  ],
  venda=dict(
    h="R$ 88.200 por mês sobre R$ 900.000: o contrato cobre?",
    abre="O comercializador do exemplo recolhe no fornecimento para consumo, e a compra de energia para revenda não entra como crédito. Contrato fechado antes da reforma, sem regra de tributo, deixa essa conta em aberto entre as partes. Nós fechamos a conta e o texto:",
    faz=["revisamos a cláusula de tributos, garantia e rescisão dos contratos;", "projetamos o capital de giro com o imposto no fornecimento;", "conferimos quem recolhe em cada operação da carteira."],
    manda="Você manda a lista de contratos, com volume, prazo e tipo de comprador.", prazo=CBS,
    msg="Quero rever os meus contratos de energia.")),
"imobiliarias-e-corretores": dict(
  meio="A comissão dos parceiros passa pela sua conta? Vemos o contrato e a nota com você.",
  casos=[
    ("Divido comissão com corretores", "O que é pago direto ao outro corretor fica fora da sua base. Ajustamos proposta, contrato e recibo para o rateio aparecer separado desde a assinatura.", "Divido comissão e quero separar o rateio."),
    ("Administro aluguéis", "A sua taxa tem redução de 50%, e o aluguel é repasse do proprietário. Conferimos conta, relatório e contrato de administração.", "Administro aluguéis e quero conferir taxa e repasse."),
    ("Sou corretor pessoa física", "O corretor pode ser contribuinte e precisar de cadastro. Comparamos continuar como pessoa física, abrir empresa ou se associar a uma imobiliária.", "Sou corretor pessoa física e quero comparar os formatos."),
  ],
  venda=dict(
    h="R$ 3.150 a mais por mês, só por causa do caminho da comissão",
    abre="Na imobiliária do exemplo, isso acontece quando R$ 60.000 dos corretores parceiros entram na receita da empresa. O negócio é o mesmo, e o imposto muda conforme quem recebe e o que está escrito. Dá para corrigir no próximo contrato. Nós ajustamos com você:",
    faz=["redigimos a cláusula de rateio e o modelo de recibo;", "calculamos o imposto por venda, locação e administração;", "revisamos o contrato de corretor associado e o de corretagem."],
    manda="Você manda o contrato de corretagem e diz como paga os parceiros.", prazo=SIMPLES,
    msg="Quero ajustar o rateio de comissão da minha imobiliária.")),
"traducao-e-servicos-administrativos": dict(
  meio="O dinheiro do credor passa pela sua conta? Organizamos o repasse e o contrato com você.",
  casos=[
    ("Faço cobrança para terceiros", "Só a comissão entra na base, e o valor recuperado é do credor. Ajustamos conta separada, prestação de contas e contrato para provar isso.", "Faço cobrança e quero separar repasse e comissão."),
    ("Faço tradução ou apoio administrativo", "Há pouco crédito, porque o custo é trabalho, mas o cliente empresa recupera o imposto. Calculamos o preço por página, hora ou contrato.", "Faço tradução ou apoio e quero calcular o preço."),
    ("Atendo cliente no exterior", "O serviço usado fora do país pode ser exportação imune. Conferimos contrato, pagamento e a prova do local de consumo.", "Atendo cliente no exterior e quero saber se é exportação."),
  ],
  venda=dict(
    h="R$ 200 mil recuperados na sua conta: de quem é essa receita?",
    abre="A empresa do exemplo ganha R$ 25.000 de comissão e recolhe R$ 5.040 no mês. Se os R$ 200.000 dos credores entrarem na conta sem controle, a discussão passa a ser sobre R$ 21.000 de débito. Contrato, conta e relatório mostram de quem é o dinheiro. Nós montamos os três:",
    faz=["definimos conta, conciliação e prestação de contas ao credor;", "calculamos o preço de cada serviço, com e sem crédito do cliente;", "revisamos contratos, uso de dados do devedor e limites da cobrança."],
    manda="Você manda o contrato com o credor ou o cliente e a receita do mês por serviço.", prazo=SIMPLES,
    msg="Quero organizar os repasses e o preço dos meus serviços.")),
"arquitetura": dict(
  meio="Tem projeto que termina depois de março? Conferimos as etapas e o contrato com você.",
  casos=[
    ("Tenho projetos em andamento", "Estudo, anteprojeto e executivo atravessam a virada, e cada etapa precisa de data e nota. Revisamos o contrato e o calendário de faturamento.", "Tenho projetos em andamento e quero rever as etapas."),
    ("Também administro ou executo obra", "Projeto tem redução de 30%, e construção civil tem 50%. O contrato precisa dizer qual serviço é prestado. Separamos escopo, honorário e nota.", "Projeto e acompanho obras e quero separar os serviços."),
    ("Recebo reserva técnica de lojas", "Ela não é honorário de projeto e fica sujeita à alíquota padrão. Ajustamos o tratamento, a nota e a informação ao cliente.", "Recebo reserva técnica e quero ajustar o tratamento."),
  ],
  venda=dict(
    h="R$ 3.675 ou R$ 5.250 de débito pelos mesmos projetos",
    abre="O escritório do exemplo fatura R$ 50.000 em projetos, com a redução de 30% no primeiro valor e sem ela no segundo. Um sócio de fora da profissão ou uma loja no mesmo CNPJ pode custar essa diferença todo mês. Nós conferimos a sociedade e os contratos:",
    faz=["analisamos sócios, objeto social e atividades do CNPJ;", "separamos projeto, administração, obra e reserva técnica;", "revisamos o contrato, com etapas, revisões, visitas e direito autoral."],
    manda="Você manda o contrato social e um contrato de projeto recente.", prazo=SIMPLES,
    msg="Quero conferir a redução e os contratos do meu escritório.")),
"bares": dict(
  casos=[
    ("Vendo mais bebida do que comida", "Cerveja, chope, vinho e drinque pagam a alíquota padrão e chegam com o Seletivo no preço. Refazemos a carta com o custo novo e a margem de cada item.", "Vendo mais bebida do que comida e quero refazer a carta."),
    ("Tenho cozinha forte", "A comida e a bebida sem álcool preparada na casa têm redução de 40%. Conferimos o cadastro do caixa, para a porção não sair com o imposto do chope.", "Tenho cozinha no bar e quero conferir o cadastro."),
    ("Tenho contrato com cervejaria", "Meta de compra, multa e equipamento emprestado pesam mais quando o custo muda. Simulamos o contrato com o seu pior trimestre e negociamos os pontos críticos.", "Tenho contrato com cervejaria e quero rever as condições."),
  ],
  venda=dict(
    h="R$ 4.557 por mês: quanto disso está no preço do seu chope?",
    abre="O bar do exemplo vende R$ 70.000 em bebida alcoólica e R$ 30.000 em cozinha e bebida sem álcool. Se o caixa registrar tudo como bebida, são mais R$ 1.260 por mês. O cardápio de 2027 precisa sair com cada item na regra certa. Nós montamos com você:",
    faz=["calculamos custo e margem de cada bebida e de cada prato;", "conferimos cadastro, notas de compra e créditos;", "revisamos contratos com cervejaria, distribuidora e dono do imóvel."],
    manda="Você manda o cardápio e a venda do mês, dividida entre bebida e cozinha.", prazo=SIMPLES,
    msg="Quero refazer os preços do meu bar.")),
"produtores-rurais-pj": dict(
  casos=[
    ("Faturo menos de R$ 3,6 milhões", "Você pode ficar fora do imposto ou entrar por escolha. Comparamos os dois caminhos com a sua safra, os seus insumos e quem compra de você.", "Faturo menos de R$ 3,6 milhões e quero comparar os caminhos."),
    ("Estou perto do limite ou tenho outra empresa", "Passar do limite traz o imposto no segundo mês seguinte, com regra própria para excesso de até 20%. A participação em outra agropecuária soma. Projetamos a receita do ano.", "Estou perto do limite e quero projetar a receita."),
    ("Vou vender antecipado ou fazer barter", "A CPR fixa quantidade e qualidade, e o credor pode ir direto à execução. Revisamos volume, quebra de safra, frete e classificação antes da assinatura.", "Vou fazer venda antecipada ou barter e quero rever o contrato."),
  ],
  venda=dict(
    h="R$ 100.238 ou R$ 100.000: qual opção rende mais na sua safra?",
    abre="No exemplo, ficar fora rende um pouco mais, porque o comprador desconta o crédito presumido e pode pagar por ele. Basta comprar uma máquina no ano ou vender para quem não toma crédito, e o resultado muda. A diferença depende do preço que você negocia. Nós comparamos:",
    faz=["fazemos a conta das duas opções com a safra e os gastos da fazenda;", "calculamos o crédito de quem compra e o que pedir no preço;", "revisamos arrendamento, parceria, CPR e a sucessão da fazenda."],
    manda="Você manda a receita da última safra, o que pretende comprar e para quem vende.", prazo=CBS,
    msg="Quero saber qual opção compensa para a minha fazenda.")),
}
