# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='politica-de-uso-de-ia-na-empresa',
    data='2027-02-11',
    chip=('consult', 'IA e equipe'),
    crumb='Política de uso de IA',
    title='Política de uso de IA na empresa: que dado não pode entrar',
    h1='Política de uso de IA na empresa: o que escrever e que dado não pode entrar',
    desc='Uma linha que diz “use com bom senso” não protege ninguém. Veja a tabela por tipo de dado, dez cláusulas prontas e a conta que mostra por que treinar.',
    alt='Figura de um documento com sinal de conferido e três moedas em cores diferentes',
    llms='política de uso de inteligência artificial na empresa: classificação do dado em quatro faixas, dez cláusulas de texto, exceções, prestadores, incidente e punição; LGPD, arts. 6º, 11, 33 e 46; CLT, art. 482; NIST AI 600-1 (2024); pesquisa SAP e Oxford Economics (2026); exemplo com 25 pessoas e 375 usos por semana.',
    curta='não entra, em ferramenta nenhuma, senha, dado de cartão e documento que o cliente proibiu por contrato. Não entra em ferramenta sem contrato com a empresa qualquer dado que identifique cliente, empregado ou negócio. O que já é público pode entrar. A política precisa dizer isso com exemplos, nomear as ferramentas aceitas, criar um caminho rápido para exceção e avisar o que fazer quando alguém errar.',
    corpo='''
## O estagiário perguntou, e ninguém soube responder
“Posso colar a planilha de vendas para ele montar o gráfico?” A pergunta chega ao gerente numa terça-feira. Ele acha que sim. A diretora, na sala ao lado, acha que não. O estagiário espera dois minutos, volta à mesa e cola.

A diferença entre as duas opiniões é o espaço de uma política. O que ela precisa dizer para que o estagiário saiba a resposta sem perguntar? Serve para a empresa de cinco pessoas e para a de quinhentas, porque o uso já começou nas duas. Em pesquisa da SAP com a Oxford Economics, 82% das empresas brasileiras disseram que empregados usam IA sem aprovação ao menos de vez em quando (Forbes Brasil, 2026).

## O que é a política e o que ela não é
**Política de uso** é a regra interna que diz quem pode usar qual ferramenta, com que dado e com que conferência. Não é a política de privacidade do site, que fala com o cliente e conta o que a empresa faz com os dados dele. As duas precisam combinar: se a [política de privacidade](/politica-de-privacidade/) diz que nada é enviado a terceiros, a equipe não pode colar cadastro em um robô.

**Ferramenta aceita** é a que tem contrato com a empresa e configuração conferida. **Dado identificável** é o que leva a uma pessoa ou a um negócio, mesmo sem nome.

Para o instituto americano de padrões NIST (2024), o tema tem quatro peças: regra de uso aceitável escrita, inventário das ferramentas, critério para relatar incidente e extensão das regras aos prestadores. O documento foi pensado para organizações de qualquer porte e não obriga ninguém no Brasil. Usamos como lista de conferência.

## A pergunta certa é sobre o dado
A lista de ferramentas proibidas envelhece em semanas. A de tarefas confunde, porque “resumir” pode ser inofensivo ou grave. O tipo de dado muda pouco.

TAB|O que entra e o que não entra, por tipo de dado|elaboração própria, com base em Brasil (2018, arts. 5º, 6º, 11, 33 e 46)
| Faixa | Exemplos | Ferramenta sem contrato | Ferramenta aceita |
| Pública | Anúncio publicado, lei, texto do site, manual do fabricante | Sim | Sim |
| Interna | Procedimento, ata sem nomes, planilha com totais por mês | Não | Sim |
| Restrita | Nome, CPF, preço negociado, contrato, salário, conversa de cliente | Não | Só na tarefa autorizada, com o mínimo |
| Vedada | Senha, cartão, laudo médico, documento com sigilo por contrato | Não | Não, salvo projeto aprovado |

A planilha do estagiário cai na segunda faixa se traz total por mês e na terceira se traz venda por cliente. Ele resolve sozinho: apaga a coluna de nomes, sobe uma faixa e usa a ferramenta aceita.

A faixa vedada é curta de propósito. Quando tudo é proibido, a equipe deixa de levar a sério o que de fato é.

## Dez cláusulas que cabem em duas páginas
TAB|Texto de partida da política, com a razão de cada cláusula|elaboração própria, a partir de NIST (2024) e Brasil (1943; 2018)
| Cláusula | Redação sugerida | Por que existe |
| 1. Alcance | “Vale para empregados, sócios, estagiários e prestadores.” | O prestador é o ponto cego mais comum |
| 2. Ferramentas | “São aceitas as do Anexo 1, com a conta da empresa.” | O anexo muda sem mexer na regra |
| 3. Dados | “Aplica-se a tabela de faixas. Na dúvida, vale a mais restrita.” | Decide sem reunião |
| 4. Limpeza | “Antes de colar, retire nomes, números e o que não for necessário.” | Cumpre o princípio da necessidade |
| 5. Decisão | “IA não decide sozinha sobre pessoa: contratar, punir, negar crédito.” | Revisão e discriminação |
| 6. Voz e imagem | “Não crie voz ou rosto de alguém sem autorização escrita.” | Direito da pessoa |
| 7. Exceção | “Pedido por mensagem a [nome], com resposta em um dia útil.” | Sem ela, a exceção acontece escondida |
| 8. Acesso | “A empresa registra o uso das contas corporativas.” | Transparência e prova |
| 9. Erro | “Avise [nome] na hora, antes de apagar.” | A prova some com a conversa |
| 10. Consequência | “Orientação, advertência e medidas maiores conforme a gravidade.” | A pena precisa ser proporcional |

A cláusula 7 é a que mais falta nos modelos prontos. Uma regra sem caminho para exceção é cumprida até a primeira pressa. Um dia útil é prazo que a empresa aguenta e que o empregado aceita esperar.

A cláusula 5 trata de um tema próprio, porque a pessoa afetada pode pedir [revisão da decisão automática](/artigos/decisao-automatica-de-credito-e-preco-direito-de-revisao/).

AD

## Quanto erro sobra com regra e com treino
Pense em 25 pessoas que usam IA 15 vezes por semana. São 375 usos. Se um em cada 50 leva dado que não devia, acontecem 7,5 por semana e 390 por ano.

Com regra lida, exemplos e ferramenta aceita, suponha que a proporção caia para um em 500. Sobram 39 por ano. O treinamento, 40 minutos para cada um, consome menos de 17 horas da empresa inteira. As proporções são hipótese nossa. Para achar a sua, peça que cada setor mostre, com voluntários, as dez últimas perguntas feitas à ferramenta e conte quantas passariam na tabela.

Repare no que o número não diz: 39 não é zero. Por isso a cláusula 9 existe. E, se um único erro puder custar o maior cliente, troque o treino por bloqueio técnico naquele setor.

O efeito desses erros aparece na resposta dos executivos brasileiros ouvidos na mesma pesquisa.

GRAF|Gráfico 1 – O que empresas brasileiras atribuem ao uso não aprovado|Em % dos líderes ouvidos no Brasil|Forbes Brasil (2026), pesquisa SAP e Oxford Economics
: Vazamento de dados ou de propriedade intelectual = 43 | 43% | *
: Vulnerabilidade de segurança = 32 | 32%
: Violação de norma = 31 | 31%

São 200 líderes no país, respondendo sobre a própria empresa, em estudo de um fornecedor de tecnologia. O Gráfico 1 mede percepção. Ainda assim, quatro em dez relatam vazamento, o que recomenda começar pela tabela de dados e deixar para depois o capítulo sobre produtividade.

## Sem ciência assinada, a punição não se sustenta
Em 2026, foi noticiada a decisão do TRT do Rio que manteve a justa causa de um profissional que levou código de um banco ao ChatGPT. Pesaram as normas internas e as cláusulas de sigilo (Sindpd, 2026). No mesmo levantamento, o tribunal gaúcho desfez a justa causa de uma adolescente que usou a ferramenta para escrever um abaixo-assinado. Entre os motivos estavam a idade e o pouco tempo de casa.

A CLT trata a violação de segredo e a indisciplina como faltas graves (Brasil, 1943, art. 482, “g” e “h”). Para provar as duas, a empresa mostra que a regra existia, que a pessoa a conhecia e que o caso era sério. Colha a ciência com data, repita a conversa uma vez por ano e guarde a versão que valia em cada época.

Na Coreia do Sul, a Samsung reagiu a três vazamentos em vinte dias anunciando limite de 1.024 bytes por pergunta e uma ferramenta própria (TechSpot, 2023). Ela restringiu e ofereceu alternativa ao mesmo tempo, e é essa combinação que recomendamos.

## “Na minha empresa são só seis pessoas”
Então a política cabe em uma mensagem. Quatro linhas: a ferramenta que usamos é esta, com a conta da empresa; não cole nome, CPF, contrato nem salário; se precisar, fale comigo; se colou sem querer, me avise antes de apagar. Peça um “li e entendi” de cada um. Esse texto pode crescer depois, quando aparecerem as primeiras dúvidas.

Em nenhum tamanho funciona copiar um modelo de quinze páginas que ninguém abre. A política está pronta quando o estagiário consegue responder à própria pergunta.

Reserve uma hora nesta semana. Na primeira metade, pergunte à equipe o que usa e para quê. Na segunda, preencha a tabela de faixas com três exemplos reais do seu negócio em cada linha. As cláusulas vêm prontas daqui. Os exemplos só você tem, e são eles que a equipe vai lembrar. Se durante a conversa aparecer um caso já ocorrido, siga o roteiro do [contrato colado na IA](/artigos/funcionario-colou-contrato-de-cliente-em-ferramenta-de-ia/).
''',
    refs=["BRASIL. **Decreto-lei nº 5.452, de 1º de maio de 1943**. Consolidação das Leis do Trabalho. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452.htm>. Acesso em: 31 dez. 2026.","BRASIL. **Lei nº 13.709, de 14 de agosto de 2018**. Lei Geral de Proteção de Dados Pessoais. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>. Acesso em: 31 dez. 2026.","FORBES BRASIL. **Uso não autorizado de IA atinge 82% das empresas brasileiras**. Pesquisa SAP e Oxford Economics. São Paulo, 16 set. 2026. Disponível em: <https://forbes.com.br/forbes-money/2026/09/uso-nao-autorizado-de-ia-atinge-82-das-empresas-brasileiras-entenda-os-riscos/>. Acesso em: 31 dez. 2026.","NIST. NATIONAL INSTITUTE OF STANDARDS AND TECHNOLOGY. **Artificial Intelligence Risk Management Framework**: generative artificial intelligence profile (NIST AI 600-1). Gaithersburg, jul. 2024. Disponível em: <https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf>. Acesso em: 31 dez. 2026.","SINDPD. **Conversas com o ChatGPT chegam aos processos trabalhistas**. São Paulo, 14 dez. 2026. Disponível em: <https://sindpd.org.br/2026/12/14/conversas-chatgpt-processos-trabalhistas/>. Acesso em: 31 dez. 2026.","TECHSPOT. **Samsung warns employees about ChatGPT privacy dangers following confidential leaks**. [S. l.], abr. 2023. Disponível em: <https://www.techspot.com/news/98181-samsung-warns-employees-chatgpt-privacy-dangers-following-confidential.html>. Acesso em: 31 dez. 2026."],
    pitch='A boa política é a que o estagiário consulta sozinho. Ela cabe em duas páginas e traz exemplos do seu negócio.',
    msg='Olá! Li o artigo sobre política de uso de IA e quero uma para a minha empresa.',
    chamada='Você manda as ferramentas em uso e três exemplos de tarefa, e devolvemos a tabela de faixas preenchida para o seu negócio.',
    faq=[
        ('Posso proibir a IA de vez na empresa?', 'Pode. A empresa define os meios de trabalho. O problema é prático: a pessoa usa no celular, e você perde a visão do que sai. Proibição total faz sentido em setor com sigilo alto, como o que guarda laudo médico ou processo em segredo de justiça, e funciona melhor com bloqueio na rede. Nos demais, uma ferramenta aceita com regra curta costuma reduzir mais o risco. Se optar por proibir, escreva o motivo, diga até quando e reveja a cada seis meses. A regra sem razão explicada é a primeira a ser ignorada quando o prazo aperta.'),
        ('A política precisa de sindicato ou de assinatura de cada um?', 'Regra interna sobre ferramentas de trabalho não depende, em geral, de negociação com o sindicato. A assinatura não é exigida por lei para a regra existir, mas é ela que prova o conhecimento. Colha a ciência individual, em papel ou por meio eletrônico com registro de data, e inclua a política no pacote de admissão. Para quem já trabalha na casa, faça uma conversa de 40 minutos com exemplos e recolha o aceite no fim. Se a convenção coletiva da categoria já trata de tecnologia ou monitoramento, leia o texto antes de publicar o seu.'),
        ('Quem deve cuidar da política em empresa pequena?', 'Uma pessoa só, com nome escrito. Pode ser o sócio, a gerente administrativa ou quem cuida dos dados pessoais. O papel é responder exceção em um dia útil, manter a lista de ferramentas e receber aviso de erro. Não precisa entender de programação. Precisa conhecer os contratos com cláusula de sigilo e ter poder para dizer não. Reserve uma hora por mês: rever a lista, ler as exceções concedidas e incluir na tabela os exemplos novos. Se a mesma exceção aparece três vezes, ela virou regra e deve entrar no texto.'),
        ('Dado pessoal pode entrar na ferramenta contratada?', 'Pode, na tarefa autorizada e com o mínimo necessário, se o contrato com o fornecedor cuidar de segurança, uso e guarda (Brasil, 2018, arts. 6º, III, 39 e 46). Dado de saúde, religião ou biometria pede regra mais rígida (art. 11), e por isso está na faixa vedada, salvo projeto aprovado. Antes de liberar, confira três configurações: o treino com as conversas está desligado, o histórico tem prazo para apagar e cada pessoa tem o próprio acesso. Conta compartilhada desfaz tudo, porque ninguém descobre depois quem colou o quê.'),
    ],
    fontes=[],
    leia=['funcionario-colou-contrato-de-cliente-em-ferramenta-de-ia','contrato-de-inteligencia-artificial-clausulas','funcionario-com-outro-emprego-ou-concorrente'],
    casos=[
        ('A equipe já usa e não há regra', 'Começamos pelo levantamento, sem clima de investigação, e em seguida preenchemos a tabela de faixas com exemplos do seu negócio.', 'Olá! Li o artigo sobre política de uso de IA. Minha equipe já usa e não temos regra.'),
        ('Tenho uma política que ninguém lê', 'Reduzimos o texto a duas páginas, com exemplos por setor e caminho para exceção, e preparamos a conversa de 40 minutos com a equipe.', 'Olá! Li o artigo sobre política de uso de IA. Já tenho uma política e quero simplificar.'),
        ('Um cliente exigiu a política no contrato', 'Lemos a exigência dele, ajustamos a política ao que foi prometido e deixamos pronta a prova de ciência da equipe.', 'Olá! Li o artigo sobre política de uso de IA. Um cliente pediu nossa política de IA.'),
    ],
    venda={'h':'390 usos indevidos por ano, ou 39?','abre':'No exemplo de 25 pessoas, a diferença veio de uma tabela clara, uma ferramenta aceita e 40 minutos de conversa. O texto genérico da internet não traz os exemplos que a sua equipe reconhece. Escrevemos com base no que ela já faz:','faz':['a tabela de faixas com exemplos reais de cada setor;','as dez cláusulas ajustadas aos contratos de sigilo que você já assinou;','o termo de ciência e o roteiro da conversa com a equipe.'],'manda':'Você manda as ferramentas em uso, o número de pessoas e três tarefas feitas com IA.','prazo':None,'msg':'Olá! Li o artigo sobre política de uso de IA e quero a tabela de faixas para a minha empresa.'},
)
TEMA = 'marca-software-e-dados'
OUTROS_TEMAS = ['equipe-e-trabalho']
SUBTEMA = 'ia-e-software'
AREA = 'lgpd-e-compliance'
ANCORA = 'Política de IA: a tabela por tipo de dado'
CONVITE = ('A equipe pergunta o que pode colar na IA? Mande três exemplos de tarefa, e devolvemos a faixa de cada uma.', None)
CAPA = ("consult", lambda c: f'{c.doc(260, 130, 300, 390, 9)}{c._check(500, 460, 60)}{c.coin(760, 230, 78, "SIM", fs=44, fill="url(#cream)")}{c.coin(930, 330, 78, "?", fs=84, fill="url(#cream)")}{c.coin(1060, 460, 78, "NÃO", fs=42)}')
