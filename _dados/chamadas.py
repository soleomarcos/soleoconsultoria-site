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


# Artigos já publicados, bloco 2 (31/12/2026): decisões de sócio, contrato, dívida, imóvel, veículo e reforma
CHAMADAS.update({
    "acordo-de-socios-o-que-incluir": dict(
        casos=[
            ("Somos dois sócios, metade de cada um", "Com 50% para cada lado, o empate vai para o juiz e a empresa espera. Escrevemos com vocês as etapas para resolver o impasse, da reunião com prazo até a compra da parte do outro.", "Olá! Li o artigo sobre acordo de sócios. Somos dois sócios com metade cada um e queremos definir as regras."),
            ("Um sócio trabalha mais do que o outro", "Pró-labore paga o trabalho, e lucro paga a participação. Separamos os dois por escrito, com função, horário, valor e o que muda se alguém deixar o dia a dia.", "Olá! Li o artigo sobre acordo de sócios. Um sócio trabalha mais do que o outro e queremos acertar isso."),
            ("Vai entrar um sócio ou investidor", "É a hora de definir voto, preço de saída e venda conjunta, antes de o dinheiro entrar. Revisamos o contrato social e preparamos o acordo para os dois dizerem a mesma coisa.", "Olá! Li o artigo sobre acordo de sócios. Vai entrar um sócio novo e quero preparar os documentos."),
        ],
        venda=dict(
            h="O melhor dia para combinar a saída é antes de alguém querer sair",
            abre="Enquanto todos se entendem, preço, prazo e voto se resolvem em uma conversa. Depois do primeiro conflito, cada ponto vira disputa, e o modelo da abertura não responde a nenhum deles. Nós conduzimos essa conversa e colocamos o resultado no papel:",
            faz=["ouvimos os sócios e listamos as decisões que ainda não têm regra;", "redigimos o acordo com voto, trabalho, lucro, saída, morte e concorrência;", "ajustamos o contrato social no que precisa valer contra terceiros e registramos na junta."],
            manda="Você manda o contrato social, o número de sócios e o ponto em que vocês mais discordam.",
            prazo=None,
            msg="Olá! Li o artigo sobre acordo de sócios. Quero colocar por escrito as regras entre os sócios da minha empresa.",
        ),
    ),
    "adiamento-reforma-tributaria-cbs-ibs-marco-2027": dict(
        casos=[
            ("Já tinha mudado preço ou sistema para janeiro", "Em janeiro e fevereiro continuam PIS, Cofins e IPI. Conferimos o que precisa voltar atrás, o que pode ficar pronto e a data certa de cada mudança na nota e na tabela.", "Olá! Li o artigo sobre o adiamento da CBS. Já tinha preparado a empresa para janeiro e quero rever as datas."),
            ("Estou no Simples e preciso decidir em março", "A opção de recolher CBS e IBS fora do DAS não foi adiada. Simulamos os dois caminhos em janeiro e fevereiro, com o tipo de cliente e as compras da sua empresa.", "Olá! Li o artigo sobre o adiamento da CBS. Estou no Simples e quero simular a opção de março."),
            ("Tenho contrato ou estoque na virada", "O que é entregue antes e depois de 1º de março segue regras diferentes. Separamos contratos, pedidos e estoque por data e dizemos o que assinar ou antecipar.", "Olá! Li o artigo sobre o adiamento da CBS. Tenho contratos e estoque que passam por 1º de março."),
        ],
        venda=dict(
            h="Dois meses a mais. O que a sua empresa faz com eles?",
            abre="A cobrança passou para 1º de março, e o acordo diz que a prorrogação é única. O tempo extra serve para refazer preço, contrato e cadastro com calma. Quem espera um novo adiamento pode chegar a março com a tabela antiga. Nós organizamos esses dois meses com você:",
            faz=["definimos o que fica como está até fevereiro e o que muda em março;", "refazemos preço e contratos com a CBS de 10,4%;", "acompanhamos o julgamento no STF e avisamos se algo mudar para o seu caso."],
            manda="Você manda o regime, a atividade e o que já tinha sido alterado para janeiro.",
            prazo="A cobrança começa em 1º de março de 2027. A opção do Simples vai de 1º a 31 de março.",
            msg="Olá! Li o artigo sobre o adiamento da CBS. Quero preparar a minha empresa até 1º de março.",
        ),
    ),
    "alteracao-do-contrato-social-prazo-e-registro": dict(
        casos=[
            ("Um sócio vai entrar ou sair", "A data do registro define até quando cada um responde pelas dívidas. Preparamos a alteração, a quitação entre os sócios e o pedido à junta dentro dos 30 dias.", "Olá! Li o artigo sobre alteração do contrato social. Um sócio vai entrar ou sair da empresa."),
            ("Assinamos e não registramos", "Passados 30 dias da assinatura, a mudança só vale a partir do registro. Conferimos o documento, o que aconteceu nesse intervalo e a melhor forma de regularizar.", "Olá! Li o artigo sobre alteração do contrato social. Assinamos uma alteração e ainda não registramos."),
            ("Vou mudar endereço, atividade ou capital", "Atividade nova pode mexer em imposto e licença, e a redução de capital tem prazo de 90 dias. Verificamos os efeitos antes e incluímos tudo em uma só alteração.", "Olá! Li o artigo sobre alteração do contrato social. Vou mudar endereço, atividade ou capital."),
        ],
        venda=dict(
            h="Assinado há mais de 30 dias? Só vale a partir do registro",
            abre="Nesse intervalo, o sócio que saiu continua aparecendo para o banco e para o Fisco, e o que entrou ainda não tem poder reconhecido. O documento é simples, mas o erro nele aparece anos depois. Nós cuidamos da mudança inteira:",
            faz=["conferimos quem precisa aprovar e com quantos votos;", "redigimos a alteração e corrigimos as cláusulas antigas que atrapalham;", "acompanhamos o registro e a atualização nos demais cadastros com o seu contador."],
            manda="Você manda o contrato social em vigor e diz o que vai mudar.",
            prazo="São 30 dias, contados da assinatura, para levar o documento à junta.",
            msg="Olá! Li o artigo sobre alteração do contrato social. Preciso alterar o contrato da minha empresa.",
        ),
    ),
    "autopecas-estoque-monofasico-credito-2027": dict(
        casos=[
            ("Compro a maior parte de distribuidor", "Nessas peças o crédito é discutível, porque a venda do distribuidor teve alíquota zero. Calculamos o valor em jogo e apresentamos as duas leituras antes de você decidir se usa.", "Olá! Li o artigo sobre estoque de autopeças. Compro de distribuidor e quero saber se tenho o crédito."),
            ("Meu inventário não separa por fornecedor", "Sem essa separação, o crédito fica difícil de provar. Cruzamos a lista de 31 de dezembro com as notas de compra e montamos a memória de cálculo por item.", "Olá! Li o artigo sobre estoque de autopeças. Meu inventário não está separado e quero organizar."),
            ("Tenho oficina e vendo peças no serviço", "Peça e mão de obra seguem contas diferentes, e o estoque da oficina também entra. Separamos as duas receitas e verificamos quais peças dão direito ao crédito.", "Olá! Li o artigo sobre estoque de autopeças. Tenho oficina e quero ver o crédito das peças."),
        ],
        venda=dict(
            h="R$ 18,5 mil de diferença no estoque de uma só loja",
            abre="É a distância entre as duas leituras da lei em um estoque de R$ 800 mil. O crédito é de 9,25% do custo, em doze parcelas, e depende de inventário e nota que batam. Usar a mais traz cobrança, e deixar de usar é dinheiro perdido. Nós fazemos a conta com o seu contador:",
            faz=["conferimos o inventário de 31 de dezembro com as notas de compra;", "separamos as peças por fornecedor e calculamos o crédito de cada grupo;", "preparamos a memória de cálculo que o regulamento manda guardar por cinco anos."],
            manda="Você manda o valor do estoque em 31 de dezembro, os principais fornecedores e o regime da empresa.",
            prazo="O crédito precisa ser apropriado até 30 de junho de 2027.",
            msg="Olá! Li o artigo sobre estoque de autopeças. Quero saber quanto do meu estoque gera crédito.",
        ),
    ),
    "aval-e-fianca-o-que-o-socio-poe-em-risco": dict(
        casos=[
            ("O banco pediu a minha assinatura", "Antes de assinar, dá para negociar o limite da garantia, o prazo e até trocá-la por outro bem. Lemos o contrato e mostramos o que muda para você e para a sua família.", "Olá! Li o artigo sobre aval e fiança. O banco pediu a minha assinatura e quero conferir antes."),
            ("Saí da sociedade e o aval continua", "A alteração do contrato social não libera o avalista. Listamos as garantias ativas e pedimos a liberação ou a substituição ao credor, por escrito.", "Olá! Li o artigo sobre aval e fiança. Saí da empresa e ainda tenho garantia no banco."),
            ("Estou sendo cobrado pela dívida da empresa", "O credor pode exigir tudo de quem assinou, mas a dívida pode ter sido alterada sem a sua assinatura. Verificamos o título, o contrato e a defesa que cabe em cada um.", "Olá! Li o artigo sobre aval e fiança. Estou sendo cobrado por uma dívida da empresa."),
        ],
        venda=dict(
            h="Na segunda assinatura, a dívida da empresa passa a ser sua",
            abre="A limitada separa os patrimônios, e o aval junta os dois de novo naquela dívida. Muitos sócios só descobrem quantas garantias assinaram quando vendem a participação ou quando a parcela atrasa. Nós levantamos isso antes:",
            faz=["listamos avais e fianças ativos, com valor, prazo e credor;", "negociamos limite, substituição ou liberação da garantia;", "defendemos o sócio que já está sendo cobrado, com o contrato na mão."],
            manda="Você manda o contrato, ou a proposta do banco, e diz se ainda é sócio da empresa.",
            prazo=None,
            msg="Olá! Li o artigo sobre aval e fiança. Quero saber por quais dívidas da empresa eu respondo.",
        ),
    ),
    "carro-comprado-de-pessoa-fisica-credito-cbs-ibs": dict(
        casos=[
            ("Tenho loja e compro de particular", "O crédito é de 10,5% do valor pago e só abate o imposto daquele carro. Revisamos a nota de entrada, a declaração do vendedor e o preço máximo que vale pagar em cada compra.", "Olá! Li o artigo sobre carro comprado de pessoa física. Tenho loja e quero conferir o crédito."),
            ("Compro carro para uso da empresa", "Comprando de particular, a empresa fica sem crédito. Comparamos o preço real das ofertas, de loja e de particular, já com o imposto que a empresa consegue descontar.", "Olá! Li o artigo sobre carro comprado de pessoa física. Quero comprar carro para uso da empresa."),
            ("Minha loja está no Simples", "O crédito do artigo vale para quem está no regime regular. Comparamos continuar na guia única, recolher por fora ou trocar de regime com os carros que você vende.", "Olá! Li o artigo sobre carro comprado de pessoa física. Minha loja está no Simples e quero comparar."),
        ],
        venda=dict(
            h="R$ 60 mil na loja pode sair mais barato que R$ 56 mil fora dela",
            abre="Para a empresa que usa o carro, o crédito inverte a comparação. Para a loja, ele define até quanto dá para pagar ao dono sem perder a margem. Nos dois casos, o documento da compra decide se o desconto existe. Nós conferimos com você:",
            faz=["calculamos o custo de cada compra depois do crédito;", "montamos o modelo de nota de entrada e a declaração do vendedor;", "definimos a rotina de compra com quem avalia o carro e com o contador."],
            manda="Você manda o preço de compra e de venda de um carro recente e o regime da empresa.",
            prazo="A regra passa a valer com a cobrança, em 1º de março de 2027.",
            msg="Olá! Li o artigo sobre carro comprado de pessoa física. Quero saber se a minha empresa tem direito ao crédito.",
        ),
    ),
    "cbs-e-ibs-fora-do-das-simples-nacional": dict(
        casos=[
            ("Vendo principalmente para empresas", "O cliente passa a comparar o crédito que cada fornecedor entrega. Calculamos quanto a sua nota dá hoje, quanto daria por fora do DAS e o que isso muda na negociação.", "Olá! Li o artigo sobre CBS e IBS fora do DAS. Vendo para empresas e quero fazer a simulação."),
            ("Compro muito de fornecedor fora do Simples", "Quem sai da guia passa a descontar o imposto das compras. Somamos as suas compras com crédito e mostramos a partir de que ponto a mudança compensa.", "Olá! Li o artigo sobre CBS e IBS fora do DAS. Compro muito e quero ver se compensa mudar."),
            ("Já fiz a opção na primeira janela", "Ainda é preciso acertar nota, preço e caixa para o recolhimento separado. Conferimos o que muda em cada um e se vale continuar ou renunciar na próxima janela.", "Olá! Li o artigo sobre CBS e IBS fora do DAS. Já fiz a opção e quero conferir se está tudo certo."),
        ],
        venda=dict(
            h="15% ou 87%: a partir de quanto compensa para você?",
            abre="No exemplo, o atacadista ganha com a mudança quando 15% das vendas vão para empresas. A prestadora de serviços precisa de mais de 87%. A sua empresa está em algum ponto entre os dois, e a escolha vale para o semestre inteiro. Nós achamos esse ponto:",
            faz=["levantamos vendas para empresas e compras com crédito, junto com o seu contador;", "calculamos o imposto e o preço para o cliente nas duas opções;", "preparamos nota, tabela de preços e o pedido no portal, se compensar."],
            manda="Você manda o faturamento, a parte vendida a empresas e o valor das compras por mês.",
            prazo="A opção vai de 1º a 31 de março de 2027 e vale a partir de 1º de julho.",
            msg="Olá! Li o artigo sobre CBS e IBS fora do DAS. Quero saber se compensa para a minha empresa.",
        ),
    ),
    "cbs-e-ibs-na-nota-fiscal-campos-cst": dict(
        casos=[
            ("Minhas notas estão sendo rejeitadas", "A rejeição quase sempre vem do cadastro do item ou da versão do emissor. Vemos a mensagem de erro, o código usado e a regra do produto e dizemos o que corrigir.", "Olá! Li o artigo sobre CBS e IBS na nota. Minhas notas estão sendo rejeitadas."),
            ("Uso o mesmo código em todos os itens", "Quem usa 000001 em tudo pode pagar alíquota cheia no que teria redução. Conferimos os itens que mais faturam, um a um, com o artigo da lei de cada código.", "Olá! Li o artigo sobre CBS e IBS na nota. Uso o mesmo código para tudo e quero revisar."),
            ("Estou no Simples e começo em março", "Os campos passam a ser exigidos em todos os documentos em 1º de março, inclusive na nota de serviço. Preparamos cadastro, emissor e quem emite antes dessa data.", "Olá! Li o artigo sobre CBS e IBS na nota. Estou no Simples e quero me preparar para março."),
        ],
        venda=dict(
            h="Um código errado custa imposto a mais ou crédito do cliente",
            abre="O cadastro da nota deixou de ser assunto só do sistema. Ele define a alíquota que a empresa paga e o crédito que o comprador consegue usar. Um erro nos itens principais se repete em todas as vendas do mês. Nós revisamos com o seu contador:",
            faz=["classificamos os itens que mais faturam, com CST, cClassTrib e base legal;", "testamos a nota de cada tipo de operação que a empresa faz;", "deixamos uma tabela pronta para quem cadastra produto novo."],
            manda="Você manda o regime, o tipo de nota que emite e a lista dos itens mais vendidos.",
            prazo="Para o Simples, os campos passam a ser obrigatórios em 1º de março de 2027.",
            msg="Olá! Li o artigo sobre CBS e IBS na nota. Quero revisar os códigos dos meus produtos ou serviços.",
        ),
    ),
    "cnpj-produtor-rural-2027": dict(
        casos=[
            ("Minha receita passa de R$ 3,6 milhões", "Você é contribuinte e precisa do CNPJ em janeiro. Organizamos a inscrição, a nota, o crédito das compras e o caixa para o imposto que começa em março.", "Olá! Li o artigo sobre CNPJ do produtor rural. Minha receita passa de R$ 3,6 milhões."),
            ("Tenho parte em empresa rural da família", "A receita da empresa pode entrar na sua soma e mudar a sua situação no meio do ano. Juntamos os números de todos e mostramos a que distância você está do limite.", "Olá! Li o artigo sobre CNPJ do produtor rural. Sou sócio de empresa da família e quero somar as receitas."),
            ("O comprador ou o banco pediu CNPJ", "Quem está fora da CBS e do IBS foi dispensado até o fim de 2028. Verificamos o seu caso e preparamos a resposta, ou a inscrição, se ela for mesmo necessária.", "Olá! Li o artigo sobre CNPJ do produtor rural. O comprador ou o banco me pediu CNPJ."),
        ],
        venda=dict(
            h="R$ 3,6 milhões: a sua fazenda passa desse limite em 2027?",
            abre="A linha é a receita rural do ano, somada à das empresas de que você participa. Quem cruza no meio do ano passa a cobrar imposto na venda, com nota e prazo novos, em plena safra. Saber antes permite planejar a entrega e o contrato. Nós fazemos essa conta:",
            faz=["somamos a receita da fazenda e das empresas da família;", "comparamos ficar fora, optar por entrar ou organizar a produção em empresa;", "preparamos CNPJ, nota e contratos com o seu contador."],
            manda="Você manda a venda do último ano, o que produz e se tem parte em outra empresa rural.",
            prazo="Para o contribuinte, a inscrição é exigida desde 1º de janeiro de 2027.",
            msg="Olá! Li o artigo sobre CNPJ do produtor rural. Quero saber se a minha fazenda precisa em 2027.",
        ),
    ),
    "como-calcular-o-valor-de-uma-empresa-para-venda": dict(
        casos=[
            ("Recebi uma proposta pela empresa", "O preço é só uma parte: forma de pagamento, dívidas e garantia mudam o que chega a você. Conferimos a conta do comprador e preparamos a sua resposta por escrito.", "Olá! Li o artigo sobre valor da empresa. Recebi uma proposta e quero conferir antes de responder."),
            ("Quero vender em um ou dois anos", "É tempo suficiente para corrigir o que derruba o preço, como dono que faz tudo, conta misturada e contrato vencido. Apontamos o que rende mais e em que ordem.", "Olá! Li o artigo sobre valor da empresa. Quero vender em um ou dois anos e preparar a empresa."),
            ("Vou comprar uma empresa ou a parte de um sócio", "O lucro apresentado nem sempre é o que fica depois que o dono sai. Refazemos o lucro ajustado, levantamos as dívidas e indicamos o que incluir no contrato.", "Olá! Li o artigo sobre valor da empresa. Vou comprar uma empresa e quero verificar o preço."),
        ],
        venda=dict(
            h="Preço de R$ 784 mil, R$ 587.900 no bolso do dono",
            abre="A loja do exemplo vale R$ 784 mil para quem exige 25% ao ano, mas o empréstimo e o imposto saem antes. Quem negocia só pelo preço cheio descobre a diferença no dia de assinar. Nós fazemos a conta completa antes da primeira reunião:",
            faz=["calculamos o lucro ajustado e a faixa de preço que dá para defender;", "estimamos o imposto e as dívidas para chegar ao valor líquido;", "conduzimos proposta, verificação dos documentos e contrato de venda."],
            manda="Você manda o faturamento, o lucro aproximado, as dívidas e quanto o dono retira por mês.",
            prazo=None,
            msg="Olá! Li o artigo sobre valor da empresa. Quero saber quanto a minha empresa vale e quanto sobra para mim.",
        ),
    ),
    "como-dar-baixa-no-cnpj-encerrar-empresa": dict(
        casos=[
            ("A empresa parou e o CNPJ está aberto", "Declaração que não foi entregue gera multa mesmo sem faturamento. Levantamos o que ficou pendente, quanto custa acertar e a ordem para pedir a baixa.", "Olá! Li o artigo sobre baixa de CNPJ. A empresa está parada e o CNPJ continua aberto."),
            ("Tenho dívidas e quero encerrar", "A baixa é aceita, mas a cobrança passa para sócios e administradores. Listamos as dívidas, vemos o que negociar antes e o que cada um assume no distrato.", "Olá! Li o artigo sobre baixa de CNPJ. Quero encerrar e a empresa tem dívidas."),
            ("Ainda não sei se fecho ou vendo", "Clientela, contrato de aluguel e marca podem ter comprador. Comparamos baixar, vender o ponto ou suspender, com o que sobra e o que continua sob sua responsabilidade.", "Olá! Li o artigo sobre baixa de CNPJ. Estou em dúvida entre fechar e vender a empresa."),
        ],
        venda=dict(
            h="A Junta não cobra pela baixa. O custo está no que ficou para trás",
            abre="Rescisão, tributo em aberto, multa de contrato e declaração esquecida não somem com o CNPJ. Quem abandona o endereço fica em situação pior, porque a Justiça presume encerramento irregular. Nós fechamos a empresa na ordem certa:",
            faz=["levantamos débitos, contratos e declarações pendentes;", "negociamos as dívidas e preparamos rescisões e distrato;", "acompanhamos a baixa e as declarações finais com o seu contador."],
            manda="Você manda o CNPJ, o regime e diz desde quando a empresa está parada e se há empregados.",
            prazo=None,
            msg="Olá! Li o artigo sobre baixa de CNPJ. Quero encerrar a minha empresa sem deixar pendência.",
        ),
    ),
    "como-precificar-com-cbs-e-ibs": dict(
        casos=[
            ("Vendo para empresas", "O cliente desconta o imposto da nota e olha o preço líquido. Refazemos a tabela e escrevemos a explicação que o seu vendedor leva para a renegociação.", "Olá! Li o artigo sobre preço com CBS e IBS. Vendo para empresas e quero refazer a tabela."),
            ("Vendo para o consumidor final", "Aqui o imposto a mais aparece inteiro no preço. Calculamos quanto repassar, quanto absorver e o que o crédito das compras devolve à sua margem.", "Olá! Li o artigo sobre preço com CBS e IBS. Vendo para o consumidor e quero proteger a margem."),
            ("Tenho muitos produtos ou serviços", "Refazer item por item leva tempo, e poucos deles respondem pela maior parte do lucro. Começamos por esses e deixamos a planilha pronta para os demais.", "Olá! Li o artigo sobre preço com CBS e IBS. Tenho muitos itens e quero saber por onde começar."),
        ],
        venda=dict(
            h="R$ 365 a menos para um cliente, R$ 646,68 a mais para outro",
            abre="É o mesmo serviço de R$ 10 mil, vendido a uma empresa e a um consumidor. Quem soma 10,5% ao preço de hoje cobra o imposto antigo e o novo juntos. Quem não mexe em nada perde margem. Nós refazemos o preço com você:",
            faz=["retiramos o PIS e a Cofins e calculamos o preço líquido de cada item;", "incluímos o crédito das compras e a redução da atividade, quando houver;", "preparamos a cláusula de imposto e a mensagem para os clientes atuais."],
            manda="Você manda três itens com custo e preço atual, o regime e quem compra de você.",
            prazo="A tabela nova precisa estar pronta para 1º de março de 2027.",
            msg="Olá! Li o artigo sobre preço com CBS e IBS. Quero refazer os preços da minha empresa para março.",
        ),
    ),
    "contrato-com-distribuidora-multa-galonagem-e-saida-do-posto": dict(
        casos=[
            ("Quero trocar de bandeira", "O custo vem de três números: litros que faltam, bônus não amortizado e equipamentos. Calculamos os três e comparamos com o que a nova distribuidora oferece.", "Olá! Li o artigo sobre contrato com distribuidora. Quero trocar a bandeira do meu posto."),
            ("Não consigo cumprir a galonagem", "A diferença se acumula todo mês e aparece de uma vez na saída. Organizamos o histórico de compras e levamos à distribuidora uma proposta de revisão do volume.", "Olá! Li o artigo sobre contrato com distribuidora. Meu posto não atinge a galonagem do contrato."),
            ("Vou renovar ou comprar um posto", "O volume assinado agora define a multa dos próximos anos. Lemos o contrato, testamos o volume com as vendas reais e indicamos o que negociar antes de assinar.", "Olá! Li o artigo sobre contrato com distribuidora. Vou renovar ou comprar um posto e quero revisar o contrato."),
        ],
        venda=dict(
            h="Sair no terceiro ano: R$ 360 mil ou R$ 504 mil?",
            abre="A diferença de R$ 144 mil, no exemplo, vem do volume que um dos postos deixou de comprar. O juiz pode reduzir a multa, mas quem prova é o histórico de compras, e não a reclamação. Nós preparamos a negociação com números:",
            faz=["calculamos multa, bônus e equipamentos na data em que você quer sair;", "reunimos as provas de volume, preço e investimento já devolvido;", "negociamos a saída ou o contrato novo com a distribuidora."],
            manda="Você manda o contrato, os litros comprados por mês e a data em que ele termina.",
            prazo=None,
            msg="Olá! Li o artigo sobre contrato com distribuidora. Quero saber quanto custa sair do contrato do meu posto.",
        ),
    ),
    "contratos-longo-prazo-reforma-tributaria-clausulas": dict(
        casos=[
            ("Sou fornecedor com preço fechado", "Entre empresas, a lei não garante reajuste por causa do imposto novo. Lemos o contrato, calculamos a diferença e preparamos o aditivo antes de março.", "Olá! Li o artigo sobre contratos de longo prazo. Sou fornecedor e o meu preço está fechado."),
            ("Sou cliente e recebi pedido de aumento", "Se a sua empresa toma crédito, o preço líquido pode até cair. Refazemos a conta do fornecedor e indicamos o que aceitar, recusar ou condicionar.", "Olá! Li o artigo sobre contratos de longo prazo. Recebi pedido de aumento por causa da reforma."),
            ("Tenho contrato com órgão público", "Aqui a lei garante o reequilíbrio, com cálculo e pedido durante a vigência. Montamos a planilha e o requerimento, com prazo de resposta de 90 dias.", "Olá! Li o artigo sobre contratos de longo prazo. Tenho contrato público e quero pedir o reequilíbrio."),
        ],
        venda=dict(
            h="Sem cláusula, quem paga a diferença do imposto?",
            abre="Quem o contrato disser, e muitos contratos não dizem nada. Depois de março, a conversa acontece com a margem já menor e a outra parte sem pressa de resolver. Um aditivo assinado antes custa pouco e evita essa disputa. Nós cuidamos dos seus contratos:",
            faz=["listamos os contratos que passam de fevereiro, por valor e risco;", "calculamos o preço sem PIS e Cofins e com o imposto destacado;", "redigimos o aditivo e ajudamos na negociação com a outra parte."],
            manda="Você manda os contratos de maior valor e diz se é fornecedor ou cliente em cada um.",
            prazo="O aditivo precisa estar assinado antes de 1º de março de 2027.",
            msg="Olá! Li o artigo sobre contratos de longo prazo. Quero revisar os contratos que passam de março.",
        ),
    ),
    "distrato-imovel-na-planta-quanto-devolver": dict(
        casos=[
            ("Sou construtora e o comprador desistiu", "O percentual depende do patrimônio de afetação e do quadro-resumo do contrato. Conferimos os dois, calculamos o saldo e preparamos o distrato que libera a unidade para venda.", "Olá! Li o artigo sobre distrato de imóvel. Sou construtora e um comprador quer desistir."),
            ("Minha obra vai passar dos 180 dias", "Cada mês além da tolerância custa 1% do que o comprador pagou, se ele quiser esperar. Estimamos o custo total e organizamos os acordos antes das ações.", "Olá! Li o artigo sobre distrato de imóvel. Minha obra vai atrasar e quero calcular o custo."),
            ("Comprei e não consigo continuar pagando", "Antes de aceitar a multa, vale ver se cabe comprador substituto ou se o contrato tem falha. Verificamos os documentos e o valor que deve voltar.", "Olá! Li o artigo sobre distrato de imóvel. Comprei na planta e não consigo continuar pagando."),
        ],
        venda=dict(
            h="Devolver R$ 60 mil ou R$ 40 mil: o que diz o seu contrato?",
            abre="Os dois valores saem dos mesmos R$ 80 mil pagos. A diferença está no patrimônio de afetação e no texto que o comprador assinou. Uma conta apresentada sem isso vira processo e deixa a unidade parada. Nós resolvemos caso a caso ou em lote:",
            faz=["conferimos matrícula, quadro-resumo e pagamentos;", "calculamos multa, corretagem, correção e data da devolução;", "redigimos o distrato e revisamos o contrato das próximas vendas."],
            manda="Você manda o contrato, o total pago e o motivo do distrato.",
            prazo="A devolução é feita em até 180 dias do distrato ou 30 dias do habite-se, conforme o caso.",
            msg="Olá! Li o artigo sobre distrato de imóvel. Quero conferir o valor a devolver.",
        ),
    ),
    "emolumentos-de-cartorio-credito-para-a-empresa": dict(
        casos=[
            ("Registramos garantias ou contratos todo mês", "O volume transforma um crédito pequeno em valor relevante no ano. Levantamos os atos, conferimos em nome de quem saem as notas e acertamos a rotina com o financeiro.", "Olá! Li o artigo sobre crédito dos emolumentos. Minha empresa registra muitos atos por mês."),
            ("Vamos comprar um imóvel para a empresa", "Escritura, registro e garantia somam custos que podem gerar crédito. Calculamos o total da operação e deixamos os dados da nota certos antes do dia da assinatura.", "Olá! Li o artigo sobre crédito dos emolumentos. A empresa vai comprar um imóvel em 2027."),
            ("Sou titular de cartório", "As empresas vão pedir nota com CNPJ e destaque do tributo. Organizamos cadastro, emissão e orientação do balcão para atender sem retrabalho.", "Olá! Li o artigo sobre crédito dos emolumentos. Sou titular de cartório e quero preparar a emissão."),
        ],
        venda=dict(
            h="O mesmo ato custa R$ 3.315 para uma empresa e R$ 3.000 para outra",
            abre="A diferença é o crédito de R$ 315, que depende do regime, do motivo do ato e do CNPJ na nota. Um recibo tirado no CPF do funcionário já basta para perder o desconto. Nós ajustamos isso antes de março:",
            faz=["listamos os atos de cartório do ano e o crédito de cada tipo;", "separamos o que é da empresa e o que é de interesse dos sócios;", "definimos com o contador quem pede a nota e como ela é conferida."],
            manda="Você manda o regime da empresa, os tipos de ato mais comuns e quanto gasta com cartório por mês.",
            prazo="O crédito começa com a cobrança, em 1º de março de 2027.",
            msg="Olá! Li o artigo sobre crédito dos emolumentos. Quero saber se a minha empresa pode descontar esse valor.",
        ),
    ),
    "empresa-que-vende-imovel-quanto-paga-de-imposto": dict(
        casos=[
            ("Vou vender a sede ou um galpão", "Imóvel de uso paga imposto sobre o ganho inteiro. Calculamos IRPJ, CSLL, CBS e IBS na data prevista e mostramos o preço líquido antes de você aceitar a proposta.", "Olá! Li o artigo sobre venda de imóvel pela empresa. Vou vender a sede ou um galpão."),
            ("Tenho holding com imóveis alugados", "O imóvel que já esteve no imobilizado continua gerando ganho de capital, segundo a Receita. Verificamos o histórico de cada um e o risco de seguir outro caminho.", "Olá! Li o artigo sobre venda de imóvel pela empresa. Tenho holding e quero vender um imóvel."),
            ("Compro imóveis para revender", "O registro como estoque e o custo documentado definem a conta. Revisamos contrato social, contabilidade e o abatimento que passa a valer com a CBS e o IBS.", "Olá! Li o artigo sobre venda de imóvel pela empresa. Minha empresa compra e revende imóveis."),
        ],
        venda=dict(
            h="R$ 170 mil ou R$ 36.960 na venda do mesmo imóvel",
            abre="No exemplo, os dois galpões foram vendidos por R$ 1,2 milhão, e o que muda é a função que o imóvel teve na empresa. Quem calcula depois de assinar já não consegue escolher a data nem a forma de pagamento. Nós fazemos a conta antes da proposta:",
            faz=["levantamos valor contábil, uso do imóvel e regime da empresa;", "calculamos o imposto da venda antes e depois de março;", "preparamos o contrato, com preço, prazo e quem paga cada custo."],
            manda="Você manda o preço previsto, o valor que está no balanço e o uso que o imóvel teve.",
            prazo="As vendas a partir de 1º de março de 2027 passam a pagar também CBS e IBS.",
            msg="Olá! Li o artigo sobre venda de imóvel pela empresa. Quero saber quanto vou pagar de imposto.",
        ),
    ),
    "escala-5x2-o-que-muda-na-empresa": dict(
        casos=[
            ("Minha escala tem turno descoberto", "A solução pode ser uma pessoa em tempo parcial ou menos gente no dia fraco. Refazemos a escala com o movimento de cada dia e o custo de cada saída.", "Olá! Li o artigo sobre a escala 5x2. Minha escala ficou com turnos descobertos."),
            ("Ainda não mudei contratos e ponto", "A regra vale desde 16 de dezembro, e o divisor da hora extra também mudou. Conferimos ponto, folha e contratos e indicamos o que corrigir primeiro.", "Olá! Li o artigo sobre a escala 5x2. Ainda não ajustei contratos e ponto."),
            ("Preciso de dias com horários diferentes", "Nove horas em um dia e menos em outro dependem de negociação com o sindicato. Lemos a convenção da categoria e preparamos a proposta de acordo.", "Olá! Li o artigo sobre a escala 5x2. Preciso de horários diferentes em alguns dias."),
        ],
        venda=dict(
            h="Cobrir a escala por R$ 2.900, por R$ 1.740 ou sem gasto novo?",
            abre="As três saídas resolvem os mesmos três turnos da loja do exemplo. Contratar por reflexo pode criar um custo fixo que a venda daquele dia não paga. Deixar como está gera hora extra e passivo. Nós montamos a escala com você:",
            faz=["calculamos quantas pessoas cada dia precisa, pelo movimento real;", "comparamos tempo integral, tempo parcial e redução de equipe;", "ajustamos contratos, ponto e acordo com o sindicato, se for necessário."],
            manda="Você manda os dias e horários de funcionamento, quantas pessoas tem e a escala atual.",
            prazo="Em 16 de dezembro de 2027, o limite cai de 42 para 40 horas por semana.",
            msg="Olá! Li o artigo sobre a escala 5x2. Quero montar uma escala que feche com a minha equipe.",
        ),
    ),
    "execucao-fiscal-quando-o-socio-responde": dict(
        casos=[
            ("Recebi cobrança no meu nome", "Não pagar o tributo da empresa, sozinho, não basta para cobrar do sócio. Verificamos a certidão, o motivo do pedido e o prazo e preparamos a defesa com os documentos da época.", "Olá! Li o artigo sobre execução fiscal. Recebi cobrança no meu nome por dívida da empresa."),
            ("Já tinha saído da sociedade", "Quem saiu antes, com registro na junta, fica em regra fora da cobrança. Reunimos a alteração registrada e pedimos a sua exclusão do processo.", "Olá! Li o artigo sobre execução fiscal. Já tinha saído da empresa e estou sendo cobrado."),
            ("Quero fechar a empresa que tem tributos", "Fechar sem comunicar é o que mais leva a cobrança ao administrador. Organizamos o encerramento, a negociação da dívida e as provas que protegem os sócios.", "Olá! Li o artigo sobre execução fiscal. Quero encerrar a empresa e há tributos em aberto."),
        ],
        venda=dict(
            h="R$ 180 mil em 2018, R$ 420,8 mil em 2026",
            abre="É o crescimento de um tributo parado, no exemplo do artigo. Enquanto ele cresce, a discussão pode passar da empresa para os bens de quem administrava. Pagar, negociar ou se defender têm custos diferentes, e a escolha depende do papel de cada sócio. Nós analisamos o processo:",
            faz=["conferimos certidão, datas, prescrição e quem foi incluído;", "indicamos a defesa que cabe para a empresa e para cada sócio;", "comparamos parcelamento e transação com a chance de vencer a discussão."],
            manda="Você manda o número do processo ou a notificação e diz se era administrador e em que período.",
            prazo=None,
            msg="Olá! Li o artigo sobre execução fiscal. Quero saber se respondo pela dívida da empresa.",
        ),
    ),
    "financiamento-ou-capital-de-giro-custo-total": dict(
        casos=[
            ("Tenho uma proposta para assinar", "A taxa anunciada pode esconder tarifa, seguro e garantia. Refazemos o custo total, lemos o contrato e apontamos o que pedir ao banco antes da assinatura.", "Olá! Li o artigo sobre custo do crédito. Tenho uma proposta do banco e quero conferir."),
            ("Falta caixa todo mês", "Quando o empréstimo vira rotina, o problema costuma estar no prazo de recebimento ou no preço. Olhamos o ciclo de caixa antes de escolher a linha de crédito.", "Olá! Li o artigo sobre custo do crédito. Falta caixa todo mês e quero entender o motivo."),
            ("Vou comprar máquina, veículo ou imóvel", "Prazo curto para bem de vida longa aperta o caixa. Comparamos as linhas pelo custo efetivo e testamos a parcela nos três meses mais fracos do ano.", "Olá! Li o artigo sobre custo do crédito. Vou financiar um investimento e quero comparar."),
        ],
        venda=dict(
            h="1,69% ao mês pode custar mais do que 1,89%",
            abre="No exemplo, a taxa menor sai por 27,93% ao ano, contra 25,19% da outra, por causa de tarifa e seguro. Além do custo, há a garantia, que pode colocar os bens dos sócios no contrato. Nós comparamos as propostas antes da sua assinatura:",
            faz=["calculamos o custo efetivo de cada proposta, no mesmo valor e prazo;", "revisamos garantias, vencimento antecipado e custo de quitar antes;", "preparamos a contraproposta com os pontos que dá para negociar."],
            manda="Você manda as propostas, a finalidade do dinheiro e o faturamento médio por mês.",
            prazo=None,
            msg="Olá! Li o artigo sobre custo do crédito. Quero comparar propostas antes de assinar com o banco.",
        ),
    ),
    "holding-familiar-o-que-e-como-funciona": dict(
        casos=[
            ("Temos imóveis e filhos adultos", "A holding pode evitar o inventário das quotas doadas, com um custo de entrada. Somamos ITCMD, cartório, contador e imposto do aluguel e comparamos com doar ou fazer testamento.", "Olá! Li o artigo sobre holding familiar. Temos imóveis e filhos e quero saber se compensa."),
            ("A família tem uma empresa em funcionamento", "Aqui o que mais importa é quem vai comandar. Desenhamos a holding com regras de voto, trabalho de familiares, lucro e saída, para a empresa não parar na sucessão.", "Olá! Li o artigo sobre holding familiar. Nossa família tem uma empresa e quero planejar a sucessão."),
            ("Já me ofereceram uma holding pronta", "Promessa de imposto zero ou de blindagem não combina com as regras de 2026. Lemos a proposta e dizemos o que ela entrega, o que custa e o que falta.", "Olá! Li o artigo sobre holding familiar. Recebi uma proposta de holding e quero uma segunda opinião."),
        ],
        venda=dict(
            h="Holding, doação ou testamento: qual serve para os seus bens?",
            abre="Desde a LC 227/2026, a holding não reduz a base do imposto de doação, e muitas propostas ainda prometem isso. Ela continua útil para organizar comando, renda e sucessão. Para uma família com poucos bens, outro caminho pode custar menos. Nós comparamos antes de abrir empresa:",
            faz=["levantamos bens, dívidas, herdeiros e regime de casamento;", "calculamos o custo de entrada e o custo anual de cada alternativa;", "redigimos contrato social, doação e acordo de sócios, se a holding compensar."],
            manda="Você manda a lista de bens, o Estado, o número de filhos e o que a família quer resolver.",
            prazo=None,
            msg="Olá! Li o artigo sobre holding familiar. Quero saber se ela compensa para a minha família.",
        ),
    ),
    "locacao-comercial-prazo-renovacao-multa": dict(
        casos=[
            ("Meu contrato vence em até dois anos", "O pedido de renovação só cabe entre um ano e seis meses antes do fim. Conferimos se os seus contratos somam cinco anos e marcamos a data da ação ou da proposta.", "Olá! Li o artigo sobre locação comercial. Meu contrato vence em até dois anos e quero garantir a renovação."),
            ("Vou alugar e fazer obra", "O valor da obra e o prazo do contrato precisam conversar. Calculamos em quanto tempo ela se paga e negociamos carência, multa, reajuste e direito de ficar.", "Olá! Li o artigo sobre locação comercial. Vou alugar um ponto e fazer obra."),
            ("Quero sair antes ou reduzir o aluguel", "A multa costuma diminuir com o tempo cumprido, e a revisão a preço de mercado pode ser pedida depois de três anos. Fazemos as duas contas e indicamos a mais vantajosa.", "Olá! Li o artigo sobre locação comercial. Quero sair do imóvel ou rever o aluguel."),
        ],
        venda=dict(
            h="R$ 180 mil de obra em um ponto que você pode perder?",
            abre="No exemplo, o contrato de cinco anos compensa quando a chance de o dono pedir a loja no terceiro ano passa de 30%. Quem assina prazo curto para economizar no aluguel arrisca o investimento inteiro. Nós revisamos o contrato antes da obra ou do vencimento:",
            faz=["verificamos o direito à renovação e a janela para pedir;", "calculamos prazo, multa e reajuste com o valor do investimento;", "negociamos com o proprietário ou entramos com a ação no prazo."],
            manda="Você manda o contrato, os anteriores, se houver, e quanto pretende investir no ponto.",
            prazo="A ação de renovação só pode ser proposta entre um ano e seis meses antes do fim do contrato.",
            msg="Olá! Li o artigo sobre locação comercial. Quero saber se tenho direito à renovação do meu ponto.",
        ),
    ),
    "multa-contratual-quanto-pode-cobrar": dict(
        casos=[
            ("O cliente saiu antes do prazo", "A multa cheia pode ser reduzida se parte do contrato foi cumprida. Calculamos o valor com mais chance de ser mantido e preparamos a cobrança com a cláusula e as provas.", "Olá! Li o artigo sobre multa contratual. O cliente saiu antes do prazo e quero cobrar a multa."),
            ("Estão me cobrando uma multa alta", "Entre empresas há teto e há redução pelo juiz. Conferimos se cobraram multa, mensalidades e prejuízo pelo mesmo fato e respondemos com a conta correta.", "Olá! Li o artigo sobre multa contratual. Estão me cobrando uma multa e quero contestar."),
            ("Quero corrigir o meu modelo de contrato", "Multa que diminui com o tempo cumprido resiste melhor a uma discussão. Reescrevemos as cláusulas de atraso e de saída para o tipo de cliente que você atende.", "Olá! Li o artigo sobre multa contratual. Quero revisar a multa do meu modelo de contrato."),
        ],
        venda=dict(
            h="A sua multa seria mantida ou cortada pelo juiz?",
            abre="Seis mensalidades no segundo mês e seis no vigésimo segundo são o mesmo texto e resultados bem diferentes. A cláusula copiada de outro contrato costuma falhar justamente quando alguém precisa dela. Nós calculamos o valor que se sustenta:",
            faz=["lemos a cláusula e verificamos teto, redução e indenização extra;", "calculamos a multa proporcional ao que foi cumprido;", "negociamos ou conduzimos a cobrança, ou a defesa, com as provas do contrato."],
            manda="Você manda o contrato, a data em que ele foi quebrado e o valor em discussão.",
            prazo=None,
            msg="Olá! Li o artigo sobre multa contratual. Quero saber quanto dá para cobrar no meu caso.",
        ),
    ),
    "planejamento-tributario-2027-empresas": dict(
        casos=[
            ("Faturo mais de R$ 5 milhões no presumido", "A presunção sobe 20% na parte que passa desse valor. Refazemos a comparação com o lucro real usando a sua margem, a folha e as compras que dão crédito.", "Olá! Li o artigo sobre planejamento tributário. Faturo mais de R$ 5 milhões no presumido."),
            ("Estou no Simples e vendo para empresas", "Há três caminhos: tudo no DAS, CBS e IBS por fora ou sair do regime. Colocamos os três lado a lado, com o imposto, o lucro e o custo para o cliente.", "Olá! Li o artigo sobre planejamento tributário. Estou no Simples e quero comparar os caminhos."),
            ("Os sócios retiram lucro todo mês", "Acima de R$ 50 mil por mês há retenção de 10%. Combinamos pró-labore, lucro e datas de pagamento com o regime da empresa, porque uma escolha afeta a outra.", "Olá! Li o artigo sobre planejamento tributário. Quero planejar a retirada dos sócios junto com o regime."),
        ],
        venda=dict(
            h="A mesma empresa, quatro caminhos, lucro de R$ 16 mil a R$ 27 mil",
            abre="É a diferença por mês entre o lucro presumido e o Simples com CBS e IBS por fora, no exemplo do artigo. Outra empresa, com margem e folha diferentes, teria a ordem invertida. O planejamento de 2026 já não serve. Nós refazemos com o seu contador:",
            faz=["simulamos os regimes com a sua receita, folha e compras;", "revisamos preço, contratos e retirada dos sócios em conjunto;", "entregamos o calendário das escolhas do ano, com o responsável por cada uma."],
            manda="Você manda o regime atual, o faturamento, a folha e as principais despesas.",
            prazo="As principais escolhas do ano vencem entre janeiro e abril.",
            msg="Olá! Li o artigo sobre planejamento tributário. Quero comparar os caminhos para a minha empresa em 2027.",
        ),
    ),
    "quanto-custa-demitir-um-funcionario": dict(
        casos=[
            ("Vou desligar uma pessoa este mês", "O pagamento deve sair em até dez dias, e o atraso custa um salário. Calculamos a rescisão, conferimos férias, FGTS e estabilidade e revisamos os documentos antes do aviso.", "Olá! Li o artigo sobre custo de demissão. Vou desligar um funcionário este mês."),
            ("Preciso reduzir a equipe", "A economia só aparece depois que o custo das rescisões volta. Fazemos a conta por pessoa e em conjunto e mostramos em quantos meses o caixa melhora.", "Olá! Li o artigo sobre custo de demissão. Preciso reduzir a equipe e quero planejar."),
            ("O funcionário quer fazer acordo", "O acordo previsto em lei reduz o custo, mas tem forma certa. O combinado por fora vira processo. Preparamos o documento e o cálculo do que cada lado recebe.", "Olá! Li o artigo sobre custo de demissão. O funcionário propôs um acordo e quero fazer certo."),
        ],
        venda=dict(
            h="R$ 14,3 mil na rescisão, mas só R$ 8,6 mil são da decisão",
            abre="O restante já era devido, mesmo que o empregado pedisse para sair. Separar os dois valores muda a decisão, e no acordo essa parcela cai para R$ 4,6 mil no exemplo. O risco maior está no erro, que volta como processo. Nós conferimos antes do aviso:",
            faz=["calculamos a rescisão nas formas possíveis e o tempo para recuperar o custo;", "verificamos estabilidade, banco de horas, férias e depósitos de FGTS;", "preparamos aviso, acordo e recibos com o seu contador."],
            manda="Você manda o salário, a data de admissão, as férias pendentes e o motivo do desligamento.",
            prazo="As verbas devem ser pagas em até dez dias do término do contrato.",
            msg="Olá! Li o artigo sobre custo de demissão. Quero calcular uma rescisão antes de dar o aviso.",
        ),
    ),
    "recuperacao-judicial-o-que-e-como-funciona": dict(
        casos=[
            ("As parcelas não cabem mais no caixa", "Muitas vezes a negociação direta com banco e fornecedores resolve sem processo. Montamos o quadro das dívidas e a proposta que a operação consegue pagar.", "Olá! Li o artigo sobre recuperação judicial. As parcelas não cabem no caixa da empresa."),
            ("Já há execução, bloqueio ou protesto", "A recuperação suspende cobranças por 180 dias, mas não alcança todas as dívidas. Separamos o que entra e o que fica de fora e dizemos se ela protegeria a sua empresa.", "Olá! Li o artigo sobre recuperação judicial. A empresa já tem execução ou bloqueio."),
            ("Um cliente meu entrou em recuperação", "O credor tem prazo para conferir o valor e votar o plano. Verificamos o seu crédito na lista, a classe dele e o que a proposta de pagamento representa em dinheiro.", "Olá! Li o artigo sobre recuperação judicial. Um cliente meu entrou com o pedido e me deve."),
        ],
        venda=dict(
            h="Negociar agora ou pedir 180 dias de suspensão?",
            abre="A recuperação só serve para a empresa que dá resultado na operação, e tributos e dívidas com alienação fiduciária ficam de fora. Pedida com a folha atrasada e o estoque vazio, ela salva pouco. Vista cedo, talvez nem seja necessária. Nós fazemos esse diagnóstico:",
            faz=["separamos as dívidas por garantia, credor e urgência;", "calculamos quanto a operação consegue pagar por mês;", "conduzimos a negociação e, se for o caminho, preparamos o pedido e o plano."],
            manda="Você manda o total das dívidas, os principais credores e o faturamento dos últimos meses.",
            prazo="Depois que o juiz aceita o pedido, o plano precisa ser apresentado em 60 dias, sem prorrogação.",
            msg="Olá! Li o artigo sobre recuperação judicial. Quero saber qual é a melhor saída para as dívidas da empresa.",
        ),
    ),
    "reforma-tributaria-simples-nacional-o-que-muda": dict(
        casos=[
            ("Vendo para o consumidor final", "Em geral, vale ficar no DAS. Conferimos se é o seu caso, revisamos o anexo e preparamos a nota, que passa a exigir os campos novos em 1º de março.", "Olá! Li o artigo sobre o Simples na reforma. Vendo para o consumidor e quero conferir se fico no DAS."),
            ("Vendo para empresas de fora do Simples", "O cliente recebe menos crédito de você do que de um concorrente do regime regular. Calculamos essa diferença e o preço que mantém a venda, dentro ou fora do DAS.", "Olá! Li o artigo sobre o Simples na reforma. Vendo para empresas e quero saber se perco cliente."),
            ("Já me pediram crédito ou desconto", "A resposta depende do que a sua guia recolhe de CBS e IBS. Fazemos a conta e escrevemos a proposta que você envia ao cliente, com o número certo.", "Olá! Li o artigo sobre o Simples na reforma. Um cliente me pediu crédito ou desconto."),
        ],
        venda=dict(
            h="O seu cliente vai comparar crédito. Quanto a sua nota dá?",
            abre="No DAS, ele aproveita só a parte pequena que a empresa recolheu de CBS e IBS. Por fora, aproveita o valor cheio, e a sua empresa assume mais imposto e mais controle. A escolha certa depende de quem compra de você. Nós simulamos os dois lados:",
            faz=["separamos as vendas por tipo de cliente;", "calculamos imposto, crédito e preço nas duas opções;", "preparamos nota, sistema e o pedido no portal, se a mudança compensar."],
            manda="Você manda o faturamento, a atividade e a parte das vendas que vai para empresas.",
            prazo="A escolha para o segundo semestre vai de 1º a 31 de março de 2027.",
            msg="Olá! Li o artigo sobre o Simples na reforma. Quero simular as duas opções para a minha empresa.",
        ),
    ),
    "renegociar-divida-com-banco-como-ler-a-proposta": dict(
        casos=[
            ("Recebi a proposta e preciso responder", "Parcela menor pode vir com total maior, saldo sem detalhe e garantia nova. Lemos o documento inteiro e devolvemos os pontos a negociar antes da assinatura.", "Olá! Li o artigo sobre renegociação com banco. Recebi uma proposta e preciso responder."),
            ("Uso o limite da conta todo mês", "É uma das linhas mais caras, e trocar por prazo longo pode reduzir muito o juro. Comparamos as alternativas e o que muda na garantia de cada uma.", "Olá! Li o artigo sobre renegociação com banco. Vivo no limite da conta e quero trocar a dívida."),
            ("Já assinei e a parcela voltou a pesar", "A confissão não impede discutir o que veio antes. Pedimos a planilha da dívida, conferimos juros e tarifas e avaliamos nova negociação ou revisão.", "Olá! Li o artigo sobre renegociação com banco. Já renegociei e a parcela voltou a pesar."),
        ],
        venda=dict(
            h="Parcela R$ 2.124 menor, dívida R$ 54 mil maior",
            abre="É o efeito de passar de 36 para 60 meses no exemplo de R$ 200 mil. Pode valer a pena, se a empresa precisar do fôlego e souber o que entregou em troca. O problema é assinar olhando só a parcela. Nós lemos a proposta com você:",
            faz=["conferimos o saldo confessado, com principal, juros, tarifas e seguros;", "comparamos o custo total de cada prazo e de outras linhas;", "negociamos garantias, vencimento antecipado e o que acontece no atraso."],
            manda="Você manda a proposta, o extrato da dívida e a parcela que cabe no caixa.",
            prazo=None,
            msg="Olá! Li o artigo sobre renegociação com banco. Quero que vocês leiam a proposta antes de eu assinar.",
        ),
    ),
    "representacao-comercial-comissao-e-rescisao": dict(
        casos=[
            ("Minha empresa quer encerrar o contrato", "A indenização soma todas as comissões desde o primeiro mês. Calculamos o valor, verificamos se há justo motivo e preparamos o aviso e a quitação.", "Olá! Li o artigo sobre representação comercial. Minha empresa quer encerrar um contrato."),
            ("Sou representante e fui dispensado", "A conta inclui comissões pagas, pendentes e o aviso. Reunimos notas e pedidos, conferimos se houve corte de comissão ou de zona e apresentamos a cobrança.", "Olá! Li o artigo sobre representação comercial. Sou representante e perdi a representação."),
            ("Pago 1/12 junto com a comissão", "O STJ anulou essa forma de pagamento, e a empresa pode ter de pagar de novo. Estimamos o passivo por representante e corrigimos o contrato daqui para a frente.", "Olá! Li o artigo sobre representação comercial. Pago a indenização por mês e quero corrigir."),
        ],
        venda=dict(
            h="Cinco anos de comissão, R$ 60 mil para encerrar",
            abre="O valor do exemplo cresceu sem aparecer em nenhum relatório, com comissão média de R$ 10 mil por mês. Para a empresa, é um passivo que precisa entrar na decisão. Para o representante, é um direito que depende de documentos. Nós fazemos a conta dos dois lados:",
            faz=["levantamos as comissões desde o início e calculamos indenização e aviso;", "verificamos o motivo da saída e as mudanças feitas durante o contrato;", "redigimos o acordo de encerramento ou o contrato novo, sem as cláusulas que a lei proíbe."],
            manda="Você manda o contrato, a data de início e a comissão média por mês.",
            prazo=None,
            msg="Olá! Li o artigo sobre representação comercial. Quero calcular a indenização do meu contrato.",
        ),
    ),
    "saida-de-socio-como-calcular-haveres": dict(
        casos=[
            ("Sou o sócio que quer sair", "O aviso por escrito fixa a data em que a empresa é avaliada. Preparamos esse aviso, conferimos o balanço e cuidamos dos avais e senhas que ainda estão no seu nome.", "Olá! Li o artigo sobre saída de sócio. Quero sair da sociedade e receber a minha parte."),
            ("Meu sócio quer sair e o caixa não aguenta", "Sem acordo, a lei fala em dinheiro e em 90 dias. Calculamos o valor real e negociamos parcelas, garantia e correção que a empresa consiga cumprir.", "Olá! Li o artigo sobre saída de sócio. Meu sócio quer sair e preciso negociar o pagamento."),
            ("Não concordamos com o preço", "Imóvel, marca e processos em andamento costumam explicar a diferença. Fazemos o balanço especial com critério aceito pelos dois e mostramos de onde vem cada número.", "Olá! Li o artigo sobre saída de sócio. Os sócios não concordam com o valor da parte."),
        ],
        venda=dict(
            h="25% da empresa: R$ 150 mil ou R$ 250 mil?",
            abre="O primeiro valor sai do balanço comum. O segundo, do balanço feito para a saída, com imóvel a preço de mercado, marca e processos. Quem fecha pelo número errado perde dinheiro ou tira do caixa o que a empresa não tem. Nós chegamos ao valor com documentos:",
            faz=["lemos o contrato social e definimos o critério e a data da saída;", "preparamos o balanço especial com o contador e, se preciso, um avaliador;", "redigimos o acordo com valor, parcelas, garantia e quitação e registramos na junta."],
            manda="Você manda o contrato social, o último balanço e o percentual de quem sai.",
            prazo="Sem outro combinado, o pagamento é em dinheiro, em 90 dias depois de apurado o valor.",
            msg="Olá! Li o artigo sobre saída de sócio. Quero calcular o valor da parte de quem sai.",
        ),
    ),
    "usado-na-troca-pelo-novo-conta-da-concessionaria": dict(
        casos=[
            ("Avalio o usado acima do mercado para vender o novo", "Esse agrado não reduz o imposto do novo, e o desconto reduz. Refazemos a regra de avaliação com os seus números e deixamos uma tabela simples para o vendedor.", "Olá! Li o artigo sobre usado na troca. Quero rever a forma de avaliar o usado na concessionária."),
            ("Tenho muitos usados parados no pátio", "O crédito fica preso ao carro até a revenda. Calculamos o custo de cada mês parado e o preço em que vale vender, repassar a lojista ou nem receber na troca.", "Olá! Li o artigo sobre usado na troca. Tenho muitos usados parados e quero fazer a conta."),
            ("Sou empresa e vou trocar a frota", "O preço escrito na nota define o crédito da sua empresa. Comparamos as propostas da concessionária pelo custo final, com o imposto da entrega dos carros atuais.", "Olá! Li o artigo sobre usado na troca. Minha empresa vai trocar a frota e quero comparar propostas."),
        ],
        venda=dict(
            h="R$ 450 por troca, com o mesmo dinheiro do cliente",
            abre="É quanto custa a mais, no exemplo, avaliar o usado em R$ 50 mil em vez de dar o desconto no novo. O cliente paga os mesmos R$ 70 mil. Multiplicado pelas trocas do mês, o valor já justifica mudar a rotina da mesa. Nós ajustamos com a sua equipe:",
            faz=["simulamos as propostas mais comuns da loja com CBS e IBS;", "revisamos nota do novo, nota de entrada do usado e declaração do vendedor;", "escrevemos a política de avaliação e treinamos quem fecha a venda."],
            manda="Você manda quantas trocas faz por mês, o valor médio dos usados e um exemplo recente de proposta.",
            prazo="A diferença passa a existir com a cobrança, em 1º de março de 2027.",
            msg="Olá! Li o artigo sobre usado na troca. Quero rever as trocas da minha concessionária.",
        ),
    ),
    "venda-de-carro-em-consignacao-contrato-nota-e-responsabilidade": dict(
        casos=[
            ("Tenho loja e vendo carro de terceiros", "Comissão e venda em nome próprio pedem contratos e notas diferentes. Vemos como a sua loja trabalha hoje e escrevemos o modelo que combina com o negócio real.", "Olá! Li o artigo sobre consignação de veículos. Tenho loja e vendo carros de terceiros."),
            ("Deixei meu carro na loja e não recebi", "O dono tem proteção na lei, mas precisa provar que o carro era dele e o preço combinado. Reunimos recibo, conversas e anúncio e cobramos a loja.", "Olá! Li o artigo sobre consignação de veículos. Deixei meu carro na loja e tive problema."),
            ("O comprador reclamou de defeito", "A responsabilidade depende de quem vendeu e do que foi informado. Conferimos contrato, laudo e nota e preparamos a resposta ao cliente antes que vire processo.", "Olá! Li o artigo sobre consignação de veículos. O comprador reclamou de defeito no carro."),
        ],
        venda=dict(
            h="R$ 760 ou até R$ 7.602 de imposto no mesmo carro",
            abre="O carro é de R$ 80 mil, e a loja fica com R$ 8 mil nos dois casos. O que muda é o contrato: na comissão, o imposto parte do que a loja ganhou; na venda em nome próprio, pode partir do preço inteiro. Nós acertamos contrato, nota e seguro:",
            faz=["definimos, por tipo de negócio, se a loja vende ou intermedeia;", "redigimos o contrato com placa, preço, prazo e quem responde por multa e defeito;", "conferimos a nota com o seu contador e a cobertura do seguro do pátio."],
            manda="Você manda o contrato ou recibo que usa hoje, quantos carros de terceiros tem e como emite a nota.",
            prazo="A CBS e o IBS começam a ser cobrados em 1º de março de 2027.",
            msg="Olá! Li o artigo sobre consignação de veículos. Quero revisar o contrato e a nota da minha loja.",
        ),
    ),
})
