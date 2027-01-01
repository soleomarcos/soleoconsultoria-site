# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='projeto-de-sistema-estourou-quem-paga',
    data='2027-02-16',
    chip=('contratos', 'Contratos'),
    crumb='Projeto de sistema estourou',
    title='Projeto de sistema estourou o orçamento: quem paga?',
    h1='O projeto de sistema estourou o prazo e o orçamento: quem paga a diferença, e como provar de quem é a causa',
    desc='Em Joinville, a fornecedora foi condenada a devolver R$ 1,07 milhão por um sistema que não funcionou. Veja quem paga em cada causa e o que provar.',
    alt='Contrato com duas assinaturas, seta e moeda partida',
    llms='projeto de software que estourou prazo e orçamento: quem paga conforme a causa (pedido novo, erro do fornecedor, atraso do cliente, imprevisto), sentença de Joinville de 2026 com devolução de R$ 1.068.750,98, STJ REsp 1.731.193 sobre entrega parcial, caso inglês De Beers v Atos (2010), Código Civil arts. 421-A, 475, 476, 603 e 619, divisão de um pedido de acréscimo de R$ 72 mil.',
    curta='paga quem causou o acréscimo, e quem cobra precisa provar a causa. Pedido novo do cliente, aprovado por escrito, é do cliente. Erro, retrabalho e item que já estava no contrato são do fornecedor. Atraso do cliente em entregar dados gera custo se foi avisado na época. Se o sistema não serve para o que foi contratado, a discussão muda: pode haver devolução do que já foi pago.',
    corpo='''
## Uma fábrica, um sistema e R$ 1,6 milhão
Em setembro de 2010, duas empresas têxteis de Santa Catarina contrataram um sistema de gestão por cerca de R$ 1,6 milhão. Ele entrou em operação em 1º de janeiro de 2011. Em fevereiro, com falhas em série, elas suspenderam os pagamentos. Em maio, abandonaram o programa. Em julho, encerraram o contrato.

Cada lado contou uma história. A fornecedora atribuiu o fracasso à resistência dos empregados. As contratantes apontaram defeito no produto. A perícia encontrou **erros de programação**, e a culpa dividida não foi reconhecida, porque a resistência da equipe não ficou provada.

A sentença, divulgada em novembro de 2026, mandou devolver R$ 1.068.750,98 e cancelou uma cobrança de R$ 101.811,69. As empresas também queriam repassar multas aplicadas por órgãos federais, e esse pedido foi negado (Santa Catarina, 2026). É decisão de primeira instância e pode mudar em recurso.

Passaram-se mais de quinze anos entre o contrato e a sentença. Quem quer resolver antes precisa fazer, no mês do estouro, a pergunta que o perito fez no processo: **o que causou cada real a mais?**

## Quatro causas, quatro respostas
TAB|Quem paga o acréscimo, conforme a causa|elaboração própria, com base no Código Civil (Brasil, 2002).
| Causa | Quem paga, em regra | Prova que decide |
| O cliente pediu função nova | O cliente | Pedido escrito, com preço e novo prazo aceitos |
| Erro, retrabalho ou item que já estava no contrato | O fornecedor | Lista de entregas do contrato e relatório de testes |
| O cliente demorou a entregar dados, pessoas ou respostas | O cliente, no custo que o atraso gerou | Aviso enviado na época, com data |
| Ninguém previu: lei nova, falha de terceiro | Quem assumiu o risco no contrato; sem cláusula, negocia-se | Cláusula de riscos e data do fato |

A primeira linha tem apoio em uma regra antiga, feita para obras. Com preço fechado, só se cobra a mais pelo que mudou por instrução escrita do dono. A exceção é o dono que acompanhava tudo, via o acréscimo e nunca protestou (Brasil, 2002, art. 619). Em sistemas, ela serve de comparação, e o melhor é copiá-la para o contrato.

A última linha depende do que foi assinado. Entre empresas, a lei manda respeitar a divisão de riscos combinada e trata a revisão como exceção (art. 421-A).

## Repartindo um pedido de R$ 72 mil
Uma distribuidora contratou um sistema por R$ 180 mil, preço fechado, em oito meses. No décimo mês, a fornecedora pede mais R$ 72 mil para terminar, 40% acima. Pagar tudo ou recusar tudo são as duas respostas ruins.

Ela pede a lista das horas e separa por causa.

**R$ 28 mil** são dois relatórios que o gerente comercial solicitou por e-mail no quinto mês. Não estavam na proposta, e a fornecedora respondeu com o preço. A distribuidora paga.

**R$ 30 mil** são horas para migrar os dados antigos. O item constava da proposta, e a fornecedora calculou mal. Ela arca.

**R$ 14 mil** são seis semanas de equipe parada, esperando o cadastro de produtos. Se houve aviso na época, a distribuidora paga. Se a reclamação apareceu só agora, falta a prova, e o valor vira negociação.

TAB|Quanto a distribuidora paga, conforme o aviso de atraso|elaboração própria, com valores de exemplo.
| Situação do aviso | A distribuidora paga a mais | Total do projeto |
| Atraso avisado na época | R$ 42 mil | R$ 222 mil |
| Atraso nunca avisado | R$ 28 mil | R$ 208 mil |
| Aceitar o pedido sem separar | R$ 72 mil | R$ 252 mil |

GRAF|Gráfico 1 – De onde vem o acréscimo de R$ 72 mil|% do pedido|elaboração própria, com valores de exemplo.
: Erro de cálculo da fornecedora = 42 | 42%
: Função nova, pedida por escrito = 39 | 39% | *
: Espera por dados do cliente = 19 | 19%

Um e-mail com data vale R$ 14 mil nessa conta. Por isso **a prova se constrói durante o projeto**, e quase nunca depois.

AD

## Entregou uma parte: isso conta?
Conta, se a parte serve para alguma coisa. O Superior Tribunal de Justiça julgou o caso de uma fabricante de autopeças que recebeu só uma fração do sistema contratado. Os tribunais anteriores tinham culpado os pedidos de mudança da cliente. O STJ decidiu que o serviço parcial só afasta o descumprimento total quando atende à finalidade do contrato. Desfez o negócio e mandou devolver o que foi pago (Brasil, 2020, REsp 1.731.193).

Aplique ao seu caso com uma pergunta: **dá para usar o que foi entregue sem o resto?** Um módulo financeiro que funciona sozinho tem valor. Um cadastro de produtos sem emissão de nota, não.

## Parar de pagar ou parar de trabalhar
Nenhum dos lados pode exigir a parte do outro antes de cumprir a sua (Brasil, 2002, art. 476). A regra parece autorizar qualquer suspensão. Ela autoriza a de quem está em dia e pode provar que o outro não está.

Um processo inglês mostra o risco. Em 2008, a mineradora De Beers contratou a Atos para criar um sistema por £ 2,9 milhões, preço fixo. O trabalho era muito maior do que a fornecedora calculara. Ela exigiu mais £ 4 milhões e parou. O juiz criticou os dois: a cliente por requisitos confusos e por reter uma parcela, a fornecedora por ter entendido mal o que vendeu. Quem perdeu foi a Atos, porque **parar para forçar um aumento rompeu o contrato**. A cliente pedia £ 8,3 milhões e recebeu £ 1,4 milhão (Pinsent Masons, [2010]).

A lei inglesa é outra, e o raciocínio ajuda nos dois países. Reter uma parcela sem base é falta. Abandonar o trabalho para ganhar na mesa é falta maior.

E quem quiser dispensar a fornecedora sem culpa dela deve fazer conta antes. Em contrato de serviço com prazo certo, a dispensa sem justa causa obriga a pagar o vencido e metade do que faltava (Brasil, 2002, art. 603).

## Os próximos 30 dias
**Dia 1 a 5.** Peça a lista de horas ou itens do acréscimo, com data e motivo. Não assine aceite nem confissão de dívida.

**Dia 6 a 12.** Classifique cada linha nas quatro causas. Junte proposta, e-mails, atas e telas com erro.

**Dia 13 a 20.** Teste o que foi entregue com pedidos reais, como em [uma migração](/artigos/implantacao-de-erp-o-que-testar-antes-de-migrar/). Anote o que serve sozinho.

**Dia 21 a 30.** Proponha um aditivo com três itens: o que cada um paga, a nova data e a [multa por atraso](/artigos/multa-contratual-quanto-pode-cobrar/). Se não houver acordo, notifique com prazo para corrigir. Só depois decida entre exigir a entrega e desfazer o contrato, com perdas e danos nos dois casos (art. 475).

Terminar com a mesma fornecedora costuma custar menos do que recomeçar, desde que ela aceite a divisão por escrito. Se a parte entregue não serve e a lista mostra erros sem correção há meses, a conta se inverte, e recomeçar com outra sai mais barato do que insistir.

Para o próximo projeto, ponha no [contrato de prestação de serviços](/artigos/contrato-de-prestacao-de-servicos-modelo-e-clausulas/) a lista de entregas, o teste de aceite e a regra de que pedido novo só vale com preço e prazo escritos.
''',
    refs=["BRASIL. **Lei nº 10.406, de 10 de janeiro de 2002**. Institui o Código Civil. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm>. Acesso em: 31 dez. 2026.", "BRASIL. Superior Tribunal de Justiça. **Serviço parcial só não representa inadimplemento total quando atende à finalidade do contrato** (REsp 1.731.193). 16 nov. 2020. Disponível em: <https://www.stj.jus.br/sites/portalp/Paginas/Comunicacao/Noticias/16112020-Servico-parcial-so-nao-representa-inadimplemento-total-quando-atende-a-finalidade-do-contrato.aspx>. Acesso em: 31 dez. 2026.", "PINSENT MASONS. **De Beers v Atos Origin** ([2010] EWHC 3276 (TCC)). Out-Law, Londres, [2010]. Disponível em: <https://www.pinsentmasons.com/en-gb/out-law/guides/de-beers-v-atos>. Acesso em: 31 dez. 2026.", "SANTA CATARINA. Tribunal de Justiça. **Falhas na implantação de sistema de gestão empresarial geram condenação milionária** (processo nº 0047866-27.2012.8.24.0038, 2ª Vara Cível de Joinville). 6 nov. 2026. Disponível em: <https://www.tjsc.jus.br/web/imprensa/-/falhas-na-implantacao-de-sistema-de-gestao-empresarial-geram-condenacao-milionaria>. Acesso em: 31 dez. 2026."],
    pitch='Separamos o acréscimo por causa, medimos o que foi entregue e conduzimos o aditivo, a notificação ou a devolução.',
    msg='Olá! Li o artigo sobre projeto de sistema que estourou e quero analisar o meu caso.',
    chamada='Você envia o contrato, o pedido de acréscimo e os principais e-mails, e recebe a divisão por causa e a proposta de acordo.',
    faq=[
        ('O fornecedor pode cobrar a mais em contrato de preço fechado?', 'Pode cobrar o que mudou a pedido do cliente, se houver registro do pedido e, de preferência, do preço aceito. O que já estava na proposta e saiu mais caro do que ele calculou continua por conta dele. A dificuldade aparece quando a proposta descreve o sistema em duas linhas, porque os dois lados passam a discutir o que estava incluído. Nesse caso, valem os documentos ao redor: atas, mensagens, telas aprovadas, apresentações de venda. Peça a lista de horas por item antes de responder. Um valor único, sem detalhamento, não permite saber o que é mudança e o que é retrabalho.'),
        ('Posso parar de pagar um sistema que não funciona?', 'Pode reter a parcela ligada à entrega que falhou, se você está em dia com a sua parte e consegue mostrar a falha. Avise por escrito, liste os defeitos, dê prazo para correção e diga qual parcela fica suspensa. Continue pagando o que não tem discussão, como licença de um módulo que você usa. Suspender tudo, sem aviso, costuma virar argumento da outra parte. No caso de Joinville, as contratantes suspenderam os pagamentos depois das falhas, e a perícia confirmou os erros do programa. Foi a prova técnica que sustentou a decisão, e não a suspensão em si.'),
        ('Consigo de volta o que já paguei?', 'Em alguns casos, sim. Quando o que foi entregue não serve para a finalidade do contrato, os tribunais têm desfeito o negócio com devolução dos valores. Quando parte funciona e é usada, a tendência é descontar essa parte. Três documentos pesam mais: a descrição do que foi contratado, o registro dos defeitos com data e a prova de que a empresa deixou de usar o sistema. Se a operação continua rodando nele, pedir a devolução integral fica difícil. Nessa hipótese, abatimento no preço, correção com prazo ou ressarcimento de prejuízo demonstrado são pedidos mais viáveis.'),
        ('Quem responde se a culpa foi dos dois?', 'Cada um suporta a parte que causou, na medida em que ela ficar provada. Por isso a divisão por causa é útil antes de qualquer processo. Se o cliente atrasou os dados por seis semanas e o fornecedor errou a programação por três meses, o atraso de um não apaga o erro do outro. A alegação de culpa da equipe do cliente aparece em quase toda defesa e precisa de prova, como avisos enviados durante o projeto. Quem nunca registrou o problema terá dificuldade em usá-lo depois. Mantenha uma ata curta por reunião, com pendências, donos e datas.'),
        ('Vale a pena levar o caso à Justiça?', 'Depende do valor, da prova e do tempo que a empresa aceita esperar. O processo de Joinville tratava de um contrato de 2010 e teve sentença divulgada em 2026. Antes disso, calcule três números: quanto custa terminar com a mesma fornecedora, quanto custa recomeçar com outra e quanto se pode recuperar com a prova que existe hoje. Se a diferença for pequena, um acordo com quitação e entrega dos dados resolve mais rápido. Se houver muito dinheiro e documentação boa, peça uma perícia antecipada enquanto o sistema ainda está instalado, porque depois de desligado fica difícil demonstrar o defeito.'),
    ],
    fontes=[],
    leia=['implantacao-de-erp-o-que-testar-antes-de-migrar', 'contrato-de-prestacao-de-servicos-modelo-e-clausulas', 'multa-contratual-quanto-pode-cobrar'],
    casos=[
        ('A fornecedora pediu um acréscimo para terminar', 'Separamos o pedido em mudança, erro, espera e imprevisto, conferimos a prova de cada linha e escrevemos a contraproposta com prazo.', 'Olá! Li o artigo sobre projeto de sistema. A fornecedora pediu acréscimo e quero avaliar.'),
        ('O sistema não funciona e já paguei quase tudo', 'Organizamos os registros de falha, verificamos o que serve sozinho e definimos entre correção, abatimento no preço e devolução dos valores.', 'Olá! Li o artigo sobre projeto de sistema. Já paguei e o sistema não funciona.'),
        ('Sou a empresa de software e o cliente não aceita', 'Reunimos pedidos de mudança, atrasos do cliente e entregas aceitas, e montamos a cobrança do que mudou ou o acordo de encerramento.', 'Olá! Li o artigo sobre projeto de sistema. Sou fornecedor e o cliente não aceita a entrega.'),
    ],
    venda={'h': 'De um pedido de R$ 72 mil, a parte do cliente era R$ 42 mil', 'abre': 'O acréscimo chega em um número só, e a resposta apressada custa caro dos dois lados. Separado por causa, ele vira uma lista do que pagar, do que recusar e do que negociar. Nós fazemos essa divisão com os seus documentos e conduzimos a conversa até o aditivo ou o encerramento:', 'faz': ['lemos contrato, proposta e mensagens e classificamos cada item do acréscimo;', 'comparamos o custo de terminar, recomeçar ou pedir devolução;', 'redigimos o aditivo, a notificação ou o acordo de saída, com entrega dos dados.'], 'manda': 'Envie primeiro o contrato e o pedido de acréscimo. Devolvemos a divisão inicial por causa e o que falta provar.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre projeto de sistema que estourou e quero enviar o meu contrato.'},
)
TEMA = 'contratos'
OUTROS_TEMAS = []
SUBTEMA = 'tecnologia-e-marketing'
AREA = 'contratos-empresariais'
ANCORA = 'Quem paga quando o sistema estoura o orçamento'
CONVITE = ('Recebeu um pedido de acréscimo no projeto de sistema? Envie o valor e o contrato, e separamos o que é seu.', None)
CAPA = ("consult", lambda c: f'{c.doc(190, 170, 260, 330, 6)}{c.arrow(480, 340, 640, 340)}{c.coin(760, 280, 96, "42", fs=78)}{c.coin(950, 420, 76, "30", fs=60, fill="url(#cream)")}')
