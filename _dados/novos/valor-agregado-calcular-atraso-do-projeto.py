# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='valor-agregado-calcular-atraso-do-projeto',
    data='2027-02-16',
    chip=('consult', 'Projetos'),
    crumb='Valor agregado',
    title='Valor agregado: como calcular o atraso do projeto',
    h1='Valor agregado em projetos: como saber, com três números, quanto a obra vai atrasar e quanto vai custar',
    desc='Na sexta semana de uma reforma de 12, três números já mostram entrega na 15ª e custo de R$ 154 mil. Veja a conta do valor agregado passo a passo.',
    alt='Calendário com marcador, seta e barras em alturas diferentes',
    llms='análise de valor agregado (EVM) em projeto pequeno: valor planejado, valor agregado e custo real, índices de prazo e de custo, prazo agregado (earned schedule) de Lipke, por que o índice de prazo comum volta a 1 no fim de projeto atrasado, exemplo de reforma de loja de R$ 120 mil em 12 semanas, previsão de custo final, estudos de estabilidade de Henderson e Zwikael (2008) e De Koning e Vanhoucke (2016).',
    curta='anote, em uma mesma data, quanto deveria estar pronto, quanto está pronto de fato e quanto já foi gasto, tudo em reais. Dividir o pronto pelo gasto mostra o custo final provável. Para o prazo, veja em que semana do plano o pronto de hoje deveria ter acontecido. No exemplo, a reforma de 12 semanas indica, já na sexta, entrega na 15ª.',
    corpo='''
## "Estamos na metade do prazo e gastamos menos do que o previsto"
A frase é verdadeira e engana. Uma loja contratou a reforma do salão por R$ 120 mil, em 12 semanas. No fim da sexta, o plano previa R$ 60 mil em serviços. O gasto está em R$ 54 mil. A dona respira aliviada.

Falta o terceiro número. Do que foi gasto, **quanto virou obra pronta?** Ela percorre a lista com o encarregado e soma o preço do que está terminado: R$ 42 mil. A obra gastou menos porque andou menos, e cada real gasto entregou 78 centavos.

Essa é a ideia do **valor agregado**. O nome vem do inglês *earned value*, e a técnica é usada há décadas em contratos do governo dos Estados Unidos. Ela cabe em uma folha.

## Os três números
TAB|A reforma no fim da sexta semana|elaboração própria, com valores de exemplo. Definições conforme Warburton (2010).
| Número | Pergunta que responde | Na reforma |
| Valor planejado | Quanto deveria estar pronto hoje, a preço de orçamento? | R$ 60 mil |
| Valor agregado | Quanto está pronto hoje, a preço de orçamento? | R$ 42 mil |
| Custo real | Quanto já foi gasto para chegar aqui? | R$ 54 mil |

Os dois primeiros usam o preço do orçamento, e nunca o da nota. É isso que permite comparar obra com obra.

O cuidado está em medir o pronto. Divida o projeto em dez a vinte entregas, cada uma com preço: demolição, elétrica, piso, forro, balcão. Conte o valor inteiro quando a entrega estiver terminada e aceita. **Pela metade, conta zero.** A regra parece dura, mas elimina o "noventa por cento pronto" que dura um mês.

## Quanto vai custar no fim
Divida o pronto pelo gasto: 42 por 54 dá 0,78. Cada real gasto rende 78 centavos de obra. Se o ritmo continuar, os R$ 120 mil de serviço vão custar R$ 120 mil divididos por 0,78, ou **R$ 154 mil**.

Essa é uma das respostas possíveis. Se o estouro veio de um fato isolado, como um cano rompido na segunda semana, o resto pode sair pelo preço combinado. Some os R$ 54 mil gastos aos R$ 78 mil que faltam, e o total fica em R$ 132 mil. A diferença entre os dois valores é a pergunta a fazer ao encarregado: o que encareceu vai se repetir? Enquanto a causa não aparece, trabalhe com a faixa inteira, de R$ 132 mil a R$ 154 mil, e deixe o sócio avisado do valor maior.

## Quanto vai atrasar
O caminho antigo divide o pronto pelo planejado: 42 por 60, 0,70. O número avisa que há atraso, mas não diz de quantas semanas. E ele tem um defeito. Quando a obra termina, mesmo muito depois, o pronto alcança o planejado, e o índice volta a 1. No papel, o atraso some (Warburton, 2010; Lipke, 2011).

Lipke propôs medir em tempo. Procure no plano a semana em que R$ 42 mil deveriam estar prontos. Ao fim da quarta, eram R$ 32 mil; ao fim da quinta, R$ 46 mil. O ponto fica em 4,7 semanas. A obra está na sexta. Dividindo 4,7 por 6, chega-se a 0,79, e doze semanas divididas por 0,79 dão **15,3 semanas**.

TAB|O mesmo atraso, medido de dois jeitos até o fim da obra|elaboração própria. A obra do exemplo termina na 15ª semana.
| Fim da semana | Planejado, em R$ mil | Pronto, em R$ mil | Índice comum | Índice em tempo | Previsão de entrega |
| 6 | 60 | 42 | 0,70 | 0,79 | 15,3 |
| 9 | 96 | 74 | 0,77 | 0,78 | 15,4 |
| 12 | 120 | 103 | 0,86 | 0,81 | 14,8 |
| 14 | 120 | 117 | 0,98 | 0,82 | 14,6 |
| 15 | 120 | 120 | 1,00 | 0,80 | 15,0 |

Leia a linha da 14ª semana. O índice comum diz 98%, quase perfeito, em uma obra que já passou duas semanas do prazo. O índice em tempo continua em 0,82. Para quem paga aluguel de loja fechada, só o segundo serve.

AD

## Em que momento o número merece confiança
Há uma regra famosa: depois de 20% do projeto, o índice de custo quase não muda. Ela nasceu de contratos militares dos Estados Unidos, e a pesquisa posterior mostrou que não vale para todos.

GRAF|Gráfico 1 – Quanto do projeto precisa estar pronto para o índice se firmar|% concluído|regra citada e refutada por Henderson e Zwikael (2008); médias de De Koning e Vanhoucke (2016), em nove projetos holandeses.
: Regra antiga, custo = 20 | 20%
: Nove projetos, custo = 38 | 38% | *
: Nove projetos, prazo = 44 | 44% | *

Henderson e Zwikael (2008) testaram a regra em 26 projetos comuns, e só três tinham índice estável aos 20%. De Koning e Vanhoucke (2016) acompanharam nove projetos de uma empresa de engenharia e acharam médias de 38% para o custo e 44% para o prazo, com muita variação entre eles.

A reforma tinha 35% pronto na sexta semana. Por essa régua, as previsões de R$ 154 mil e de 15 semanas ainda podem mudar. Use-as para perguntar e agir, e evite usá-las para multar o fornecedor.

## O que fazer na sexta semana
O aviso cedo vale pelo que ainda dá para mudar. Com dois terços da obra pela frente, a dona tem três escolhas, e cada uma pede um documento.

**Aceitar a 15ª semana.** Avise quem depende da data: o locador, a equipe contratada, a campanha de abertura.

**Recuperar tempo.** Peça ao empreiteiro um plano com mais gente ou turnos, com preço, e aprove por escrito. Concentre-se nas entregas que travam as outras. Adiantar a pintura não ajuda se o forro atrasou.

**Diminuir a obra.** Deixe o balcão novo para depois e abra com o salão pronto.

O dinheiro também decide. Faltam R$ 34 mil para cobrir a diferença entre o orçamento e a previsão. Confira se a [reserva de contingência](/artigos/reserva-de-contingencia-quanto-somar-ao-orcamento/) alcança esse valor. Se o atraso é do fornecedor, veja [o que a multa permite cobrar](/artigos/multa-contratual-quanto-pode-cobrar/).

Há situações em que a técnica ajuda pouco. Projeto de duas semanas acaba antes do segundo cálculo. Trabalho de pesquisa, em que ninguém sabe listar as entregas, não tem valor planejado confiável. E o método não mede qualidade: serviço mal feito conta como pronto até alguém recusar.

## Uma folha, a cada quinze dias
Peça ao fornecedor a lista de entregas com preço e data antes de assinar. Ela vira a coluna do planejado. Depois, a cada quinze dias, caminhe pela obra, marque o que foi aceito e preencha uma linha da Tabela 2.

Ligue o pagamento a essa lista. Se a parcela vence pelo que está pronto, e não pelo calendário, o pagamento e a obra andam juntos, e a surpresa da sexta semana aparece na segunda. Em projeto de tecnologia, a mesma lista ajuda a decidir [quem paga o acréscimo](/artigos/projeto-de-sistema-estourou-quem-paga/), porque mostra o que estava combinado desde o início.

Se a obra já começou sem essa lista, monte-a agora com o que falta. O índice passa a valer dali em diante, e o que ficou para trás entra como uma linha só.
''',
    refs=["DE KONING, P.; VANHOUCKE, M. Stability of earned value management: do project characteristics influence the stability moment of the cost and schedule performance index. **The Journal of Modern Project Management**, p. 9-25, maio/ago. 2016. Disponível em: <https://discovery.ucl.ac.uk/1506314/1/De-Koning_Stability_earned_value_management_VoR.pdf>. Acesso em: 1 jan. 2027.", "HENDERSON, K.; ZWIKAEL, O. Does project performance stability exist? A re-examination of CPI and evaluation of SPI(t) stability. **CrossTalk**, v. 21, n. 4, p. 7-13, 2008. Disponível em: <https://www.earnedschedule.com/Docs/Does%20Project%20Performance%20Stability%20Exist%20%20Henderson%20Zwikael.pdf>. Acesso em: 31 dez. 2026.", "LIPKE, W. Earned schedule: schedule performance analysis from EVM measures. **PM World Today**, jan. 2011. Disponível em: <https://www.earnedschedule.com/Docs/Earned%20Schedule%20-%20schedule%20performance%20analysis%20from%20EVM%20measures.pdf>. Acesso em: 1 jan. 2027.", "WARBURTON, R. D. H. **Earned value management and the cost performance index**. Newtown Square: Project Management Institute, 2010. Disponível em: <https://www.pmi.org/learning/library/earned-value-management-cost-index-6427>. Acesso em: 31 dez. 2026."],
    pitch='Dividimos o projeto em entregas com preço, montamos a folha quinzenal e avisamos quando prazo ou custo saírem do combinado.',
    msg='Olá! Li o artigo sobre valor agregado e quero acompanhar um projeto em andamento.',
    chamada='Você envia o orçamento, o cronograma e o que já foi pago, e recebe a data provável de entrega e o custo final provável.',
    faq=[
        ('O que é valor agregado em um projeto?', 'É a soma do preço de orçamento de tudo o que já está pronto e aceito em uma data. Se a reforma tinha R$ 8 mil para a elétrica e ela foi concluída, esses R$ 8 mil contam, mesmo que a execução tenha custado R$ 10 mil. A comparação com o que deveria estar pronto mostra o atraso. A comparação com o que foi gasto mostra se cada real está rendendo o esperado. O termo também aparece em economia e em tributos com outro sentido, o de riqueza criada pela empresa. Em gestão de projetos, ele mede trabalho concluído.'),
        ('Qual a diferença entre SPI e CPI?', 'São as siglas em inglês dos dois índices. O SPI, de prazo, divide o valor do que está pronto pelo valor do que deveria estar. O CPI, de custo, divide o valor do que está pronto pelo que foi gasto. Em ambos, abaixo de 1 é sinal de problema. Uma obra com SPI de 0,70 e CPI de 0,78 está atrasada e cara. O SPI comum perde utilidade no fim do projeto, porque volta a 1 quando tudo termina. Por isso, prefira a versão medida em tempo, que compara semanas do plano com semanas corridas.'),
        ('Preciso de um programa para calcular?', 'Não. Uma planilha com seis colunas resolve: data, planejado, pronto, gasto, índice de custo e semana equivalente do plano. O trabalho está em preparar a lista de entregas com preço, antes de começar, e em ir até o local conferir. Programas de gestão de projetos calculam os índices sozinhos, mas dependem da mesma informação. Se alguém digita "60% concluído" por estimativa, o resultado sai errado com gráfico bonito. Para projeto de até vinte entregas, a planilha preenchida a cada quinze dias por uma pessoa que visita a obra funciona melhor do que um sistema abandonado.'),
        ('Serve para projeto de software ou de consultoria?', 'Serve quando dá para listar entregas que alguém possa aceitar: tela funcionando, relatório conferido, equipe treinada. Ponha preço em cada uma e use a regra de contar só o que foi aceito. Evite medir por horas trabalhadas, porque horas mostram esforço e não resultado. Em trabalho de descoberta, no qual a lista muda toda semana, o método perde o chão. Nesse caso, divida o contrato em etapas curtas, com um resultado verificável no fim de cada uma, e decida se continua. O valor agregado volta a ser útil dentro de cada etapa.'),
        ('Posso suspender o pagamento se o índice estiver baixo?', 'O índice sozinho não autoriza a suspensão. O que autoriza é o contrato, ou o fato de o fornecedor não ter cumprido a parte que vencia antes da sua. Se as parcelas estão ligadas a entregas, a que corresponde a serviço não concluído ainda não venceu. Se estão ligadas a datas, envie antes uma notificação com a lista do que falta e um prazo para corrigir. Guarde as folhas quinzenais assinadas, porque elas provam a situação em cada data. Parar de pagar sem esse cuidado pode transformar quem estava com a razão em devedor.'),
    ],
    fontes=[],
    leia=['reserva-de-contingencia-quanto-somar-ao-orcamento', 'multa-contratual-quanto-pode-cobrar', 'projeto-de-sistema-estourou-quem-paga'],
    casos=[
        ('Tenho uma obra em andamento e desconfio do prazo', 'Montamos a lista de entregas com preço, visitamos ou conferimos por fotos o que está pronto e calculamos a data e o custo prováveis.', 'Olá! Li o artigo sobre valor agregado. Tenho uma obra em andamento e quero conferir o prazo.'),
        ('O fornecedor pede a parcela e a obra não andou', 'Comparamos o que foi pago com o que foi aceito, lemos as cláusulas de medição e preparamos a notificação com prazo para corrigir.', 'Olá! Li o artigo sobre valor agregado. O fornecedor pede a parcela e a obra não andou.'),
        ('Vou contratar um projeto grande', 'Transformamos a proposta em entregas com preço e data, ligamos os pagamentos a elas e deixamos a folha de acompanhamento anexada ao contrato.', 'Olá! Li o artigo sobre valor agregado. Vou contratar um projeto e quero ligar pagamento a entrega.'),
    ],
    venda={'h': 'O aviso de R$ 154 mil aparece na sexta semana', 'abre': 'Quem compara só o gasto com o orçamento descobre o problema na entrega. Com a lista de serviços aceitos, a data e o custo prováveis aparecem na metade do caminho, quando ainda há o que mudar. Nós montamos essa folha e acompanhamos o projeto até o aceite final:', 'faz': ['dividimos o contrato em entregas com preço, data e critério de aceite;', 'calculamos a cada quinze dias a previsão de prazo e de custo final;', 'preparamos a resposta: plano de recuperação, aditivo, notificação ou redução do projeto.'], 'manda': 'Envie primeiro o orçamento detalhado e os pagamentos feitos até hoje. Devolvemos a situação da obra em uma folha.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre valor agregado e quero saber a situação real do meu projeto.'},
)
TEMA = 'abrir-e-organizar'
OUTROS_TEMAS = []
SUBTEMA = 'projetos'
AREA = 'gestao-administrativa-e-processos'
ANCORA = 'Como calcular o atraso com o valor agregado'
CONVITE = ('Seu projeto está no prazo mesmo? Envie o orçamento e o que já foi pago, e calculamos a data provável.', None)
CAPA = ("consult", lambda c: f'{c._cal(190, 180, "SEMANA", "6")}{c.arrow(490, 340, 620, 340)}{c._barras(680, 500, (230, 160, 205), (1,))}')
