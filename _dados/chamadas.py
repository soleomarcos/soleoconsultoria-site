# -*- coding: utf-8 -*-
"""Chamadas dos artigos: bloco "Qual é o caso da sua empresa?" e tópico comercial antes das perguntas frequentes.

Modelo aprovado pelo Marcos em 31/12/2026. Aqui ficam os artigos já publicados. Artigo novo traz os mesmos dois campos,
casos e venda, no próprio dict em _dados/artigos_empresa*.py. O gerador _ferramentas/chamadas.py junta os dois e confere
tamanho e palavras. Regras de texto em _ferramentas/README.md, seção "Chamadas dos artigos".

casos  três situações: (rótulo que a pessoa reconhece, o que muda no caso dela e o que fazemos, mensagem do WhatsApp)
venda  h      subtítulo do tópico, com um número ou fato do próprio artigo
       abre   o que a empresa perde ao decidir sem conferir; termina apresentando a lista, com dois-pontos
       faz    três itens
       manda  o que a pessoa envia ao chamar
       prazo  só quando a lei, o edital ou o contrato tem data; senão None
       msg    mensagem do WhatsApp do botão principal
"""


CHAMADAS = {
    "transacao-pgfn-divida-ativa-desconto": dict(
        casos=[
            ("Cada inscrição é de até R$ 97.260", "Pessoa física, MEI, micro e pequena empresa têm desconto de 30% a 50% do total nas inscrições feitas até 1º de outubro de 2025. O prazo mais curto dá o desconto maior. Calculamos com você qual parcela o caixa aguenta.", "Olá! Li o artigo sobre a dívida ativa da União. Minhas inscrições são de até R$ 97.260 e quero ver o desconto."),
            ("Tenho inscrição acima desse valor", "O desconto depende da capacidade de pagamento calculada pela PGFN. Se a empresa piorou e o cálculo não mostra isso, preparamos o pedido de revisão com balanço, extratos e fluxo de caixa.", "Olá! Li o artigo sobre a dívida ativa da União. Tenho inscrição acima de R$ 97.260 e quero conferir a capacidade de pagamento."),
            ("Já tenho parcelamento ou execução", "Para trocar de plano é preciso desistir do parcelamento atual, e a desistência não volta atrás. Comparamos os dois antes de você assinar e verificamos os bens penhorados.", "Olá! Li o artigo sobre a dívida ativa da União. Já tenho parcelamento ou execução e quero comparar antes de trocar."),
        ],
        venda=dict(
        h="R$ 104.800 ou R$ 180.000: quanto a sua empresa vai pagar?",
        abre="Os dois valores quitam a mesma dívida do exemplo. O que separa um do outro é a classificação da capacidade de pagamento, que pode ser revista com documentos. Quem adere sem conferir aceita o número que a tela mostrar. Nós conferimos antes:",
        faz=["separamos as inscrições prescritas ou já pagas, para a empresa não negociar o que não deve;", "comparamos as modalidades, com o total e a parcela de cada uma;", "preparamos o pedido de revisão quando o balanço mostra menos fôlego do que a PGFN calculou."],
        manda="Você manda o valor aproximado da dívida e diz se há parcelamento ou execução. A lista do Regularize ajuda, mas pode ficar para depois.",
        prazo="A adesão termina em 29 de janeiro, às 19h, e o pedido de revisão precisa ser feito antes disso.",
        msg="Olá! Li o artigo sobre a dívida ativa da União. Quero saber quanto a minha empresa pagaria no acordo antes de 29 de janeiro.",
        ),
    ),
}


# Artigos já publicados, bloco 1 (31/12/2026): os que receberam visita em dezembro e três de decisão de janeiro
CHAMADAS.update({
    "itcmd-2027-doacao-de-quotas": dict(
        casos=[
            ("Quero doar e moro em SP, MG ou PR", "Nesses Estados a alíquota ainda era única em setembro. O resultado depende do valor que cabe a cada filho e da data do registro na junta. Fazemos a conta das duas formas, com a lei atual e com as faixas.", "Olá! Li o artigo sobre doação de quotas. Moro em SP, MG ou PR e quero comparar doar agora com esperar."),
            ("A empresa vale bem mais do que o balanço", "A norma nacional de 2026 adota o valor de mercado, e é essa distância que mais pesa no imposto. Estimamos o valor da empresa e mostramos quanto muda para cada filho antes de qualquer registro.", "Olá! Li o artigo sobre doação de quotas. A empresa vale mais do que o balanço mostra e quero calcular o imposto."),
            ("Só um dos filhos trabalha na empresa", "Dividir as quotas por igual pode deixar o comando com quem não está no dia a dia. Escrevemos com a família quem decide, quem recebe lucro e o que acontece se um deles quiser sair.", "Olá! Li o artigo sobre doação de quotas. Só um dos filhos trabalha na empresa e quero organizar a divisão."),
        ],
        venda=dict(
            h="R$ 5 milhões para dois filhos: quanto cada um pagaria?",
            abre="No exemplo, cada filho recebe R$ 2,5 milhões e pagaria R$ 91.986 pelas faixas do projeto paulista. Com outro valor ou outro Estado, esperar pode custar mais ou custar menos. Quem registra a doação sem essa conta descobre o imposto quando não dá mais para escolher. Nós fazemos antes:",
            faz=["avaliamos a empresa pelo balanço e pelo mercado e calculamos o imposto de cada filho;", "comparamos doar agora, doar em etapas ou esperar a lei do seu Estado;", "redigimos a doação com as cláusulas de comando, renda e saída que a família escolher."],
            manda="Você manda o Estado, o número de filhos e o patrimônio que aparece no último balanço.",
            prazo=None,
            msg="Olá! Li o artigo sobre doação de quotas. Quero saber quanto cada filho pagaria se eu passar a empresa.",
        ),
    ),
    "cliente-nao-pagou-como-cobrar-notificacao-extrajudicial": dict(
        casos=[
            ("O atraso tem menos de 30 dias", "Ainda é a fase em que a conversa costuma resolver, desde que a cobrança venha com data e valor. Ajustamos a mensagem, a conta de multa e juros e a notificação que sai no 15º dia.", "Olá! Li o artigo sobre cobrança. Tenho cliente com menos de 30 dias de atraso e quero cobrar do jeito certo."),
            ("Já passou de 30 dias e o cliente some", "Aqui entram o protesto e a suspensão das vendas a prazo. Verificamos se o seu documento pode ser protestado, preparamos a notificação e indicamos quando vale entrar na Justiça.", "Olá! Li o artigo sobre cobrança. O atraso passou de 30 dias e o cliente não responde."),
            ("Tenho vários clientes devendo", "Cobrar todos do mesmo jeito gasta tempo com quem não vai pagar. Separamos a carteira por valor, idade e documento e definimos a ordem, começando pelo que tem mais chance de voltar.", "Olá! Li o artigo sobre cobrança. Tenho vários clientes devendo e quero saber por onde começar."),
        ],
        venda=dict(
            h="R$ 10 mil vencidos há 60 dias já são R$ 11.200",
            abre="Essa é a conta do exemplo, com multa de 10% e juros de 1% ao mês previstos em contrato. O valor cresce no papel, mas a chance de receber cai com o tempo, e cada tipo de documento tem prazo próprio para a cobrança. Nós cuidamos do que já venceu:",
            faz=["conferimos contrato, nota e comprovante de entrega e dizemos o que cada um permite cobrar;", "calculamos o valor atualizado e preparamos a notificação e o acordo por escrito;", "conduzimos o protesto ou a ação quando o cliente não responde."],
            manda="Você manda o total vencido, a quantidade de clientes e o documento que tem de cada um.",
            prazo="Duplicata prescreve em 3 anos e contrato por escrito, em 5. O cheque só pode ser executado até 6 meses depois do prazo de apresentação.",
            msg="Olá! Li o artigo sobre cobrança. Tenho valores vencidos e quero saber o que dá para cobrar.",
        ),
    ),
    "conta-da-empresa-bloqueada-judicialmente": dict(
        casos=[
            ("A conta foi bloqueada esta semana", "O primeiro passo é achar o processo e a data da intimação, porque dali correm cinco dias úteis. Localizamos a ordem, somamos o que cada banco reteve e preparamos o pedido de liberação do que passou da dívida.", "Olá! Li o artigo sobre conta bloqueada. A conta da empresa foi bloqueada esta semana e preciso saber o que pedir."),
            ("O dinheiro retido era da folha", "O juiz não reconhece sozinho os valores que a lei protege: a empresa precisa alegar e provar. Reunimos extratos, folha e data de pagamento e apresentamos o pedido com o efeito no caixa.", "Olá! Li o artigo sobre conta bloqueada. O valor retido era da folha de pagamento."),
            ("Tenho processo e quero evitar o bloqueio", "Antes da ordem ainda dá para oferecer garantia ou negociar. Vemos o valor cobrado, a fase do processo e o que custa menos para a empresa, entre acordo, seguro garantia e outro bem.", "Olá! Li o artigo sobre conta bloqueada. Tenho processo em andamento e quero me preparar."),
        ],
        venda=dict(
            h="Dívida de R$ 120 mil, bloqueio de R$ 160 mil: o que volta?",
            abre="No exemplo, R$ 40 mil foram retidos a mais, e a devolução depende de um pedido com os três extratos. Passados os cinco dias úteis sem defesa, o bloqueio vira penhora e o banco transfere o valor em 24 horas. Nós entramos nesse intervalo:",
            faz=["localizamos o processo, a ordem e a data em que o prazo começou;", "pedimos a devolução do excesso e do que a lei protege, com os documentos;", "negociamos o restante, em acordo ou troca de garantia, conforme a dívida."],
            manda="Você manda o valor retido em cada banco, o número do processo, se tiver, e a data da folha.",
            prazo="São cinco dias úteis contados da intimação. De 20 de dezembro a 20 de janeiro o prazo fica suspenso, mas o dinheiro continua retido.",
            msg="Olá! Li o artigo sobre conta bloqueada. A conta da minha empresa está bloqueada e quero saber o que pedir primeiro.",
        ),
    ),
    "contratar-pj-sem-vinculo-de-emprego": dict(
        casos=[
            ("Vou contratar o primeiro PJ fixo", "O risco se decide antes da assinatura, na forma como o trabalho vai acontecer. Lemos a proposta, perguntamos sobre horário, chefia e entrega e escrevemos o contrato de acordo com essa rotina.", "Olá! Li o artigo sobre contratar PJ. Vou contratar o primeiro prestador fixo e quero fazer o contrato certo."),
            ("Já pago notas mensais às mesmas pessoas", "Quem cumpre horário e recebe ordens todo dia pode pedir o vínculo, com qualquer contrato. Verificamos prestador por prestador, calculamos o valor em discussão e indicamos o que ajustar na rotina.", "Olá! Li o artigo sobre contratar PJ. Já tenho prestadores mensais e quero saber o risco de cada um."),
            ("Quero passar empregados para PJ", "A mesma pessoa, na mesma função e com a mesma chefia é a situação mais difícil de defender. Comparamos o custo dos dois modelos e mostramos quando a mudança se sustenta e quando não compensa.", "Olá! Li o artigo sobre contratar PJ. Penso em passar empregados para PJ e quero comparar antes."),
        ],
        venda=dict(
            h="Economia de R$ 70.886 ou conta de R$ 92.176?",
            abre="Os dois números são do mesmo contrato de R$ 10.500 por mês, em dois anos. O primeiro vale quando o prestador trabalha com autonomia. O segundo, quando o juiz encontra uma rotina de emprego. O texto do contrato sozinho não decide isso. Nós verificamos os dois lados:",
            faz=["comparamos o custo de CLT e PJ no regime tributário da sua empresa;", "analisamos a rotina de cada prestador e apontamos o que se parece com emprego;", "escrevemos ou corrigimos o contrato, com escopo, entrega, preço e saída."],
            manda="Você manda quantos prestadores tem, o que cada um faz e o valor mensal. O contrato atual ajuda, se houver.",
            prazo=None,
            msg="Olá! Li o artigo sobre contratar PJ. Quero conferir o contrato e a rotina dos prestadores da minha empresa.",
        ),
    ),
    "contrato-de-prestacao-de-servicos-modelo-e-clausulas": dict(
        casos=[
            ("Vou assinar um contrato novo", "O escopo e a saída são os pontos que mais geram discussão, e costumam ter uma linha só. Lemos a minuta e devolvemos o texto com o que incluir, o que retirar e o motivo.", "Olá! Li o artigo sobre contrato de prestação de serviços. Vou assinar um contrato novo e quero revisar antes."),
            ("O cliente quer encerrar antes do prazo", "Sem cláusula de saída, a lei manda pagar metade do que faltava, inclusive entre empresas. Verificamos se houve motivo, calculamos o valor e preparamos a resposta por escrito.", "Olá! Li o artigo sobre contrato de prestação de serviços. O cliente quer encerrar antes do prazo."),
            ("Meu contrato passa de março de 2027", "A CBS e o IBS entram na nota, e alguém vai arcar com a diferença. Conferimos se o preço é com ou sem tributo e redigimos o aditivo que diz como fica o valor.", "Olá! Li o artigo sobre contrato de prestação de serviços. Meu contrato atravessa 2027 e quero ajustar o preço."),
        ],
        venda=dict(
            h="Sair no 5º mês de um contrato de 12 pode custar R$ 28 mil",
            abre="É a metade dos sete meses que faltavam, em um contrato de R$ 8 mil por mês sem cláusula de saída. O modelo da internet raramente trata disso, e quem assina só percebe quando uma das partes quer parar. Nós lemos o contrato antes desse dia:",
            faz=["revisamos escopo, preço, reajuste, prazo, multa e saída, com o comentário ao lado de cada cláusula;", "ajustamos o preço para a CBS e o IBS de 2027;", "negociamos com a outra parte os pontos que ela não aceitar."],
            manda="Você manda o contrato, ou a minuta, e diz de que lado está e o que mais preocupa.",
            prazo=None,
            msg="Olá! Li o artigo sobre contrato de prestação de serviços. Quero que vocês revisem o meu contrato.",
        ),
    ),
    "cronograma-reforma-tributaria-2026-2033": dict(
        casos=[
            ("Tenho contratos longos com preço fechado", "Um contrato de cinco anos assinado hoje passa por cinco combinações de imposto. Listamos os seus contratos por data de término e escrevemos quem suporta cada mudança.", "Olá! Li o artigo sobre o cronograma da reforma. Tenho contratos longos e quero saber o que ajustar."),
            ("Preciso preparar março de 2027", "Em um só dia saem PIS e Cofins e entra a CBS de 10,4%. Organizamos com o seu contador o que muda no preço, na nota, no estoque e no caixa, com um responsável para cada item.", "Olá! Li o artigo sobre o cronograma da reforma. Quero preparar a empresa para março de 2027."),
            ("Tenho benefício ou saldo de ICMS", "Esses dois casos têm prazo próprio, e a habilitação do benefício termina em 2028. Verificamos o ato que concedeu, os documentos do saldo e o que precisa ser pedido, e quando.", "Olá! Li o artigo sobre o cronograma da reforma. Tenho benefício ou saldo de ICMS e quero conferir o prazo."),
        ],
        venda=dict(
            h="Quais dessas datas mexem no resultado da sua empresa?",
            abre="O calendário é igual para todos, mas o efeito não é. Uma empresa sente março de 2027 no preço, outra sente 2029 no contrato, e outra tem um saldo de ICMS para documentar até 2032. Quem trata todas as datas como iguais gasta esforço no lugar errado. Nós separamos as suas:",
            faz=["montamos o calendário da empresa, com contratos, regime e benefícios;", "calculamos o efeito de cada data no preço e na margem;", "redigimos os aditivos dos contratos que atravessam a mudança."],
            manda="Você manda o regime tributário, a atividade e uma lista dos contratos com mais de um ano pela frente.",
            prazo="A CBS começa a ser cobrada em 1º de março de 2027.",
            msg="Olá! Li o artigo sobre o cronograma da reforma. Quero o calendário com as datas que atingem a minha empresa.",
        ),
    ),
    "divida-de-fgts-como-negociar": dict(
        casos=[
            ("A dívida já está na PGFN", "É a única que entra no acordo com desconto. Vemos a classificação da empresa no Regularize, separamos o que é do trabalhador e simulamos a parcela do primeiro ano, que costuma ser a mais pesada.", "Olá! Li o artigo sobre dívida de FGTS. O débito está na PGFN e quero simular o acordo."),
            ("O débito ainda está na Caixa ou no FGTS Digital", "Nessa fase existe parcelamento, sem desconto. Conferimos os meses em aberto e comparamos parcelar agora com as outras saídas, conforme a data em que você precisa do certificado.", "Olá! Li o artigo sobre dívida de FGTS. O débito ainda não foi inscrito e quero ver o parcelamento."),
            ("Preciso do certificado para crédito ou licitação", "A data do banco ou do edital define a ordem do trabalho. Verificamos o que impede a emissão, o que pode ser corrigido no cadastro e o que precisa entrar em acordo.", "Olá! Li o artigo sobre dívida de FGTS. Preciso do certificado de regularidade e quero saber o que falta."),
        ],
        venda=dict(
            h="R$ 60 mil de FGTS: quanto o acordo realmente tira?",
            abre="No exemplo, R$ 20 mil. O edital anuncia até 70%, mas o depósito do trabalhador é pago inteiro, e o desconto só alcança os acréscimos. Quem adere sem essa conta se surpreende com a parcela e pode perder o acordo se não disser de quem é cada valor. Nós preparamos a adesão:",
            faz=["conferimos a dívida e retiramos do cálculo o que já foi pago ou prescreveu;", "simulamos o total, as 12 parcelas das rescisões e o prazo do saldo;", "organizamos com o seu contador a lista de trabalhadores que o acordo exige em 30 dias."],
            manda="Você manda o valor aproximado da dívida, os anos a que ela se refere e se precisa do certificado com data marcada.",
            prazo="A adesão termina em 29 de janeiro de 2027, às 19h, para dívidas inscritas até 17 de julho de 2026.",
            msg="Olá! Li o artigo sobre dívida de FGTS. Quero saber quanto a minha empresa pagaria no acordo até 29 de janeiro.",
        ),
    ),
    "emolumento-de-cartorio-quem-paga-cbs-e-ibs": dict(
        casos=[
            ("Sou titular de cartório", "Onde a lei do Estado não permite somar o tributo, ele sai da sua receita. Verificamos a regra local, refazemos a conta dos repasses e mostramos o efeito no mês da serventia.", "Olá! Li o artigo sobre emolumento e CBS. Sou titular de cartório e quero ver a regra do meu Estado."),
            ("Vou comprar ou registrar imóvel em 2027", "O orçamento do ato pode subir 10,5% entre a proposta e a assinatura. Calculamos os atos da operação e conferimos quem paga essa diferença no contrato de compra.", "Olá! Li o artigo sobre emolumento e CBS. Tenho um ato de imóvel marcado para 2027 e quero prever o custo."),
            ("Minha empresa registra muitos atos por mês", "Construtora, banco e loteadora sentem o acréscimo em volume. Somamos os atos do ano, verificamos o crédito que a empresa pode tomar e ajustamos a planilha de cada operação.", "Olá! Li o artigo sobre emolumento e CBS. Minha empresa registra muitos atos e quero calcular o efeito."),
        ],
        venda=dict(
            h="Ato de R$ 3 mil: R$ 315 do usuário ou R$ 285 do cartório?",
            abre="A resposta depende da lei de cada Estado, e ela ainda está mudando. Cobrar sem autorização expõe o titular, e deixar de cobrar onde a lei permite reduz a receita todos os meses. Para quem usa o cartório, o risco é fechar a compra com o custo antigo. Nós conferimos o seu caso:",
            faz=["verificamos a lei do Estado e a orientação da corregedoria na data do ato;", "calculamos o tributo sobre a tabela, com e sem os repasses;", "redigimos o procedimento de cobrança do cartório ou a cláusula de custos do contrato."],
            manda="Você manda o Estado, o tipo de ato e o valor da tabela ou do orçamento.",
            prazo="A cobrança começa em 1º de março de 2027. No Rio, a sanção ou o veto do projeto sai até 18 de janeiro.",
            msg="Olá! Li o artigo sobre emolumento e CBS. Quero saber quem paga o tributo no meu Estado.",
        ),
    ),
    "impostos-revenda-de-veiculos-usados": dict(
        casos=[
            ("Minha loja está no Simples", "O DAS é calculado sobre o preço inteiro do carro, e não sobre o que a loja ganhou. Refazemos o ano com as suas vendas e mostramos em que ponto o lucro presumido passa a custar menos.", "Olá! Li o artigo sobre impostos na revenda de veículos. Minha loja está no Simples e quero comparar os regimes."),
            ("Já estou no lucro presumido", "Pagar só sobre a margem exige atividade no contrato social e nota de entrada e de saída de cada carro. Conferimos os documentos por amostra e apontamos o que a fiscalização pode recusar.", "Olá! Li o artigo sobre impostos na revenda de veículos. Estou no lucro presumido e quero conferir os documentos."),
            ("Vendo carro que fica no nome do dono", "Comissão e compra são negócios diferentes, com imposto e responsabilidade diferentes. Verificamos como a sua loja faz hoje e escrevemos o contrato e a nota que combinam com o negócio real.", "Olá! Li o artigo sobre impostos na revenda de veículos. Vendo carro de terceiros e quero acertar contrato e nota."),
        ],
        venda=dict(
            h="Mesmos 48 carros: R$ 324.540 ou R$ 154.996 de imposto?",
            abre="A diferença entre os dois regimes, no exemplo, é de R$ 169.544 por ano. Ela muda com o preço médio, a margem, a folha e o ICMS do Estado, e em uma loja pequena o Simples pode sair mais barato. Só a conta com os seus carros responde. Nós fazemos junto com o seu contador:",
            faz=["comparamos os regimes com as vendas e a folha da sua loja;", "revisamos o contrato social e a nota de entrada, que sustentam o imposto sobre a margem;", "calculamos o que muda no preço dos carros com a CBS e o IBS a partir de março."],
            manda="Você manda quantos carros vende por mês, o preço médio de compra e de venda e o regime atual.",
            prazo="A saída do Simples comunicada em janeiro de 2027 só vale a partir de 2028. A CBS começa em 1º de março.",
            msg="Olá! Li o artigo sobre impostos na revenda de veículos. Quero comparar os regimes com os números da minha loja.",
        ),
    ),
    "locadora-de-veiculos-credito-frota-e-seminovos": dict(
        casos=[
            ("Tenho frota comprada até 2026", "Esses carros podem ser vendidos com CBS zero até o valor de compra, depois de 12 meses na frota. Listamos os veículos por data e nota e marcamos o mês em que cada um pode sair.", "Olá! Li o artigo sobre frota de locadora. Tenho carros comprados até 2026 e quero planejar a venda."),
            ("Vou renovar a frota em 2027", "A compra dá crédito inteiro no mês, e a venda paga imposto cheio. Montamos o fluxo de caixa da renovação, com o crédito que sobra e o tempo que ele leva para ser usado.", "Olá! Li o artigo sobre frota de locadora. Vou renovar a frota em 2027 e quero ver o efeito no caixa."),
            ("Minha locadora está no Simples", "A conta do artigo vale para o regime regular. Comparamos ficar no Simples, recolher CBS e IBS por fora ou mudar de regime, conforme o tamanho da frota e quem são os seus clientes.", "Olá! Li o artigo sobre frota de locadora. Minha locadora está no Simples e quero comparar os regimes."),
        ],
        venda=dict(
            h="Vender dois meses antes pode custar R$ 8 mil por carro",
            abre="No exemplo, o carro que sai no 11º mês perde a alíquota zero que teria no 13º. Em uma frota de dezenas de veículos, a data da venda pesa tanto quanto o preço. Nós organizamos esse calendário com os seus carros:",
            faz=["separamos a frota por data de compra, nota e regra aplicável;", "calculamos o imposto de cada venda e o mês em que ela rende mais;", "ajustamos os contratos de aluguel para a CBS e o IBS destacados."],
            manda="Você manda a quantidade de carros, os anos de compra e quantos pretende vender em 2027.",
            prazo="A cobrança da CBS começa em 1º de março de 2027.",
            msg="Olá! Li o artigo sobre frota de locadora. Quero o calendário de venda dos carros da minha frota.",
        ),
    ),
    "nota-fiscal-produtor-rural-2027": dict(
        casos=[
            ("Quem emite a nota é o comprador", "Em muitos casos isso continua até o fim de 2028, só nas vendas dentro do Estado. Verificamos a regra que o seu Estado tinha em outubro de 2026 e o que pedir ao laticínio, ao frigorífico ou à cerealista.", "Olá! Li o artigo sobre nota do produtor rural. O comprador emite a nota por mim e quero saber se continua."),
            ("Eu mesmo emito, ou vou começar", "A nota errada tira o crédito de quem compra e pode virar desconto no seu preço. Conferimos cadastro, produto e código e deixamos a rotina pronta para quem emite na fazenda.", "Olá! Li o artigo sobre nota do produtor rural. Emito a minha própria nota e quero conferir se está certa."),
            ("Compro de produtores", "O crédito presumido só existe com documento fiscal da compra. Revisamos as notas de entrada por fornecedor e calculamos quanto a empresa deixaria de descontar com o cadastro de hoje.", "Olá! Li o artigo sobre nota do produtor rural. Minha empresa compra de produtores e quero garantir o crédito."),
        ],
        venda=dict(
            h="Sem a nota, o comprador perde R$ 1.373 por mês",
            abre="É o crédito de um laticínio que compra R$ 60 mil de leite por mês, ou R$ 16.476 em um ano. Quem perde esse valor tende a pagar menos ou a comprar de outro. A nota certa entra na negociação do preço. Nós resolvemos isso antes da próxima entrega:",
            faz=["verificamos quem deve emitir no seu Estado e até quando;", "acertamos cadastro, produto e código da nota com o seu contador;", "ajustamos o contrato com a cooperativa ou o comprador, com o crédito na conta do preço."],
            manda="Você manda o Estado, o produto, a venda média por mês e quem emite a nota hoje.",
            prazo="A regra vale para as vendas feitas a partir de 1º de janeiro de 2027.",
            msg="Olá! Li o artigo sobre nota do produtor rural. Quero saber quem emite a nota da minha fazenda em 2027.",
        ),
    ),
    "pix-reforma-tributaria-2026-taxado": dict(
        casos=[
            ("Vendo para o consumidor, por Pix ou cartão", "A primeira fase do split payment não alcança essas vendas, mas a CBS de março entra no preço. Calculamos o efeito na sua margem e conferimos se os recebimentos batem com as notas.", "Olá! Li o artigo sobre Pix e reforma tributária. Vendo para o consumidor e quero ver o efeito na margem."),
            ("Vendo para empresas", "O imposto pode passar a sair no momento do pagamento, primeiro por opção e depois por obrigação. Projetamos o caixa sem esse dinheiro e mostramos quanto a empresa precisa ter de reserva.", "Olá! Li o artigo sobre Pix e reforma tributária. Vendo para empresas e quero projetar o caixa."),
            ("Recebo Pix da empresa na conta pessoal", "O valor continua sendo receita da empresa, qualquer que seja a conta. Levantamos o que entrou, comparamos com as notas emitidas e montamos com o seu contador a forma de acertar.", "Olá! Li o artigo sobre Pix e reforma tributária. Recebo vendas na conta pessoal e quero organizar."),
        ],
        venda=dict(
            h="O Pix continua sem imposto. O seu caixa é que pode mudar",
            abre="Com o split payment, a empresa paga o mesmo tributo, só que no momento em que recebe. Quem usa esse dinheiro para comprar mercadoria ou pagar a folha vai precisar de outra fonte. Saber o valor com antecedência evita empréstimo de última hora. Nós fazemos essa projeção:",
            faz=["calculamos quanto do seu caixa é imposto à espera do vencimento;", "conferimos os recebimentos por Pix e cartão com as notas emitidas;", "revisamos preço e prazo de recebimento antes de a regra chegar à sua empresa."],
            manda="Você manda o faturamento médio, as formas de recebimento e se vende para empresas ou para o consumidor.",
            prazo=None,
            msg="Olá! Li o artigo sobre Pix e reforma tributária. Quero saber o efeito do split payment no caixa da minha empresa.",
        ),
    ),
    "sair-do-simples-nacional-2027-prazo": dict(
        casos=[
            ("Continuo no Simples e vendo para empresas", "De 1º a 31 de março dá para pedir o recolhimento da CBS e do IBS fora do DAS, com efeito em julho. Calculamos se o crédito maior para o cliente compensa o imposto a mais.", "Olá! Li o artigo sobre sair do Simples. Vendo para empresas e quero avaliar a opção de março."),
            ("Já comuniquei a saída", "A partir de 1º de janeiro mudam a nota, a folha, os impostos do trimestre e o preço. Conferimos a escolha entre presumido e real e montamos a lista do que acertar no primeiro mês.", "Olá! Li o artigo sobre sair do Simples. Já comuniquei a saída e quero preparar o novo regime."),
            ("Perdi o prazo de dezembro", "A comunicação feita agora só vale em 2028. Até lá, ainda se pode corrigir anexo, folha e receitas mal separadas no DAS, o que às vezes rende mais do que trocar de regime.", "Olá! Li o artigo sobre sair do Simples. Perdi o prazo de dezembro e quero saber o que ainda dá para fazer."),
        ],
        venda=dict(
            h="A mesma troca economiza R$ 169 mil ou custa R$ 150 mil",
            abre="A revenda de usados do exemplo pagaria menos da metade fora do Simples. A prestadora com folha alta quase dobraria o imposto. O que decide é a combinação de margem, folha e tipo de cliente, e essa combinação é só sua. Nós fazemos a conta com o seu contador:",
            faz=["comparamos Simples, presumido e real com a sua receita e a sua folha;", "avaliamos a opção de março, com o crédito que o seu cliente recebe em cada caso;", "conferimos o anexo e a separação de receitas do DAS atual."],
            manda="Você manda a receita dos últimos 12 meses, o valor da folha e a atividade.",
            prazo="A opção de recolher CBS e IBS fora do DAS vai de 1º a 31 de março de 2027.",
            msg="Olá! Li o artigo sobre sair do Simples. Quero comparar os regimes com os números da minha empresa.",
        ),
    ),
    "tributacao-de-dividendos-acima-de-50-mil": dict(
        casos=[
            ("Um sócio recebe mais de R$ 50 mil por mês", "A retenção é de 10% sobre o valor inteiro do mês. Montamos o calendário de retiradas de 2027 e mostramos quanto volta na declaração e quanto fica com a Receita.", "Olá! Li o artigo sobre dividendos. Um sócio recebe mais de R$ 50 mil por mês e quero planejar as retiradas."),
            ("Temos lucros antigos para distribuir", "O tratamento depende da data em que a distribuição foi aprovada e de como a ata foi escrita. Conferimos ata, balanço e registro do valor a pagar antes do próximo pagamento.", "Olá! Li o artigo sobre dividendos. Temos lucros antigos a distribuir e quero conferir os documentos."),
            ("A empresa paga contas pessoais dos sócios", "Escola, cartão e carro podem ser somados ao lucro do mês. Separamos o que é despesa da empresa, pró-labore e distribuição e refazemos a rotina de pagamento com o seu contador.", "Olá! Li o artigo sobre dividendos. A empresa paga despesas dos sócios e quero organizar isso."),
        ],
        venda=dict(
            h="R$ 72 mil retidos no ano, R$ 57.600 a receber de volta",
            abre="É o caso do sócio que retira R$ 60 mil por mês e não tem outra renda. Com R$ 50 mil por mês, não haveria retenção. A diferença está em planejar data e valor antes de pagar, com a contabilidade fechada para sustentar o lucro. Nós planejamos com vocês:",
            faz=["simulamos as retiradas de cada sócio, mês a mês, com o imposto do ano;", "definimos a parte de pró-labore e a de lucro, com o custo de cada uma;", "revisamos atas e registros de lucros que ainda não foram pagos."],
            manda="Você manda o número de sócios, a retirada média de cada um e o regime da empresa.",
            prazo=None,
            msg="Olá! Li o artigo sobre dividendos. Quero planejar as retiradas dos sócios em 2027.",
        ),
    ),
    "origem-da-sociedade-limitada-ltda-no-brasil": dict(
        casos=[
            ("O contrato é o mesmo da abertura", "O modelo da junta raramente diz como sai um sócio ou quem decide em caso de empate. Lemos o seu contrato social e devolvemos a lista do que falta, na ordem de importância.", "Olá! Li o artigo sobre a sociedade limitada. Meu contrato social é o da abertura e quero revisar."),
            ("Um sócio não colocou o capital que prometeu", "Os credores podem cobrar o que falta de qualquer sócio, inclusive de quem já pagou a sua parte. Conferimos os comprovantes e escrevemos a forma de regularizar.", "Olá! Li o artigo sobre a sociedade limitada. O capital não foi todo pago e quero regularizar."),
            ("Assinei aval ou uso a mesma conta", "São as duas situações que mais levam a dívida até os bens do sócio. Listamos os avais ativos, separamos as contas e mostramos o que pode ser negociado com o banco.", "Olá! Li o artigo sobre a sociedade limitada. Tenho aval ou contas misturadas e quero saber o meu risco."),
        ],
        venda=dict(
            h="Ana pagou a sua parte e ainda pode responder por R$ 40 mil",
            abre="No exemplo, o sócio dela não colocou o capital prometido, e a lei permite cobrar dos dois. A limitada protege quem mantém contrato, capital e contas em ordem. Um contrato que ninguém lê desde a abertura costuma falhar em algum desses pontos. Nós revisamos com vocês:",
            faz=["conferimos capital, poderes de assinatura e avais ativos;", "escrevemos as regras de empate, saída e morte de sócio;", "preparamos a alteração e o registro na junta comercial."],
            manda="Você manda o contrato social e diz quantos sócios a empresa tem.",
            prazo=None,
            msg="Olá! Li o artigo sobre a sociedade limitada. Quero revisar o contrato social da minha empresa.",
        ),
    ),
    "termo-de-exclusao-do-simples-nacional": dict(
        casos=[
            ("Paguei tudo e a exclusão continua", "Se a lista inteira foi paga ou parcelada nos 90 dias, o termo perde o efeito. Conferimos as datas e os comprovantes e preparamos o pedido de correção à Receita.", "Olá! Li o artigo sobre o termo de exclusão. Paguei os débitos e a exclusão continua aparecendo."),
            ("O débito não existe ou já prescreveu", "Mesmo com o prazo vencido, pode haver pedido de revisão ou ação judicial. Verificamos a origem de cada débito e dizemos se há fundamento antes de você gastar com o processo.", "Olá! Li o artigo sobre o termo de exclusão. Acho que o débito não é devido e quero verificar."),
            ("A saída está confirmada", "O novo regime começa em 1º de janeiro, com outra nota, outra folha e outro preço. Comparamos presumido e real e organizamos o primeiro trimestre com o seu contador.", "Olá! Li o artigo sobre o termo de exclusão. Minha empresa saiu do Simples e quero preparar o novo regime."),
        ],
        venda=dict(
            h="Fora do Simples, R$ 12.540 a mais por mês. E na sua empresa?",
            abre="Esse é o aumento da prestadora do exemplo, com receita de R$ 100 mil e folha de R$ 30 mil. Em um comércio de margem pequena, o resultado pode ser o contrário. Antes de aceitar a saída ou brigar contra ela, vale saber o que o termo diz e quanto cada caminho custa. Nós verificamos:",
            faz=["conferimos a data da ciência, os débitos da lista e os pagamentos;", "indicamos se cabe correção, revisão ou ação, e com que chance;", "calculamos o novo regime e ajustamos o preço dos contratos em andamento."],
            manda="Você manda o termo, a data em que abriu a mensagem e a receita aproximada do ano.",
            prazo="Para quem não regularizou, a saída vale a partir de 1º de janeiro de 2027.",
            msg="Olá! Li o artigo sobre o termo de exclusão. Quero saber o que ainda dá para fazer no caso da minha empresa.",
        ),
    ),
    "lucro-presumido-ou-lucro-real-2027": dict(
        casos=[
            ("Minha margem é apertada", "Com margem abaixo da que a lei presume, o presumido cobra sobre um lucro que não existiu. Calculamos o ponto de equilíbrio da sua empresa e o imposto nos dois regimes.", "Olá! Li o artigo sobre presumido ou real. Minha margem é apertada e quero comparar os regimes."),
            ("Presto serviços no lucro presumido", "Acima de R$ 5 milhões por ano, a presunção de 32% sobe para 38,4%. Refazemos a conta com a sua receita por trimestre e com a CBS, que passa a dar crédito nos dois regimes.", "Olá! Li o artigo sobre presumido ou real. Presto serviços e quero ver o efeito do aumento em 2027."),
            ("Estou saindo do Simples", "A primeira escolha de regime vale para o ano inteiro. Organizamos os números que a contabilidade do Simples nem sempre tem e comparamos antes do primeiro pagamento.", "Olá! Li o artigo sobre presumido ou real. Estou saindo do Simples e preciso escolher o regime."),
        ],
        venda=dict(
            h="R$ 388,7 mil ou R$ 220,8 mil de imposto sobre o mesmo lucro?",
            abre="A distribuidora do exemplo pagaria R$ 167,9 mil a mais no presumido, porque lucra 6% e a lei supõe mais do que isso. Quem renova o regime por hábito só vê a diferença no fim do ano, quando já não pode trocar. Nós comparamos antes da escolha:",
            faz=["levantamos receita, compras e lucro com o seu contador;", "calculamos os dois regimes, trimestre a trimestre, já com a CBS;", "mostramos a margem em que o resultado se inverte, para você acompanhar durante o ano."],
            manda="Você manda a receita do ano, o lucro aproximado e a atividade da empresa.",
            prazo="A escolha é feita, na prática, em fevereiro e vale para 2027 inteiro.",
            msg="Olá! Li o artigo sobre presumido ou real. Quero a comparação dos dois regimes com os números da minha empresa.",
        ),
    ),
    "recuperacao-de-creditos-tributarios-empresas": dict(
        casos=[
            ("Revendo produtos no Simples", "Peças, bebidas, cosméticos e remédios podem ter o imposto pago na fábrica e cobrado outra vez no DAS. Verificamos os seus produtos por amostra e estimamos o valor antes de qualquer pedido.", "Olá! Li o artigo sobre recuperação de créditos. Revendo produtos no Simples e quero verificar se paguei a mais."),
            ("Recebi proposta de uma empresa de recuperação", "Erro de cadastro e tese em discussão são coisas diferentes, com riscos diferentes. Lemos a proposta e o contrato e dizemos de onde sai o crédito e quem responde se a Receita recusar.", "Olá! Li o artigo sobre recuperação de créditos. Recebi uma proposta e quero conferir antes de assinar."),
            ("Já compensei e estou inseguro", "Compensação sem documento pode virar cobrança com multa. Conferimos o que foi declarado, a prova que existe e, se for preciso, o que corrigir antes de a Receita perguntar.", "Olá! Li o artigo sobre recuperação de créditos. Já fiz compensações e quero conferir se estão certas."),
        ],
        venda=dict(
            h="R$ 104.205 em cinco anos: a sua empresa tem esse direito?",
            abre="A autopeça do exemplo pagou de novo R$ 1.318 por mês sem perceber, porque a guia vencia no dia certo. O prazo corre guia por guia, e a cada mês a mais antiga deixa de poder ser pedida. Também há empresas em que não existe nada a recuperar, e dizemos isso logo. Nós verificamos:",
            faz=["comparamos cadastro, notas e declarações de um período de amostra;", "separamos o erro documentado da tese que ainda depende da Justiça;", "preparamos o pedido e corrigimos o cadastro, para o erro não voltar no mês seguinte."],
            manda="Você manda o regime da empresa, a faixa de faturamento e os principais produtos que vende.",
            prazo="A guia paga em janeiro de 2022 só pode ser pedida até janeiro de 2027.",
            msg="Olá! Li o artigo sobre recuperação de créditos. Quero verificar se a minha empresa pagou imposto a mais.",
        ),
    ),
    "aliquota-cbs-ibs-2026-2027": dict(
        casos=[
            ("Minha atividade pode ter redução", "A alíquota de 10,5% pode cair para 7,35% ou 4,2%, conforme o serviço e o produto. Verificamos em que artigo da lei a sua atividade se encaixa e quais condições a empresa precisa cumprir.", "Olá! Li o artigo sobre a alíquota de CBS e IBS. Quero saber se a minha atividade tem redução."),
            ("Preciso refazer a tabela de preços", "Somar 10,5% ao preço de hoje cobra duas vezes, porque o PIS e a Cofins ainda estão dentro dele. Retiramos o tributo antigo e montamos o preço novo por produto ou serviço.", "Olá! Li o artigo sobre a alíquota de CBS e IBS. Preciso refazer a tabela de preços para março."),
            ("Vendo para empresas e para o consumidor", "O primeiro toma crédito, e o segundo paga o valor cheio. Fazemos a conta para os dois públicos e mostramos onde dá para repassar e onde a margem precisa ceder.", "Olá! Li o artigo sobre a alíquota de CBS e IBS. Vendo para empresas e consumidores e quero simular os dois."),
        ],
        venda=dict(
            h="R$ 1.050 ou R$ 735 no mesmo serviço de R$ 10 mil?",
            abre="A diferença é a redução de 30%, que depende da atividade e da forma da sociedade. Quem usa a alíquota errada cobra a mais e perde cliente, ou cobra a menos e paga a diferença depois. Nós definimos a sua antes de março:",
            faz=["enquadramos cada produto e serviço na regra da lei, com o artigo que a sustenta;", "calculamos o preço sem PIS e Cofins e com a CBS e o IBS;", "conferimos com o seu contador o código que vai na nota."],
            manda="Você manda a atividade, o regime tributário e os três produtos ou serviços que mais vende.",
            prazo="A cobrança da CBS começa em 1º de março de 2027.",
            msg="Olá! Li o artigo sobre a alíquota de CBS e IBS. Quero saber qual alíquota vale para a minha empresa.",
        ),
    ),
    "cbs-e-ibs-o-que-sao-e-diferencas": dict(
        casos=[
            ("Estou no Simples Nacional", "A guia única continua, mas o crédito que o seu cliente recebe é menor. Vemos para quem você vende e calculamos se vale recolher a CBS e o IBS fora do DAS.", "Olá! Li o artigo sobre CBS e IBS. Estou no Simples e quero saber o que muda para mim."),
            ("Estou no lucro presumido ou real", "Em março saem PIS e Cofins e entra a CBS de 10,4%, com crédito das compras. Fazemos a conta com as suas vendas e despesas e mostramos se o imposto sobe ou desce.", "Olá! Li o artigo sobre CBS e IBS. Estou no presumido ou real e quero fazer a conta da minha empresa."),
            ("Ainda não comecei a me preparar", "Preço, contrato, nota e caixa são os quatro pontos por onde começar. Olhamos os quatro com você e dizemos o que precisa estar pronto até março e o que pode esperar.", "Olá! Li o artigo sobre CBS e IBS. Ainda não comecei a preparar a empresa e quero saber por onde ir."),
        ],
        venda=dict(
            h="A CBS chega em março. O que ela muda no seu preço?",
            abre="Saber o que são os dois tributos é a primeira parte. A segunda é descobrir quanto da sua venda vira imposto e quanto volta como crédito das compras, e isso nenhuma tabela pronta responde. Empresas do mesmo ramo podem ter resultados opostos. Nós fazemos a conta da sua:",
            faz=["calculamos a CBS e o IBS das suas vendas e o crédito das suas compras;", "revisamos preço e contratos que atravessam março de 2027;", "conferimos o cadastro de produtos e serviços com o seu contador."],
            manda="Você manda a atividade, o regime e o faturamento médio por mês.",
            prazo="A cobrança da CBS começa em 1º de março de 2027.",
            msg="Olá! Li o artigo sobre CBS e IBS. Quero saber o que esses tributos mudam na minha empresa.",
        ),
    ),
    "credito-de-cbs-e-ibs-como-funciona": dict(
        casos=[
            ("Compro muito de empresa do Simples", "O crédito dessas compras é só o que o fornecedor pagou no DAS. Listamos os seus fornecedores por regime e calculamos o preço real de cada um depois do crédito.", "Olá! Li o artigo sobre crédito de CBS e IBS. Compro de empresas do Simples e quero comparar fornecedores."),
            ("Minha maior despesa é a folha", "Salário não dá crédito, e por isso o serviço costuma recolher mais. Levantamos as despesas que dão crédito e muitas vezes ficam de fora, como benefícios, aluguel e software.", "Olá! Li o artigo sobre crédito de CBS e IBS. Minha maior despesa é a folha e quero ver o que gera crédito."),
            ("Tenho saldo acumulado de ICMS", "O saldo de 2032 poderá ser usado em 240 parcelas, se o Estado homologar. Verificamos a origem do crédito e os documentos que faltam enquanto ainda é possível consegui-los.", "Olá! Li o artigo sobre crédito de CBS e IBS. Tenho saldo de ICMS e quero organizar os documentos."),
        ],
        venda=dict(
            h="De R$ 10.500 para R$ 6.300: o que o crédito faz no imposto",
            abre="No exemplo, R$ 40 mil em compras com nota certa reduziram o recolhimento em R$ 4.200 no mês. Uma nota sem o destaque ou um fornecedor que não transfere crédito tira parte desse valor sem ninguém notar. Nós montamos a lista de créditos da sua empresa:",
            faz=["classificamos as despesas em com crédito, sem crédito e crédito limitado;", "comparamos fornecedores pelo preço depois do crédito;", "definimos com o seu contador a rotina de conferência das notas de entrada."],
            manda="Você manda a atividade, o regime e as cinco maiores despesas do mês.",
            prazo="O crédito da CBS passa a valer com a cobrança, em 1º de março de 2027.",
            msg="Olá! Li o artigo sobre crédito de CBS e IBS. Quero saber quais despesas da minha empresa geram crédito.",
        ),
    ),
    "reforma-tributaria-aluguel-venda-imoveis": dict(
        casos=[
            ("Tenho imóveis alugados no meu nome", "A pessoa física só paga CBS e IBS com mais de três imóveis alugados e receita acima de R$ 240 mil no ano anterior. Somamos os seus contratos e mostramos a distância até o limite.", "Olá! Li o artigo sobre aluguel e venda de imóveis. Tenho imóveis alugados no meu nome e quero fazer a conta."),
            ("Penso em abrir uma holding de imóveis", "A economia do imposto mensal pode sumir com ITBI, cartório e contador. Comparamos os dois cenários com os seus imóveis e dizemos em quantos anos a mudança se paga.", "Olá! Li o artigo sobre aluguel e venda de imóveis. Quero comparar pessoa física e holding."),
            ("Construo, vendo ou intermedeio imóveis", "O custo documentado de cada unidade reduz a base do imposto na venda. Organizamos o estoque, o preço das unidades e, nas imobiliárias do Simples, a decisão de março.", "Olá! Li o artigo sobre aluguel e venda de imóveis. Minha empresa vende ou intermedeia e quero me preparar."),
        ],
        venda=dict(
            h="R$ 1.566 no seu nome ou R$ 918 na holding: qual compensa?",
            abre="São os impostos de um mês, para três apartamentos alugados a R$ 3 mil cada. A holding economiza R$ 648, mas basta o custo de mantê-la passar disso para a vantagem acabar. Com mais imóveis ou aluguel maior, a conta muda outra vez. Nós fazemos a sua:",
            faz=["comparamos pessoa física e empresa, com impostos, ITBI, cartório e contador;", "conferimos se os contratos antigos podem usar a regra de transição;", "revisamos os contratos de aluguel e de venda que atravessam março."],
            manda="Você manda quantos imóveis tem, o aluguel de cada um e se pretende comprar ou vender em 2027.",
            prazo="A CBS começa em 1º de março. A opção das imobiliárias do Simples vai de 1º a 31 de março de 2027.",
            msg="Olá! Li o artigo sobre aluguel e venda de imóveis. Quero comparar os impostos dos meus imóveis.",
        ),
    ),
    "reforma-tributaria-postos-de-combustiveis": dict(
        casos=[
            ("Compro a prazo e vendo no cartão", "O imposto por litro sobe junto com o preço da distribuidora, e o posto financia a diferença até receber. Calculamos o capital de giro com os seus litros, prazos e taxas.", "Olá! Li o artigo sobre postos de combustíveis. Quero calcular o capital de giro do meu posto."),
            ("Atendo frotas e transportadoras", "O cliente do regime regular pode tomar crédito do combustível, desde que a nota esteja certa. Revisamos cadastro, nota e contrato de frota para o posto usar isso na negociação.", "Olá! Li o artigo sobre postos de combustíveis. Atendo frotas e quero acertar nota e contrato."),
            ("A loja e os serviços pesam no resultado", "Fora da bomba, a alíquota é a normal, com crédito das compras. Separamos as receitas do posto e refazemos o preço de loja, lubrificante, troca de óleo e lavagem.", "Olá! Li o artigo sobre postos de combustíveis. Quero ver o efeito na loja e nos serviços do posto."),
        ],
        venda=dict(
            h="Até R$ 0,66 a mais por litro de gasolina no seu caixa",
            abre="É a diferença do exemplo entre dezembro e março, somando CBS e ICMS. O posto não recolhe esse valor, mas paga à distribuidora antes de receber do cliente. Quem chega a março sem limite de crédito negociado compra menos ou paga juros. Nós preparamos o caixa do posto:",
            faz=["calculamos o dinheiro parado em tanque e em cartão, mês a mês, até março;", "revisamos prazo e limite no contrato com a distribuidora;", "separamos combustível, loja e serviços, com o preço de cada um."],
            manda="Você manda os litros vendidos por mês, por produto, o prazo da distribuidora e a parte das vendas no cartão.",
            prazo="O ICMS por litro sobe em 1º de fevereiro, e a CBS entra em 1º de março de 2027.",
            msg="Olá! Li o artigo sobre postos de combustíveis. Quero saber quanto de capital de giro o meu posto vai precisar.",
        ),
    ),
    "reforma-tributaria-prestadores-de-servicos": dict(
        casos=[
            ("Minha profissão tem conselho", "Dezoito profissões pagam 7,35% em 2027, se a sociedade cumprir as condições da lei. Conferimos o quadro de sócios, o registro e o contrato social antes de você usar a redução no preço.", "Olá! Li o artigo sobre prestadores de serviços. Minha profissão tem conselho e quero conferir a redução."),
            ("Estou na regra geral de 10,5%", "Agência, software e consultoria sem conselho entram aqui. Calculamos o crédito das suas compras, o que o cliente empresa recupera e o preço que mantém a sua margem.", "Olá! Li o artigo sobre prestadores de serviços. Estou na regra geral e quero refazer o preço."),
            ("Tenho contratos mensais em andamento", "Sem cláusula de tributo, o cliente pode recusar o repasse em março. Lemos os contratos recorrentes e preparamos o aditivo e a mensagem que o apresenta ao cliente.", "Olá! Li o artigo sobre prestadores de serviços. Tenho contratos mensais e quero ajustar antes de março."),
        ],
        venda=dict(
            h="Hoje, R$ 3.650. Em março, R$ 5.775, R$ 6.300 ou R$ 1.575?",
            abre="Os três valores são de prestadores com a mesma receita de R$ 100 mil: um escritório de engenharia, uma agência e uma clínica. O que muda é a redução da atividade e a compra que dá crédito. O nome da empresa não resolve o enquadramento. Nós verificamos o seu:",
            faz=["confirmamos se a atividade tem redução e quais condições faltam;", "calculamos o imposto de março com as suas compras e o seu regime;", "ajustamos preço e contratos, com o texto do repasse para o cliente."],
            manda="Você manda a atividade, o regime, o faturamento por mês e as principais despesas.",
            prazo="A troca de PIS e Cofins pela CBS acontece em 1º de março de 2027.",
            msg="Olá! Li o artigo sobre prestadores de serviços. Quero saber se o imposto da minha empresa sobe ou desce.",
        ),
    ),
    "split-payment-reforma-tributaria-quando-comeca": dict(
        casos=[
            ("Uso o dinheiro do imposto para girar", "Quando o tributo sai no pagamento, esse fôlego acaba. Calculamos quanto do seu caixa é imposto à espera do vencimento e quais prazos dá para renegociar antes disso.", "Olá! Li o artigo sobre split payment. Uso o dinheiro do imposto como capital de giro e quero projetar o caixa."),
            ("Vendo para empresas e posso aderir em 2027", "A primeira fase é opcional. Comparamos aderir ou esperar, com os seus créditos, o prazo dos clientes e o que o banco vai cobrar para operar assim.", "Olá! Li o artigo sobre split payment. Vendo para empresas e quero saber se vale aderir em 2027."),
            ("Meu financeiro vai ter de mudar a rotina", "O valor recebido deixa de ser igual ao da nota. Redesenhamos a conciliação, a conferência do crédito e as perguntas a fazer ao banco e ao fornecedor do sistema.", "Olá! Li o artigo sobre split payment. Quero preparar a rotina do financeiro para essa mudança."),
        ],
        venda=dict(
            h="De R$ 75 mil a R$ 112,5 mil: quanto o caixa pode perder",
            abre="É o efeito em uma empresa que vende R$ 500 mil por mês a outras empresas. O imposto continua o mesmo, mas deixa de financiar a compra e a folha. Quem calcula com antecedência negocia prazo com calma, e quem descobre no extrato recorre ao banco. Nós fazemos a projeção:",
            faz=["projetamos o caixa mês a mês, com o tributo saindo no recebimento;", "revisamos os prazos de clientes e fornecedores e os contratos que os fixam;", "comparamos o custo de aderir cedo com o de esperar a obrigatoriedade."],
            manda="Você manda o faturamento, o prazo médio de recebimento e quanto vende para empresas.",
            prazo=None,
            msg="Olá! Li o artigo sobre split payment. Quero saber quanto vai faltar no caixa da minha empresa.",
        ),
    ),
})
