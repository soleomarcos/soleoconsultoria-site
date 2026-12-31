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
}
