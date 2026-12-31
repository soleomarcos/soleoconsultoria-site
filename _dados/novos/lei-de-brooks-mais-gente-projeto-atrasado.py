# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='lei-de-brooks-mais-gente-projeto-atrasado',
    data='2027-01-22',
    chip=('consult', 'Gestão'),
    crumb='Mais gente no projeto atrasado',
    title='Lei de Brooks: mais gente no projeto atrasado resolve?',
    h1='Lei de Brooks: colocar mais gente no projeto atrasado ajuda ou atrasa mais? A conta das semanas que faltam',
    desc='Quem chega precisa aprender e ocupa quem já sabe. Veja a conta: com menos de quatro semanas de trabalho pela frente, contratar atrasou a entrega do exemplo.',
    alt='Equipe de quatro pessoas recebendo dois novos integrantes',
    llms='lei de Brooks (The Mythical Man-Month, 1975): por que aumentar a equipe de um projeto atrasado pode atrasar mais, experimento de Staats, Milkman e Fox (2012) com duplas e quartetos, crítica de McConnell (1999), conta do ponto de equilíbrio em semanas e comparação com hora extra (CLT, art. 59) e corte de escopo.',
    curta='depende de quanto falta. Gente nova passa um tempo aprendendo, ocupa quem ensina e aumenta as conversas necessárias. Se o trabalho que resta é maior do que essa perda, reforçar a equipe adianta a entrega. Se é menor, atrasa. No exemplo deste artigo, o limite fica em quase quatro semanas. Abaixo dele, cortar parte da entrega ou fazer hora extra por pouco tempo funciona melhor.',
    corpo='''
## “Contrata mais dois e termina logo”
O novo sistema de pedidos de uma distribuidora devia entrar em operação no dia 1º. Faltam 600 horas de trabalho e a equipe tem quatro pessoas. O dono oferece a solução que resolveria uma mudança de estoque: mais gente. A responsável pelo projeto responde que isso vai atrasar ainda mais, e a conversa vira questão de confiança.

Os dois podem ter razão, e a diferença entre eles cabe em uma conta. Este texto mostra a origem do argumento dela, o que os experimentos encontraram e como calcular o caso da sua empresa antes de abrir a vaga.

## O que Fred Brooks viu na IBM
Frederick Brooks dirigiu um dos maiores projetos de programação dos anos 1960 e escreveu a frase que ficou conhecida como lei de Brooks: “Adding manpower to a late software project makes it later” (Brooks, 1975, p. 25), ou, em tradução nossa, “acrescentar pessoas a um projeto de software atrasado o atrasa mais”.

Três custos explicam a frase. O primeiro é o aprendizado: quem chega ainda não produz. O segundo é o ensino: alguém da equipe para de produzir para explicar. O terceiro é a comunicação, que cresce mais depressa do que a equipe. Quatro pessoas formam 6 pares que precisam se entender. Seis formam 15. Dez formam 45.

O argumento vale para tarefas que dependem umas das outras. Descarregar um caminhão se divide bem, e o dobro de gente leva perto da metade do tempo. Decidir como o pedido, o estoque e a nota conversam entre si não se divide. Brooks usou a comparação da gravidez: leva nove meses, não importa quantas mulheres sejam designadas (Brooks, 1975, p. 17).

## Duplas e quartetos montando Lego
Bradley Staats, Katherine Milkman e Craig Fox sortearam alunos de um curso para executivos em 34 duplas e 33 quartetos e mediram o trabalho para montar a mesma figura de Lego. A medida era a soma dos minutos de todos, com limite de meia hora no relógio.

TAB|Trabalho e tempo para montar a mesma figura|Staats, Milkman e Fox (2012, Tabela 1). O tempo de relógio foi calculado por nós, dividindo o trabalho somado pelo número de pessoas.
| Medida | Equipes de duas pessoas | Equipes de quatro pessoas |
| Trabalho somado, em minutos | 36,3 | 52,6 |
| Tempo de relógio, em minutos | 18,2 | 13,2 |
| Trabalho somado previsto por quem não participou | 22,9 | 30,1 |

O quarteto terminou antes, com 28% menos tempo, mas gastou 45% mais trabalho. Há textos na internet que dizem que os quartetos demoraram mais no relógio, mas a tabela do estudo mostra o contrário. A última linha traz a parte mais útil para quem aprova orçamento: as pessoas consultadas sabiam que o grupo maior gastaria mais e, mesmo assim, erraram por mais no grupo maior.

Repare no que o experimento não tinha: ninguém chegou no meio. Todos começaram juntos e aprenderam ao mesmo tempo. No projeto atrasado, some a isso o custo de ensinar.

## A conta da distribuidora
Faltam 600 horas. Cada pessoa rende 30 horas úteis por semana, então as quatro fazem 120 horas e terminam em cinco semanas. O que acontece com mais duas?

Nas duas primeiras semanas, os novos aprendem, e cada um ocupa 10 horas semanais de um colega. Há ainda nove pares a mais para conversar. Se cada par gasta uma hora por semana de cada lado, são 18 horas. A equipe passa a render 82 horas por semana, menos do que antes. Da terceira semana em diante, seis pessoas rendem 162 horas.

O prazo cai de 5 para 4,7 semanas: um dia e meio de ganho. As duas contratações, a R$ 50 por hora, custam R$ 18.765 no período.

{grafico}

O Gráfico 1 mostra o que acontece com outros tamanhos de trabalho. Com 360 horas pela frente, a equipe original terminaria em três semanas, e a reforçada termina um dia depois, tendo gasto R$ 12.840 a mais. As linhas se cruzam em 457 horas, ou 3,8 semanas da equipe atual. Quanto mais cedo o reforço chega, mais tempo ele tem para se pagar.

AD

## Cinco saídas para o mesmo atraso
TAB|O que fazer com 600 horas pela frente e quatro pessoas na equipe|elaboração própria, com as premissas do texto e custo de R$ 50 por hora. A hora extra usa R$ 75 e não inclui reflexos em férias e 13º nem queda de rendimento.
| Opção | Prazo, em semanas | Custo a mais |
| Manter a equipe e avisar a nova data | 5,0 | R$ 0 |
| Contratar duas pessoas que ainda vão aprender | 4,7 | R$ 18.765 |
| Trazer duas pessoas que já conhecem o sistema | 3,7 | R$ 14.815 |
| Duas horas extras por dia para os quatro | 3,75 | R$ 11.250 |
| Adiar 20% das funções para depois da estreia | 4,0 | R$ 0 |

O que encarece a contratação é o aprendizado. Quem já trabalhou com aquele sistema, como um ex-funcionário ou a equipe do próprio fornecedor, encurta o prazo de verdade. E a opção sem custo, entregar primeiro o que a operação usa no dia 1º, ganha uma semana.

## Hora extra tem limite na lei e no corpo
A jornada pode ser acrescida de até duas horas por dia, por acordo individual, convenção ou acordo coletivo, com pagamento pelo menos 50% maior (Brasil, 1943, art. 59). Quatro pessoas somam assim 40 horas por semana. A conta da Tabela 2 supõe a mesma produção na décima hora de trabalho. Quanto mais semanas durar o esforço, menos provável é essa hipótese, por isso trate a hora extra como saída curta e com data para terminar.

Trazer alguém como prestador também pede cuidado. Se a pessoa cumpre horário, recebe ordens e trabalha só para você, o contrato pode ser tratado como emprego. O assunto está em [contratar PJ sem vínculo de emprego](/artigos/contratar-pj-sem-vinculo-de-emprego/) e em [terceirização e responsabilidade da contratante](/artigos/terceirizacao-quando-a-contratante-responde/).

## O que os críticos de Brooks dizem
O próprio Brooks chamou a frase de simplificação exagerada. Steve McConnell (1999) lista três objeções. O projeto “atrasado” costuma estar muito mais longe do fim do que se admite, e então há tempo para o reforço se pagar. O efeito pertence à fase final. E o custo de treino usado no exemplo de Brooks, para ele, é exagerado.

Nossa conta concorda com a primeira objeção: quanto mais trabalho falta, melhor para o reforço. A dificuldade está em saber quanto falta. Veja em [por que os prazos estouram](/artigos/falacia-do-planejamento-prazo-de-projeto/) como corrigir essa estimativa. Uma simulação de projetos de software estimou que troca, chegada e adaptação de pessoal podem elevar custo e prazo em cerca de 40% a 60% (Abdel-Hamid, 1989). O número sai de um modelo de computador, sem medição em empresas, mas indica que a rotatividade merece linha própria no plano.

## Antes de abrir a vaga, meça o que falta
Reforçar a equipe adianta o projeto quando o trabalho restante dura mais do que o tempo de aprender e ensinar. Peça à responsável três números: horas que faltam, semanas até um novato render e horas de quem vai ensinar. Se faltar menos de um mês, corte escopo ou traga quem já conhece o serviço. Se faltarem três, contrate agora, porque cada semana de espera aproxima você do lado errado do gráfico.
''',
    graficos=[
        {'titulo': 'Com menos de 457 horas pela frente, o reforço atrasa', 'sub': 'Dias úteis até terminar, conforme as horas de trabalho que faltam', 'x': 'Horas de trabalho que faltam', 'esq': 40, 'eixo_x': [120, 240, 360, 480, 600, 720, 840], 'eixo_y': [0, 5, 10, 15, 20, 25, 30, 35], 'rot': ('{} horas', '{} dias úteis'), 'fonte': 'elaboração própria. Equipe de quatro pessoas a 30 horas úteis por semana; dois novatos com duas semanas de aprendizado.', 'linhas': [('Quatro pessoas', 'l', [(120, 5), (840, 35)], [(360, 15, (10, 14, 'start')), (840, 35, (-10, 0, 'end'))]), ('Quatro mais duas novas', 'r', [(120, 7.3), (164, 10), (840, 30.9)], [(360, 16, (-4, -10, 'end')), (840, 30.9, (0, 20, 'end'))])]},
    ],
    refs=["ABDEL-HAMID, T. K. A study of staff turnover, acquisition, and assimilation and their impact on software development cost and schedule. **Journal of Management Information Systems**, v. 6, n. 1, p. 21-40, 1989. Disponível em: <https://jmis-web.org/articles/2>. Acesso em: 31 dez. 2026.","BRASIL. **Decreto-lei nº 5.452, de 1º de maio de 1943**. Consolidação das Leis do Trabalho. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452.htm>. Acesso em: 31 dez. 2026.","BROOKS, F. P. **The mythical man-month**: essays on software engineering. Reading: Addison-Wesley, 1975. Capítulo 2. Disponível em: <https://courses.cs.duke.edu/compsci408/fall16/readings/mythical_man_month.pdf>. Acesso em: 31 dez. 2026.","McCONNELL, S. **Brooks’ law repealed?** Nov./dez. 1999. Disponível em: <https://stevemcconnell.com/articles/brooks-law-repealed/>. Acesso em: 31 dez. 2026.","STAATS, B. R.; MILKMAN, K. L.; FOX, C. R. The team scaling fallacy: underestimating the declining efficiency of larger teams. **Organizational Behavior and Human Decision Processes**, v. 118, n. 2, p. 132-142, 2012. Disponível em: <https://faculty.wharton.upenn.edu/wp-content/uploads/2012/05/OBHDP_2012b.pdf>. Acesso em: 31 dez. 2026."],
    pitch='Contratar no fim do projeto é uma das decisões mais caras tomadas sem conta. Nós medimos o que falta, comparamos as saídas e deixamos o contrato do reforço pronto.',
    msg='Olá! Li o artigo sobre mais gente no projeto atrasado e quero avaliar o prazo de um projeto da minha empresa.',
    chamada='Você envia o cronograma, a equipe e o que falta entregar, e recebe a comparação entre reforçar, cortar escopo e mudar a data.',
    faq=[
        ('A lei de Brooks vale fora da tecnologia?', 'Vale onde o trabalho exige aprender o contexto e combinar partes: implantação de sistema, projeto de arquitetura, preparação de auditoria, desenvolvimento de produto. Perde força onde a tarefa se divide em pedaços iguais, como inventário, embalagem ou digitação de cadastro. Um mesmo projeto tem os dois tipos. Na troca de sistema da distribuidora, revisar 9 mil produtos pode receber dez pessoas de uma vez, enquanto definir a regra de desconto continua com duas. Separe a lista de tarefas nesses dois grupos antes de decidir, e coloque o reforço só no primeiro.'),
        ('Como descubro quanto tempo um novato leva para render?', 'Use as últimas contratações para função parecida e pergunte ao gestor em que semana a pessoa passou a entregar sem ajuda. Depois meça o custo de quem ensina, anotando por uma semana as horas gastas com dúvidas. Dois cuidados encurtam esse período: tarefas descritas por escrito e um único responsável por tirar dúvidas. Se nenhuma contratação serve de comparação, teste a conta com duas, quatro e seis semanas. Se a decisão muda entre elas, trate o reforço como aposta.'),
        ('E se eu contratar por prazo curto só para o projeto?', 'O prazo curto não reduz o aprendizado, apenas limita a despesa. A pessoa chega, aprende, rende por pouco tempo e sai levando o que aprendeu. Funciona para o trabalho divisível e para quem já domina a ferramenta. Quanto à forma, há contrato por prazo determinado, trabalho temporário por empresa registrada e prestação de serviços, cada um com condições próprias. A escolha errada pode gerar cobrança de vínculo e de verbas depois. Defina primeiro a tarefa e a duração, e só então o tipo de contrato que as comporta.'),
        ('O cliente exige a data original. O que ofereço?', 'Ofereça uma entrega menor na data combinada e o restante em um segundo prazo por escrito. No exemplo, adiar 20% das funções economiza uma semana sem nenhum gasto. A conversa anda melhor quando você mostra a lista do que fica pronto e pergunta o que o cliente usa no primeiro dia. Registre a mudança em aditivo, com as duas datas e o efeito sobre a multa por atraso, se houver. Se nada puder ser adiado, compare o custo da multa com o do reforço antes de escolher.'),
        ('Trocar o responsável pelo projeto acelera?', 'Raramente no curto prazo, porque o substituto também precisa aprender, e o cargo é justamente o que concentra mais informação. A troca faz sentido quando o responsável esconde atraso, não decide ou perdeu a confiança da equipe. Nesse caso, planeje a passagem: duas semanas com os dois juntos, uma lista das decisões pendentes e uma data nova anunciada pelo substituto. Se o problema for falta de tempo do responsável, tirar dele as tarefas de rotina custa menos do que trocá-lo e devolve horas na mesma semana.'),
    ],
    fontes=[],
    leia=['contratar-pj-sem-vinculo-de-emprego','terceirizacao-quando-a-contratante-responde','trabalho-hibrido-estudo-1612-funcionarios'],
    casos=[
        ('O projeto atrasou e pensam em contratar', 'Se faltam poucas semanas, o reforço pode atrasar mais. Medimos o trabalho restante e o tempo de aprendizado e mostramos se compensa contratar, cortar escopo ou mudar a data.', 'Olá! Li o artigo sobre a lei de Brooks. Meu projeto atrasou e quero saber se vale contratar mais gente.'),
        ('Vou trazer um prestador para ajudar a terminar', 'Quem já conhece o serviço encurta o prazo, mas o contrato precisa refletir a rotina real. Definimos tarefa, duração, entrega e pagamento sem criar risco de vínculo.', 'Olá! Li o artigo sobre a lei de Brooks. Vou contratar um prestador para terminar o projeto e quero o contrato certo.'),
        ('A equipe já está fazendo hora extra', 'A lei limita o acréscimo a duas horas por dia, com adicional. Conferimos os registros, calculamos o custo com os reflexos e montamos um plano de saída com data para acabar.', 'Olá! Li o artigo sobre a lei de Brooks. Minha equipe está fazendo hora extra no projeto e quero regularizar.'),
    ],
    venda={'h': 'R$ 18.765 em contratações para adiantar o projeto um dia e meio', 'abre': 'No exemplo, o reforço quase não muda a data, e adiar uma parte da entrega ganha uma semana sem custo. A diferença só aparece para quem mede o trabalho que falta, e o fornecedor ou a equipe nem sempre têm interesse em dizer esse número. Nós levantamos a informação e comparamos as saídas:', 'faz': ['medimos as horas que faltam por tarefa e separamos o que pode ser dividido;', 'calculamos prazo e custo de reforçar, fazer hora extra, cortar escopo ou mudar a data;', 'preparamos o contrato do reforço ou o aditivo com a nova entrega para o cliente.'], 'manda': 'Você envia o cronograma e a lista do que falta. Devolvemos a comparação com os seus números e a recomendação para a próxima semana.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre mais gente no projeto atrasado e quero avaliar o prazo de um projeto da minha empresa.'},
)
TEMA = 'abrir-e-organizar'
OUTROS_TEMAS = ['equipe-e-trabalho']
SUBTEMA = 'projetos'
AREA = 'gestao-administrativa-e-processos'
ANCORA = 'Lei de Brooks: quando mais gente atrasa o projeto'
CONVITE = ('Quantas semanas faltam no seu projeto? Envie o cronograma, e verificamos se contratar ajuda ou atrasa.', None)
CAPA = ("consult", lambda c: f'{c._pessoa(210, 340, .85)}{c._pessoa(340, 340, .85)}{c._pessoa(470, 340, .85)}{c._pessoa(600, 340, .85)}{c._txt(712, 345, "+", 110, c.GOLD)}{c._pessoa(830, 340, .85, "url(#gold)")}{c._pessoa(960, 340, .85, "url(#gold)")}')
