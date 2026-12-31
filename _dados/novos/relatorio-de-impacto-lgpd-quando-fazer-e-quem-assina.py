# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='relatorio-de-impacto-lgpd-quando-fazer-e-quem-assina',
    data='2027-01-25',
    chip=('contratos', 'LGPD'),
    crumb='Relatório de impacto',
    title='Relatório de impacto na LGPD: quando fazer e quem assina',
    h1='Relatório de impacto na LGPD: qual projeto exige antes de começar e quem assina',
    desc='Duas perguntas mostram se o projeto é de alto risco. Veja o relatório de uma rede de academias passo a passo, com a pontuação antes e depois das medidas.',
    alt='Relatório com lista de riscos e barras que diminuem',
    llms='Relatório de impacto à proteção de dados (RIPD) na LGPD (arts. 5º, XVII, 10 e 38): critério de alto risco da Resolução CD/ANPD 2/2022, momento, responsável, revisão e envio à ANPD. Caso de uma rede de academias com reconhecimento facial, matriz de risco de 55 para 17 pontos, e comparação com o art. 35 do GDPR.',
    curta='faça o relatório antes de iniciar um projeto que junte grande volume de pessoas, ou efeito sério sobre elas, com dado sensível, menores, vigilância ou decisão automática. Quem responde por ele é a empresa que decide o uso dos dados. A lei não diz quem assina; recomendamos o responsável pelo projeto, com o parecer do encarregado.',
    corpo='''
## A catraca que reconhece 9.000 rostos
Uma rede de seis academias quer trocar o cartão pelo rosto. São 9.000 alunos, 700 deles adolescentes. O fornecedor promete instalar em duas semanas. O sócio pergunta ao advogado se falta algum papel e ouve falar, pela primeira vez, em relatório de impacto.

Vale a pena parar o projeto por causa disso? Neste caso, sim, por alguns dias. As próximas seções montam o relatório dessa academia, porque o passo a passo serve para qualquer projeto novo com dados de pessoas.

## O documento em uma frase
Relatório de Impacto à Proteção de Dados Pessoais, o RIPD, é o documento em que a empresa descreve um uso de dados que pode trazer risco às pessoas e as medidas que adotou para diminuí-lo (Brasil, 2018, art. 5º, XVII). O conteúdo mínimo tem três partes: os tipos de dados, como são coletados e protegidos, e a análise da própria empresa sobre as medidas (art. 38).

Ele se parece com o laudo de uma obra. A empresa olha o projeto no papel, acha o ponto fraco e corrige antes de gastar com a instalação.

## Duas perguntas definem o alto risco
A lei permite que a Agência Nacional de Proteção de Dados (ANPD) exija o relatório, mas não traz uma lista fechada de casos. Enquanto o regulamento próprio não sai, a ANPD orienta a usar o critério da norma sobre empresas de pequeno porte (ANPD, 2023). Ele pede a soma de uma condição de cada lado (ANPD, 2022, art. 4º).

TAB|O teste do alto risco aplicado à academia|elaboração própria, com base em ANPD (2022, art. 4º; 2023)
| Pergunta | Condições | Academia |
| 1. O alcance é grande? | Larga escala, ou efeito significativo sobre direitos das pessoas | 9.000 alunos em seis unidades: sim |
| 2. O tipo de uso é delicado? | Tecnologia nova, vigilância de área pública, decisão só automática, ou dado sensível, de criança, adolescente ou idoso | Rosto é dado sensível, e há adolescentes: sim |
| Resultado | Um sim em cada linha | Alto risco: fazer o relatório antes |

Dado sensível é o que a lei protege com mais rigor, como saúde, religião e biometria. A lista não esgota os casos: a ANPD diz que cabe à empresa avaliar outras situações (ANPD, 2023).

Mude a premissa. Um estúdio com 40 alunos adultos e a mesma catraca responde sim à segunda pergunta e, em princípio, não à primeira. O relatório deixa de ser recomendado por esse critério, embora continue exigível se a ANPD pedir. E um escritório que só faz a própria folha de 12 empregados fica longe dos dois.

## Antes de começar, e de novo quando mudar
A orientação oficial é elaborar o RIPD antes de iniciar o uso dos dados. Se o projeto já está no ar, o relatório deve ser feito assim que o alto risco for percebido (ANPD, 2023). Depois, ele é revisto quando algo muda: um novo dado, um novo fornecedor, um incidente.

O regulamento europeu tem a mesma ordem: avaliação anterior ao tratamento, consulta ao encarregado, quando houver, e revisão se o risco mudar (União Europeia, 2016, art. 35). Lá, a avaliação é obrigatória em situações listadas, entre elas o uso de dado sensível em larga escala. A academia de São Paulo e a de Madri chegariam ao mesmo documento por caminhos diferentes.

## Quem faz, quem opina, quem assina
O responsável é o controlador, ou seja, a empresa que decide o uso dos dados. O encarregado, pessoa que atende titulares e ANPD, deve de preferência ser consultado. Fornecedor e especialistas podem ajudar (ANPD, 2023). O relatório do fabricante da catraca não substitui o da academia, porque ele descreve o equipamento, e não o uso.

Sobre a assinatura, a lei silencia. Nossa sugestão tem três nomes: o responsável pelo projeto, que assume as medidas; o encarregado, que registra a opinião, inclusive se for contrária; e um sócio ou diretor, que aceita o risco que sobrou. O terceiro nome importa porque algum risco sempre sobra, e a decisão de conviver com ele é da direção.

AD

## A pontuação da academia, risco por risco
Para cada risco, dê nota de 1 a 5 à chance de acontecer e ao estrago. Multiplique. Depois escreva a medida e pontue de novo. As notas são julgamento da equipe, e o exemplo mostra o método.

TAB|Matriz de risco da catraca facial|elaboração própria. Nota = chance × estrago, de 1 a 25.
| Risco | Antes | Medida | Depois |
| Vazamento dos códigos do rosto | 3 × 5 = 15 | Código cifrado, sem guardar a foto | 1 × 5 = 5 |
| Aluno barrado por erro de leitura | 4 × 3 = 12 | Liberação na recepção, sem constrangimento | 2 × 2 = 4 |
| Uso do rosto para outra finalidade | 3 × 4 = 12 | Proibição no contrato com o fornecedor | 1 × 4 = 4 |
| Adolescente sem regra própria | 4 × 4 = 16 | Cartão como padrão para menores de 18 | 1 × 4 = 4 |
| Soma | 55 | | 17 |

O erro de leitura merece nota alta. O instituto americano de padrões testou 189 algoritmos com mais de 18 milhões de imagens e viu a taxa de falsa identificação variar de 10 a 100 vezes entre grupos de pessoas, conforme o algoritmo (Grother; Ngan; Hanaoka, 2019). Os sistemas mudaram desde então. Pergunte ao fornecedor qual é a taxa do modelo que ele vende.

GRAF|Gráfico 1 – As medidas cortam 69% da pontuação de risco|Nota de cada risco, antes e depois das medidas|elaboração própria, com os dados da Tabela 2
: Adolescentes, antes = 16 | 16 | *
: Adolescentes, depois = 4 | 4
: Vazamento, antes = 15 | 15 | *
: Vazamento, depois = 5 | 5
: Erro de leitura, antes = 12 | 12 | *
: Erro de leitura, depois = 4 | 4
: Outro uso, antes = 12 | 12 | *
: Outro uso, depois = 4 | 4

O Gráfico 1 mostra onde a medida rende mais. A soma cai de 55 para 17 pontos, e a maior queda está nos menores de idade. A nota dos adolescentes cai de 16 para 4 com uma decisão que não custa equipamento: manter o cartão para eles. O vazamento continua com 5, o maior risco final, e é ele que a direção aceita ao assinar.

A conclusão pode virar. Se a única medida possível deixasse a nota do vazamento em 15, o relatório recomendaria não instalar. Um documento que nunca pode dizer não perde a utilidade.

## Empresa pequena perde benefícios no alto risco
Há uma consequência pouco comentada. A norma da ANPD dá às empresas de pequeno porte regras mais leves, como a dispensa de indicar encarregado e prazos em dobro. Quem faz tratamento de alto risco, em regra, não aproveita esse regime (ANPD, 2022, art. 3º). Para um estúdio em crescimento, instalar o reconhecimento facial em larga escala pode custar também o fim dos prazos maiores.

O envio do relatório, por sua vez, só acontece quando a ANPD pede, e a publicação é opcional (ANPD, 2023). Guarde-o pronto. No uso apoiado em legítimo interesse, ela também pode solicitá-lo (Brasil, 2018, art. 10, § 3º).

## O que ainda não se sabe
O regulamento do RIPD está na agenda da ANPD, com consulta pública no primeiro semestre de 2027 e decisão no segundo (ANPD, 2026). O modelo e a lista de casos podem mudar.

Também falta prova de quanto o relatório protege. Iwaya e outros (2024) reuniram 45 estudos sobre avaliações de impacto na prática e encontraram só quatro com dados quantitativos. O ganho demonstrável é outro: decidir com os riscos escritos e ter o documento quando alguém pedir.

## O próximo projeto da sua empresa
Aplique as duas perguntas a cada projeto novo que use dados de pessoas: aplicativo, câmera, programa de pontos, sistema de seleção. Com dois "sim", separe alguns dias antes de assinar com o fornecedor. Se o projeto envolve o rosto ou a digital de empregados, leia [biometria no ponto e na portaria](/artigos/biometria-de-funcionario-no-ponto-e-na-portaria-lgpd/). Se depende de um sistema de terceiros, confira o contrato em [LGPD e fornecedor](/artigos/lgpd-fornecedor-contrato-quem-responde-vazamento/). E deixe o [roteiro de vazamento](/artigos/vazamento-de-dados-o-que-fazer-lgpd/) junto do relatório.
''',
    refs=["ANPD. AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS. **Relatório de Impacto à Proteção de Dados Pessoais (RIPD)**: perguntas e respostas. Brasília, DF, [2023]. Disponível em: <https://www.gov.br/anpd/pt-br/canais_atendimento/agente-de-tratamento/relatorio-de-impacto-a-protecao-de-dados-pessoais-ripd>. Acesso em: 31 dez. 2026.","ANPD. AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS. **Resolução CD/ANPD nº 2, de 27 de janeiro de 2022**. Agentes de tratamento de pequeno porte. Disponível em: <https://www.normasbrasil.com.br/norma/resolucao-2-2022_426801.html>. Acesso em: 31 dez. 2026.","ANPD. AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS. **Resolução CD/ANPD nº 37, de 21 de dezembro de 2026**. Agenda Regulatória 2027-2028. Disponível em: <https://atlaspublico.com.br/regulacao/dou/resolucao-cd-anpd-n-37-de-21-de-dezembro-de-2026-1059801>. Acesso em: 31 dez. 2026.","BRASIL. **Lei nº 13.709, de 14 de agosto de 2018**. Lei Geral de Proteção de Dados Pessoais. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>. Acesso em: 31 dez. 2026.","GROTHER, P.; NGAN, M.; HANAOKA, K. **Face recognition vendor test, part 3**: demographic effects. Gaithersburg: NIST, 2019. (NISTIR 8280). Disponível em: <https://nvlpubs.nist.gov/nistpubs/ir/2019/nist.ir.8280.pdf>. Acesso em: 31 dez. 2026.","IWAYA, L. H.; ALAQRA, A. S.; HANSEN, M.; FISCHER-HÜBNER, S. Privacy impact assessments in the wild: a scoping review. **Array**, v. 23, 100356, 2024. Resumo. Disponível em: <https://research.chalmers.se/en/publication/542076>. Acesso em: 31 dez. 2026.","UNIÃO EUROPEIA. **Regulamento (UE) 2016/679 (GDPR)**: artigo 35. 2016. Disponível em: <https://www.activemind.legal/en/legislation/gdpr/article-35/>. Acesso em: 31 dez. 2026."],
    pitch='No exemplo, as medidas levam a soma dos riscos de 55 para 17 pontos.',
    msg='Olá! Li o artigo sobre relatório de impacto e quero saber se o meu projeto precisa de um.',
    chamada='Você descreve o projeto em um parágrafo, com número de pessoas e tipos de dados, e devolvemos o teste do alto risco.',
    faq=[
        ('O relatório de impacto é obrigatório?', 'A lei permite que a ANPD determine a elaboração (Brasil, 2018, art. 38), e a orientação dela é fazê-lo sempre que o uso dos dados puder gerar alto risco (ANPD, 2023). Não existe hoje uma lista fechada de casos obrigatórios para empresas privadas. Na prática, quem espera o pedido escreve o documento às pressas, com o projeto já instalado e caro de mudar. Se o seu caso soma grande alcance com dado sensível, menores, vigilância ou decisão automática, trate o relatório como etapa do projeto. O regulamento próprio deve ser decidido no segundo semestre de 2027 (ANPD, 2026).'),
        ('Preciso de um relatório para a empresa toda?', 'Não. A recomendação é ter um por projeto ou finalidade, porque os riscos de uma catraca são diferentes dos riscos de um programa de pontos. Projetos parecidos podem ser reunidos, como a mesma catraca em seis unidades. Quando duas empresas decidem juntas, cada uma responde pelo seu documento. O registro geral das operações é outro papel: ele lista todas as atividades com dados em poucas linhas e ajuda a descobrir quais delas pedem o relatório. Comece pelo registro e marque com um sinal as linhas de alto risco.'),
        ('Quanto tempo demora e quanto escrever?', 'Depende do projeto e de quanto já se sabe sobre ele. Para um sistema único, o texto pode ter poucas páginas: descrição, dados, fundamento, riscos, medidas, opiniões e decisão. O que consome tempo é conseguir respostas do fornecedor sobre armazenamento, acesso e exclusão. Peça isso antes de assinar o contrato, quando ele ainda quer vender. Evite copiar um modelo longo e preencher tudo com "não se aplica". Um relatório curto, com notas justificadas e nome de quem assumiu cada medida, serve melhor em uma fiscalização.'),
        ('Sistema com inteligência artificial precisa de relatório?', 'Aplique as mesmas duas perguntas. Um sistema que escolhe currículos ou define limite de crédito pode afetar de forma significativa os direitos das pessoas e decidir sozinho, o que preenche os dois lados do teste. Um assistente que resume atas internas, sem dado sensível, tende a ficar fora. Verifique quais dados saem para o fornecedor, se ele os usa para treinar o sistema e quem revisa as decisões. A lei dá à pessoa o direito de pedir revisão de decisões totalmente automáticas que afetem os seus interesses (Brasil, 2018, art. 20).'),
        ('Tenho de mostrar o relatório aos clientes?', 'Não há dever geral de divulgar. A ANPD considera a publicação uma boa forma de mostrar compromisso, sem obrigar (ANPD, 2023). Uma saída é publicar um resumo com a finalidade, os dados usados e as medidas, deixando de fora detalhes de segurança e segredos do negócio. O aviso de privacidade continua necessário e tem outra função: explicar o uso a quem entrega o dado. No exemplo da academia, um cartaz na recepção com o uso do rosto e a opção do cartão informa mais do que vinte páginas na internet.'),
    ],
    fontes=[],
    leia=['lgpd-fornecedor-contrato-quem-responde-vazamento','vazamento-de-dados-o-que-fazer-lgpd','custo-de-vazamento-de-dados-brasil-2026'],
    casos=[
        ('Vou instalar um sistema novo com dados', 'Antes de assinar, aplicamos o teste do alto risco e pedimos ao fornecedor as respostas que o relatório exige. Se der dois sins, escrevemos o documento com a sua equipe.', 'Olá! Li o artigo sobre relatório de impacto. Vou instalar um sistema novo e quero saber se preciso do relatório.'),
        ('O projeto já está no ar sem relatório', 'Ainda dá tempo: a orientação é elaborar assim que o risco for percebido. Pontuamos o que existe hoje e definimos quais medidas entram primeiro.', 'Olá! Li o artigo sobre relatório de impacto. Meu projeto já está funcionando sem relatório e quero regularizar.'),
        ('A ANPD ou um cliente pediu o relatório', 'O pedido traz prazo, e o conteúdo mínimo está na lei. Reunimos as informações, escrevemos a análise e conferimos se a prática corresponde ao que será enviado.', 'Olá! Li o artigo sobre relatório de impacto. Recebi um pedido para apresentar o relatório e preciso de ajuda.'),
    ],
    venda={'h':'De 55 para 17 pontos: o que o relatório muda antes da instalação','abre':'No exemplo, a maior queda veio de manter o cartão para adolescentes, decisão que não custa equipamento e que ninguém tinha cogitado. Depois da obra pronta, a mesma mudança vira retrabalho e aditivo com o fornecedor. Nós fazemos a análise enquanto o projeto ainda está no papel:','faz':['aplicamos o teste do alto risco aos seus projetos em andamento;','escrevemos o relatório, com riscos pontuados, medidas e responsáveis;','levamos ao fornecedor as perguntas e as cláusulas que o relatório exigir.'],'manda':'Você descreve o projeto em um parágrafo, com número de pessoas e tipos de dados, e devolvemos o teste do alto risco.','prazo':None,'msg':'Olá! Li o artigo sobre relatório de impacto e quero saber se o meu projeto precisa de um.'},
)
TEMA = 'marca-software-e-dados'
OUTROS_TEMAS = ['abrir-e-organizar']
SUBTEMA = 'dados-e-lgpd'
AREA = 'lgpd-e-compliance'
ANCORA = 'Relatório de impacto: quando fazer e quem assina'
CONVITE = ('Vai instalar câmera, catraca ou aplicativo? Descreva o projeto, e aplicamos as duas perguntas com você.', None)
CAPA = ("contratos", lambda c: f'{c.doc(300, 140, 260, 350, 8)}{c._barras(660, 480, [300, 230, 150, 80], (3,), 70, 24)}')
