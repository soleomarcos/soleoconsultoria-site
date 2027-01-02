# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='lgpd-fornecedor-contrato-quem-responde-vazamento',
    data='2026-12-31',
    chip=('contratos', 'LGPD'),
    crumb='LGPD e contrato com fornecedor',
    title='LGPD e fornecedor: quem paga pelo vazamento',
    h1='LGPD e fornecedor: quem paga quando os dados vazam no sistema dele',
    desc='O cliente cobra de você mesmo se o vazamento foi no fornecedor. Veja quem paga, as cláusulas que devolvem o prejuízo e quanto o teto do contrato deixa de fora.',
    alt='Contrato com fornecedor de sistema, cadeado e moedas',
    llms='LGPD e fornecedor (operador): responsabilidade solidária e direito de regresso (art. 42), aviso à ANPD em três dias úteis (Res. CD/ANPD 15/2024), suboperador no guia da ANPD, STJ REsp 2.147.374/SP, conta do teto contratual de R$ 18 mil contra prejuízo de R$ 60 mil e orientação europeia de 2024.',
    curta='diante do cliente, responde a sua empresa, e o fornecedor pode responder junto se descumpriu a lei ou as suas instruções. Quem pagar pode cobrar do outro a parte dele. O contrato decide se essa cobrança vale a pena: um teto de doze mensalidades de R$ 1.500 devolve R$ 18 mil de um prejuízo de R$ 60 mil, e R$ 42 mil ficam com você.',
    corpo='''
## O vazamento aconteceu do outro lado
Uma rede de clínicas usa um sistema de agendamento contratado por mensalidade. O fornecedor sofre uma invasão, e nome, telefone e convênio de milhares de pacientes aparecem na internet. Os pacientes nunca ouviram falar do fornecedor. Eles ligam para a clínica.

Quem paga? A dúvida vale para toda empresa que entrega dados a terceiros: folha de pagamento, sistema de vendas, disparo de mensagens, contabilidade, hospedagem de site. A resposta tem uma parte na lei, que vale para o cliente, e outra no contrato, que vale entre as empresas.

## Quem decide e quem executa
A Lei Geral de Proteção de Dados (LGPD) separa dois papéis. Controlador é quem decide por que e como usar os dados: a clínica. Operador é quem trata os dados em nome dela: o fornecedor do sistema. O operador deve seguir as instruções do controlador (Brasil, 2018, art. 39).

Suboperador é o fornecedor do fornecedor, como o serviço de nuvem que hospeda o sistema. A Autoridade Nacional de Proteção de Dados (ANPD) recomenda que o operador só o contrate com autorização do controlador, geral ou para cada caso (Brasil, 2022). Sem essa regra, a clínica nem sabe onde os dados estão.

## O que a lei cobra de cada um
Quem causa dano por descumprir a lei deve repará-lo. O operador responde junto com o controlador quando descumpre a lei ou as instruções recebidas (Brasil, 2018, art. 42, § 1º, I). Responder junto significa que o cliente pode cobrar tudo de qualquer um dos dois. Quem pagar tem direito de cobrar do outro a parte que lhe cabe (art. 42, § 4º).

A invasão por criminosos não encerra a discussão. Em dezembro de 2024, a Terceira Turma do Superior Tribunal de Justiça manteve a responsabilidade de uma empresa que alegava ataque de terceiros, porque ela não provou ter adotado a segurança esperada (Lemos; Rocha, 2025).

O prazo também corre contra você. A comunicação à ANPD e aos clientes deve sair em três dias úteis, contados do conhecimento de que o incidente atingiu dados pessoais, quando ele puder causar risco ou dano relevante. Para empresas de pequeno porte, o prazo dobra (Brasil, 2024, arts. 6º e 9º). A obrigação é do controlador, que depende do fornecedor para saber o que houve.

## Seis cláusulas e o problema que cada uma resolve
TAB|O que escrever no contrato com quem trata os seus dados|elaboração própria, com base em Brasil (2018, 2022, 2024). Os prazos são sugestão nossa.
| Cláusula | O que escrever | Problema que resolve |
| Instruções | Quais dados, para quê, por quanto tempo | Uso dos dados para outro fim |
| Aviso | Até 24 horas da suspeita, com dados mínimos | Prazo da ANPD perdido |
| Suboperador | Lista de nomes e aviso de troca | Dados em empresa desconhecida |
| Prova de segurança | Relatório anual e registros de acesso | Defesa sem documento |
| Teto próprio | Limite maior para dados pessoais | Prejuízo que o teto geral não cobre |
| Saída | Devolução e exclusão com declaração | Cópia esquecida no antigo fornecedor |

A lei não obriga o contrato escrito entre as duas empresas. O guia da ANPD o trata como boa prática (Brasil, 2022). Na falta dele, provar qual instrução foi descumprida vira a parte mais difícil da cobrança.

## O que pedir como prova de segurança
"Seguimos as melhores práticas" não ajuda em um processo. Peça respostas que possam ser guardadas: quem tem acesso à base e com qual senha ou segundo fator; de quantos em quantos dias é feita a cópia e quando ela foi testada; se os dados ficam cifrados; e por quanto tempo os registros de acesso são mantidos. Um questionário de uma página, respondido e datado todo ano, mostra que a sua empresa escolheu e acompanhou o fornecedor com cuidado. Ele também mostra, antes do contrato, quem não sabe responder.

## A conta do teto de responsabilidade
Quase todo contrato de sistema limita a responsabilidade do fornecedor, por exemplo a doze mensalidades. Suponha mensalidade de R$ 1.500 e os gastos abaixo depois do vazamento. Os valores são hipóteses para demonstração.

TAB|Quem fica com o prejuízo de R$ 60 mil, em R$|elaboração própria. Supõe falha provada do fornecedor.
| Item | Valor |
| Perícia e correção do acesso | 20.000 |
| Aviso aos clientes e atendimento | 10.000 |
| Defesa e indenizações | 30.000 |
| Prejuízo total | 60.000 |
| Devolvido pelo fornecedor, com o teto | 18.000 |
| Fica com a sua empresa | 42.000 |

O teto vale entre as empresas. O cliente que teve os dados expostos não assinou aquele contrato e cobra o dano inteiro.

{grafico}

AD

O Gráfico 1 mostra que, com o teto de doze mensalidades, cada real acima de R$ 18 mil fica com você. Um teto próprio de R$ 100 mil para dados pessoais cobre todo o prejuízo do exemplo. O número certo depende de quantos clientes estão na base e do tipo de dado.

## E se o fornecedor for grande demais para negociar?
Acontece com sistemas de adesão: o contrato é igual para todos, e ninguém do outro lado muda uma linha. Restam três saídas. Peça o anexo de proteção de dados, que muitos fornecedores já têm pronto e só entregam a quem pede. Envie menos dados, porque campo que não foi preenchido não vaza. E cubra a diferença com seguro ou com reserva.

Vale também comparar fornecedores por esse critério. O relatório anual da Verizon, publicado em maio de 2026, encontrou participação de terceiros em 48% das violações analisadas, alta de 60% sobre o ano anterior (Verizon, 2026). A amostra é internacional e não mede o Brasil em separado.

O estrago vai além da indenização. Martin, Borah e Palmatier (2017) estudaram 414 vazamentos em 261 empresas com ações em bolsa e mediram queda média de 0,29% no valor de mercado. Em empresa fechada não há cotação para medir, mas o cliente perdido aparece no caixa.

## A cadeia inteira, na Europa
Em outubro de 2024, o conselho que reúne as autoridades de proteção de dados da União Europeia respondeu até onde vai o dever de conhecer a cadeia. O controlador deve ter à mão nome, endereço e contato de todos os operadores e suboperadores. A profundidade da verificação varia com o risco (Comitê Europeu para a Proteção de Dados, 2026).

A ANPD ainda não exige essa lista. Pedi-la agora custa um e-mail, e ela responde à primeira pergunta de qualquer cliente estrangeiro que audite os seus fornecedores.

## Por onde começar
O contrato define quanto do prejuízo volta para a sua empresa, e o teto geral costuma deixar a maior parte com você. Liste os fornecedores que recebem dados de clientes ou empregados. Para cada um, anote a mensalidade, o teto de responsabilidade e o prazo de aviso. Comece a renegociar pelo que guarda mais dados sensíveis, como saúde e biometria.

Se o vazamento já aconteceu, a ordem das primeiras medidas está em [vazamento de dados: o que fazer](/artigos/vazamento-de-dados-o-que-fazer-lgpd/).
''',
    graficos=[
        {'titulo': 'Quanto do prejuízo fica com a sua empresa', 'sub': 'Em milhares de R$, conforme o teto de responsabilidade do fornecedor', 'x': 'Prejuízo total com o vazamento, em milhares de R$', 'eixo_x': [20, 40, 60, 80, 100, 120], 'eixo_y': [0, 20, 40, 60, 80, 100, 120], 'rot': ('prejuízo de R$ {} mil', 'R$ {} mil'), 'fonte': 'elaboração própria, com as premissas da Tabela 2.', 'linhas': [('Teto de 12 mensalidades, R$ 18 mil', 'r', [(20, 2), (120, 102)], [(60, 42, (-4, -10, 'end')), (120, 102, (-4, -10, 'end'))]), ('Teto próprio para dados, R$ 100 mil', 'l', [(20, 0), (100, 0), (120, 20)], [(60, 0, (0, -10, 'middle')), (120, 20, (-4, -12, 'end'))])]},
    ],
    refs=[
        'BRASIL. Autoridade Nacional de Proteção de Dados. **Guia orientativo para definições dos agentes de tratamento de dados pessoais e do encarregado**. Versão 2.0. Brasília, DF: ANPD, abr. 2022. Disponível em: <https://www.gov.br/anpd/pt-br/documentos-e-publicacoes/Segunda_Versao_do_Guia_de_Agentes_de_Tratamento_retificada.pdf/@@download/file>. Acesso em: 31 dez. 2026.',
        'BRASIL. Autoridade Nacional de Proteção de Dados. **Resolução CD/ANPD nº 15, de 24 de abril de 2024**. Regulamento de Comunicação de Incidente de Segurança. Disponível em: <https://www.normasbrasil.com.br/norma/?id=458235>. Acesso em: 31 dez. 2026.',
        'BRASIL. **Lei nº 13.709, de 14 de agosto de 2018**. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>. Acesso em: 31 dez. 2026.',
        'COMITÊ EUROPEU PARA A PROTEÇÃO DE DADOS. **EDPB opinions at a glance**: processing chains. Parecer 22/2024. Bruxelas: EDPB, 2026. Disponível em: <https://www.edpb.europa.eu/system/files/2026-11/edpb-opinions-at-a-glance-230926-processing-chains_en.pdf>. Acesso em: 31 dez. 2026.',
        'LEMOS; ROCHA. **Responsabilidade civil por dados vazados**: REsp 2.147.374/SP. Migalhas, 29 maio 2025. Disponível em: <https://www.migalhas.com.br/depeso/431249/responsabilidade-civil-por-dados-vazados-resp-2-147-374-sp>. Acesso em: 31 dez. 2026.',
        'MARTIN, K. D.; BORAH, A.; PALMATIER, R. W. Data privacy: effects on customer and firm performance. **Journal of Marketing**, v. 81, n. 1, p. 36-58, 2017. Disponível em: <https://scispace.com/pdf/data-privacy-effects-on-customer-and-firm-performance-56fpxnktsp.pdf>. Acesso em: 31 dez. 2026.',
        'VERIZON. **2026 Data Breach Investigations Report**: comunicado. 19 maio 2026. Disponível em: <https://www.verizon.com/about/news/breach-industry-wide-dbir-finds>. Acesso em: 31 dez. 2026.',
    ],
    pitch='É o resultado de um limite de doze mensalidades, cláusula que passa despercebida em contrato de sistema. O técnico de informática cuida da segurança, e o fornecedor escreve o contrato que protege a ele. Falta alguém ler esse contrato pelo seu lado, antes do incidente. É o que fazemos: listamos os fornecedores que recebem dados e o teto de responsabilidade de cada um; redigimos o anexo de proteção de dados, com aviso em 24 horas, suboperadores e teto próprio; deixamos pronto o roteiro do incidente, com os modelos de aviso à ANPD e aos clientes.',
    msg='Olá! Li o artigo sobre LGPD e fornecedor e quero revisar os contratos com quem guarda dados dos meus clientes.',
    chamada='Você envia o contrato do sistema que guarda mais dados de clientes, e devolvemos as cláusulas a mudar, em ordem de prejuízo.',
    faq=[
        ('Meu fornecedor diz que a responsabilidade é minha. Ele tem razão?', 'Em parte. O cliente pode cobrar de você, porque a sua empresa decidiu coletar os dados. O fornecedor também responde quando descumpre a LGPD ou as suas instruções (Brasil, 2018, art. 42, § 1º, I), e quem pagar pode cobrar a parte do outro (§ 4º). O que ele costuma citar é a cláusula de limitação do contrato. Ela vale entre vocês dois e não atinge o cliente. Guarde as instruções enviadas, os chamados abertos e o aviso do incidente, porque é com esses papéis que se mostra de quem foi a falha.'),
        ('O contador e a empresa de folha de pagamento também entram?', 'Entram. Os dois recebem CPF, salário, dependentes e às vezes atestados médicos dos seus empregados. Quando executam o serviço seguindo as suas instruções, são operadores. O contador pode ser controlador em tarefas que a lei atribui a ele, como guardar documentos próprios da profissão. A diferença muda quem avisa a ANPD e quem responde a um pedido do empregado. Escreva no contrato quais tarefas estão em cada papel, por quanto tempo os arquivos ficam guardados e por qual canal devem ser enviados. Planilha de salários solta em aplicativo de mensagens é um ponto fraco comum.'),
        ('Em quanto tempo o fornecedor precisa me avisar?', 'A lei não fixa um prazo entre as duas empresas, e por isso ele deve estar no contrato. Sugerimos até 24 horas da suspeita, mesmo com informação incompleta. O seu prazo para comunicar a ANPD e os clientes é de três dias úteis, contados do conhecimento de que o incidente afetou dados pessoais, e dobra para empresas de pequeno porte (Brasil, 2024, arts. 6º e 9º). O aviso deve trazer a data, o tipo de dado, o número aproximado de pessoas e as medidas tomadas. Registre o incidente e guarde o registro por cinco anos (art. 10).'),
        ('Qual é a multa da ANPD?', 'Pode chegar a 2% do faturamento da empresa no Brasil no último exercício, sem os tributos, com limite de R$ 50 milhões por infração (Brasil, 2018, art. 52). Antes dela existem advertência, prazo para corrigir e publicação da infração, e a ANPD considera o porte, a boa-fé e as medidas de segurança adotadas. Em uma empresa que fatura R$ 5 milhões por ano, o máximo seria R$ 100 mil por infração. A indenização pedida pelos clientes é discutida em separado, na Justiça, e a multa não a substitui nem a desconta.'),
        ('Posso exigir isso em um contrato que já está em vigor?', 'Pode propor um aditivo, e a renovação é o melhor momento para negociar. O argumento é simples: o fornecedor também responde pela lei, e a instrução escrita protege os dois. Peça primeiro o que não custa dinheiro a ele, como prazo de aviso, lista de suboperadores e devolução dos dados na saída. Deixe o teto de responsabilidade para a segunda conversa, com o número de clientes na base em mãos. Se ele recusar tudo, registre a recusa, reduza os dados enviados e comece a comparar outros fornecedores antes do vencimento.'),
    ],
    fontes=[],
    leia=[
        'vazamento-de-dados-o-que-fazer-lgpd',
        'custo-de-vazamento-de-dados-brasil-2026',
        'contrato-de-prestacao-de-servicos-modelo-e-clausulas',
    ],
    casos=[
        ('O fornecedor avisou que houve vazamento', 'O prazo da ANPD é de três dias úteis e já pode estar correndo. Avaliamos se é preciso comunicar, escrevemos os avisos e cobramos do fornecedor as informações que faltam.', 'Olá! Li o artigo sobre LGPD e fornecedor. Meu fornecedor avisou de um vazamento e preciso decidir se comunico a ANPD.'),
        ('Vou assinar com um sistema novo', 'Antes de assinar, medimos o teto de responsabilidade contra o tamanho da sua base e pedimos aviso em 24 horas, lista de suboperadores e devolução dos dados na saída.', 'Olá! Li o artigo sobre LGPD e fornecedor. Vou assinar com um sistema novo e quero revisar a parte de dados do contrato.'),
        ('Um cliente grande pediu prova da LGPD', 'Quem audita quer ver contratos, lista de fornecedores e registro de incidentes. Montamos esse conjunto a partir do que você já tem e apontamos o que ainda falta.', 'Olá! Li o artigo sobre LGPD e fornecedor. Um cliente pediu comprovação da LGPD, inclusive dos meus fornecedores.'),
    ],
    venda={'h': 'R$ 42 mil de um prejuízo de R$ 60 mil: a parte que o teto deixa com você', 'abre': 'É o resultado de um limite de doze mensalidades, cláusula que passa despercebida em contrato de sistema. O técnico de informática cuida da segurança, e o fornecedor escreve o contrato que protege a ele. Falta alguém ler esse contrato pelo seu lado, antes do incidente. É o que fazemos:', 'faz': ['listamos os fornecedores que recebem dados e o teto de responsabilidade de cada um;', 'redigimos o anexo de proteção de dados, com aviso em 24 horas, suboperadores e teto próprio;', 'deixamos pronto o roteiro do incidente, com os modelos de aviso à ANPD e aos clientes.'], 'manda': 'Você envia o contrato do sistema que guarda mais dados de clientes, e devolvemos as cláusulas a mudar, em ordem de prejuízo.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre LGPD e fornecedor e quero revisar os contratos com quem guarda dados dos meus clientes.'},
)
TEMA = 'marca-software-e-dados'
AREA = 'lgpd-e-compliance'
ANCORA = 'LGPD e fornecedor: quem paga pelo vazamento'
CONVITE = ('Qual é o teto de responsabilidade no contrato do seu sistema? Envie o contrato, e fazemos a conta com você.', None)
CAPA = ("contratos", lambda c: f'{c.doc(320, 140, 230, 330, 7)}{c.arrow(590, 310, 690, 310)}{c.store(740, 230, 1.3)}{c.coin(1060, 440, 80, "?", fill="url(#cream)", fs=86)}')
