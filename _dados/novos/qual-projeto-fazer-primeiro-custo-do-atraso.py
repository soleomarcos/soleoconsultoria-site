# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='qual-projeto-fazer-primeiro-custo-do-atraso',
    data='2027-01-22',
    chip=('consult', 'Gestão'),
    crumb='Qual projeto fazer primeiro',
    title='Portfólio de projetos: qual fazer primeiro pelo custo',
    h1='Portfólio de projetos: a divisão que mostra qual fazer primeiro quando a equipe é uma só',
    desc='Divida o que cada projeto rende por semana pelas semanas que ele ocupa. No exemplo, trocar a ordem dos mesmos quatro projetos economizou R$ 31.300.',
    alt='Barras de tamanhos diferentes e uma página com a ordem dos projetos',
    llms='portfólio de projetos na empresa média: custo do atraso por semana dividido pela duração, regra de Smith (1956), comparação de cinco ordens para quatro projetos, efeito de tocar tudo ao mesmo tempo, notas com pesos iguais (Dawes, 1979) e pesquisa de Cooper (2006) sobre empresas sem seleção de projetos.',
    curta='comece pelo projeto que mais rende por semana de trabalho da equipe. Para achá-lo, estime quanto a empresa ganha por semana com cada um pronto e divida pelas semanas que ele leva. Faça do maior resultado para o menor, um de cada vez. Projeto com data fixada em lei fura a fila, e projeto que não se paga sai dela antes da conta.',
    corpo='''
## Quatro bons projetos e uma equipe
Uma distribuidora de alimentos com 60 funcionários aprovou quatro projetos para o ano: novo sistema de pedidos, renegociação dos fretes, loja virtual para restaurantes e troca da iluminação do galpão. Todos se pagam. A mesma equipe de três pessoas tocará todos. Na reunião de janeiro, cada diretor defende o seu, e a solução diplomática é começar os quatro juntos.

Entre as opções da mesa, foi a mais cara. O custo de cada ordem pode ser calculado antes. Este texto mostra a conta, para empresas em que a lista de ideias é maior do que a equipe.

## Quanto custa esperar uma semana
Portfólio é o conjunto de projetos que disputam as mesmas pessoas e o mesmo dinheiro. Custo do atraso é o que a empresa deixa de ganhar, ou continua a gastar, em cada semana sem o projeto pronto. Se os fretes renegociados vão poupar R$ 1.500 por semana, cada semana de espera custa R$ 1.500.

Duração, aqui, é o tempo da equipe que o projeto ocupa. Os dois números se combinam por uma razão simples: enquanto a equipe faz um projeto, todos os outros esperam. Um projeto longo na frente cobra a espera de toda a fila.

TAB|Os quatro projetos da distribuidora|elaboração própria, com valores hipotéticos. O ganho por semana é a margem nova ou a despesa que deixa de existir.
| Projeto | Semanas da equipe | Ganho por semana, depois de pronto | Ganho dividido pelas semanas |
| Renegociar os fretes | 2 | R$ 1.500 | 750 |
| Loja virtual | 8 | R$ 2.800 | 350 |
| Sistema de pedidos | 12 | R$ 3.000 | 250 |
| Trocar a iluminação | 3 | R$ 600 | 200 |

A última coluna é a que ordena. O sistema de pedidos tem o maior ganho e fica em terceiro, porque prende a equipe por três meses. Os fretes, o segundo menor ganho, vêm primeiro.

## As cinco ordens, em dinheiro
Para comparar, multiplique o ganho semanal de cada projeto pela semana em que ele termina e some. Na ordem da divisão, os fretes acabam na semana 2 e custaram R$ 3.000 de espera. A loja acaba na semana 10 e custou R$ 28.000. O sistema, na 22, custou R$ 66.000. A iluminação, na 25, custou R$ 15.000. Total: R$ 112.000.

GRAF|Gráfico 1 – Custo da espera em cada ordem|Soma do que a empresa deixa de ganhar até os quatro projetos ficarem prontos, em R$|elaboração própria, com os dados da Tabela 1 e uma equipe só.
: Todos ao mesmo tempo = 152400 | R$ 152.400
: Ordem em que foram pedidos = 143300 | R$ 143.300
: Maior ganho primeiro = 140000 | R$ 140.000
: Mais curto primeiro = 117400 | R$ 117.400
: Ganho dividido pelas semanas = 112000 | R$ 112.000 | *

Os quatro projetos terminam na mesma semana 25 em todas as opções. O trabalho é igual, a equipe é igual, e a diferença entre a ordem dos pedidos e a melhor chega a R$ 31.300. Testamos as 24 ordens possíveis em sequência, e nenhuma fica abaixo de R$ 112.000.

Começar tudo junto perde R$ 40.400. Com a atenção dividida em quatro, os fretes só acabam na semana 8, a iluminação na 11, a loja na 21 e o sistema na 25. Ninguém ganhou nada com isso, e a conta ainda supõe que trocar de assunto não consome tempo.

## Uma regra de 1956
A divisão não é novidade de aplicativo. Wayne Smith demonstrou, em 1956, que ordenar tarefas pelo peso dividido pela duração dá o menor custo total de espera quando há um só recurso (Smith, 1956; Baker; Trietsch, [2019]). Em desenvolvimento de produtos, a conta ganhou o apelido de CD3, sigla em inglês para custo do atraso dividido pela duração (Emergn, 2013).

A demonstração cabe em dois projetos vizinhos. Se eles trocam de lugar, um passa a esperar a duração do outro. A troca só compensa quando o ganho do que sobe, multiplicado pela duração do que desce, supera o inverso. É a comparação entre as duas divisões.

Vale para três condições: uma equipe, projetos independentes e ganho semanal constante. Quando uma delas falha, a ordem precisa de ajuste.

AD

## O que muda a ordem
**O ganho estimado estava errado.** O sistema de pedidos passaria à frente da loja virtual se rendesse mais de R$ 4.200 por semana, que é 350 multiplicado por 12. Como a estimativa é de R$ 3.000, o erro teria de ser de 40%. Já entre o sistema e a iluminação a folga é menor. Discuta o número só onde ele pode trocar posições.

**Há uma data que não se mexe.** Adequar a nota fiscal ao imposto novo não disputa lugar: tem prazo, e o custo de perder é parar de vender. Reserve a equipe para esse projeto primeiro e ordene os demais no tempo que sobra.

**Um projeto depende do outro.** Se a loja virtual só funciona com o sistema de pedidos pronto, os dois viram um projeto de 20 semanas e R$ 5.800, com divisão de 290. Continuam atrás dos fretes e à frente da iluminação.

**O projeto pode ser cortado.** Se a parte do sistema que controla o estoque rende R$ 2.000 e leva quatro semanas, sua divisão é 500, e ela sobe para o segundo lugar. Dividir projeto grande é a forma mais barata de melhorar o portfólio.

## Quando o ganho não cabe em reais
Treinar a equipe ou melhorar o atendimento também disputa lugar, e forçar um valor em reais pode dar falsa precisão. Nesse caso, use três ou quatro critérios com nota de 0 a 10 e pesos iguais, e divida a soma pelas semanas.

Parece simples demais, e há prova a favor. Robyn Dawes (1979) comparou três formas de prever o desempenho de estudantes de pós-graduação da Universidade de Illinois. A correlação entre previsão e resultado, medida em que 1 é acerto perfeito, foi de 0,33 para o julgamento de avaliadores, 0,60 para a soma de critérios com pesos iguais e 0,69 para a fórmula com pesos ótimos. A soma simples ficou perto da fórmula e longe do palpite. O caso é de seleção de alunos, e não de projetos, mas o problema tem a mesma forma: juntar informações diferentes sem se deixar levar por uma.

## A pergunta que vem antes da fila
A ordem não diz se o projeto merece ser feito, e o próprio manual da Emergn faz essa ressalva. Antes, compare o ganho de cada um com o custo e retire quem não se paga. Robert Cooper (2006) relata que quase 80% das empresas não tinham um sistema de seleção de projetos em funcionamento e que 44% dos projetos de produtos novos ficavam abaixo da meta de lucro. Os números são de pesquisas da América do Norte com desenvolvimento de produtos, de duas décadas atrás. Servem como sinal de que aprovar é mais comum do que escolher.

Projeto financiado pede mais uma coluna. Se a loja virtual exige R$ 100 mil de empréstimo, os juros do período reduzem o ganho semanal. Veja a conta em [financiamento ou capital de giro](/artigos/financiamento-ou-capital-de-giro-custo-total/). E, se dois sócios discordam da ordem, a decisão por números precisa estar prevista no [acordo de sócios](/artigos/acordo-de-socios-o-que-incluir/).

## A lista de segunda-feira
Faça primeiro o projeto com maior ganho por semana de equipe e só comece o seguinte quando ele terminar. Escreva os projetos em andamento, pergunte de cada um quanto rende por semana e quantas semanas faltam, e divida. Use as semanas que **faltam**, porque as já gastas não voltam. O que ficar em último lugar pode ser suspenso hoje, com data para voltar à fila. Se a dúvida for encerrar de vez, a conta é a do [custo afundado](/artigos/encerrar-projeto-custo-afundado/).
''',
    graficos=[],
    refs=["BAKER, K. R.; TRIETSCH, D. **Research notes for chapter 2**: principles of sequencing and scheduling. 2. ed. Hanover: Dartmouth College, [2019]. Disponível em: <https://faculty.tuck.dartmouth.edu/images/uploads/faculty/principles-sequencing-scheduling-2e/Notes2e2.pdf>. Acesso em: 31 dez. 2026.","COOPER, R. G. Winning at new products: pathways to profitable innovation. In: PMI RESEARCH CONFERENCE, 2006. **Proceedings** [...]. Newtown Square: PMI, 2006. Disponível em: <https://www.pmi.org/learning/library/winning-new-product-development-projects-8049>. Acesso em: 31 dez. 2026.","DAWES, R. M. The robust beauty of improper linear models in decision making. **American Psychologist**, v. 34, n. 7, p. 571-582, 1979. Disponível em: <https://www.cmu.edu/dietrich/sds/docs/dawes/the-robust-beauty-of-improper-linear-models-in-decision-making.pdf>. Acesso em: 31 dez. 2026.","EMERGN. **CD3**: cost of delay divided by duration. Technique Library, 2013. Disponível em: <https://scotentsd.github.io/agile/files/VFQ-Technique-Library-CD3.pdf>. Acesso em: 31 dez. 2026.","SMITH, W. E. Various optimizers for single-stage production. **Naval Research Logistics Quarterly**, v. 3, n. 1-2, p. 59-66, 1956. Disponível em: <https://econpapers.repec.org/RePEc:wly:navlog:v:3:y:1956:i:1-2:p:59-66>. Acesso em: 31 dez. 2026."],
    pitch='Sem conta, a fila de projetos segue quem insiste mais. Nós levamos os números de cada um, calculamos a ordem e mostramos aos sócios quanto custa mudá-la.',
    msg='Olá! Li o artigo sobre qual projeto fazer primeiro e quero ordenar os projetos da minha empresa.',
    chamada='Você envia a lista de projetos com o ganho esperado e o tempo da equipe, e recebe a ordem, com o custo de cada alternativa.',
    faq=[
        ('Como estimo o ganho por semana de um projeto?', 'Comece pelo que muda no caixa. Se o projeto reduz despesa, divida a economia do ano por 52. Se aumenta venda, use a margem depois de impostos, produto e frete, nunca o faturamento. Se evita perda, multiplique o valor da perda pela frequência com que ocorre. Escreva a premissa ao lado do número, para que alguém possa contestar. Não busque precisão: a divisão só precisa ser boa o bastante para separar 750 de 350. Refine apenas quando dois projetos ficarem próximos e a troca entre eles fizer diferença relevante.'),
        ('Posso tocar dois projetos se tenho duas equipes?', 'Sim. A regra vale para cada equipe que trabalha separada. Distribua os projetos pela ordem da divisão: o primeiro vai para uma equipe, o segundo para a outra, e quem terminar pega o próximo da lista. Com mais de uma equipe, essa distribuição dá um bom resultado, mas nem sempre o melhor possível, então vale testar algumas trocas. Confira se as equipes são mesmo separadas. É comum haver uma pessoa que decide ou configura tudo nas duas, e então a fila real é a dela.'),
        ('Os projetos já começaram. Devo parar algum?', 'Refaça a divisão com o que falta. Um projeto que levava 12 semanas e está na décima só precisa de duas, e sua posição sobe muito: R$ 3.000 divididos por 2 dão 1.500. Em geral, vale terminar o que está perto do fim e suspender o que mal começou. Considere o custo de parar, como contrato de fornecedor e material que estraga. Ao suspender, registre onde parou e o que falta, para que a retomada não consuma o tempo que a ordem nova economizou.'),
        ('O diretor quer o projeto dele primeiro. O que faço?', 'Mostre o custo da preferência, sem discutir a qualidade do projeto. No exemplo, atender à ordem dos pedidos custa R$ 31.300 a mais do que a melhor ordem. Pode haver motivo para pagar isso, como um cliente grande que depende daquela entrega. Nesse caso, o motivo tem valor, e ele deve entrar no ganho semanal do projeto, com a premissa escrita. O que muda é a conversa: em vez de disputar importância, os diretores discutem se o ganho é de R$ 3.000 ou de R$ 4.200.'),
        ('Com que frequência refaço a lista?', 'A cada projeto concluído e quando entrar um pedido novo com ganho alto. Refazer toda semana cria troca de prioridade e desperdiça preparação. Entre uma revisão e outra, vale uma regra: pedido novo só interrompe o projeto em andamento se tiver data legal ou se a divisão dele for bem maior do que a do projeto atual, calculada com as semanas que faltam. Guarde as versões da lista. Depois de um ano, compare o ganho previsto com o obtido e corrija os próximos números com essa diferença.'),
    ],
    fontes=[],
    leia=['financiamento-ou-capital-de-giro-custo-total','pratica-de-gestao-produtividade-estudo-fabricas','encerrar-projeto-custo-afundado'],
    casos=[
        ('Temos projetos demais e nada termina', 'Levantamos o ganho e as semanas que faltam em cada projeto, calculamos a ordem e indicamos o que suspender agora, com data para voltar e o custo de cada escolha.', 'Olá! Li o artigo sobre a ordem dos projetos. Temos muitos projetos abertos e nada termina.'),
        ('Os sócios não concordam sobre a prioridade', 'A conta mostra quanto custa cada preferência. Preparamos o comparativo para a reunião e, se for o caso, incluímos no acordo de sócios a forma de aprovar e ordenar projetos.', 'Olá! Li o artigo sobre a ordem dos projetos. Os sócios não concordam sobre o que fazer primeiro.'),
        ('Vou definir os projetos do ano', 'Separamos o que é obrigatório por lei, retiramos o que não se paga e ordenamos o restante pelo ganho por semana, já com o efeito de juros e de caixa em cada um.', 'Olá! Li o artigo sobre a ordem dos projetos. Quero definir os projetos deste ano com critério.'),
    ],
    venda={'h': 'A mesma equipe, os mesmos projetos e R$ 31.300 de diferença', 'abre': 'Na distribuidora do exemplo, nenhum projeto mudou. Mudou a fila. O trabalho está em obter ganhos que os diretores aceitem como verdadeiros, e é aí que alguém sem projeto próprio na disputa ajuda. Entramos com a conta e com a reunião em que ela é decidida:', 'faz': ['levantamos com cada área o ganho por semana e o tempo real da equipe;', 'calculamos a ordem, testamos os números duvidosos e apontamos o que suspender;', 'conduzimos a reunião de decisão e registramos a regra para os próximos pedidos.'], 'manda': 'Você envia a lista de projetos, mesmo incompleta. Devolvemos a tabela com a ordem e o custo de cada alternativa.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre qual projeto fazer primeiro e quero ordenar os projetos da minha empresa.'},
)
TEMA = 'abrir-e-organizar'
OUTROS_TEMAS = []
SUBTEMA = 'projetos'
AREA = 'gestao-administrativa-e-processos'
ANCORA = 'Portfólio de projetos: qual fazer primeiro com uma equipe só'
CONVITE = ('Tem mais projetos do que equipe? Envie a lista, e calculamos com você qual vem primeiro.', None)
CAPA = ("consult", lambda c: f'{c._barras(210, 510, [360, 250, 180, 120], (0,), 100, 28)}{c.doc(790, 150, 250, 350, 8)}')
