# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='cliente-cancelou-contrato-assinado-quanto-cobrar',
    data='2027-01-27',
    chip=('contratos', 'Contratos'),
    crumb='Contrato cancelado',
    title='Cliente cancelou contrato assinado: quanto a empresa cobra',
    h1='O cliente quer cancelar um contrato já assinado: a conta do que ele deve, conforme o tipo de contrato',
    desc='Contrato de R$ 120 mil cancelado no quarto mês: o valor a receber vai de R$ 12,7 mil a R$ 50 mil, conforme o tipo. Faça a conta do seu.',
    alt='Contrato com moedas empilhadas e seta de saída',
    llms='cliente cancela contrato entre empresas: conta de um contrato de R$ 120 mil em quatro hipóteses (serviço com prazo, art. 603; empreitada, art. 623; prazo indeterminado, arts. 473 e 599; multa contratual, arts. 413 e 416), STJ REsp 2.206.604 e 1.874.358, TJPR, TJMG, § 648 do BGB e Fuller e Perdue (1936).',
    curta='o cliente paga sempre o que já foi feito. O que vem por cima muda com o contrato: em serviço com prazo certo, metade do que faltava; em obra, uma indenização calculada sobre o lucro que restava; em contrato sem prazo, o aviso prévio; e, se houver multa escrita, a multa. Confira primeiro se ele tem motivo para sair, porque a falha sua muda a conta.',
    corpo='''
## A mensagem chega numa sexta à tarde
“Decidimos encerrar o contrato. Favor suspender os trabalhos.” A empresa que recebe isso vendeu doze meses de serviço por R$ 120 mil, contratou gente para atender e está no quarto mês. Entregou R$ 40 mil e recebeu R$ 30 mil. Faltam oito meses, ou R$ 80 mil.

O primeiro impulso é cobrar os R$ 90 mil que faltam. O do cliente é pagar os R$ 10 mil em aberto e sumir. Os dois costumam estar errados, e o valor certo depende de uma pergunta anterior: que contrato foi esse?

## Três prejuízos dentro de um cancelamento
Lon Fuller e William Perdue (1936) separaram o que se perde quando um contrato é quebrado, e a divisão continua útil para montar a cobrança:

1. **O que já foi entregue** e não foi pago. No caso, R$ 10 mil. Devolver isso apenas desfaz um ganho do cliente.
2. **O que foi gasto por confiar no contrato**: a máquina comprada, o funcionário admitido, o material sob medida.
3. **O que se ganharia até o fim.** Com margem de 25% sobre os R$ 80 mil restantes, R$ 20 mil.

A lei brasileira não usa esses nomes, mas cada regra abaixo protege um pedaço diferente dessa lista. Por isso o mesmo cancelamento rende valores tão distantes.

## Que contrato você assinou
**Serviço com prazo certo** é o que tem data para acabar: doze meses de manutenção, um semestre de consultoria. Se o cliente dispensa o prestador sem justa causa, paga por inteiro o que venceu e metade do que faltava até o fim (Brasil, 2002, art. 603). Durante anos se discutiu se a regra servia para empresas. O Superior Tribunal de Justiça (STJ) respondeu que sim em 2025, mesmo sem cláusula no contrato, em um caso de administração de condomínio (Migalhas, 2025).

**Empreitada** é a encomenda de uma obra ou de um resultado definido. O dono pode parar a obra quando quiser, desde que pague as despesas e o lucro do que foi feito, mais uma indenização razoável, calculada pelo que o empreiteiro ganharia se concluísse (art. 623). A lei não dá percentual. O Tribunal de Justiça do Paraná fixou, em 2017, metade do valor líquido que faltava receber, além de liberar os 5% que o dono havia retido (Rocha; Pinheiro, 2020).

**Contrato sem prazo** pode ser encerrado por qualquer lado, com aviso. Se o pagamento é mensal, o mínimo da lei para serviços são oito dias (art. 599). O contrato pode exigir mais.

**Contrato com multa de saída** segue a multa. Ela dispensa prova de prejuízo (art. 416), e o juiz a reduz quando parte da obrigação foi cumprida ou o valor é excessivo (art. 413).

## O mesmo cancelamento em quatro contratos
Aqui estão os R$ 120 mil do exemplo. Para a obra, supomos que os R$ 40 mil executados já incluem custo e lucro, e que a indenização fica entre metade e o total do lucro restante. A multa é de 20% sobre o que faltava.

TAB|Quanto o cliente ainda deve, em R$|elaboração própria, com base no Código Civil (Brasil, 2002). Já recebidos: 30.000.
| Tipo de contrato | Pelo que foi feito | Pelo cancelamento | Falta receber |
| Serviço com prazo certo | 40.000 | 40.000 | 50.000 |
| Obra por empreitada | 40.000 | 10.000 a 20.000 | 20.000 a 30.000 |
| Multa escrita de 20% | 40.000 | 16.000 | 26.000 |
| Sem prazo, aviso de oito dias | 40.000 | 2.667 | 12.667 |

GRAF|Gráfico 1 – O tipo de contrato vale mais do que a discussão sobre culpa|Valor a receber depois do cancelamento, em R$ mil|elaboração própria, com os dados da Tabela 1. Na empreitada, o maior valor da faixa.
: Serviço com prazo certo = 50 | R$ 50 mil | *
: Obra por empreitada = 30 | R$ 30 mil
: Multa escrita de 20% = 26 | R$ 26 mil
: Sem prazo, com aviso = 12.7 | R$ 12,7 mil

Na primeira linha, são R$ 40 mil do que foi feito, mais R$ 40 mil de metade do que faltava, menos os R$ 30 mil recebidos: R$ 50 mil. Já a terceira linha traz um alerta. A empresa que escreveu multa de 20% para se proteger fica com pouco mais da metade do que receberia se o contrato não falasse em multa. Multa baixa protege o cliente. Antes de aceitar a cláusula no próximo contrato, compare o percentual com a metade do que restaria nos primeiros meses. O texto sobre [multa contratual](/artigos/multa-contratual-quanto-pode-cobrar/) mostra quando o juiz corta o excesso.

AD

## Quando você investiu para atender aquele cliente
Há uma proteção extra. Se uma das partes fez investimentos consideráveis para cumprir o contrato, o encerramento só produz efeito depois de um prazo compatível com esses investimentos (Brasil, 2002, art. 473, parágrafo único).

O STJ aplicou a regra a uma empresa de telemarketing que ampliou a operação para uma cooperativa médica. O aviso prévio do contrato foi respeitado, e mesmo assim não bastava para recuperar o gasto. O tribunal paulista havia negado a indenização porque o contrato já previa um prazo de aviso. O STJ discordou e reconheceu o direito ao ressarcimento (Consultor Jurídico, 2021).

No exemplo, imagine que a empresa comprou um equipamento de R$ 24 mil só para aquele cliente, contando pagá-lo em doze meses. No quarto, recuperou R$ 8 mil. Os R$ 16 mil restantes entram na conversa quando o contrato não tem prazo. Somá-los à metade do que faltava, no contrato com prazo, exige cuidado: essa metade já cobre parte do mesmo prejuízo, e cobrar duas vezes enfraquece o pedido.

## O aviso que faltou custou a multa
Um caso de Minas Gerais serve de alerta para quem recebe. Uma siderúrgica rompeu um contrato, e o tribunal a condenou a pagar o lucro que a contratada deixou de ter, até R$ 119.320. A multa prevista no contrato, porém, foi negada, porque faltou a notificação formal prévia que o próprio contrato pedia (Minas Gerais, 2025).

Quem cobra precisa cumprir o rito que assinou. Abra o contrato na cláusula de rescisão, veja prazo, forma e endereço do aviso e responda ao cancelamento seguindo cada passo, mesmo que o cliente tenha pulado todos.

## Na Alemanha, a conta começa pelo preço cheio
O código alemão deixa o cliente encerrar a encomenda a qualquer momento até a conclusão. Em troca, o contratado recebe o preço combinado, menos o que economizou e o que ganhou, ou deixou de ganhar por má vontade, em outro trabalho. Para evitar briga sobre custos, presume que ele tem direito a 5% do preço da parte não executada (Alemanha, § 648). Sobre os nossos R$ 80 mil, seriam R$ 4 mil sem provar mais nada.

A lição serve aqui. No Brasil, a metade do art. 603 dispensa a prova da economia, enquanto a indenização da obra pede planilha. Se você trabalha por empreitada, guarde o orçamento interno, com custo e margem de cada etapa. Sem ele, o juiz arbitra.

## Quando o valor cai ou desaparece
O cliente que sai porque você descumpriu o contrato não está cancelando: está encerrando por justa causa, e pode até cobrar de volta (arts. 475 e 602). Atrasos, reclamações sem resposta e entregas recusadas mudam a tabela inteira. Veja o que ele pode pedir em [serviço com defeito entre empresas](/artigos/servico-com-defeito-entre-empresas-o-que-cobrar/).

A conta também muda se o contrato permite saída livre com aviso, se o cliente é consumidor e se nada foi assinado. Nesta última hipótese, a prova vem primeiro, e o caminho está em [contrato verbal](/artigos/contrato-verbal-tem-validade-como-provar/).

## O que responder na segunda-feira
Escreva ao cliente em até dois dias úteis. Confirme o recebimento, informe o que foi entregue até a data, com a lista, e peça que ele diga o motivo da saída. Não concorde nem discuta valores nessa primeira mensagem.

Depois monte a sua linha da Tabela 1: parte feita, parte paga, parte que faltava, tipo de contrato. Envie a conta com vencimento e uma proposta de acordo abaixo dela. O espaço de negociação fica entre a parte executada, que ele deve em qualquer hipótese, e o valor da sua linha.
''',
    graficos=[],
    refs=["ALEMANHA. **Bürgerliches Gesetzbuch (BGB)**, § 648. Berlin: Bundesministerium der Justiz. Disponível em: <https://www.gesetze-im-internet.de/bgb/__648.html>. Acesso em: 31 dez. 2026.","BRASIL. **Lei nº 10.406, de 10 de janeiro de 2002**. Institui o Código Civil. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm>. Acesso em: 31 dez. 2026.","CONSULTOR JURÍDICO. **Aviso prévio insuficiente gera dever de indenizar no fim do contrato** (REsp nº 1.874.358). 25 ago. 2021. Disponível em: <https://www.conjur.com.br/2021-ago-25/aviso-previo-insuficiente-gera-dever-indenizar-fim-contrato>. Acesso em: 31 dez. 2026.","FULLER, L. L.; PERDUE, W. R. The reliance interest in contract damages: I. **Yale Law Journal**, v. 46, n. 1, p. 52-96, 1936. Disponível em: <https://uzh.ch/cmsssl/ius/dam/jcr:9541ea8d-4d25-4ba3-ae78-64a4b38f89cd/Fuller%20L.L,%20Perdue%20W.%20Jr_The%20Reliance%20Interest%20in%20Contract%20Damages.pdf>. Acesso em: 31 dez. 2026.","MIGALHAS. **STJ: indenização por contrato encerrado vale para pessoa jurídica** (REsp nº 2.206.604/SP). 4 jul. 2025. Disponível em: <https://www.migalhas.com.br/quentes/434010/stj-indenizacao-por-contrato-encerrado-vale-para-pessoa-juridica>. Acesso em: 31 dez. 2026.","MINAS GERAIS. Tribunal de Justiça. **Siderúrgica deve pagar indenização por quebra de contrato** (Acórdão nº 1.0000.25.345830-1/001). 3 dez. 2025. Disponível em: <https://www.tjmg.jus.br/portal-tjmg/noticias/siderurgica-deve-pagar-indenizacao-por-quebra-de-contrato-8ACC82199A9916EE019AE44F668142B9-00.htm>. Acesso em: 31 dez. 2026.","ROCHA, D.; PINHEIRO, A. O direito de indenização no contrato de empreitada. **Migalhas**, 30 abr. 2020. Disponível em: <https://www.migalhas.com.br/depeso/325853/o-direito-de-indenizacao-no-contrato-de-empreitada>. Acesso em: 31 dez. 2026."],
    pitch='Antes de aceitar os R$ 10 mil em aberto, veja quanto o seu tipo de contrato permite cobrar. Nós fazemos a conta e conduzimos o acerto.',
    msg='Olá! Li o artigo sobre cliente que cancelou contrato assinado e quero saber quanto posso cobrar.',
    chamada='Você envia o contrato, a mensagem do cliente e o que já foi entregue e pago, e recebe a conta e a resposta pronta.',
    faq=[
        ('E se o cliente desistir antes de eu começar?', 'O contrato assinado já obriga, mesmo sem nenhum dia de trabalho. Em serviço com prazo certo, a metade do que faltava é calculada sobre o total, porque nada venceu. No exemplo de R$ 120 mil, a conta chegaria a R$ 60 mil, valor que o cliente certamente vai discutir. Junte o que mostra que você se preparou: compra de material, contratação, recusa de outro trabalho para a mesma data. Um acordo pelos gastos, mais uma parte da margem, é comum nessa fase e evita transformar um cliente arrependido em processo.'),
        ('Posso ficar com o sinal que ele pagou?', 'Depende do que o contrato chama de sinal. Se for arras, dadas para confirmar o negócio, quem recebeu pode retê-las quando a outra parte desiste. Se for apenas o adiantamento da primeira parcela, ele entra na conta como valor pago e pode sobrar algo a devolver. Quando o texto não esclarece, a discussão é provável. Em novos contratos, escreva a função do valor: se confirma o negócio, se é abatido do preço e o que acontece com ele na desistência de cada parte.'),
        ('O cliente deve pagar o material que já comprei?', 'Em obra, sim: as despesas dos serviços feitos entram na lei de forma expressa (Brasil, 2002, art. 623). Em serviço com prazo, a metade do que faltava costuma absorver esse gasto, e o pedido separado precisa mostrar que o material é exclusivo daquele contrato. Ofereça o material ao cliente. Se ele não quiser, venda pelo melhor preço que conseguir e abata o valor recebido. Quem demonstra que tentou reduzir o prejuízo chega mais forte à negociação, com nota de compra, tentativa de devolução e recibo da revenda.'),
        ('Ele parou de pagar sem avisar. Conta como cancelamento?', 'Primeiro conta como atraso. Notifique, dê prazo e diga que, sem pagamento, os trabalhos param e o contrato se encerra por culpa dele. Se o contrato tiver cláusula que o encerra automaticamente, ela age sozinha; se não tiver, a lei pede aviso ao devedor (Brasil, 2002, art. 474). A diferença importa: antes do encerramento, você cobra parcelas vencidas; depois dele, cobra também o que perdeu com o fim antecipado. Guarde cada mensagem, porque a data em que o contrato acabou define até quando correm as parcelas.'),
        ('Vale a pena ir à Justiça por esse valor?', 'Compare três números: o valor da sua linha na tabela, o custo do processo e o tempo até receber. Contrato assinado, prova da entrega e notificação bem feita encurtam o caminho. Nossa página sobre o tempo para cobrar um contrato na Justiça mostra a espera em cada estado. Antes disso, uma notificação com a conta aberta e prazo curto pode bastar, porque o cliente percebe que existe um valor calculável e documentado. Se ele responder propondo parcelas, formalize com confissão de dívida e vencimento antecipado.'),
    ],
    fontes=[],
    leia=['multa-contratual-quanto-pode-cobrar','contrato-de-prestacao-de-servicos-modelo-e-clausulas','tempo-para-cobrar-contrato-na-justica-por-estado'],
    casos=[
        ('O cliente cancelou e só quer pagar o que está em aberto', 'Identificamos o tipo de contrato, somamos o que a lei ou a cláusula acrescenta ao serviço feito e enviamos a conta com proposta de acordo e prazo para resposta.', 'Olá! Li o artigo sobre contrato cancelado. O cliente só quer pagar o que está em aberto e quero saber o valor certo.'),
        ('Investi para atender um cliente que está saindo', 'Levantamos o investimento feito para aquele contrato, quanto dele já foi recuperado e se o aviso recebido é compatível, para pedir prazo maior ou ressarcimento.', 'Olá! Li o artigo sobre contrato cancelado. Investi para atender o cliente e ele está saindo.'),
        ('Sou eu que preciso encerrar um contrato', 'Calculamos o custo de sair em cada caminho, conferimos aviso e motivo e redigimos a comunicação, para que a saída não vire uma cobrança maior do que o contrato.', 'Olá! Li o artigo sobre contrato cancelado. Preciso encerrar um contrato e quero saber quanto isso custa.'),
    ],
    venda={'h': 'O mesmo cancelamento rende R$ 50 mil ou R$ 12,7 mil', 'abre': 'A diferença está no tipo de contrato e no cumprimento do rito de saída, e nenhum dos dois aparece na mensagem do cliente. Uma resposta apressada pode aceitar por escrito o menor valor. Fazemos a conta antes de você responder:', 'faz': ['classificamos o contrato e calculamos o valor devido em cada hipótese;', 'redigimos a resposta ao cancelamento conforme a cláusula de aviso;', 'negociamos o acerto e, se não houver acordo, preparamos a cobrança.'], 'manda': 'Você envia o contrato, a mensagem de cancelamento e a lista do que foi entregue e pago. Devolvemos a conta e a resposta para envio.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre contrato cancelado e quero a conta do que o cliente me deve.'},
)
TEMA = 'contratos'
OUTROS_TEMAS = []
SUBTEMA = 'multa-rescisao-e-reajuste'
AREA = 'contratos-empresariais'
ANCORA = 'Cliente cancelou contrato assinado: a conta em quatro tipos de contrato'
CONVITE = ('O cliente cancelou no meio do contrato? Calculamos com você quanto ele ainda deve.', None)
CAPA = ("contratos", lambda c: f'{c.doc(180, 150, 240, 330, 7)}{c.arrow(460, 250, 640, 250)}{c.coin(760, 250, 86, "R$")}{c.coin(900, 400, 86, "R$")}{c.coin(1040, 250, 86, "R$", fill="url(#cream)")}')
