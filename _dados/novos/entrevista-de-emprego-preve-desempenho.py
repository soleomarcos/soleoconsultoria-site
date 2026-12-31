# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='entrevista-de-emprego-preve-desempenho',
    data='2027-01-29',
    chip=('rt', 'Equipe'),
    crumb='Entrevista e desempenho',
    title='Entrevista de emprego prevê desempenho? Só com roteiro',
    h1='Entrevista de emprego prevê desempenho? O que muda quando todos respondem às mesmas perguntas',
    desc='Conversa livre acerta pouco: roteiro igual para todos mais que dobra a previsão. Veja a conta para cinco candidatos e um modelo de quatro perguntas.',
    alt='Duas pessoas ao lado de uma folha com notas de entrevista',
    llms='validade da entrevista de emprego: Sackett e outros (2022) reviram Schmidt e Hunter (1998), entrevista estruturada 0,42 e livre 0,19, amostra de trabalho 0,33, prova de conhecimento 0,40, anos de experiência 0,07; Dana, Dawes e Peterson (2013) e as respostas ao acaso; simulação para cinco candidatos; roteiro com notas; Lei 9.029/1995, CLT arts. 373-A e 442-A e LGPD.',
    curta='prevê pouco quando é conversa livre e bem mais quando segue um roteiro com as mesmas perguntas e notas definidas antes. Na revisão mais recente, a ligação com o desempenho é de 0,19 na entrevista livre e de 0,42 na estruturada, em uma escala em que 1 seria acerto perfeito. Escolhendo entre cinco candidatos, a chance de contratar alguém acima da média passa de 59% para 70%.',
    corpo='''
## “Gostei dele nos primeiros cinco minutos”
Uma distribuidora procurava um comprador. O dono conversou quarenta minutos com cada um de cinco candidatos. Com um falou de futebol, com outro de fornecedores, com a terceira da mudança de cidade. Escolheu o primeiro, que era simpático e respondia rápido. Seis meses depois, o estoque estava cheio do que não vendia.

O dono acha que teve azar. A pesquisa sobre seleção sugere outra explicação: ele fez cinco entrevistas diferentes e comparou as impressões que cada uma deixou. A pergunta que interessa a quem contrata, sobretudo em empresa sem departamento de pessoal, é o que muda na previsão quando a conversa ganha estrutura.

## O que significa prever
Os estudos comparam a nota que a pessoa teve na seleção com o desempenho medido depois, no trabalho. O resultado é um número chamado **validade**, de 0 a 1. Zero é sorteio. Um seria acertar a ordem de todos os candidatos.

**Entrevista estruturada** é a que fixa, antes de receber o primeiro candidato, as perguntas, a ordem e o que vale nota alta ou baixa em cada resposta. **Entrevista livre** é a conversa que segue o interesse do momento. Entre as duas há graus: um roteiro sem notas já é meia estrutura.

## A régua foi corrigida em 2022
Por mais de vinte anos, consultorias citaram uma tabela publicada em 1998 por Frank Schmidt e John Hunter. Paul Sackett e colegas reviram as contas e concluíram que uma correção estatística havia sido usada em excesso, o que inflava os números. Quase tudo caiu, e a ordem mudou (Sackett et al., 2022).

TAB|Ligação entre o método de seleção e o desempenho no trabalho, de 0 a 1|Sackett et al. (2022, Tabela 3).
| Método | Estimativa de 1998 | Estimativa revista |
| Entrevista estruturada | 0,51 | 0,42 |
| Prova de conhecimento do cargo | 0,48 | 0,40 |
| Amostra de trabalho (fazer uma tarefa real) | 0,54 | 0,33 |
| Teste de capacidade cognitiva | 0,51 | 0,31 |
| Entrevista livre | 0,38 | 0,19 |
| Anos de experiência | 0,18 | 0,07 |

A entrevista estruturada passou para o primeiro lugar. A livre perdeu metade do valor que se atribuía a ela. E a última linha contraria um hábito: exigir muitos anos de experiência quase não ajuda a prever quem vai trabalhar bem. No Brasil, o empregador não pode exigir mais de seis meses de experiência na mesma atividade (Brasil, 1943, art. 442-A).

O número da entrevista estruturada também varia bastante de um estudo para outro. Em oito de cada dez situações, os autores esperam validade de pelo menos 0,18. Roteiro mal feito, portanto, pode render tão pouco quanto a conversa.

## Por que a conversa engana quem entrevista
Três pesquisadores pediram a estudantes que previssem as notas futuras de colegas. Com a ficha escolar em mãos e sem entrevista, a previsão acertava mais: ligação de 0,61 com a nota real. Depois de entrevistar, caía para 0,31. A conversa acrescentou impressões que pesaram mais do que o dado (Dana; Dawes; Peterson, 2013).

A parte mais incômoda veio de um grupo em que os entrevistados respondiam ao acaso, seguindo uma regra sorteada. Os entrevistadores não perceberam. Disseram, na mesma medida dos outros, que tinham conhecido bem a pessoa. Quem conversa constrói uma história coerente com qualquer resposta, e a história dá confiança.

O experimento foi com estudantes e notas, não com vendedores e metas. Ele explica o mecanismo. O tamanho do efeito no trabalho é o da Tabela 1.

## Cinco candidatos, uma vaga: a conta
O que é, na prática, passar de 0,19 para 0,42? Simulamos 400 mil processos com cinco candidatos cada, em que a empresa contrata sempre quem teve a maior nota.

TAB|Quem acaba contratado entre cinco candidatos, conforme o método|elaboração própria, em simulação com as validades de Sackett et al. (2022) e distribuição normal de notas e desempenho.
| Método usado para escolher | Acima da média | Entre os 20% melhores | Entre os 20% piores |
| Sorteio | 50% | 20% | 20% |
| Anos de experiência (0,07) | 53% | 22% | 18% |
| Entrevista livre (0,19) | 59% | 27% | 14% |
| Entrevista estruturada (0,42) | 70% | 35% | 8% |

{grafico}

O maior ganho está na última coluna. Com roteiro, a chance de trazer alguém entre os 20% piores cai de 14% para 8%. Em cem contratações, são seis erros graves a menos. Some o que custa [desligar quem não deu certo](/artigos/quanto-custa-demitir-um-funcionario/) e o tempo de quem treinou.

O Gráfico 1 traz o outro lado: número de candidatos também pesa. Com três pessoas e roteiro, a chance é de 64%. Com dez e conversa livre, é de 62%. Um bom roteiro com três candidatos vale o mesmo que muita divulgação e pouca pergunta.

AD

## Um roteiro para comprador, em quatro perguntas
O órgão que cuida do pessoal do governo americano resume a técnica em dois pontos: perguntas iguais para todos e notas ancoradas em exemplos do que é resposta boa ou fraca, com avaliadores que pontuam sozinhos antes de conversar (OPM, [2026]). Para a distribuidora, ficaria assim:

TAB|Roteiro comentado para uma vaga de comprador|elaboração própria, com o método descrito por OPM ([2026]).
| Pergunta igual para todos | Nota 1 | Nota 5 |
| Conte uma compra sua que encalhou. O que fez depois? | Culpa outro, sem número | Diz quantidade, prazo e o que mudou |
| O fornecedor sobe 12% e você tem 20 dias de estoque. O que faz? | Aceita ou recusa de imediato | Pergunta giro, compara oferta, negocia prazo |
| Com esta planilha, quanto você compraria do item A? | Chuta | Usa venda, prazo de entrega e saldo |
| Como avisou o chefe de um erro seu? | Diz que não erra | Conta quando avisou e com qual solução |

A terceira pergunta é uma amostra de trabalho, e reunir métodos diferentes dá mais informação do que repetir o mesmo. Dê a nota logo após cada resposta, some no fim e só então converse com o outro avaliador. Se quiser falar de futebol, deixe para depois da soma.

## O que a lei tira do roteiro
A estrutura ajuda também na defesa da empresa, porque mostra que todos foram tratados pelo mesmo critério. A lei proíbe discriminar no acesso ao emprego por sexo, origem, raça, cor, estado civil, situação familiar, deficiência e idade, entre outros motivos, com multa de dez vezes o maior salário pago (Brasil, 1995, arts. 1º e 3º). Perguntar se a candidata pretende ter filhos não prevê desempenho e cria prova contra você. Recusar alguém por gravidez ou situação familiar é vedado (Brasil, 1943, art. 373-A, II).

Currículo e notas são dados pessoais. Peça só o necessário para a vaga e diga por quanto tempo vai guardar (Brasil, 2018, art. 6º).

## Quando a estrutura não resolve
Os estudos reúnem principalmente empresas dos Estados Unidos e da Europa, com desempenho avaliado por chefes, que também erram. Em equipe de três pessoas, a convivência pesa mais do que em uma linha de produção, e uma pergunta sobre ela pode entrar no roteiro, com nota. E nenhuma seleção corrige salário fora do mercado: se só aparece um candidato, não há escolha a fazer, tema de [desemprego baixo e vaga aberta](/artigos/desemprego-baixo-dificuldade-para-contratar/).

## Escreva as perguntas antes de abrir a agenda
A entrevista prevê desempenho o bastante para valer o tempo, desde que seja a mesma para todos. Na próxima vaga, liste as três situações em que o último ocupante do cargo acertou ou errou, transforme cada uma em pergunta e defina a nota 1 e a nota 5. Leva uma hora. Depois de seis meses, compare as notas com a [avaliação de desempenho](/materiais/avaliacao-de-desempenho/) do contratado: é assim que você descobre qual pergunta funciona na sua empresa.
''',
    graficos=[
        {'titulo': 'Roteiro e número de candidatos somam', 'sub': 'Chance de contratar alguém acima da média, em %, conforme o número de candidatos', 'x': 'Candidatos entrevistados para a vaga', 'esq': 42, 'eixo_x': [3, 5, 10], 'eixo_y': [50, 55, 60, 65, 70, 75, 80], 'rot': ('{} candidatos', '{}%'), 'fonte': 'elaboração própria, em simulação com as validades de Sackett et al. (2022).', 'linhas': [('Entrevista estruturada', 'l', [(3, 64), (5, 70), (10, 75)], [(3, 64, (4, -10, 'start')), (5, 70, (0, -11, 'middle')), (10, 75, (-4, -10, 'end'))]), ('Entrevista livre', 'r', [(3, 57), (5, 59), (10, 62)], [(3, 57, (4, 18, 'start')), (5, 59, (0, 18, 'middle')), (10, 62, (-4, 18, 'end'))])]},
    ],
    refs=["BRASIL. **Decreto-lei nº 5.452, de 1º de maio de 1943**. Consolidação das Leis do Trabalho. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452.htm>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei nº 9.029, de 13 de abril de 1995**. Proíbe práticas discriminatórias na relação de trabalho. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://planalto.gov.br/ccivil_03/leis/l9029.htm>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei nº 13.709, de 14 de agosto de 2018**. Lei Geral de Proteção de Dados Pessoais. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>. Acesso em: 31 dez. 2026.", "DANA, J.; DAWES, R.; PETERSON, N. Belief in the unstructured interview: the persistence of an illusion. **Judgment and Decision Making**, v. 8, n. 5, p. 512-520, 2013. Disponível em: <https://dlab.sauder.ubc.ca/sjdm/journal/12/121130a/jdm121130a.html>. Acesso em: 31 dez. 2026.", "OPM. OFFICE OF PERSONNEL MANAGEMENT. **Structured interviews**. Washington, [2026]. Disponível em: <https://www.opm.gov/policy-data-oversight/assessment-and-selection/other-assessment-methods/structured-interviews/>. Acesso em: 31 dez. 2026.", "SACKETT, P. R. et al. Revisiting meta-analytic estimates of validity in personnel selection: addressing systematic overcorrection for restriction of range. **Journal of Applied Psychology**, v. 107, n. 11, p. 2040-2068, 2022. Disponível em: <https://www.gwern.net/doc/statistics/meta-analysis/2021-sackett.pdf>. Acesso em: 31 dez. 2026."],
    pitch='Montamos o roteiro da vaga, com perguntas, notas e o que não perguntar, e a avaliação dos primeiros noventa dias.',
    msg='Olá! Li o artigo sobre entrevista de emprego e quero montar um roteiro para a minha vaga.',
    chamada='Você descreve o cargo e o que deu errado na última contratação, e recebe o roteiro com notas.',
    faq=[
        ('Quantas perguntas a entrevista precisa ter?', 'De quatro a seis costumam caber em quarenta minutos com tempo para resposta de verdade. Mais importante do que a quantidade é que todas liguem a uma tarefa do cargo e tenham nota definida antes. Se você não sabe dizer o que seria uma resposta nota 5, troque a pergunta. Prefira pedir um caso passado ou propor uma situação concreta, porque “quais são seus defeitos?” rende resposta decorada. Reserve os dez minutos finais para o candidato perguntar, sem nota. Quem entrevista em dupla deve pontuar separado e só depois comparar.'),
        ('Teste prático pode ser cobrado do candidato sem pagar?', 'Um teste curto, com tarefa criada para a seleção, é parte do processo e não gera pagamento. O risco começa quando a empresa usa o resultado ou deixa a pessoa trabalhar na operação por um turno ou mais: isso se aproxima de serviço prestado e pode ser tratado como vínculo ou indenização. Use um exercício de até uma hora, igual para todos, com dados fictícios, e guarde a folha de notas. Para avaliar por mais tempo, registre a pessoa em contrato de experiência, que existe para isso e dura no máximo noventa dias.'),
        ('A primeira impressão não vale nada?', 'Vale pouco como previsão e muito como confiança, e essa combinação é o problema. No estudo com entrevistados que respondiam ao acaso, quem perguntava continuou achando que conhecia a pessoa (Dana; Dawes; Peterson, 2013). Para cargos em que a apresentação faz parte do trabalho, como recepção ou vendas externas, transforme a impressão em item do roteiro: clareza ao explicar, atenção ao que foi perguntado, com nota para cada um. Dessa forma ela conta uma vez só, com o peso que você escolheu.'),
        ('Teste de personalidade ajuda na escolha?', 'Pode complementar, desde que tenha base técnica e ligação com o cargo. A Tabela 1 mostra só parte dos métodos avaliados, e nenhum chega perto do acerto perfeito. Antes de pagar por um questionário, peça ao fornecedor o estudo que relaciona a nota ao desempenho em cargo parecido, no Brasil, e quem é o responsável técnico. Testes psicológicos são de uso privativo de psicólogo. E não use o resultado como corte único: some à entrevista com notas e à tarefa prática, que são mais baratas e tratam do trabalho que a pessoa vai fazer.'),
        ('Posso gravar a entrevista?', 'Pode, com aviso e motivo claro, porque voz e imagem são dados pessoais (Brasil, 2018, art. 6º). Diga antes que vai gravar, para que serve e quando será apagado, e aceite a recusa sem prejudicar o candidato. Na maior parte das vezes, a folha de notas preenchida na hora cumpre melhor a função: ocupa menos espaço, mostra o critério e evita guardar comentário fora do assunto. Conserve as notas de todos os candidatos, inclusive os recusados, pelo prazo que você informou, porque são elas que provam o tratamento igual.'),
    ],
    fontes=[],
    leia=['quanto-custa-demitir-um-funcionario', 'desemprego-baixo-dificuldade-para-contratar', 'pratica-de-gestao-produtividade-estudo-fabricas'],
    casos=[
        ('Contratei três pessoas para a mesma vaga em um ano', 'Quando a vaga repete, o erro costuma estar no que se pergunta ou no que se promete. Comparamos o que foi avaliado com o que o cargo exige e refazemos o roteiro com notas.', 'Olá! Li o artigo sobre entrevista. A mesma vaga já teve três pessoas em um ano e quero corrigir a seleção.'),
        ('Vou abrir várias vagas de uma vez', 'Em dez contratações, o método pesa mais do que a sorte. Montamos um roteiro por cargo, a folha de notas e o treino de quem vai entrevistar, antes do primeiro candidato.', 'Olá! Li o artigo sobre entrevista. Vou contratar várias pessoas e quero um roteiro por cargo.'),
        ('Um candidato recusado diz que foi discriminado', 'A defesa depende de mostrar que todos responderam ao mesmo e receberam nota pelo mesmo critério. Reunimos os registros do processo e preparamos a resposta.', 'Olá! Li o artigo sobre entrevista. Um candidato recusado alega discriminação e preciso responder.'),
    ],
    venda={'h': 'Com roteiro, a chance de contratar entre os 20% piores cai para 8%', 'abre': 'Na conversa livre, ela é de 14%, e o dono só descobre meses depois, com o treinamento pago e a rescisão pela frente. A diferença entre os dois caminhos é uma hora de preparo por vaga. Nós fazemos esse preparo com quem conhece o cargo:', 'faz': ['escrevemos o roteiro da vaga, com perguntas, tarefa prática e o que vale nota 1 e nota 5;', 'treinamos quem entrevista e tiramos do processo o que a lei não permite perguntar;', 'montamos a avaliação dos noventa dias e o contrato de experiência que a acompanha.'], 'manda': 'Envie primeiro a descrição da vaga, mesmo que seja um parágrafo, e conte por que o último saiu. Devolvemos as perguntas para a sua revisão.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre entrevista de emprego e quero montar um roteiro para a minha vaga.'},
)
TEMA = 'equipe-e-trabalho'
OUTROS_TEMAS = ['economia-e-comportamento']
SUBTEMA = 'contratar'
AREA = 'trabalhista-preventivo'
ANCORA = 'Entrevista de emprego: roteiro com notas'
CONVITE = ('Tem vaga aberta agora? Diga o cargo, e indicamos as perguntas que mais ajudam a escolher.', None)
CAPA = ("rt", lambda c: f'{c._pessoa(330, 380, 1.5)}{c._pessoa(590, 380, 1.5, "url(#gold)")}{c.doc(800, 150, 250, 340, 8)}')
