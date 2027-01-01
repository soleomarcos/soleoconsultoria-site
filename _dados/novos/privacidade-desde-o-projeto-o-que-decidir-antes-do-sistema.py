# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='privacidade-desde-o-projeto-o-que-decidir-antes-do-sistema',
    data='2027-02-22',
    chip=('contratos', 'LGPD'),
    crumb='Privacidade desde o projeto',
    title='Privacidade desde o projeto: o que decidir antes do sistema',
    h1='Privacidade desde o projeto: as sete decisões que custam pouco antes do sistema e muito depois',
    desc='Uma imobiliária alemã foi multada porque o arquivo dela não sabia apagar. Veja as sete decisões a tomar antes de contratar um sistema e quanto elas poupam.',
    alt='Projeto de sistema desenhado em papel e marca de conferido',
    llms='Privacidade desde o projeto (privacy by design, Ann Cavoukian) aplicada à compra de sistemas por pequenas e médias empresas: sete princípios traduzidos em decisões, conta do botão de exclusão (R$ 2.400 no projeto, R$ 22.500 dois anos depois), caso Deutsche Wohnen e estudo de Bednar et al. (2019). LGPD arts. 46 e 49.',
    curta='antes de assinar, decida quais campos o sistema terá, quem vê cada um, quando o dado se apaga e como ele sai em caso de troca. A decisão que mais poupa é a da exclusão: pedida no projeto, custa horas; pedida depois, vira outro projeto. Peça que o fornecedor mostre o botão funcionando.',
    corpo='''
## Um arquivo que não sabia apagar
Em 2019, a autoridade de dados de Berlim multou a Deutsche Wohnen, dona de milhares de apartamentos alugados, em 14,5 milhões de euros. Ninguém tinha invadido nada. O problema era o sistema de arquivo: comprovantes de renda e documentos de inquilinos ficavam lá sem um jeito de eliminar o que já não servia.

Sete anos depois, em junho de 2026, a Justiça confirmou a infração e reduziu o valor para cerca de 900 mil euros. Pesou a favor da empresa ter gasto mais de 4 milhões na troca do sistema antes de a lei europeia valer (Latham & Watkins, 2026). A notícia não diz se ainda cabe recurso. O projeto de correção, a multa e sete anos de processo nasceram de uma pergunta que faltou na compra: como se apaga?

## A ideia canadense que entrou na lei brasileira
Ann Cavoukian, que chefiou a autoridade de privacidade de Ontário, deu nome à prática de resolver a privacidade no desenho do produto: *privacy by design*. Ela a resumiu em sete princípios, entre eles o de que a coleta deve ficar no mínimo estrito (Cavoukian, [2009]).

A Lei Geral de Proteção de Dados (LGPD) adotou a lógica. As medidas de segurança valem desde a concepção do produto ou serviço até a execução (Brasil, 2018, art. 46, § 2º), e os sistemas precisam ser estruturados para cumprir os princípios da lei (art. 49). Isso alcança quem compra pronto: a empresa escolhe os campos, os acessos e os prazos, mesmo sem escrever uma linha de código.

## Sete princípios viram sete perguntas ao fornecedor
TAB|O que cada princípio pede na compra de um sistema|elaboração própria, com base em Cavoukian ([2009]) e Brasil (2018)
| Princípio | Pergunta na reunião | Decisão a registrar |
| Prevenir | O que acontece se um notebook for roubado? | Senha em duas etapas e arquivo cifrado |
| Privacidade como padrão | Quais campos já vêm marcados? | Tudo opcional nasce desligado |
| Embutida no desenho | Posso tirar um campo? | Lista final de campos, com motivo |
| Ganho dos dois lados | O relatório funciona sem o nome? | Relatórios por código ou faixa |
| Ciclo completo | Como se apaga, e em quanto tempo sai da cópia? | Prazo por tipo de dado |
| Transparência | Quem abriu esta ficha ontem? | Registro de acesso ligado |
| Respeito à pessoa | Como entrego ou corrijo os dados dela? | Exportação por pessoa |

O quarto princípio da Tabela 1 costuma surpreender. Cavoukian recusa a troca de privacidade por funcionalidade: o bom desenho entrega as duas. O dono de uma escola quer saber quais turmas perdem mais alunos. Consegue isso com turma, idade por faixa e data de saída. Nome e telefone não mudam o resultado e só aumentam o estrago de uma planilha esquecida.

O terceiro tem efeito imediato. Se a ficha de matrícula traz 30 campos e a escola usa 18, sobram 12. Com 5.000 alunos, são 60.000 respostas que alguém digita, corrige e protege sem nenhum uso. Tirar o campo antes do lançamento leva um minuto. Depois, alguém vai dizer que o relatório da diretoria depende dele, e a discussão dura semanas.

## Quanto custa o botão de exclusão
Uma rede de escolas de idiomas vai encomendar o sistema de matrículas. Alguém propõe a função de apagar o aluno depois do prazo. Os valores abaixo são hipóteses nossas, para mostrar o raciocínio: hora técnica de R$ 150 e hora administrativa de R$ 30.

TAB|A mesma função, antes e depois de o sistema entrar em uso|elaboração própria, com valores hipotéticos
| Etapa | No projeto | Dois anos depois |
| Levantar onde o dado está | incluído | 40 h × R$ 150 = R$ 6.000 |
| Programar | 16 h × R$ 150 = R$ 2.400 | 60 h × R$ 150 = R$ 9.000 |
| Testar sem quebrar o resto | incluído | 30 h × R$ 150 = R$ 4.500 |
| Revisar 1.500 fichas à mão, 4 minutos cada | não há | 100 h × R$ 30 = R$ 3.000 |
| Total | R$ 2.400 | R$ 22.500 |

GRAF|Gráfico 1 – Adiar a função multiplica o custo por nove|Custo da função de exclusão, em R$|contas da Tabela 2
: Pedida no projeto = 2400 | 2.400
: Pedida dois anos depois = 22500 | 22.500 | *

A função custaria R$ 2.400 no projeto e R$ 22.500 dois anos depois. O Gráfico 1 responde à objeção mais comum, a de que talvez a função nunca seja usada. Pelas contas, ela se paga se a chance de precisar dela for maior que 10,7% (2.400 ÷ 22.500). Como a lei manda eliminar o dado quando a finalidade acaba (Brasil, 2018, arts. 15 e 16), a necessidade virá, e só a data é incerta.

E se o sistema for descartável, usado por três meses em um evento? Aí o botão não compensa: apagar a base inteira no fim custa menos do que programar qualquer botão. O projeto deve trazer essa data de encerramento, com responsável.

AD

## Por que o programador não faz isso sozinho
Três pesquisadores entrevistaram em profundidade seis engenheiros experientes sobre privacidade no trabalho deles. Apareceu uma distância entre o que a lei espera e o que eles sentem como tarefa própria: muitos viam o tema como responsabilidade de outra pessoa e relatavam pouco controle e pouca autonomia para decidir (Bednar; Spiekermann; Langheinrich, 2019). Seis entrevistas não medem uma profissão. Explicam, porém, uma cena conhecida: o cliente supõe que o sistema “já vem com LGPD”, o técnico supõe que o cliente pediria, e ninguém pergunta.

A consequência é prática. O pedido precisa constar da proposta, com critério de aceite. “Adequado à LGPD” não dá para testar. “O usuário com perfil de gerente apaga um aluno, e o nome dele some da busca, do relatório e, em 35 dias, da cópia de segurança” dá.

## Em sistema pronto, a margem é menor
No software por assinatura, a pequena empresa não muda o código. Ainda escolhe campos, perfis de acesso, prazo de guarda e fornecedor. Se ele não mostra a exclusão nem a exportação, considere isso como defeito do produto e compare com outro. A lei não exige o sistema mais caro. Ela leva em conta a natureza dos dados, as características do uso e a tecnologia disponível (Brasil, 2018, art. 46, § 1º). Falta norma da agência que detalhe o que é suficiente em cada porte, e a decisão registrada é a melhor defesa enquanto isso.

## Antes de assinar
Reserve uma hora com três pessoas: quem atende o cliente, quem cuida das contas e quem conhece o sistema atual. Cada campo precisa de alguém que diga para que ele serve. Campo sem defensor sai da lista. Dessa conversa saem os cinco passos:

1. Liste os campos e risque os que não têm uso em 12 meses.
2. Defina prazo para cada tipo de dado e peça a exclusão automática.
3. Escreva de três a cinco testes de aceite, como o do parágrafo sobre o gerente.
4. Assista à demonstração da exclusão e da exportação com uma ficha fictícia.
5. Ponha no contrato a devolução dos dados na saída e o prazo para o fornecedor apagar.

Guarde a lista com a proposta assinada. Ela é a prova de que a privacidade entrou no projeto. Se o sistema já roda há anos, comece pelo campo que ninguém usa. Para os prazos, veja [dados de funcionários](/artigos/dados-de-funcionarios-o-que-guardar-e-por-quanto-tempo-lgpd/) e [apagar ou anonimizar](/artigos/apagar-ou-anonimizar-dados-de-clientes-lgpd/). Para o contrato, [quem responde pelo vazamento](/artigos/lgpd-fornecedor-contrato-quem-responde-vazamento/).
''',
    refs=["BEDNAR, K.; SPIEKERMANN, S.; LANGHEINRICH, M. Engineering privacy by design: are engineers ready to live up to the challenge? **The Information Society**, v. 35, n. 3, p. 122-142, 2019. Disponível em: <https://arxiv.org/abs/2006.04579>. Acesso em: 1 jan. 2027.","BRASIL. **Lei nº 13.709, de 14 de agosto de 2018**. Lei Geral de Proteção de Dados Pessoais. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>. Acesso em: 31 dez. 2026.","CAVOUKIAN, A. **Privacy by design**: the 7 foundational principles. Implementation and mapping of fair information practices. Toronto: Information and Privacy Commissioner of Ontario, [2009]. Disponível em: <https://student.cs.uwaterloo.ca/~cs492/papers/7foundationalprinciples_longer.pdf>. Acesso em: 1 jan. 2027.","LATHAM & WATKINS. **Landgericht Berlin I hebt DSGVO-Millionen-Bußgeld weitgehend auf**. Berlim, 9 jun. 2026. Disponível em: <https://www.lw.com/de/news/2026/06/landgericht-berlin-i-hebt-dsgvo-millionen-bussgeld-weitgehend-auf-mit-signalwirkung-fur-ki>. Acesso em: 1 jan. 2027."],
    pitch='Na conta do artigo, a função de exclusão custa R$ 2.400 no projeto e R$ 22.500 dois anos depois.',
    msg='Olá! Li o artigo sobre privacidade desde o projeto e vou contratar um sistema para a minha empresa.',
    chamada='Você envia a proposta do sistema, e devolvemos a lista de campos, prazos e testes que devem entrar no contrato.',
    faq=[
        ('O que é privacidade desde o projeto?', 'É decidir a proteção dos dados enquanto o produto, o sistema ou o formulário ainda está sendo desenhado. A expressão foi difundida por Ann Cavoukian, ex-comissária de privacidade de Ontário, no Canadá, em sete princípios. No Brasil, a LGPD manda observar as medidas de segurança desde a fase de concepção até a execução (Brasil, 2018, art. 46, § 2º). Para quem compra sistema, a tradução é simples: definir campos, acessos, prazos e forma de exclusão antes de assinar, e pedir que o fornecedor mostre cada coisa funcionando em uma ficha de teste.'),
        ('Comprei um sistema pronto. A responsabilidade é do fornecedor?', 'Ela se divide. O fornecedor responde pela segurança do que entrega e pelo que faz com os dados. A empresa decide quais informações pedir, quem acessa e por quanto tempo ficam, e responde por essas escolhas diante do cliente. Por isso o contrato precisa dizer onde os dados ficam, quem pode vê-los, como ocorre o aviso em caso de incidente e em que prazo tudo é devolvido ou apagado na saída. Peça também a lista de empresas que o fornecedor contrata, porque os dados costumam passar por mais de uma.'),
        ('Preciso de relatório de impacto para contratar um sistema?', 'Nem todo sistema pede. O relatório faz sentido quando o uso traz risco alto, como dado de saúde, biometria, crianças ou acompanhamento em larga escala, e a agência pode solicitá-lo. Para um cadastro simples de clientes, a lista de campos com motivo, prazo e acesso costuma ser suficiente e serve de ponto de partida caso o relatório venha a ser pedido. Se houver dúvida, faça a lista primeiro: ela mostra em meia hora se existe dado sensível ou uso que o cliente não espera, e aí a decisão fica fácil.'),
        ('Meu sistema já está em uso. Ainda adianta?', 'Adianta, e o começo é barato. Oculte os campos que ninguém preencheu ou consultou no último ano, reveja quem tem acesso e desligue usuários antigos. Depois peça ao fornecedor um orçamento da exclusão por prazo, com a lista dos lugares onde o dado aparece, inclusive relatórios e cópias. Enquanto a função não chega, marque uma rodada manual por semestre, com ata. Na próxima renovação do contrato, a exclusão e a exportação entram como condição para continuar. Comparar o preço da mudança com o da troca de sistema ajuda na conversa.'),
    ],
    fontes=[],
    leia=['apagar-ou-anonimizar-dados-de-clientes-lgpd','lgpd-fornecedor-contrato-quem-responde-vazamento','dados-de-funcionarios-o-que-guardar-e-por-quanto-tempo-lgpd'],
    casos=[
        ('Vou encomendar um sistema ou aplicativo', 'É a hora mais barata de decidir. Lemos a proposta, cortamos campos sem uso e escrevemos os testes de exclusão, acesso e exportação que o técnico precisa cumprir.', 'Olá! Li o artigo sobre privacidade desde o projeto. Vou encomendar um sistema e quero revisar a proposta.'),
        ('Uso sistema por assinatura', 'O código não muda, mas as escolhas são suas. Conferimos campos, perfis, prazos e contrato, e listamos o que pedir ao fornecedor na renovação.', 'Olá! Li o artigo sobre privacidade desde o projeto. Uso um sistema por assinatura e quero rever as configurações.'),
        ('Desenvolvo software para outras empresas', 'Cliente grande já pergunta por exclusão e registro de acesso. Organizamos a resposta padrão, o contrato e a lista de testes que você mostra na venda.', 'Olá! Li o artigo sobre privacidade desde o projeto. Desenvolvo software e quero me preparar para essas perguntas.'),
    ],
    venda={'h':'R$ 2.400 agora ou R$ 22.500 depois: a escolha é feita na proposta','abre':'A proposta do fornecedor fala de telas e de preço, e quase nunca diz como o dado sai. Nós lemos o documento antes da assinatura e sentamos com quem vai usar o sistema para decidir o que ele precisa saber e por quanto tempo. O resultado vai anexado ao contrato:','faz':['a lista de campos, com motivo, acesso e prazo de cada um;','os testes de aceite para exclusão, exportação e registro de acesso;','as cláusulas de devolução e eliminação dos dados na saída.'],'manda':'Envie a proposta que você recebeu, mesmo que ainda esteja em negociação.','prazo':None,'msg':'Olá! Li o artigo sobre privacidade desde o projeto e quero revisar a proposta de um sistema.'},
)
TEMA = 'marca-software-e-dados'
OUTROS_TEMAS = []
SUBTEMA = 'dados-e-lgpd'
AREA = 'lgpd-e-compliance'
ANCORA = 'Privacidade desde o projeto'
CONVITE = ('Está para assinar a proposta de um sistema? Envie o documento, e apontamos o que falta sobre os dados.', None)
CAPA = ("contratos", lambda c: f'{c.doc(300, 150, 240, 330, 6)}{c.doc(560, 150, 240, 330, 6)}{c._check(840, 430, 54)}')
