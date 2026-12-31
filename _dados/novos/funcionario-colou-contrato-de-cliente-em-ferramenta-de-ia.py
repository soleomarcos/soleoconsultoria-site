# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='funcionario-colou-contrato-de-cliente-em-ferramenta-de-ia',
    data='2027-02-11',
    chip=('consult', 'LGPD e sigilo'),
    crumb='Contrato colado na IA',
    title='Funcionário colou dados no ChatGPT: o que fazer no mesmo dia',
    h1='Funcionário colou o contrato de um cliente na IA: o que fazer no mesmo dia',
    desc='Apagar a conversa é só o primeiro passo. Veja a linha do tempo, da primeira hora ao terceiro dia útil, e quando o cliente e a ANPD precisam saber.',
    alt='Figura de um documento, uma seta e um calendário que marca três dias úteis',
    llms='o que fazer quando um empregado insere contrato ou dados de cliente em ferramenta de IA generativa: linha do tempo da primeira hora ao terceiro dia útil; LGPD, arts. 46 e 48; Resolução CD/ANPD 15/2024 e prazo em dobro para pequeno porte; CLT, art. 482, g e h; decisões do TRT-1 e do TRT-4 noticiadas em 2026; caso Samsung; retenção de 30 dias da OpenAI.',
    curta='guarde a prova, apague a conversa e desligue o uso dos dados para treino, nessa ordem e na primeira hora. No mesmo dia, leia a cláusula de sigilo do contrato e veja se havia dados de pessoas no texto. Se a conta era pessoal e o risco aos envolvidos for relevante, a comunicação à ANPD e a essas pessoas sai em três dias úteis, com prazo em dobro para o pequeno porte. O cliente pode ter prazo próprio, escrito no contrato, e às vezes menor.',
    corpo='''
## Quinta-feira, 10h20
Imagine uma empresa de cobrança com doze pessoas. A assistente recebe um contrato de 14 páginas, abre a conta pessoal do ChatGPT, cola tudo e pede um resumo. O texto traz preço, CPF de dois sócios e uma cláusula de sigilo com multa de 10% sobre R$ 480 mil. O resumo fica bom, e ela conta a novidade no almoço.

O que aconteceu ali, tecnicamente, foi a entrega de um documento sigiloso a uma empresa com a qual ninguém assinou contrato. Quanto disso é grave, e o que ainda dá para fazer até o fim do dia? Quem presta serviço com documento alheio (escritório, clínica, agência, imobiliária) vai precisar dessa resposta mais cedo ou mais tarde.

## Quatro perguntas medem o tamanho do problema
**Conta pessoal** é a que o empregado abriu para si, com termos de consumidor. **Conta empresarial** tem contrato com a empresa. **Treino** é o uso das conversas para melhorar o modelo. **Incidente**, aqui, é o acesso ou a comunicação não autorizada de dados pessoais.

TAB|O mesmo ato pode ser um deslize ou um incidente|elaboração própria, com base em Brasil (2018, arts. 46 e 48) e OpenAI ([2026a])
| Pergunta | Pesa menos | Pesa mais |
| Que conta foi usada? | Da empresa, com contrato | Pessoal |
| O treino estava ligado? | Desligado, ou conversa temporária | Ligado, ou ninguém sabe |
| Havia dado de pessoa? | Só preço e condições | CPF, saúde, salário, dívida |
| Alguém mais viu? | Não houve compartilhamento | Link da conversa enviado a terceiros |

Na assistente do exemplo, a primeira e a terceira respostas caem na coluna da direita. Falta verificar as outras duas, e isso leva cinco minutos na tela dela.

A segunda pergunta tem base técnica. Nasr et al. (2023) gastaram cerca de US$ 200 em consultas a um modelo comercial e recuperaram mais de dez mil trechos literais do material de treino, alguns com nome e telefone de pessoas reais. O risco de o seu contrato reaparecer é pequeno, mas não é zero, e só existe se o texto entrou no treino.

## O relógio, da primeira hora ao trigésimo dia
Vamos dar data ao exemplo: quinta-feira, 4 de março de 2027.

TAB|Linha do tempo do contrato colado|elaboração própria, com base em Brasil (2018, art. 48), ANPD (2022; 2024) e OpenAI ([2026a])
| Quando | O que fazer | O que não fazer |
| 10h20 às 11h20 | Copiar a tela com data, texto enviado e configuração de treino | Apagar antes de guardar a prova |
| Até 12h | Apagar a conversa, os links e o arquivo; desligar o treino | Encerrar a conta, que leva o registro junto |
| Até 15h | Ler a cláusula de sigilo: quem avisar, em quanto tempo, qual multa | Ligar para o cliente sem saber o que houve |
| Até 18h | Listar as pessoas citadas e decidir se o risco é relevante | Tratar tudo como vazamento, ou nada |
| 9/3, terça | Fim dos três dias úteis para avisar ANPD e titulares, se couber | Esperar certeza completa para comunicar |
| 12/3, sexta | O mesmo prazo, em dobro, para o pequeno porte | Contar com a dobra sem checar se há alto risco |
| 3/4, sábado | Data provável da exclusão nos servidores | Dizer ao cliente que “já foi apagado” antes disso |

A primeira linha é a que mais se perde. O impulso é apagar, e com a conversa some a única prova do que saiu e do que não saiu. A última linha também surpreende: no serviço para consumidor, a OpenAI informa que a conversa excluída sai dos sistemas em até 30 dias, salvo se já foi desvinculada da conta ou se houver dever legal ou de segurança (OpenAI, [2026a]).

A ressalva já foi usada. Por ordem judicial em um processo movido pelo jornal The New York Times, a OpenAI teve de conservar conversas apagadas até 26 de setembro de 2025 (OpenAI, [2025]). Na resposta ao cliente, portanto, a empresa afirma que excluiu a conversa e informa o prazo do fornecedor.

AD

## Quando o aviso à ANPD é devido
A lei manda comunicar o incidente que possa causar risco ou dano relevante às pessoas (Brasil, 2018, art. 48). O prazo é de três dias úteis a partir do conhecimento, contado em dobro para o agente de pequeno porte que não faz tratamento de alto risco (ANPD, 2022; 2024).

Dois CPFs de sócios, em conversa já apagada e sem link, dificilmente chegam a risco relevante. A empresa registra o caso, explica por que não comunicou e guarda a folha. Troque o anexo e a resposta muda. Se a assistente tivesse colado a planilha de 900 devedores, com valor e telefone, o risco de golpe e de exposição seria outro, e o aviso sairia.

Se não havia nenhum dado de pessoa, a ANPD fica fora da história. Sobra o contrato com o cliente. A decisão sobre risco segue o quadro de [o que fazer no vazamento](/artigos/vazamento-de-dados-o-que-fazer-lgpd/).

## Contar ao cliente quando a multa é de R$ 48 mil
A multa do exemplo, 10% de R$ 480 mil, dá R$ 48 mil. O valor explica a vontade de não contar, e por isso a primeira leitura é a do contrato. Muitos pedem aviso em 24 ou 48 horas de qualquer acesso não autorizado, e o silêncio vira a segunda infração, mais difícil de explicar do que a primeira.

Sem prazo escrito, vale a boa-fé: informe em poucos dias, com fatos. Uma mensagem útil diz o que foi enviado, para qual serviço, em que dia e hora, o que já foi feito e o que muda dali em diante. Não cabe prometer que o texto nunca reaparecerá. Cabe dizer que a conversa foi excluída, o treino foi desligado e a prova está guardada.

## Punir depende do que estava escrito
Um profissional terceirizado de tecnologia colocou código de um banco no ChatGPT e o mandou para o próprio e-mail. O TRT do Rio manteve a justa causa por unanimidade, apoiado nas normas internas, nas cláusulas de sigilo e na LGPD (Sindpd, 2026). No Rio Grande do Sul, uma atendente de 16 anos usou a ferramenta em casa para redigir um abaixo-assinado, e a justa causa caiu por ser desproporcional (Sindpd, 2026).

A assistente do nosso exemplo está mais perto do segundo caso do que do primeiro. Não havia regra, ela não escondeu e queria trabalhar melhor. A CLT permite justa causa por violação de segredo e por indisciplina (Brasil, 1943, art. 482, “g” e “h”), mas indisciplina supõe ordem anterior. Sem regra escrita, comece por orientação formal. Com regra assinada e repetição, a escala sobe.

Considere também o efeito sobre os colegas. Se quem avisou for punido como quem escondeu, o próximo erro só aparecerá quando o cliente reclamar.

## Por que vai acontecer de novo
Em 2023, a Samsung teve três episódios em vinte dias, com código-fonte e transcrição de reunião. A primeira medida anunciada foi limitar cada pergunta a 1.024 bytes (TechSpot, 2023). A conta pessoal explica boa parte do problema.

GRAF|Gráfico 1 – Quanto do uso de cada ferramenta passa por conta pessoal|Em % do uso observado em empresas|Cyberhaven (2026)
: Perplexity = 60.9 | 60,9%
: Claude = 58.2 | 58,2%
: ChatGPT = 32.3 | 32,3% | *
: Gemini = 24.9 | 24,9%

Os números do Gráfico 1 vêm de uma empresa que vende proteção contra vazamento e não detalha o método na página, então servem como ordem de grandeza. Mesmo com desconto, a leitura é clara: a regra que só proíbe não vê o que se passa na conta particular. Oferecer uma ferramenta contratada, com treino desligado, tira o motivo de usar a outra.

## Antes de fechar o dia
Escreva uma página: o que saiu, por onde, quem são as pessoas citadas, o que foi apagado, quem foi avisado e por quê. Essa folha responde ao cliente, à ANPD e a um eventual processo trabalhista.

Na semana seguinte, resolva a causa. A empresa precisa dizer [que dado não pode entrar na ferramenta](/artigos/politica-de-uso-de-ia-na-empresa/) e ter um [contrato com o fornecedor](/artigos/contrato-de-inteligencia-artificial-clausulas/) que diga o que acontece com o que entrou.
''',
    refs=["ANPD. AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS. **Resolução CD/ANPD nº 2, de 27 de janeiro de 2022**. Agentes de tratamento de pequeno porte. Disponível em: <https://www.normasbrasil.com.br/norma/resolucao-2-2022_426801.html>. Acesso em: 31 dez. 2026.","ANPD. AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS. **Resolução CD/ANPD nº 15, de 24 de abril de 2024**. Comunicação de incidente de segurança. Disponível em: <https://www.gov.br/anpd/pt-br/canais_atendimento/agente-de-tratamento/comunicado-de-incidente-de-seguranca-cis>. Acesso em: 31 dez. 2026.","BRASIL. **Decreto-lei nº 5.452, de 1º de maio de 1943**. Consolidação das Leis do Trabalho. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452.htm>. Acesso em: 31 dez. 2026.","BRASIL. **Lei nº 13.709, de 14 de agosto de 2018**. Lei Geral de Proteção de Dados Pessoais. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>. Acesso em: 31 dez. 2026.","CYBERHAVEN. **How sensitive data is flowing into AI tools**. Palo Alto, 11 fev. 2026. Disponível em: <https://www.cyberhaven.com/blog/sensitive-data-flowing-into-ai-tools>. Acesso em: 31 dez. 2026.","NASR, M. et al. **Scalable extraction of training data from (production) language models**. arXiv:2311.17035, 2023. Disponível em: <https://arxiv.org/abs/2311.17035>. Acesso em: 31 dez. 2026.","OPENAI. **How we’re responding to The New York Times’ data demands**. São Francisco, [2025]. Disponível em: <https://openai.com/index/response-to-nyt-data-demands/>. Acesso em: 31 dez. 2026.","OPENAI. **How OpenAI handles data in consumer services**. São Francisco, [2026a]. Disponível em: <https://help.openai.com/en/articles/7039943-how-openai-handles-data-in-consumer-services>. Acesso em: 31 dez. 2026.","SINDPD. **Conversas com o ChatGPT chegam aos processos trabalhistas**. São Paulo, 14 dez. 2026. Disponível em: <https://sindpd.org.br/2026/12/14/conversas-chatgpt-processos-trabalhistas/>. Acesso em: 31 dez. 2026.","TECHSPOT. **Samsung warns employees about ChatGPT privacy dangers following confidential leaks**. [S. l.], abr. 2023. Disponível em: <https://www.techspot.com/news/98181-samsung-warns-employees-chatgpt-privacy-dangers-following-confidential.html>. Acesso em: 31 dez. 2026."],
    pitch='A conversa apagada leva 30 dias para sair do servidor. O prazo para avisar é de três dias úteis.',
    msg='Olá! Li o artigo sobre contrato colado em ferramenta de IA e preciso de orientação hoje.',
    chamada='Você diz o que foi colado, em qual conta e quando, e devolvemos a ordem dos passos e se há aviso a fazer.',
    faq=[
        ('Colar dado de cliente no ChatGPT é vazamento?', 'Pode ser incidente, conforme a conta e o conteúdo. A lei fala em acesso, perda, alteração ou comunicação não autorizada de dados pessoais (Brasil, 2018, art. 46). Mandar CPF ou diagnóstico a um serviço sem contrato com a empresa se encaixa em comunicação não autorizada. Se a ferramenta foi contratada pela empresa, com regra sobre uso e guarda, o fornecedor atua em nome dela, e o mesmo gesto pode ser regular. O texto sem nenhum dado de pessoa fica fora da LGPD, mas continua protegido pela cláusula de sigilo. Anote as duas análises em separado, porque os prazos e os destinatários são diferentes.'),
        ('A empresa pode olhar a conversa do empregado com a IA?', 'Na conta e no aparelho da empresa, com regra avisada, sim. Decisões trabalhistas noticiadas em 2026 aceitaram conversas encontradas em computador corporativo, e em uma delas a empresa levou os registros ao cartório para ata notarial (Sindpd, 2026). Na conta particular, em aparelho particular, peça que a própria pessoa mostre a conversa e autorize a cópia, por escrito. Não use a senha dela nem entre sozinho. Se ela recusar, registre a recusa e trabalhe com o que é da empresa: histórico do navegador corporativo, registro de rede e o arquivo original com data de abertura.'),
        ('O modelo pode mostrar meu contrato para outra pessoa?', 'É improvável, e a possibilidade depende de o texto ter entrado no treino. Pesquisadores extraíram de um modelo comercial mais de dez mil trechos literais do material com que ele aprendeu (Nasr et al., 2023). Conversa temporária ou com o treino desligado não segue esse caminho, segundo a própria OpenAI ([2026a]). O perigo mais comum é outro: o link de compartilhamento da conversa, o acesso de alguém à conta e o histórico que fica aberto no computador. Por isso a primeira hora serve para verificar links, sair de todos os aparelhos e trocar a senha.'),
        ('Tirar os nomes antes de colar resolve?', 'Ajuda muito e nem sempre basta. Sem nome, CPF, endereço e número de processo, o texto deixa de apontar para uma pessoa na maioria dos contratos simples. Mas uma cláusula com valor, cidade e objeto pode identificar o cliente para quem é do ramo, e o dever de sigilo continua. Use três filtros: troque nomes por “Parte A” e “Parte B”, arredonde valores e cole só a cláusula que gerou a dúvida, em vez das 14 páginas. Se depois disso alguém do setor ainda reconhecer o negócio, o trecho só deve entrar em ferramenta contratada pela empresa.'),
    ],
    fontes=[],
    leia=['politica-de-uso-de-ia-na-empresa','vazamento-de-dados-o-que-fazer-lgpd','lgpd-fornecedor-contrato-quem-responde-vazamento'],
    casos=[
        ('Aconteceu hoje', 'Guarde a tela antes de apagar. Com o texto colado e a cláusula de sigilo em mãos, dizemos no mesmo dia se é preciso avisar o cliente e a ANPD.', 'Olá! Li o artigo sobre contrato colado na IA. Aconteceu hoje na minha empresa e preciso saber quem avisar.'),
        ('O cliente descobriu antes de mim', 'A resposta precisa trazer fatos e medidas, sem promessa que não dá para cumprir. Escrevemos a carta e avaliamos a multa prevista no contrato.', 'Olá! Li o artigo sobre contrato colado na IA. O cliente já sabe e pediu explicação.'),
        ('Quero regra antes que aconteça', 'Montamos a lista do que não entra, o termo de ciência da equipe e o roteiro da primeira hora, no tamanho da sua empresa.', 'Olá! Li o artigo sobre contrato colado na IA. Quero uma regra e um roteiro para a equipe.'),
    ],
    venda={'h':'R$ 48 mil de multa: avisar o cliente ou esperar?','abre':'Quem espera costuma descobrir tarde que o contrato dava 24 horas. Quem avisa sem apurar assusta o cliente por pouco. A decisão sai da leitura da cláusula e do que foi colado, e cabe em uma tarde. Nós entregamos:','faz':['a leitura da cláusula de sigilo, com prazo, multa e destinatário do aviso;','a análise de risco para as pessoas citadas e a comunicação à ANPD, quando devida;','a carta ao cliente e o registro interno do caso.'],'manda':'Você manda o trecho colado, sem os nomes, e a cláusula de sigilo do contrato.','prazo':'O aviso à ANPD, quando devido, sai em três dias úteis a partir do conhecimento do caso.','msg':'Olá! Li o artigo sobre contrato colado em ferramenta de IA e preciso decidir se aviso o cliente.'},
)
TEMA = 'marca-software-e-dados'
OUTROS_TEMAS = ['equipe-e-trabalho']
SUBTEMA = 'dados-e-lgpd'
AREA = 'lgpd-e-compliance'
ANCORA = 'Contrato colado na IA: a primeira hora'
CONVITE = ('Alguém colou documento de cliente em uma IA? Diga o que foi e quando, e apontamos quem precisa saber.', None)
CAPA = ("consult", lambda c: f'{c.doc(220, 140, 270, 370, 9)}{c.arrow(540, 325, 660, 325)}{c._cal(720, 175, "DIAS ÚTEIS", "3")}{c.coin(1040, 430, 78, "IA", fs=58)}')
