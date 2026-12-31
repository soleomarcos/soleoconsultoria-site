# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='falacia-do-planejamento-prazo-de-projeto',
    data='2027-01-22',
    chip=('consult', 'Gestão'),
    crumb='Falácia do planejamento',
    title='Falácia do planejamento: por que os prazos estouram',
    h1='Falácia do planejamento: como prometer um prazo a partir dos seus dez últimos projetos',
    desc='Quem planeja imagina o caminho sem problemas e esquece os atrasos passados. Veja como transformar dez projetos antigos em um prazo que você consegue cumprir.',
    alt='Dois calendários, com o prazo prometido e o prazo real',
    llms='falácia do planejamento: experimentos de Buehler, Griffin e Ross (1994), previsão por classe de referência em 25 obras de Hong Kong (Flyvbjerg, Hon e Fok, 2016), contraponto de Eliasson e Fosgerau (2013), método dos dez projetos com multa por atraso e limites da cláusula penal (Código Civil, arts. 412 e 413).',
    curta='os prazos estouram porque a estimativa nasce do plano ideal e ignora o que aconteceu nas outras vezes. Para corrigir, divida o prazo real pelo prometido em cada um dos seus últimos projetos e aplique essa relação à estimativa nova. No exemplo, um serviço estimado em 40 dias só foi entregue em dia, em oito de cada dez casos, com promessa de 60.',
    corpo='''
## O cliente quer uma data, e você já sabe que vai errar
Uma marcenaria que faz móveis para lojas recebe um pedido e calcula 40 dias. O cliente exige multa de R$ 1.000 por dia de atraso. O dono olha para o cálculo, confia nele e assina. Nos últimos dez projetos parecidos, só um terminou no prazo calculado.

O que chama a atenção é que ele sabe disso. Lembra do fornecedor que falhou em março e do cliente que mudou a cor em junho. Só não usa a lembrança, porque cada atraso teve uma causa diferente. A pergunta deste artigo é como transformar esse histórico em uma data, e quanto custa ignorá-lo. Serve a quem vende prazo: construtora, gráfica, software, eventos, indústria sob encomenda.

## Duas maneiras de olhar para o mesmo prazo
Falácia do planejamento é a tendência de prever que a própria tarefa vai terminar antes do que terminam as tarefas parecidas, mesmo conhecendo esse passado. Ela nasce da visão de dentro: a pessoa imagina as etapas deste projeto, uma a uma, e soma.

A visão de fora faz outra pergunta: quanto demoraram os projetos desse tipo? Não quer saber por quê. O conjunto de casos parecidos é chamado de classe de referência. As duas visões se completam, já que a primeira organiza o trabalho e a segunda corrige a data.

## O que aconteceu com 33 estudantes e suas teses
Roger Buehler, Dale Griffin e Michael Ross pediram a estudantes que estavam terminando a tese uma data provável, uma data para o caso de tudo dar certo e outra para o caso de tudo dar errado.

TAB|Previsão e resultado de 33 teses|Buehler, Griffin e Ross (1994, p. 369).
| Medida | Dias, em média | Entregaram dentro dela |
| Se tudo der certo | 27,4 | 10,8% |
| Data mais provável | 33,9 | 29,7% |
| Se tudo der errado | 48,6 | 48,7% |
| Tempo real | 55,5 | |

Nem a data pessimista bastou para metade deles. A explicação apareceu em outros testes do mesmo artigo. Quando os pesquisadores fizeram as pessoas ligar a previsão às experiências passadas, a estimativa subiu para 7,0 dias, igual ao tempo real, e 60% cumpriram. No grupo sem essa instrução, a previsão foi de 5,5 dias, e 29,3% cumpriram (p. 374-375). Quem observava de fora previa um prazo mais longo para o trabalho alheio: 8,5 dias contra 5,5 (p. 377-378).

Lembrar o passado, sozinho, não resolveu. Foi preciso ligar a lembrança à data que se ia anunciar. É isso que o próximo passo faz, com aritmética.

## Dez projetos viram um prazo
A marcenaria anota, para cada um dos dez serviços, o prazo real dividido pelo prometido. O resultado, do menor para o maior: 1,00; 1,05; 1,10; 1,20; 1,25; 1,30; 1,40; 1,50; 1,80; 2,50. O número 1,50 significa que o serviço levou uma vez e meia o prometido.

A relação do meio fica entre 1,25 e 1,30, e a oitava é 1,50. Multiplicadas pela estimativa de 40 dias, dão 51 dias, com metade das chances, e 60 dias, com oito chances em dez. Falta escolher entre elas, e a multa ajuda.

TAB|O que cada promessa teria custado nos dez projetos|elaboração própria. Estimativa de 40 dias e multa de R$ 1.000 por dia; o atraso médio conta como zero os projetos entregues em dia.
| Prazo prometido | No prazo, em dez | Atraso médio, em dias | Multa média |
| 40 dias | 1 | 16,4 | R$ 16.400 |
| 48 dias | 4 | 10,2 | R$ 10.200 |
| 52 dias | 6 | 8,0 | R$ 8.000 |
| 60 dias | 8 | 5,2 | R$ 5.200 |
| 72 dias | 9 | 2,8 | R$ 2.800 |

Prometer 40 dias custa, em média, R$ 16.400. Se a margem do serviço for de R$ 15 mil, a marcenaria trabalha para pagar a multa.

{grafico}

O Gráfico 1 mostra que os primeiros dias a mais valem muito e os últimos, pouco. De 40 para 60 dias, a multa média cai R$ 11.200, ou R$ 560 por dia acrescentado. Esse é o ponto de equilíbrio da negociação: se o cliente der um desconto menor do que R$ 560 por dia para aceitar o prazo longo, vale a pena; se ameaçar comprar de outro, compare a margem perdida com os R$ 11.200.

AD

## Hong Kong fez isso com estradas
O governo de Hong Kong pediu um estudo para corrigir as previsões de suas obras viárias. Foram usadas 25 obras locais, de 1993 a 2011, comparadas com 863 obras de 34 países. Para ter 80% de segurança, uma obra ainda em fase inicial precisaria somar 75% ao prazo e 44% ao custo. Para ter 50%, bastavam 26% e 13% (Flyvbjerg; Hon; Fok, 2016).

O caminho é o da marcenaria, com dois cuidados que o tamanho pequeno exige. Dez casos formam uma régua grosseira: um projeto diferente a mais muda a oitava posição. E a classe precisa ser parecida, porque móvel de loja e móvel de cozinha atrasam por razões diferentes. A distância entre o Brasil e Hong Kong não atrapalha, desde que se copie o método, e não os 75%.

## Nem todo atraso é ilusão
Há outra explicação, sem erro de previsão. Jonas Eliasson e Mogens Fosgerau (2013) mostram que, se entre vários projetos só são aprovados os que parecem baratos, os aprovados estourarão em média, mesmo que cada estimativa seja honesta. Quem estimou baixo por acaso ganhou a concorrência.

Isso muda o conselho para quem compra. Escolher sempre o menor prazo proposto é escolher o fornecedor que mais errou para baixo. Peça a cada um a relação dos últimos serviços, com data prometida e data real, e aplique a mesma conta.

Projetos de tecnologia merecem atenção maior. Um estudo com 5.392 deles concluiu que os estouros de custo têm cauda longa: a maioria erra pouco, e alguns erram muitas vezes o orçamento (Flyvbjerg et al., 2022). Nesse tipo de serviço, dez casos podem não incluir nenhum dos piores. Complete a conta com uma [reunião de premortem](/artigos/reuniao-premortem-antes-do-projeto/), que procura a falha que o histórico não mostra.

## A multa também tem teto
A multa contratual não pode passar do valor da obrigação principal, e o juiz deve reduzi-la se parte do serviço foi cumprida ou se o valor for manifestamente excessivo (Brasil, 2002, arts. 412 e 413). Isso não dispensa a conta. A redução depende de processo, e a [multa contratual](/artigos/multa-contratual-quanto-pode-cobrar/) combinada pode ser cobrada sem prova de prejuízo (art. 416).

Há duas proteções melhores no contrato. A primeira é suspender o prazo enquanto o cliente não aprovar o desenho ou não liberar o local. A segunda é fixar um teto para a multa, como 10% do preço. Com teto de R$ 10 mil, o projeto que levou duas vezes e meia deixa de custar R$ 60 mil. Um [contrato de serviços](/artigos/contrato-de-prestacao-de-servicos-modelo-e-clausulas/) bem escrito traz as duas.

## A lista cabe em um caderno
O prazo confiável sai da comparação com projetos passados, com margem escolhida pelo tamanho da multa. Hoje mesmo, liste os dez últimos serviços, a data prometida e a data em que o cliente recebeu. Divida uma pela outra, em dias, e coloque em ordem. Na próxima proposta, multiplique sua estimativa pelo oitavo número. Se o número parecer alto, negocie antes de assinar.
''',
    graficos=[
        {'titulo': 'Vinte dias a mais na promessa cortam a multa em dois terços', 'sub': 'Multa média por projeto, em R$, conforme o prazo prometido', 'x': 'Prazo prometido, em dias', 'esq': 54, 'eixo_x': [40, 50, 60, 70, 80, 90, 100], 'eixo_y': [0, 4000, 8000, 12000, 16000, 20000], 'rot': ('promessa de {} dias', 'multa média de R$ {}'), 'fonte': 'elaboração própria, com os dez projetos do texto.', 'linhas': [('Multa média', 'l', [(40, 16400), (44, 13000), (48, 10200), (52, 8000), (56, 6400), (60, 5200), (72, 2800), (100, 0)], [(40, 16400, (10, -4, 'start')), (52, 8000, (10, -4, 'start')), (60, 5200, (8, -9, 'start')), (72, 2800, (8, -9, 'start')), (100, 0, (0, -10, 'end'))])]},
    ],
    refs=["BRASIL. **Lei nº 10.406, de 10 de janeiro de 2002**. Institui o Código Civil. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm>. Acesso em: 31 dez. 2026.","BUEHLER, R.; GRIFFIN, D.; ROSS, M. Exploring the “planning fallacy”: why people underestimate their task completion times. **Journal of Personality and Social Psychology**, v. 67, n. 3, p. 366-381, 1994. Disponível em: <https://bear.warrington.ufl.edu/brenner/mar7588/Papers/buehler-et-al-1994.pdf>. Acesso em: 31 dez. 2026.","ELIASSON, J.; FOSGERAU, M. Cost overruns and demand shortfalls: deception or selection? **Transportation Research Part B**, v. 57, p. 105-113, 2013. Disponível em: <https://econpapers.repec.org/RePEc:eee:transb:v:57:y:2013:i:c:p:105-113>. Acesso em: 31 dez. 2026.","FLYVBJERG, B. et al. The empirical reality of IT project cost overruns: discovering a power-law distribution. **Journal of Management Information Systems**, v. 39, n. 3, 2022. Disponível em: <https://arxiv.org/abs/2210.01573>. Acesso em: 31 dez. 2026.","FLYVBJERG, B.; HON, C.; FOK, W. H. Reference class forecasting for Hong Kong’s major roadworks projects. **Proceedings of the Institution of Civil Engineers**, v. 169, n. CE6, p. 17-24, 2016. Disponível em: <https://arxiv.org/pdf/1710.09419>. Acesso em: 31 dez. 2026."],
    pitch='O histórico dos seus prazos já existe, espalhado em notas fiscais e mensagens. Nós montamos a lista, calculamos a margem e ajustamos a cláusula de atraso.',
    msg='Olá! Li o artigo sobre a falácia do planejamento e quero rever os prazos e as multas dos meus contratos.',
    chamada='Você envia as datas dos últimos serviços e o modelo de contrato, e recebe o prazo a prometer e a cláusula de atraso revista.',
    faq=[
        ('E se eu só tiver três ou quatro projetos para comparar?', 'Use os que tem e trate o resultado como um aviso. Com quatro casos, olhe o pior deles: se ele levou 1,6 vez o prometido, esse é um bom teto para a promessa. Complete a lista com dados de fora, perguntando a fornecedores, colegas do setor e clientes antigos quanto demoraram serviços parecidos. Registre daqui para a frente a data prometida e a data real de cada entrega. Quem entrega um serviço por mês completa os dez casos em menos de um ano.'),
        ('Acrescentar uma folga de 20% não dá no mesmo?', 'Só por coincidência. A folga escolhida no olho costuma nascer do mesmo otimismo que gerou a estimativa. No exemplo, 20% levariam a promessa a 48 dias, e quatro de cada dez projetos seriam entregues em dia, com multa média de R$ 10.200. O histórico mostra que seriam necessários 50%. Há ainda o efeito sobre a equipe: folga que todos conhecem vira prazo. Por isso, use dois números: a meta interna, de 40 dias, e a data prometida ao cliente, de 60, sem misturar as duas na conversa.'),
        ('O concorrente promete em 40 dias. Não vou perder a venda?', 'Pode perder algumas, e a conta diz quanto isso custa. Prometer 40 dias tem multa média de R$ 16.400 no exemplo. Se a margem do serviço é de R$ 25 mil, sobra pouco; se é de R$ 15 mil, ganhar a venda dá prejuízo. Em vez de igualar o prazo, mostre a prova: quantos dos últimos serviços foram entregues na data. Outra saída é dividir a entrega, com a parte de que o cliente precisa para abrir a loja em 40 dias e o restante em 60, com multa separada para cada etapa.'),
        ('Posso colocar no contrato que o prazo é apenas estimado?', 'Pode, se o cliente aceitar, mas isso enfraquece a venda e não elimina a responsabilidade por demora sem justificativa. Uma redação mais útil fixa a data e lista o que a suspende: aprovação do cliente, acesso ao local, entrega de material por conta dele, mudança de pedido. Cada suspensão precisa ser comunicada por escrito no dia em que ocorre, com a nova data. Sem esse registro, a discussão sobre de quem foi o atraso fica sem prova, e a multa corre desde o primeiro dia.'),
        ('Essa conta serve para orçamento, além de prazo?', 'Serve, com a mesma lista e outra coluna. Divida o custo real pelo custo orçado de cada serviço e coloque em ordem. Em muitos negócios, o custo erra menos do que o prazo, como nas obras de Hong Kong, em que a correção foi de 44% para custo e 75% para prazo, com 80% de segurança. Cuidado para não aplicar a margem duas vezes: se o prazo maior já encarece aluguel e salários, esse aumento já está no custo real dos projetos passados.'),
    ],
    fontes=[],
    leia=['multa-contratual-quanto-pode-cobrar','contrato-de-prestacao-de-servicos-modelo-e-clausulas','reuniao-premortem-antes-do-projeto'],
    casos=[
        ('Vendo serviço com data e multa por atraso', 'Com as datas dos últimos serviços, calculamos o prazo que você cumpre em oito de cada dez vezes e revemos a cláusula: teto da multa e situações em que o prazo para de contar.', 'Olá! Li o artigo sobre a falácia do planejamento. Vendo serviço com prazo e multa e quero rever o contrato.'),
        ('Estou cobrando um fornecedor que atrasou', 'A multa combinada dispensa prova de prejuízo, mas pode ser reduzida. Organizamos as datas, as mensagens e o cálculo e preparamos a cobrança ou o acordo de nova entrega.', 'Olá! Li o artigo sobre a falácia do planejamento. Um fornecedor atrasou e quero cobrar a multa do contrato.'),
        ('Vou escolher entre propostas com prazos diferentes', 'O menor prazo pode ser apenas a estimativa que mais errou. Pedimos o histórico de cada fornecedor, corrigimos as datas e comparamos as propostas na mesma base.', 'Olá! Li o artigo sobre a falácia do planejamento. Quero comparar propostas de fornecedores com prazos diferentes.'),
    ],
    venda={'h': 'Prometer 40 dias custava R$ 16.400 de multa por projeto', 'abre': 'A marcenaria do exemplo tinha a resposta nas próprias notas fiscais. Com 60 dias prometidos, a multa média cai para R$ 5.200, e a proposta continua defensável, porque vem com prova. Fazemos essa conta com o seu histórico e levamos o resultado para o contrato:', 'faz': ['reunimos datas prometidas e reais dos últimos serviços e calculamos a relação entre elas;', 'escolhemos o prazo a prometer pelo tamanho da multa e da sua margem;', 'reescrevemos a cláusula de atraso, com teto e situações que suspendem o prazo.'], 'manda': 'Você envia a lista dos últimos serviços e o contrato que usa hoje. Devolvemos a tabela de prazos e a cláusula nova.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre a falácia do planejamento e quero rever os prazos e as multas dos meus contratos.'},
)
TEMA = 'abrir-e-organizar'
OUTROS_TEMAS = ['contratos']
SUBTEMA = 'projetos'
AREA = 'gestao-administrativa-e-processos'
ANCORA = 'Falácia do planejamento: o prazo que sai dos seus dez últimos projetos'
CONVITE = ('Seus serviços costumam atrasar? Envie as datas dos últimos dez, e calculamos o prazo que dá para prometer.', None)
CAPA = ("consult", lambda c: f'{c._cal(230, 170, "PROMESSA", "40")}{c.arrow(530, 320, 670, 320)}{c._cal(710, 170, "ENTREGA", "60")}')
