# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='apagar-ou-anonimizar-dados-de-clientes-lgpd',
    data='2027-02-10',
    chip=('contratos', 'LGPD'),
    crumb='Apagar ou anonimizar dados',
    title='Apagar ou anonimizar dados: qual cumpre a LGPD',
    h1='Apagar ou anonimizar dados de clientes: qual dos dois cumpre a LGPD',
    desc='Tirar o nome do cadastro não basta. Veja quando a data de nascimento ainda aponta para uma pessoa só e como testar a sua base antes de guardar.',
    alt='Documento de cadastro, seta e pilha de fichas sem nome',
    llms='Apagar ou anonimizar dados de clientes na LGPD (arts. 12, 15, 16 e 18): diferença entre apagar, pseudonimizar e anonimizar, conta de unicidade por data de nascimento e sexo em cidades de 5 mil, 50 mil e 500 mil habitantes, teste de reidentificação da ANPD, estudo de Rocher et al. (2019) e caso Taxa 4x35.',
    curta='os dois podem cumprir a lei. Apagar resolve sempre que nenhuma norma manda guardar. Anonimizar resolve quando ninguém consegue voltar à pessoa com esforço razoável, e tirar só o nome não chega lá: data de nascimento, sexo e cidade já apontam para uma única pessoa em boa parte dos cadastros.',
    corpo='''
## A ex-aluna sumiu da lista e continuou no arquivo
Uma academia de uma cidade de 50 mil habitantes guarda 4.000 fichas de ex-alunos. O dono quer entender por que as pessoas desistem no terceiro mês. Uma ex-aluna pede para ser apagada, e o técnico faz o que parece certo: remove nome, CPF e telefone. Ficam a data de nascimento, o sexo, o plano e os dias de frequência.

O arquivo ainda fala dela? A resposta decide se a academia atendeu ao pedido ou se apenas trocou a etiqueta da pasta. A mesma dúvida aparece em clínica, escola, loja e hotel, sempre que alguém quer guardar o histórico sem guardar o cliente.

## Três saídas que costumam receber o mesmo nome
Dado pessoal é a informação ligada a uma pessoa identificada ou identificável. Basta poder chegar a ela. Quando isso deixa de ser possível, o dado está anonimizado e sai do alcance da Lei Geral de Proteção de Dados (LGPD). Se o processo puder ser desfeito com esforço razoável, volta a ser dado pessoal (Brasil, 2018, arts. 5º e 12).

Há um meio-termo. Na pseudonimização, a empresa troca o nome por um código e guarda a tabela que liga um ao outro em lugar separado (art. 13, § 4º). O risco diminui, e a lei continua valendo inteira.

TAB|O que cada saída entrega|elaboração própria, com base em Brasil (2018, arts. 5º, 12, 13, 15, 16 e 18)
| Saída | O que sobra | A LGPD ainda se aplica? | Quando usar |
| Apagar | Nada | Não | O dado perdeu a utilidade e nenhuma norma manda guardar |
| Trocar o nome por código | A pessoa, atrás de uma tabela | Sim, inteira | A empresa ainda precisa voltar ao cliente |
| Anonimizar | Um grupo, sem ninguém apontável | Não, enquanto não for reversível | Estudo de vendas, evasão ou preço |

A Tabela 1 explica o erro da academia. O técnico achou que estava na terceira linha e parou antes da segunda.

## A conta que mostra se a pessoa ainda está lá
Uma data de nascimento parece um detalhe. Pense em quantas combinações ela cria com o sexo: 80 anos de idades possíveis, 365 dias e dois sexos dão 58.400 combinações. Numa cidade menor do que isso, sobra combinação para quase todo mundo. A conta supõe nascimentos espalhados por igual, simplificação que serve para dar a ordem de grandeza.

TAB|Moradores que são os únicos com a sua data de nascimento e o seu sexo|elaboração própria. Únicos: (1 − 1/58.400) elevado a (moradores − 1). Grupo por faixa: moradores ÷ 16 (oito faixas de dez anos e dois sexos).
| Cidade | Únicos com a data completa | Pessoas por grupo, com faixa de dez anos |
| 5 mil habitantes | 91,8% | 312 |
| 50 mil habitantes | 42,5% | 3.125 |
| 500 mil habitantes | menos de 0,1% | 31.250 |

GRAF|Gráfico 1 – Quanto menor a cidade, mais a data entrega a pessoa|Moradores únicos pela combinação de data de nascimento e sexo, em %|elaboração própria
: 5 mil habitantes = 91.8 | 91,8% | *
: 50 mil habitantes = 42.5 | 42,5%
: 500 mil habitantes = 0.1 | <0,1%

Na cidade da academia, 42,5% dos moradores são únicos com só dois dados. Um vizinho que sabe o aniversário da ex-aluna acha a ficha em segundos. O Gráfico 1 também mostra o caminho de volta: trocada a data pela faixa de dez anos, cada grupo passa a ter milhares de pessoas, e o estudo sobre a desistência no terceiro mês continua possível.

Cidade grande não resolve sozinha. Se a base guardar o bairro, uma capital de 500 mil habitantes se parte em pedaços de 5 mil, e o resultado volta à primeira linha. Cada coluna a mais encolhe o grupo.

## Por que a amostra pequena não protege
Uma defesa comum diz que a base tem poucos clientes e que ninguém saberia se a pessoa está nela. Rocher, Hendrickx e De Montjoye (2019) testaram esse argumento em 210 populações e o rejeitaram. Pelo modelo deles, 99,98% dos americanos seriam encontrados em qualquer base com 15 características demográficas. O estudo trata de bases grandes dos Estados Unidos, e o modelo não descreve a sua planilha. A lição que viaja é outra: some as colunas antes de confiar no tamanho da lista.

A Agência Nacional de Proteção de Dados (ANPD) reconhece que não existe anonimização sem risco e pede avaliação contínua (ANPD, 2023, p. 13). O estudo preliminar da agência cita três perigos: separar uma pessoa das outras, ligar a ficha a outra base e deduzir algo sobre ela. O “esforço razoável” se mede em custo, tempo e tecnologia disponível, incluindo as ferramentas que a própria empresa tem (Brasil, 2018, art. 12, § 1º).

AD

## O táxi dinamarquês que apagou só o nome
A Taxa 4x35, de Copenhague, removia o nome do passageiro depois de dois anos e guardava a corrida com o telefone por mais três. Eram quase 9 milhões de viagens. A autoridade de lá concluiu que o telefone ainda identificava as pessoas e propôs multa de 1,2 milhão de coroas (GDPR.EU, 2019). A Justiça condenou a empresa, por 100 mil coroas (TV2 Kosmopol, 2023).

O valor caiu para menos de um décimo, e a tese ficou de pé: sem o nome, o dado ainda era pessoal. Em julho de 2026, as autoridades europeias publicaram orientação nova, em consulta até outubro, com três perguntas parecidas com as da ANPD: dá para isolar, ligar ou deduzir? (Cuatrecasas, 2026).

## Quando apagar é a única resposta
Terminado o uso, a regra é eliminar. A lei permite guardar em casos contados: obrigação legal, estudo por órgão de pesquisa, transferência a terceiro dentro das regras e uso exclusivo da própria empresa, com os dados anonimizados e sem acesso de terceiros (Brasil, 2018, art. 16). O estudo de evasão da academia cabe nesse último caso. Vender a base “sem nomes” a uma marca de suplementos fica fora dele.

Há dados que nem a anonimização salva. Uma ficha com doença rara, cargo único ou foto continua reconhecível por qualquer faixa de idade. Nesses casos, apague a coluna ou a linha.

## Um teste de quatro perguntas antes de guardar
Pegue dez fichas da base e tente achar as pessoas com o que qualquer funcionário tem à mão: rede social, agenda e sistema de vendas. Depois responda por escrito:

1. Alguma linha fica sozinha quando filtro por duas ou três colunas?
2. Existe código, telefone ou placa que apareça em outro sistema?
3. Consigo trocar data por faixa, bairro por região e valor por intervalo?
4. Quem mais recebe este arquivo?

Se a primeira ou a segunda resposta for sim, a base ainda é de dados pessoais. Generalize e repita o teste, ou apague. Guarde a folha com a data, porque a ANPD ainda não editou regra final sobre o tema (ANPD, 2026) e o registro mostra o cuidado que a empresa teve. Se o pedido veio do próprio cliente, veja também [como responder ao titular em 15 dias](/artigos/pedido-do-titular-lgpd-como-responder-em-15-dias/). E se o arquivo antigo já escapou, comece por [o que fazer depois de um vazamento](/artigos/vazamento-de-dados-o-que-fazer-lgpd/).
''',
    refs=["ANPD. AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS. **Estudo preliminar**: anonimização e pseudonimização para proteção de dados. Versão 1.0. Brasília, DF, dez. 2023. Disponível em: <https://www.gov.br/anpd/pt-br/assuntos/regulacao/agenda-regulatoria-1/cp-estudo-preliminar_anonimizacao_e_pseudon.pdf/@@display-file/file>. Acesso em: 31 dez. 2026.","ANPD. AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS. **Agenda regulatória**: situação das ações. Brasília, DF, 28 dez. 2026. Disponível em: <https://www.gov.br/anpd/pt-br/assuntos/regulacao/agenda-regulatoria-1>. Acesso em: 31 dez. 2026.","BRASIL. **Lei nº 13.709, de 14 de agosto de 2018**. Lei Geral de Proteção de Dados Pessoais. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>. Acesso em: 31 dez. 2026.","CUATRECASAS. **Orientações 02/2026 do CEPD sobre anonimização**. Lisboa, 2026. Disponível em: <https://www.cuatrecasas.com/es/portugal/tecnologia-medios-digitales/art/orientacoes-02-2026-do-cepd-sobre-anonimizacao>. Acesso em: 31 dez. 2026.","GDPR.EU. **Data anonymization and GDPR compliance**: the case of Taxa 4x35. 2019. Disponível em: <https://gdpr.eu/data-anonymization-taxa-4x35/>. Acesso em: 31 dez. 2026.","ROCHER, L.; HENDRICKX, J. M.; DE MONTJOYE, Y.-A. Estimating the success of re-identifications in incomplete datasets using generative models. **Nature Communications**, v. 10, 3069, 2019. Disponível em: <https://pmc.ncbi.nlm.nih.gov/articles/PMC6650473/>. Acesso em: 31 dez. 2026.","TV2 KOSMOPOL. **Taxa 4x35 idømt bøde på 100.000 kroner**. Copenhague, [2023]. Disponível em: <https://www.tv2kosmopol.dk/frederiksberg/taxa-4x35-idoemt-boede-paa-100000-kroner>. Acesso em: 31 dez. 2026."],
    pitch='Numa cidade de 50 mil habitantes, 42,5% das pessoas são únicas só pela data de nascimento e pelo sexo.',
    msg='Olá! Li o artigo sobre apagar ou anonimizar dados e quero testar a base de clientes da minha empresa.',
    chamada='Você envia a lista de colunas da sua base, sem nenhum dado de cliente, e devolvemos o que apagar, o que generalizar e o que pode ficar.',
    faq=[
        ('Tirar o nome e o CPF já anonimiza o cadastro?', 'Em geral, não. Restam telefone, e-mail, placa, data de nascimento ou código de cliente, e qualquer um deles pode levar de volta à pessoa. A LGPD só deixa de valer quando o caminho de volta exige esforço além do razoável, medido em custo, tempo e tecnologia (Brasil, 2018, art. 12). O teste prático é filtrar a planilha por duas ou três colunas. Se sobrar uma linha sozinha, a pessoa ainda está ali. Troque a data pela faixa de idade, o bairro pela região, e repita o filtro até nenhuma linha ficar isolada.'),
        ('O cliente pediu exclusão. Posso anonimizar em vez de apagar?', 'A lei lista a anonimização entre os direitos do titular quando o dado é desnecessário ou excessivo, e a eliminação quando o tratamento dependia do consentimento (Brasil, 2018, art. 18, IV e VI). Se a pessoa pediu para apagar um dado que só existia por autorização dela, apague. Guardar uma versão anonimizada para uso próprio é admitido pelo art. 16, IV, desde que ninguém de fora tenha acesso e que o teste de reidentificação dê negativo. Responda ao cliente dizendo o que foi eliminado e o que ficou em forma de estatística.'),
        ('E as cópias de segurança?', 'A cópia de segurança contém dado pessoal como qualquer outro arquivo. Reescrever cópias antigas a cada pedido costuma ser inviável, e o caminho usual é manter um ciclo curto de substituição, com uma lista de pessoas excluídas para aplicar se a cópia for restaurada. Assim, quem foi apagado não volta na primeira pane. Escreva esse ciclo na política da empresa, com o prazo em dias, e informe na resposta ao titular que o dado sairá da cópia até determinada data. A lista de excluídos deve ter só o mínimo para reconhecer a pessoa.'),
        ('Nota fiscal e contrato também devem ser apagados?', 'Ficam pelo prazo que a norma fiscal, trabalhista ou contratual exigir, porque o cumprimento de obrigação legal autoriza a guarda (Brasil, 2018, art. 16, I). O dever de guardar o documento não estende a permissão ao resto do cadastro. A nota permanece, e as preferências, o aniversário e o telefone usado para ofertas saem. Separe as duas coisas no sistema: uma pasta com prazo definido, acesso restrito e data de descarte; outra para o uso comercial, que se esvazia quando o relacionamento termina ou quando a pessoa pede.'),
    ],
    fontes=[],
    leia=['pedido-do-titular-lgpd-como-responder-em-15-dias','vazamento-de-dados-o-que-fazer-lgpd','custo-de-vazamento-de-dados-brasil-2026'],
    casos=[
        ('Quero estudar meus clientes antigos', 'Dá para medir evasão, compra média e preço sem guardar ninguém. Indicamos as colunas que saem, as que viram faixa e o teste que prova que não há volta.', 'Olá! Li o artigo sobre anonimizar dados. Quero usar o histórico de clientes antigos em estudos e preciso saber o que tirar da base.'),
        ('Um cliente pediu para ser apagado', 'Parte do cadastro sai na hora, e parte fica por obrigação fiscal ou contratual. Separamos as duas e escrevemos a resposta com o motivo de cada item mantido.', 'Olá! Li o artigo sobre apagar ou anonimizar dados. Recebi um pedido de exclusão e quero responder do jeito certo.'),
        ('Vou entregar uma base “sem nomes” a outra empresa', 'O parceiro pode ter a peça que falta para achar as pessoas. Testamos o arquivo, ajustamos as colunas e escrevemos a cláusula que proíbe reidentificar.', 'Olá! Li o artigo sobre anonimizar dados. Vou entregar uma base sem nomes a um parceiro e quero testar antes.'),
    ],
    venda={'h':'58.400 combinações parecem muitas, até contar a cidade','abre':'A sua empresa pode guardar anos de histórico achando que tirou os nomes. Se uma linha ainda aponta para alguém, cada ficha antiga conta no pedido de exclusão, na fiscalização e no vazamento. Nós testamos a base pelas colunas, sem receber dado de cliente, e entregamos:','faz':['a lista do que apagar, do que transformar em faixa e do que manter;','o teste de reidentificação escrito, com data e responsável;','a tabela de prazos de guarda e a resposta padrão para o pedido de exclusão.'],'manda':'Você envia a lista de colunas da base, sem nenhum dado de cliente, e devolvemos o destino de cada uma.','prazo':None,'msg':'Olá! Li o artigo sobre apagar ou anonimizar dados e quero testar a base da minha empresa pelas colunas.'},
)
TEMA = 'marca-software-e-dados'
OUTROS_TEMAS = ['clientes-e-responsabilidade']
SUBTEMA = 'dados-e-lgpd'
AREA = 'lgpd-e-compliance'
ANCORA = 'Apagar ou anonimizar: o teste da base'
CONVITE = ('Guarda fichas antigas sem nome? Envie só a lista de colunas, e dizemos se ainda dá para achar a pessoa.', None)
CAPA = ("contratos", lambda c: f'{c.doc(230, 160, 240, 320, 6)}{c.arrow(520, 330, 640, 330)}{c._pilha(780, 470, 6, c.CREAM)}{c._pessoa(1000, 300, 0.9)}')
