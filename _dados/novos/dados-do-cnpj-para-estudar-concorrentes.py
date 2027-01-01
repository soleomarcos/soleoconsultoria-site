# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='dados-do-cnpj-para-estudar-concorrentes',
    data='2027-02-26',
    chip=('preco', 'Números'),
    crumb='Dados do CNPJ',
    title='Como usar os dados do CNPJ para estudar os concorrentes',
    h1='Dados públicos do CNPJ: como contar concorrentes, ver quantos fecham e saber o que a base da Receita não mostra',
    desc='A base da Receita mostra quem abriu, onde e quando fechou, mas esconde faturamento e equipe. Veja o passo a passo com as 483 academias de Ribeirão Preto.',
    alt='Documento de cadastro ligado por uma seta a um gráfico de barras',
    llms='dados abertos do CNPJ para estudar concorrentes, com levantamento próprio das academias de Ribeirão Preto em dezembro de 2026: 483 ativas em 464 empresas, 81 aberturas e 50 saídas no ano, 65,1% da turma de 2019 viva após cinco anos, 40% com contato repetido em outros CNPJs, capital social mediano de R$ 10 mil; queda de 2018 explicada pela saída do personal trainer do MEI (Resolução CGSN 137/2017); o que a base não mostra e o uso conforme a LGPD.',
    curta='baixe os dados abertos da Receita, filtre o município e o código de atividade, e conte ativas, abertas e fechadas por ano. A base mostra quantos disputam o cliente e quanto tempo duram. Ela não informa faturamento, número de empregados nem preço, e parte dos telefones pertence ao contador. Use-a para decidir onde olhar, e confira na rua.',
    corpo='''
## Quantas academias cabem em Ribeirão Preto?
Uma professora de educação física quer abrir uma academia em Ribeirão Preto. Ela conhece seis concorrentes no bairro, porque passa na porta deles. Procurou no mapa do celular e achou umas oitenta na cidade.

Em dezembro de 2026, o cadastro da Receita Federal registrava 483 estabelecimentos ativos com academia como atividade principal. São seis vezes mais do que ela enxergou no celular.

A diferença não quer dizer que haja 483 salões com esteiras. Entender o que esse número conta, e o que deixa de fora, é a maior parte do trabalho. O que a base pública permite saber sobre os concorrentes? E em que ponto ela engana? A dúvida serve a quem vai abrir, mudar de bairro, comprar uma empresa ou renegociar aluguel.

## CNAE, estabelecimento e situação cadastral
A Receita publica todo mês, sem custo, o cadastro completo das empresas brasileiras. Três termos bastam para usá-lo.

**CNAE** é o código da atividade. O de academias é 9313-1/00, condicionamento físico. Cada CNPJ tem um principal e pode ter vários secundários.

**Estabelecimento** é cada endereço da empresa. Uma rede com quatro unidades tem um CNPJ de base e quatro estabelecimentos.

**Situação cadastral** diz se o registro está ativo, suspenso, inapto ou baixado, com a data. Inapto é quem deixou de entregar declarações. Baixado é quem encerrou.

Combinados, eles respondem à primeira pergunta de qualquer estudo de mercado. O código define quem é concorrente, o estabelecimento define onde, e a situação, desde quando e até quando.

## O que a base mostra e o que ela esconde
TAB|Informações da base pública do CNPJ para um estudo de concorrência|elaboração própria, com base na Receita Federal do Brasil (2024a, 2024b).
| Pergunta | Está na base? | Cuidado |
| Quantos são e em que bairro | sim | o endereço pode ser o da casa do dono |
| Quando abriram e fecharam | sim | o fechamento costuma ser registrado depois |
| Quem são os sócios e desde quando | sim | CPF aparece com parte oculta |
| Capital social e porte | sim | valor declarado, sem conferência |
| Se está no Simples ou é MEI | sim | indica a faixa máxima de receita, não a receita |
| Telefone e e-mail | sim | muitas vezes são do contador |
| Faturamento, lucro, imposto pago | não | protegidos por sigilo fiscal |
| Número de empregados | não | procure em pesquisa do IBGE ou do Ministério do Trabalho |
| Preço, clientes, qualidade | não | só visitando |

A Receita explicou por que divulga umas colunas e não outras. Nome, endereço, capital, sócios e opção pelo Simples são dados de cadastro, fora do sigilo fiscal, e o CPF segue descaracterizado (Receita Federal do Brasil, 2024b). O que vem da declaração de imposto fica de fora.

## As academias ano a ano
Filtramos município e código, e reconstruímos o total aberto no fim de cada ano. Levou menos de uma hora de computador, com programas de uso livre.

GRAF|Gráfico 1 – Academias ativas em Ribeirão Preto no fim de cada ano|Número de estabelecimentos|levantamento próprio na base de dados abertos do CNPJ (Receita Federal do Brasil, 2026); 2026 até 13 de dezembro.
: 2015 = 314 | 314
: 2017 = 425 | 425
: 2018 = 361 | 361
: 2021 = 348 | 348
: 2023 = 393 | 393
: 2025 = 452 | 452
: 2026 = 483 | 483 | *

O total cresce desde 2021. Em 2026, abriram 81 e saíram 50: cada dez entradas vieram com seis saídas. A futura sócia deve ler esse par, porque ele mostra movimento que o total esconde.

A idade também informa. Das academias abertas em 2019, 65,1% continuavam ativas cinco anos depois. Das abertas em 2017, apenas 36%.

Quem parasse aqui concluiria que 2017 foi um ano péssimo para abrir academia. Seria um erro, e ele mostra como essa base engana.

AD

## A queda de 2018 que não foi crise
Em 2018, 88 academias deixaram de estar ativas na cidade, quase o triplo de 2017, e as aberturas caíram de 86 para 24. Nada parecido com isso ocorreu na rua.

Parte da resposta está em uma norma. Desde 1º de janeiro de 2018, a ocupação de personal trainer deixou de ser aceita no registro de **MEI**, o microempreendedor individual (Comitê Gestor do Simples Nacional, 2017, arts. 5º e 8º). Os números indicam que muitos profissionais autônomos usavam o mesmo código das academias e pararam de se registrar assim: hoje nenhuma das 464 empresas do grupo é MEI. A outra parte é a limpeza do cadastro, que naquele ano retirou empresas paradas de quase todas as atividades.

A consequência é direta. Antes de 2018, a contagem misturava salões e professores. Depois, ficou mais próxima do que a professora chama de concorrente. Comparar 2017 com 2026 sem saber disso leva a erro.

Por isso o método pede uma pergunta a cada salto da série: mudou o mercado ou mudou o cadastro? Quedas em todas as cidades no mesmo ano apontam para o cadastro. No país, as aberturas desse código caíram de 14.769 para 6.414 no mesmo período.

## O telefone pode ser do contador
A primeira é o contato. Em 194 das 483 academias, **40%**, o telefone ou o e-mail aparece em pelo menos outros três CNPJs ativos da cidade. É sinal de que pertencem ao escritório de contabilidade. Ligar para essa lista significa falar com o contador.

A segunda é o capital social. Metade das empresas declarou até R$ 10 mil, valor que não compra meia dúzia de esteiras. O valor foi escrito no contrato na abertura e raramente acompanha o investimento.

A terceira é o nome. Quase metade dos registros, 218, não informa nome de fachada, e a placa da rua pode não bater com a razão social.

## Da lista à decisão
Com a base filtrada, a professora pode comparar bairros. O Jardim Botânico tem 38 academias ativas. Das 28 abertas ali entre 2016 e 2023, 26 passaram dos três anos. No Centro são 19 ativas, e 13 das 21 abertas no período chegaram lá. O primeiro é mais disputado e, mesmo assim, perdeu menos. Os grupos são pequenos, e a diferença serve para orientar a visita, sem dispensá-la.

Então o roteiro é este: liste os concorrentes de dois ou três bairros, visite os que têm de três a dez anos, anote preço, horário e movimento, e só depois faça a conta do próprio negócio. Empresa antiga em bairro disputado costuma ter algo a ensinar.

Fora do Brasil, o mesmo estudo pode ir mais longe. No Reino Unido, o registro de empresas publica as contas anuais que as sociedades limitadas são obrigadas a entregar, com balanço, e dispensa as pequenas apenas da demonstração de lucros e perdas (Companies House, 2026). Aqui, só a sociedade anônima e poucas outras divulgam números, e o concorrente limitado continua sem balanço público.

Há limite para o uso da lista. Nome de sócio é dado pessoal, e o fato de ser público não autoriza qualquer finalidade: a lei manda respeitar a boa-fé e o motivo da divulgação (Brasil, 2018, art. 7º, §§ 3º e 7º). Contar empresas é tranquilo. Montar mala direta para sócios pede análise própria.

Os novos registros podem trazer letras no CNPJ desde 31 de julho de 2026 (Agência Gov, 2026), e planilha que trata o número como valor vai perder esses concorrentes. Guarde o campo como texto. Para saber se o seu ramo cresce ou encolhe no país, use o mesmo método do texto sobre [setores que somem](/artigos/destruicao-criadora-por-que-setores-somem-brasil/). Se a conclusão for comprar um concorrente em vez de abrir outro, comece por [quanto vale a empresa](/artigos/como-calcular-o-valor-de-uma-empresa-para-venda/).
''',
    refs=["AGÊNCIA GOV. **CNPJ alfanumérico**: o que muda para empresas e empreendedores. Brasília, DF, jul. 2026. Disponível em: <https://agenciagov.ebc.com.br/noticias/202607/cnpj-alfanumerico-o-que-muda-para-empresas-e-empreendedores>. Acesso em: 1 jan. 2027.", "BRASIL. **Lei nº 13.709, de 14 de agosto de 2018**. Lei Geral de Proteção de Dados Pessoais. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>. Acesso em: 1 jan. 2027.", "COMITÊ GESTOR DO SIMPLES NACIONAL. **Resolução CGSN nº 137, de 4 de dezembro de 2017**. Altera a Resolução CGSN nº 94, de 2011. Brasília, DF, 2017. Disponível em: <https://www.normasbrasil.com.br/norma/resolucao-137-2017_353304.html>. Acesso em: 1 jan. 2027.", "COMPANIES HOUSE. **Life of a company**: part 1, accounts. Atualizado em 10 dez. 2026. Cardiff, 2026. Disponível em: <https://www.gov.uk/government/publications/life-of-a-company-annual-requirements/life-of-a-company-part-1-accounts>. Acesso em: 1 jan. 2027.", "RECEITA FEDERAL DO BRASIL. **Novo layout dos dados abertos do CNPJ**: metadados. Brasília, DF, 2024a. Disponível em: <https://www.gov.br/receitafederal/dados/cnpj-metadados.pdf>. Acesso em: 1 jan. 2027.", "RECEITA FEDERAL DO BRASIL. **Nota Técnica RFB/Cocad nº 86, de 4 de julho de 2024**. Confidencialidade das informações dos dados abertos do CNPJ. Brasília, DF, 2024b. Disponível em: <https://www.gov.br/receitafederal/dados/nota-cocad-rfb-86-2024.pdf>. Acesso em: 1 jan. 2027.", "RECEITA FEDERAL DO BRASIL. **Dados abertos do CNPJ**: base de dezembro de 2026. Brasília, DF, 2026. Disponível em: <https://arquivos.receitafederal.gov.br/index.php/s/gn672Ad4CF8N6TK?dir=/Dados/Cadastros/CNPJ/2026-12>. Acesso em: 1 jan. 2027."],
    pitch='Filtramos a base do CNPJ para a sua atividade e cidade, limpamos os registros que enganam e entregamos o mapa dos concorrentes.',
    msg='Olá! Li o artigo sobre os dados do CNPJ e quero o mapa dos meus concorrentes.',
    chamada='Você informa a atividade e a cidade, e recebe quantos são, onde estão, quantos abriram e quantos fecharam.',
    faq=[
        ('Onde baixo os dados e preciso pagar?', 'Os arquivos ficam no portal da Receita Federal, sem custo, atualizados todo mês (Receita Federal do Brasil, 2026). São grandes: só os de estabelecimentos passam de 5 gigabytes compactados, e planilha comum não abre. É preciso um programa de banco de dados ou alguém que filtre a cidade e a atividade antes. Para consultar um concorrente isolado, a página de emissão do comprovante de inscrição resolve, com o número do CNPJ na mão. Existem serviços pagos que entregam a lista pronta. Antes de contratar um, pergunte a data da base e se eles incluem empresas baixadas, porque sem elas não dá para medir quantas fecham.'),
        ('Dá para saber quanto o concorrente fatura?', 'Não pela base pública, porque faturamento vem de declaração e está protegido por sigilo fiscal. A base dá pistas de faixa. Quem está no Simples respeita o limite de receita do regime, e quem é MEI, um limite bem menor. Número de unidades e tempo de atividade também ajudam. Para estimar melhor, conte clientes em dois horários por uma semana, multiplique pelo preço da tabela e compare com o tamanho do espaço. É uma estimativa, e deve ser escrita como tal no plano. Se o concorrente for sociedade anônima ou tiver dívida emitida ao público, procure o balanço publicado, que traz o número real.'),
        ('Posso usar os e-mails da base para oferecer meu produto?', 'O e-mail genérico de empresa, como contato@, não identifica uma pessoa, e o risco é menor. O que traz nome de sócio, ou pertence a empresário individual, é dado pessoal. A lei aceita tratar dado público para nova finalidade se houver propósito legítimo e específico e respeito aos direitos do titular (Brasil, 2018, art. 7º, § 7º). Isso pede avaliação registrada, identificação clara de quem envia e opção de sair. Há também o lado prático: no nosso levantamento, quatro em cada dez contatos se repetiam em outros CNPJs, sinal de que vão parar no contador. O retorno tende a ser fraco.'),
        ('A empresa aparece ativa, mas a porta está fechada. Por quê?', 'Porque o cadastro depende de o dono comunicar o encerramento, e muitos não comunicam. O registro segue ativo até que ele faça a baixa ou que a Receita o declare inapto por falta de declarações, o que pode levar anos. Para um estudo, trate a contagem de ativas como teto. Visite uma amostra de vinte endereços e veja quantos funcionam. Se forem quinze, aplique essa proporção ao total e anote a margem de dúvida. O mesmo cuidado vale ao comprar uma empresa: o CNPJ ativo não prova operação, e as certidões e declarações mostram mais. Quem fechou de fato deve providenciar a [baixa do CNPJ](/artigos/como-dar-baixa-no-cnpj-encerrar-empresa/).'),
        ('Como escolher o CNAE certo para contar concorrentes?', 'Comece pelo cartão CNPJ de três concorrentes que você conhece e veja o código principal de cada um. Se dois usam códigos diferentes, o levantamento precisa dos dois. Depois olhe os secundários: um estúdio de pilates pode ter outro código principal e ainda disputar o mesmo aluno. Anote a regra escolhida e use a mesma em todos os anos, porque trocar o critério no meio cria saltos que não existem. E confira se houve mudança de norma no período, como a que retirou o personal trainer do MEI em 2018. Uma lista com trinta nomes que você reconhece é um bom teste antes de confiar no total.'),
    ],
    fontes=[],
    leia=['destruicao-criadora-por-que-setores-somem-brasil', 'como-calcular-o-valor-de-uma-empresa-para-venda', 'como-dar-baixa-no-cnpj-encerrar-empresa'],
    casos=[
        ('Vou abrir e quero conhecer a concorrência', 'Contamos os concorrentes por bairro, com idade e taxa de saída, e juntamos ao plano com aluguel, capital inicial e ponto de equilíbrio.', 'Olá! Li o artigo sobre os dados do CNPJ. Vou abrir uma empresa e quero o mapa dos concorrentes.'),
        ('Tenho a lista, mas não sei se é confiável', 'Retiramos registros parados, contatos repetidos e códigos errados, conferimos uma amostra de endereços e dizemos o que dá para concluir.', 'Olá! Li o artigo sobre os dados do CNPJ. Tenho uma lista de concorrentes e quero saber se serve.'),
        ('Quero comprar um concorrente', 'Levantamos histórico cadastral, sócios e unidades das empresas de interesse, e organizamos os documentos a pedir antes de fazer a proposta.', 'Olá! Li o artigo sobre os dados do CNPJ. Quero comprar um concorrente e preciso avaliar as opções.'),
    ],
    venda={'h': 'Das academias abertas em 2017, só 36% passaram dos cinco anos', 'abre': 'Lido sem contexto, esse número faz desistir de um bom ponto. Lido com a mudança de regra de 2018, ele quase não fala do mercado. É comum pensar “eu conheço meus concorrentes”, e a base costuma trazer várias vezes mais nomes do que o dono lembra. O trabalho entrega:', 'faz': ['mapa de concorrentes por bairro, com idade, abertura e saída;', 'limpeza do que distorce a contagem, com a explicação de cada corte;', 'lista curta de quem visitar e o que anotar na visita.'], 'manda': 'Envie primeiro a atividade, a cidade e o nome de três concorrentes que você já conhece.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre os dados do CNPJ e quero o mapa de concorrentes da minha cidade.'},
)
TEMA = 'economia-e-comportamento'
OUTROS_TEMAS = ['abrir-e-organizar']
SUBTEMA = 'economia-e-numeros'
AREA = 'gestao-administrativa-e-processos'
ANCORA = 'Dados do CNPJ: quantos concorrentes você tem'
CONVITE = ('Quantos concorrentes a Receita registra na sua cidade? Informe a atividade, e fazemos a contagem.', None)
CAPA = ("preco", lambda c: f'{c.doc(190, 130, 300, 400, 8)}{c.arrow(530, 340, 680, 340)}{c._barras(750, 510, [220, 300, 250, 340], (3,), 62, 22)}')
