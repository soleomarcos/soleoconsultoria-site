# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='reuniao-premortem-antes-do-projeto',
    data='2027-01-22',
    chip=('consult', 'Gestão'),
    crumb='Reunião de premortem',
    title='Premortem: a reunião que procura a falha antes do projeto',
    h1='Premortem: a reunião de 45 minutos que supõe o fracasso do projeto antes de ele começar',
    desc='A equipe imagina que o projeto já deu errado e escreve os motivos. Veja o roteiro, o que os testes comprovaram e a conta de quando a hora se paga.',
    alt='Equipe em reunião ao lado de um calendário de projeto',
    llms='premortem em projetos: roteiro de Gary Klein (2007), testes de Peabody (2017) e de Keysor, Wojtyna e Veinott (2020), leitura crítica de Collins sobre o número de 30%, conta de custo da reunião contra perda evitada e exemplo de troca do sistema de notas antes de 1º de março de 2027.',
    curta='o premortem ajuda a encontrar mais motivos de falha e reduz o excesso de confiança da equipe, conforme os testes feitos até aqui. Nenhum dos estudos que lemos mediu se os projetos atrasam menos. Como a reunião custa pouco, ela se paga com uma chance pequena de evitar um problema: no exemplo, 6%. Só funciona se cada motivo grave sair da sala com responsável e data.',
    corpo='''
## “Estamos em abril, e a troca do sistema foi um desastre”
Ainda é janeiro. Uma distribuidora de peças vai trocar o sistema que emite notas antes de 1º de março, quando a cobrança da CBS, o novo tributo federal sobre o consumo, está marcada para começar ([decisão do STF que ainda depende do plenário](/artigos/adiamento-reforma-tributaria-cbs-ibs-marco-2027/)). A gerente reúne seis pessoas e faz um pedido estranho: “imaginem que já é abril e que deu tudo errado. Escrevam por quê”.

Em dez minutos aparece o que ninguém tinha dito nas reuniões anteriores. O cadastro tem produto repetido. A pessoa que sabe configurar a impressora de etiquetas sai de férias em fevereiro. O contador não foi avisado da data.

Essa reunião se chama premortem. O nome brinca com o exame feito depois da morte, só que ele acontece enquanto ainda há o que salvar. Vale a pena gastar a hora de seis pessoas com isso? A resposta interessa a quem vai abrir filial, trocar sistema, lançar produto ou fazer mudança que não se desfaz.

## Por que “deu errado” rende mais do que “pode dar errado”
Em uma reunião comum, apontar risco parece falta de vontade. Quando o chefe afirma que o projeto fracassou, o papel se inverte, e quem encontra o motivo mais convincente está colaborando. Os psicólogos chamam de retrospecção prospectiva essa ideia de olhar para o futuro como se já fosse passado.

Dois termos ajudam a ler os estudos. Excesso de confiança é a distância entre a certeza que a pessoa declara e a chance real de acertar. Risco é um fato que pode acontecer e atrapalhar o objetivo. O premortem tenta reduzir o primeiro e aumentar a lista do segundo.

## O roteiro, minuto a minuto
A versão abaixo segue os passos de Gary Klein (2007), que divulgou a técnica, com a divisão de tempo e as duas últimas linhas acrescentadas por nós.

TAB|Roteiro de 45 minutos para seis pessoas|elaboração própria, a partir de Klein (2007).
| Minutos | O que acontece | Quem conduz |
| 0 a 5 | O plano é lido em voz alta, com data e resultado esperado | Responsável pelo projeto |
| 5 a 7 | O condutor afirma que o projeto fracassou e diz a data de hoje no futuro | Alguém de fora do projeto |
| 7 a 17 | Cada um escreve sozinho todos os motivos que imaginar | Todos, em silêncio |
| 17 a 32 | Leitura em rodada, um motivo por vez, sem defesa nem debate | O condutor anota |
| 32 a 40 | Escolha dos três motivos mais prováveis e mais caros | Todos votam |
| 40 a 45 | Cada um dos três recebe providência, nome e data | Responsável pelo projeto |

O silêncio do terceiro passo evita que todos sigam a primeira ideia dita em voz alta. A última linha é a que mais falta na prática. Sem ela, a empresa sai com uma lista longa e o mesmo plano.

Na votação, peça duas respostas para cada motivo: é provável? Custa caro? Um problema frequente e barato, como a impressora que trava, pode esperar. Um raro e caro, como a perda do cadastro, pede cópia de segurança antes do início. Se a equipe ficar dividida, escolha o que não pode ser desfeito depois da troca. Assim, uma lista de vinte itens vira um plano de três, que cabe na semana de quem já tem outro trabalho.

## O que foi testado e o que não foi
A técnica circula com uma promessa: melhorar em 30% a capacidade de identificar motivos. Klein (2007) atribui o número a um estudo de 1989. Jason Collins foi ao original e corrige: imaginar que o fato já ocorreu aumentou em cerca de 30% a **quantidade** de motivos, e a qualidade deles não foi medida (Mitchell; Russo; Pennington, 1989 apud Collins, [2026]).

TAB|O que cada estudo mediu|Peabody (2017), Keysor, Wojtyna e Veinott (2020) e Collins ([2026]), que resume os estudos de 2010 e 2016.
| Estudo | Participantes | Resultado |
| Veinott e outros, 2010 | 178 universitários | Confiança no plano caiu cerca de duas vezes mais do que com listas de prós e contras |
| Gallop e Bischoff, 2016 | 101 gerentes de programa e engenheiros, em equipes | Mais riscos relevantes do que na tempestade de ideias |
| Peabody, 2017 | 52 cadetes em exercício de campo | Menos faltas, sem mudança no tempo |
| Peabody, 2017 | 72 pessoas em laboratório | Sem diferença segura para a pergunta “qual o pior caso?” |
| Peabody, 2017 | 82 pessoas em laboratório | Mais motivos do que a pergunta “qual o pior caso?” |
| Keysor e outros, 2020 | 43 estudantes | Mesmo efeito sobre a confiança, em grupo ou sozinho |

Dá para confiar em duas afirmações: aparecem mais motivos, e a confiança exagerada diminui. São pesquisas dos Estados Unidos, com estudantes, militares e engenheiros, medidas no fim da sessão. A pergunta que o empresário faria, se o projeto atrasa menos, continua sem resposta nelas. No único exercício cronometrado, o tempo não mudou.

AD

## Quanto a reunião precisa evitar para se pagar
Sem prova de quanto ela melhora, a saída é inverter a conta. Seis pessoas, uma hora com a preparação, a R$ 60 por hora de custo de cada uma, somam R$ 360. Na distribuidora, um dia sem emitir nota deixa de render R$ 6 mil. Dividindo um pelo outro, chega-se à chance mínima: 6%. Se, em cada 17 projetos parecidos, a reunião evitar um único dia parado, ela empata.

{grafico}

O Gráfico 1 mostra que a exigência cai depressa conforme a perda cresce. Para um projeto cujo pior problema custa R$ 1.000, a reunião teria de funcionar em mais de um terço das vezes, e não compensa. Para perdas acima de R$ 6 mil, bastam poucos acertos. A conta muda se a reunião virar rotina de três horas com doze pessoas: o custo passa a R$ 2.160, e a chance mínima, a 36%.

Na lista da distribuidora, o cadastro repetido foi o motivo mais votado. A providência foi limpar os 300 produtos mais vendidos até 12 de fevereiro, com nome de quem faria. As férias foram trocadas de mês. O contador recebeu o [quadro de campos da nota](/artigos/cbs-e-ibs-na-nota-fiscal-campos-cst/) para conferir. Nenhuma das três custou dinheiro novo.

## Quando a reunião atrapalha
Se o projeto já foi decidido e nada pode mudar, pedir motivos de fracasso só produz frustração. Se o dono está na sala e reage a cada item, as pessoas escrevem o que ele aceita ouvir; nesse caso, recolha os papéis sem nome. E, se a equipe é nova no assunto, falta experiência para imaginar a falha certa. Convide alguém que já fez, como o técnico do fornecedor ou outro cliente dele.

Há também o risco do exagero. No estudo com universitários, a confiança voltou a subir depois que o grupo criou soluções (Veinott; Klein; Wiggins, 2010 apud Collins, [2026]). Pare a reunião só com a lista, e a equipe pode desistir de um bom projeto. Termine com as providências.

O premortem não substitui a conta de prazo nem a de custo. Ele aponta o que pode acontecer. Quanto aquilo pesa é outra pergunta, tratada em [matriz de risco](/artigos/matriz-de-risco-do-projeto-quando-engana/).

## Marque para esta semana
A reunião vale o tempo quando o projeto pode causar perda bem maior do que a hora das pessoas e quando ainda é possível mudar o plano. Escolha o próximo projeto que termina antes de março, chame de quatro a seis pessoas e alguém de fora para conduzir, e siga a Tabela 1. Saia da sala com três linhas: o motivo, o nome e a data.
''',
    graficos=[
        {'titulo': 'Quanto maior a perda possível, menos a reunião precisa acertar', 'sub': 'Chance mínima de evitar o problema para a reunião de R$ 360 empatar, em %', 'x': 'Perda que a reunião pode evitar (R$)', 'esq': 40, 'eixo_x': [0, 2000, 4000, 6000, 8000, 10000, 12000], 'eixo_y': [0, 10, 20, 30, 40], 'rot': ('perda de R$ {}', '{}% de chance'), 'fonte': 'elaboração própria: R$ 360 divididos pela perda.', 'linhas': [('Chance mínima, em %', 'l', [(1000, 36), (1250, 28.8), (1500, 24), (2000, 18), (3000, 12), (4000, 9), (6000, 6), (8000, 4.5), (10000, 3.6), (12000, 3)], [(1000, 36, (11, 4, 'start')), (2000, 18, (10, -4, 'start')), (4000, 9, (6, -10, 'start')), (6000, 6, (4, -11, 'start')), (12000, 3, (0, -11, 'end'))])]},
    ],
    refs=["COLLINS, J. **The premortem**. Course notes on behavioural economics and corporate decision making. [2026]. Disponível em: <https://corporate.jcx.au/premortem>. Acesso em: 31 dez. 2026.","KEYSOR, E.; WOJTYNA, A.; VEINOTT, E. S. **Premortem**: evaluating two structured analytic techniques for group brainstorming. Pôster apresentado à Society for Judgment and Decision Making, 2020. Disponível em: <https://dlab.sauder.ubc.ca/sjdm/presentations/2020-Poster-Elizabeth-premortem-confidence-brainstorming.pdf>. Acesso em: 31 dez. 2026.","KLEIN, G. Performing a project premortem. **Harvard Business Review**, v. 85, n. 9, p. 18-19, 2007. Disponível em: <https://comprobo24.github.io/assignments/performing_a_project_premortem.pdf>. Acesso em: 31 dez. 2026.","PEABODY, M. **Improving planning**: quantitative evaluation of the premortem technique in field and laboratory settings. 2017. Dissertação (Mestrado) – Michigan Technological University, Houghton, 2017. Disponível em: <https://digitalcommons.mtu.edu/etdr/374>. Acesso em: 31 dez. 2026."],
    pitch='A reunião rende mais quando quem conduz não defende o plano nem depende do chefe. Nós conduzimos, fazemos as contas dos três riscos escolhidos e acompanhamos as providências.',
    msg='Olá! Li o artigo sobre premortem e quero fazer essa reunião antes de um projeto da minha empresa.',
    chamada='Você descreve o projeto e quem participa. Conduzimos a reunião e entregamos os três riscos mais caros com providência, responsável e data.',
    faq=[
        ('Quem deve participar?', 'De quatro a seis pessoas que vão executar ou sofrer o resultado, incluindo quem não chefia. Na troca de sistema, isso significa faturamento, estoque, atendimento, financeiro e quem cuida do cadastro. Quem está na ponta conhece o detalhe que derruba o plano, como a impressora que só uma pessoa configura. Acrescente alguém de fora, que já tenha passado por projeto parecido, para compensar a falta de experiência da equipe. Acima de oito pessoas, a rodada fica longa e parte do grupo para de escrever. Nesse caso, divida em dois grupos e junte as listas depois.'),
        ('Posso fazer sozinho, se a empresa é só minha?', 'Pode. Em um teste com 43 estudantes, o efeito sobre a confiança foi parecido entre quem trabalhou sozinho e quem trabalhou em grupo (Keysor; Wojtyna; Veinott, 2020). A amostra é pequena, então trate como indicação. Reserve vinte minutos, escreva a data futura no alto da folha e liste pelo menos dez motivos de fracasso, porque os primeiros tendem a ser os óbvios. Depois mostre a lista a quem não depende de você, como o contador ou um cliente antigo, e pergunte o que faltou.'),
        ('Em que momento do projeto fazer a reunião?', 'Depois que o plano está escrito e antes de assinar o contrato mais caro. Cedo demais, não há plano a criticar, e os motivos saem genéricos. Tarde demais, o dinheiro já está preso e a equipe defende o que decidiu. Em projeto longo, repita antes de cada etapa que não tem volta, como a mudança definitiva de sistema ou a entrega das chaves do ponto antigo. A segunda sessão é mais curta: comece pela lista da primeira e pergunte o que mudou.'),
        ('Qual a diferença para uma lista de riscos comum?', 'A lista comum pergunta o que pode acontecer, e o premortem afirma que aconteceu e pede a causa. A mudança de pergunta aumenta a quantidade de motivos, segundo o estudo de 1989 resumido por Collins ([2026]). A vantagem sobre a pergunta “qual o pior caso?” não é firme: um teste com 72 pessoas não achou diferença segura, e outro, com 82, achou mais motivos com o premortem (Peabody, 2017). Na prática, use o formato que faz sua equipe falar. O que separa uma reunião útil de uma inútil é a providência com nome e data no final.'),
        ('E se o motivo apontado for uma pessoa?', 'Transforme o nome em função e em condição. “O fulano não entrega” vira “a etapa de cadastro depende de uma pessoa que já tem trabalho integral”. Dito assim, o problema tem solução: tirar tarefas, dar apoio ou mudar a data. O condutor deve avisar, no início, que os motivos falam do projeto, e corrigir a frase na hora. Se o conflito for real e antigo, trate em conversa separada, com o gestor. Registrar crítica pessoal em ata de reunião cria problema de trabalho e não protege o projeto.'),
    ],
    fontes=[],
    leia=['matriz-de-risco-do-projeto-quando-engana','cbs-e-ibs-na-nota-fiscal-campos-cst','adiamento-reforma-tributaria-cbs-ibs-marco-2027'],
    casos=[
        ('Vou trocar o sistema antes de março', 'O sistema precisa emitir nota com os campos novos quando a cobrança da CBS começar. Conduzimos a reunião com a equipe e o fornecedor e montamos o plano, com data de teste e de volta atrás.', 'Olá! Li o artigo sobre premortem. Vou trocar o sistema da empresa antes de março e quero revisar os riscos.'),
        ('Vou abrir filial ou lançar um produto', 'Antes de assinar o ponto ou comprar estoque, reunimos quem vai operar, listamos o que derrubaria o projeto e calculamos quanto custa cada problema e cada prevenção.', 'Olá! Li o artigo sobre premortem. Vou abrir filial ou lançar produto e quero avaliar o que pode dar errado.'),
        ('O último projeto deu errado e quero entender', 'Reconstruímos datas, decisões e gastos, separamos o que era previsível e transformamos a lista em perguntas para o próximo projeto e em cláusulas para o próximo contrato.', 'Olá! Li o artigo sobre premortem. Um projeto deu errado na minha empresa e quero entender antes de começar outro.'),
    ],
    venda={'h': 'Uma reunião de R$ 360 contra um dia parado de R$ 6 mil', 'abre': 'É difícil dizer ao dono que o plano dele tem uma falha, e nenhum roteiro resolve isso sozinho. Com alguém de fora na condução, a equipe pode falar sem contrariar o chefe. Nosso trabalho cobre a reunião e o que vem depois dela:', 'faz': ['conduzimos a sessão com a sua equipe e recolhemos os motivos sem identificar quem escreveu;', 'calculamos a perda e o custo de prevenir cada um dos três riscos escolhidos;', 'acompanhamos as providências até a data e ajustamos o contrato do fornecedor, se for preciso.'], 'manda': 'Você envia o plano, a data de início e a lista de participantes. Devolvemos as três providências, com nome, prazo e custo.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre premortem e quero fazer essa reunião antes de um projeto da minha empresa.'},
)
TEMA = 'abrir-e-organizar'
OUTROS_TEMAS = []
SUBTEMA = 'projetos'
AREA = 'gestao-administrativa-e-processos'
ANCORA = 'Premortem: a reunião que procura a falha antes do projeto'
CONVITE = ('Tem um projeto para começar? Conduzimos com a sua equipe a reunião que procura a falha antes do gasto.', None)
CAPA = ("consult", lambda c: f'{c._pessoa(210, 330, .9)}{c._pessoa(370, 330, .9, "url(#gold)")}{c._pessoa(530, 330, .9)}{c._cal(760, 170, "INÍCIO", "?")}')
