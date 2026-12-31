# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='formula-de-learned-hand-quando-prevenir-compensa',
    data='2027-01-28',
    chip=('consult', 'Gestão'),
    crumb='Fórmula de Hand',
    title='Fórmula de Learned Hand: quando prevenir sai mais barato',
    h1='A fórmula de um juiz de 1947 que ajuda a decidir quanto a empresa deve gastar para evitar um acidente',
    desc='Uma barcaça solta em Nova York deu ao mundo uma conta simples: prevenir vale a pena se custa menos do que a chance vezes o dano. Veja como usar no galpão.',
    alt='Balança entre moeda e percentual de risco',
    llms='fórmula de Learned Hand (B < P × L), do caso United States v. Carroll Towing (1947), aplicada a um centro de distribuição com três medidas de segurança: comparação pelo custo adicional de cada medida, inversão com dano de R$ 4 milhões, limites no Brasil (responsabilidade sem culpa, CC, art. 927, parágrafo único) e estudo de Levine, Toffel e Johnson sobre inspeções na Califórnia.',
    curta='prevenir compensa enquanto cada medida nova custar menos do que o dano que ela evita, e esse dano é a queda na chance do acidente vezes o prejuízo. Compare uma medida por vez, da mais barata para a mais cara, e pare quando a próxima custar mais do que evita. No Brasil, a conta serve para escolher onde investir. Ela não dispensa o que a lei obriga nem livra a empresa de indenizar.',
    corpo='''
## O barqueiro que não estava a bordo
Janeiro de 1944, porto de Nova York, plena guerra. Uma barcaça carregada de farinha se solta, bate em um navio e afunda. O barqueiro contratado para tomar conta dela havia descido às cinco da tarde do dia anterior e, vinte e uma horas depois, ainda não tinha voltado.

O dono da barcaça queria a indenização inteira. O outro lado respondia que, com alguém a bordo, a água teria sido bombeada a tempo. O juiz Learned Hand precisava dizer se deixar o barco sozinho era descuido, e percebeu que depende: em um porto calmo, talvez não; em um porto cheio, com dias curtos e rebocadores apressados, sim. Para explicar do que depende, escreveu uma conta de três letras (Estados Unidos, 1947).

A mesma dúvida aparece toda vez que alguém propõe uma grade, um sensor ou um segundo vigia e outro pergunta se precisa mesmo. Como decidir quanto gastar para evitar algo que talvez nunca aconteça?

## B, P e L
**P** é a probabilidade do acidente. **L**, de “loss”, é o tamanho do dano. **B**, de “burden”, é o peso da precaução, em dinheiro e trabalho. Há descuido quando B é menor do que P vezes L: quem podia evitar um dano provável por pouco e não evitou agiu mal.

A conta traduz algo que se faz por instinto. Ninguém contrata um guarda para proteger um guarda-chuva, e ninguém deixa um cofre aberto. O valor da fórmula está em obrigar a escrever os três números, porque a discussão muda de “acho exagero” para “qual é a chance e quanto custaria”.

O dono da barcaça ficou com parte do prejuízo. O tribunal não disse que alguém deve morar a bordo. Disse que, naquele porto, em horário de trabalho e sem desculpa, a ausência custava mais do que a presença.

## O corredor onde passam pessoas e empilhadeiras
Um centro de distribuição tem um corredor dividido entre pedestres e empilhadeiras. O gerente estima 8% de chance por ano de um atropelamento grave e um dano de R$ 600 mil, somando indenização, parada e afastamento. O dano esperado é de R$ 48 mil por ano.

Há três medidas na mesa. Faixas pintadas e espelhos custam R$ 4 mil por ano e baixam a chance para 5%. Barreiras fixas custam mais R$ 14 mil e a levam a 2%. Sensores nas empilhadeiras custam mais R$ 40 mil e chegam a 1%.

TAB|O que cada medida custa e evita por ano, em R$|elaboração própria, com um dano de 600.000. As probabilidades são hipóteses do exemplo.
| Medida acrescentada | Custo dela | Chance passa a | Dano que ela evita |
| Faixas e espelhos | 4.000 | 5% | 18.000 |
| Barreiras fixas | 14.000 | 2% | 18.000 |
| Sensores | 40.000 | 1% | 6.000 |

As duas primeiras passam no teste. A terceira custa R$ 40 mil para evitar R$ 6 mil. A empresa instala faixas e barreiras, gasta R$ 18 mil e reduz o dano esperado de R$ 48 mil para R$ 12 mil.

## O erro de comparar o pacote inteiro
Veja o que acontece se o fornecedor oferecer as três medidas juntas por R$ 58 mil. A queda total do dano é de R$ 42 mil. O diretor compara, conclui que segurança dá prejuízo e recusa tudo. Rejeitou, sem perceber, as barreiras que rendiam mais do que custavam.

O erro inverso também existe. Se as faixas viessem em um pacote com um item de R$ 12 mil que evita só R$ 2 mil, o conjunto custaria R$ 16 mil e evitaria R$ 20 mil. Pareceria bom, com a parte barata escondendo a ruim. Battesini (2020) trata desse problema na literatura jurídica: a pergunta correta é sobre a **próxima** unidade de cuidado. O total engana. Vale para grades, para horas de treinamento e para número de vigias.

{grafico}

O Gráfico 1 soma o que se gasta e o que ainda se arrisca. A linha cai até a segunda medida, chega a R$ 30 mil e sobe para R$ 64 mil na terceira. O ponto mais baixo é a resposta. Repare que ele não elimina o acidente: restam 2% de chance, e a empresa precisa de seguro e de um plano para o dia em que acontecer.

AD

## Quando o sensor passa a valer a pena
Os números são frágeis, e convém forçá-los. Se o gerente errou e a chance é a metade em todas as linhas, faixas e barreiras evitam R$ 9 mil cada uma. As faixas continuam compensando. As barreiras, por R$ 14 mil, deixam de compensar. Uma estimativa ruim de P mudou a decisão sobre a medida do meio.

Agora mude L. Os R$ 600 mil supõem um ferido que se recupera. Com uma morte, pensão, dano moral e obra parada levam a conta a milhões, como mostra o exemplo do [limite do seguro de responsabilidade civil](/artigos/seguro-de-responsabilidade-civil-empresarial-qual-limite/). Os sensores, que baixam a chance em um ponto percentual, passam a compensar quando o dano supera R$ 4 milhões. Um atropelamento com duas vítimas chega perto disso.

Daí sai uma orientação prática. Quando o dano possível é pequeno e repetido, invista em medir P, contando os quase acidentes. Quando pode ser uma vida, calcule com o L mais alto que for plausível.

O seguro também confunde a conta. Ele diminui o L que a empresa paga, e o corredor continua igual para quem anda nele. Use na fórmula o dano inteiro, incluindo o que cairia sobre a vítima. Quem usa só a franquia conclui que não precisa prevenir nada.

## Por que ter feito a conta não livra a empresa
No Brasil, a fórmula ajuda a decidir e pouco ajuda a se defender. O Código Civil manda indenizar mesmo sem culpa quando a atividade cria risco habitual para os outros (Brasil, 2002, art. 927, parágrafo único), e o Código de Defesa do Consumidor faz o mesmo com o serviço defeituoso (Brasil, 1990, art. 14). Nesses casos, provar que o sensor custava R$ 40 mil não muda o dever de pagar. Segundo Battesini (2020), os juízes brasileiros não aplicam a fórmula de modo expresso.

Ela pode aparecer de forma indireta. Quando a culpa da empresa é muito pequena perto do dano, o juiz pode reduzir a indenização (Brasil, 2002, art. 944, parágrafo único), e quando a vítima também errou, a gravidade das duas culpas é comparada (art. 945). Um registro de que a empresa estudou as medidas e adotou as que faziam sentido conta a favor dela nessas horas.

Existe ainda um piso. O que as normas de segurança do trabalho exigem é obrigatório, com ou sem retorno. A conta começa depois do mínimo legal, para escolher o que fazer além dele. Um documento interno dizendo que a empresa deixou de cumprir a norma porque “não compensava” seria a pior prova possível.

## Prevenir dá retorno fora do papel?
Um estudo publicado em 2012 na revista Science aproveitou um sorteio. A agência de segurança do trabalho da Califórnia inspecionava parte das empresas ao acaso, e os autores compararam cerca de oitocentas delas. As inspecionadas tiveram 9,4% menos acidentes e 26% menos gasto com tratamento e salários de afastados, sem perda de empregos que se pudesse detectar (Blanding, 2012).

O sorteio dá força ao resultado, porque as empresas dos dois grupos eram parecidas em porte e setor. Mesmo assim, ele mede o efeito de uma fiscalização na Califórnia. O de comprar barreiras no seu galpão pode ser outro. O que se aproveita é a direção: corrigir falhas conhecidas pode reduzir acidentes sem encolher a empresa. Outro experimento, com fábricas sorteadas para receber orientação, está em [prática de gestão e produtividade](/artigos/pratica-de-gestao-produtividade-estudo-fabricas/).

## A planilha de uma linha por medida
Escolha um risco e reúna três pessoas que conhecem o local. Conte os quase acidentes dos últimos doze meses. Estime a chance de hoje e a chance depois de cada medida, em faixas, por exemplo “entre 4% e 8%”. Calcule o dano com a pior hipótese plausível. Ponha uma medida por linha, da mais barata para a mais cara, e refaça a conta com a metade da chance.

O que passar nas duas versões entra no orçamento deste mês. O que passar só em uma precisa de mais informação antes da decisão. Guarde a folha com data e responsáveis, e revise quando houver um quase acidente novo, troca de equipamento ou aumento de movimento. Para riscos à saúde mental no trabalho, há exigência própria, explicada em [NR-1 e riscos psicossociais](/artigos/nr-1-riscos-psicossociais-o-que-a-empresa-precisa-fazer/).
''',
    graficos=[
        {'titulo': 'O custo total é menor com duas medidas do que com nenhuma ou com três', 'sub': 'Gasto com prevenção mais dano esperado, em R$ mil por ano', 'x': 'Medidas instaladas', 'esq': 42, 'eixo_x': [0, 1, 2, 3], 'eixo_y': [0, 20, 40, 60, 80], 'rot': ('{}', 'R$ {} mil'), 'fonte': 'elaboração própria, com os dados da Tabela 1.', 'linhas': [('Prevenção mais dano esperado', 'l', [(0, 48), (1, 34), (2, 30), (3, 64)], [(0, 48, (12, -8, 'start')), (2, 30, (0, 22, 'middle')), (3, 64, (-8, -8, 'end'))]), ('Só o dano esperado', 'r', [(0, 48), (1, 30), (2, 12), (3, 6)], [(3, 6, (-4, -10, 'end'))])]},
    ],
    refs=["BATTESINI, E. Incremental Learned Hand standard, degrees of negligence and allocation of damages. **Economic Analysis of Law Review**, v. 11, n. 1, p. 48-79, 2020. Disponível em: <https://portalrevistas.ucb.br/index.php/ealr/article/download/11602/7108/55250>. Acesso em: 31 dez. 2026.", "BLANDING, M. OSHA inspections: protecting employees or killing jobs? **HBS Working Knowledge**, 21 maio 2012. Apresenta o estudo de Levine, Toffel e Johnson publicado na Science. Disponível em: <https://www.library.hbs.edu/working-knowledge/osha-inspections-protecting-employees-or-killing-jobs>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei nº 8.078, de 11 de setembro de 1990**. Dispõe sobre a proteção do consumidor. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei nº 10.406, de 10 de janeiro de 2002**. Institui o Código Civil. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm>. Acesso em: 31 dez. 2026.", "ESTADOS UNIDOS. Court of Appeals, Second Circuit. **United States v. Carroll Towing Co.** 159 F.2d 169, 1947. Disponível em: <https://sites.oxy.edu/whitney/xaccess/ec357/cases/tort/unitedstates_v_carrolltowing.htm>. Acesso em: 31 dez. 2026."],
    pitch='Qual medida de segurança comprar primeiro? Nós montamos a conta com a sua equipe e deixamos a decisão registrada.',
    msg='Olá! Li o artigo sobre a fórmula de Learned Hand e quero aplicar a conta a um risco da minha empresa.',
    chamada='Você escolhe um risco e conta o que já aconteceu, e recebe a planilha das medidas, a ordem de investimento e o registro da decisão.',
    faq=[
        ('De onde tiro a probabilidade se nunca houve acidente?', 'Dos quase acidentes. Peça à equipe que anote por três meses cada freada, tropeço ou desvio no local. Se há vinte sustos por ano e a experiência do setor sugere um acidente grave a cada trezentos, a chance fica perto de 7% ao ano. Estatísticas da seguradora, do sindicato e do próprio fabricante do equipamento ajudam a calibrar. Trabalhe com faixa, mínima e máxima, e veja se a decisão muda dentro dela. Quando não muda, a precisão do número deixa de importar, e já dá para decidir.'),
        ('Dá para usar a conta em riscos que não são físicos?', 'Dá, sempre que houver chance, dano e custo de evitar. Segunda assinatura em pagamentos, cópia de segurança do sistema, revisão de contrato antes de assinar e checagem de crédito de cliente novo cabem na mesma tabela. Uma empresa que perde R$ 40 mil em um golpe com 10% de chance por ano tem R$ 4 mil de dano esperado. Se a confirmação por telefone derruba a chance para 2% e custa R$ 800 em tempo da equipe, ela evita R$ 3.200 e compensa. Evite usá-la para justificar descumprimento de lei.'),
        ('A fórmula não coloca preço na vida das pessoas?', 'Essa crítica é antiga e séria. A conta usa valores de indenização, que são o que a Justiça consegue pagar, e não o que uma vida vale para a família. Por isso, trate o resultado como piso: se a prevenção compensa até com o valor da indenização, não resta desculpa para adiar. Quando o risco é de morte e a medida quase empata, instale. A decisão contrária precisaria ser explicada a alguém que perdeu um parente, e essa é uma boa forma de testar qualquer planilha de segurança.'),
        ('O registro da conta pode ser usado contra mim?', 'Pode, se mostrar que a empresa conhecia um risco alto, tinha solução barata e nada fez. O documento apenas revela a decisão que foi tomada, e uma decisão ruim aparece também em e-mails e testemunhos. Escreva para decidir, com data, participantes, medidas avaliadas e prazo de instalação. Se alguma medida ficar para depois, registre o motivo e a proteção provisória. A ausência de qualquer registro também pesa: sugere que ninguém examinou um perigo que todos viam no corredor.'),
        ('Quem paga pela prevenção em obra ou serviço terceirizado?', 'Quem controla o local decide melhor, e o contrato distribui o custo. A empresa que contrata pode responder pelo acidente do terceirizado, conforme o caso, e não deve supor que o problema seja só do prestador. Faça a tabela em conjunto antes do início, com uma linha para cada medida, quem compra, quem instala e quem fiscaliza. Medidas que servem a todos, como barreira e sinalização, costumam ficar com o dono do espaço. Equipamento de proteção individual e treinamento, com o empregador de cada equipe.'),
    ],
    fontes=[],
    leia=['seguro-de-responsabilidade-civil-empresarial-qual-limite', 'nr-1-riscos-psicossociais-o-que-a-empresa-precisa-fazer', 'pratica-de-gestao-produtividade-estudo-fabricas'],
    casos=[
        ('Tenho uma lista de melhorias e pouco dinheiro', 'Colocamos cada medida em uma linha, com custo e dano evitado, testamos a conta com números piores e entregamos a ordem de compra com justificativa.', 'Olá! Li o artigo sobre a fórmula de Hand. Tenho uma lista de medidas de segurança e quero saber por onde começar.'),
        ('Já aconteceu um acidente na empresa', 'Reunimos o que era conhecido antes, as medidas possíveis e o que foi adotado, para organizar a defesa e escolher as correções que evitam a repetição.', 'Olá! Li o artigo sobre a fórmula de Hand. Tivemos um acidente e quero organizar a prova e as correções.'),
        ('Quero decidir melhor sobre riscos', 'Criamos com a diretoria um modelo de uma página para riscos físicos, de contrato e de pagamento, com faixas de chance e um responsável por revisão.', 'Olá! Li o artigo sobre a fórmula de Hand e quero um modelo de decisão de risco para a minha empresa.'),
    ],
    venda={'h': 'R$ 18 mil em prevenção derrubam R$ 36 mil de dano esperado', 'abre': 'A empresa do exemplo quase recusou as barreiras porque alguém ofereceu tudo em um pacote de R$ 58 mil. Separar as medidas mudou a decisão. Fazemos essa separação com os riscos da sua operação, em uma reunião com quem conhece o local, e deixamos o registro pronto:', 'faz': ['montamos a planilha de medidas, com custo, chance e dano evitado;', 'conferimos o que é obrigação legal e o que é escolha da empresa;', 'registramos a decisão, com prazo, responsável e data de revisão.'], 'manda': 'Você envia a descrição do risco, os acidentes e sustos do último ano e os orçamentos que já recebeu.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre a fórmula de Learned Hand e quero aplicar a conta na minha empresa.'},
)
TEMA = 'economia-e-comportamento'
OUTROS_TEMAS = ['clientes-e-responsabilidade']
SUBTEMA = 'como-a-empresa-decide'
AREA = 'gestao-administrativa-e-processos'
ANCORA = 'Fórmula de Learned Hand: até quanto vale gastar para evitar um acidente'
CONVITE = ('Qual medida de segurança comprar primeiro? Montamos a conta com a sua equipe.', None)
CAPA = ("consult", lambda c: f'<g filter="url(#sh)"><rect x="592" y="120" width="16" height="370" rx="8" fill="url(#gold)"/><rect x="490" y="480" width="220" height="22" rx="11" fill="url(#gold)"/><rect x="300" y="150" width="600" height="16" rx="8" fill="url(#gold)"/><circle cx="600" cy="130" r="24" fill="url(#gold)"/><path d="M310 160 V250 M890 160 V250" stroke="{c.GOLD}" stroke-width="6"/></g>{c.coin(310, 335, 92, "B", fs=100)}{c.coin(890, 335, 92, "P×L", fill="url(#cream)", fs=62)}')
