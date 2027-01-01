# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='quanto-custa-um-contador-e-o-que-esta-incluido',
    data='2027-03-02',
    chip=('consult', 'Finanças'),
    crumb='Custo do contador',
    title='Quanto custa um contador e o que está incluído',
    h1='Quanto custa um contador por mês, e que serviço costuma ser cobrado à parte?',
    desc='Comércio no Simples com dez empregados paga R$ 1.000 por mês na mediana paulista. Com os serviços à parte, o ano chega a R$ 15.190. Veja a conta e a tabela.',
    alt='Documento de proposta com duas colunas e moedas somadas mês a mês',
    llms='custo do contador para empresa: pesquisa Sescon-SP e Vox Populi de 2024 (255 escritórios paulistas), mensalidade mediana por regime, número de lançamentos e empregados, honorário anual adicional cobrado por 78%, serviços cobrados à parte (ECD, ECF, alteração contratual, imposto de renda dos sócios), correção pelo IPCA de 11,4%, conta anual de R$ 15.190 no Simples e R$ 23.105 no Presumido, conteúdo do contrato (Resolução CFC 1.590/2020, art. 2º), comparação com os Estados Unidos.',
    curta='em São Paulo, a mediana de 2024 vai de R$ 700 por mês, para um comércio no Simples com cinco empregados, a R$ 5.800, para uma indústria no Lucro Real com cinquenta. A mensalidade cobre a rotina. Alteração de contrato social, imposto de renda dos sócios, décimo terceiro honorário e escriturações anuais costumam vir à parte e somam perto de 27% a mais no ano. Compare propostas pelo total de doze meses.',
    corpo='''
## Duas propostas, e a mais barata custa mais
Uma loja de autopeças no Simples, com dez empregados, recebe duas propostas. O escritório A pede R$ 1.250 por mês, com tudo incluído. O B pede R$ 1.000. A dona fecha com o B e comemora a economia de R$ 3 mil no ano.

Em dezembro chega um boleto a mais, o décimo terceiro honorário. Em abril, a cobrança das declarações dos dois sócios. Em junho, a da mudança de endereço no contrato social. A economia prevista desapareceu, e ninguém agiu de má-fé. A proposta do B dizia "rotina mensal", e cada lado leu de um jeito.

O preço da mensalidade informa pouco sem a lista do que ela cobre. Quanto se paga em média, e o que fica de fora?

## A mensalidade, por tamanho e regime
A melhor fonte pública é a pesquisa do sindicato paulista das empresas contábeis, feita pelo Vox Populi em junho de 2024 com 255 escritórios (Sescon-SP, 2024). Ela pergunta quanto se cobra de uma empresa-tipo, definida por lançamentos contábeis e empregados. Usamos a **mediana**, o valor do meio da fila, porque a média sobe com poucos escritórios caros.

TAB|Mensalidade mediana em São Paulo, em R$ de 2024|Sescon-SP (2024, p. 14-28). Margem de erro da pesquisa de 5,9 pontos.
| Empresa | 300 lançamentos, 5 empregados | 600 lançamentos, 10 empregados | 1.000 lançamentos, 50 empregados |
| Comércio, Simples | 700 | 1.000 | 1.950 |
| Serviços, Simples | 560 | 900 | 1.888 |
| Indústria, Simples | 706 | 1.200 | 2.000 |
| Comércio, Presumido | 1.200 | 1.600 | 2.812 |
| Serviços, Presumido | 1.000 | 1.500 | 2.775 |
| Comércio, Lucro Real | 2.325 | 3.200 | 5.664 |
| Serviços, Lucro Real | 2.200 | 3.328 | 5.500 |
| Indústria, Lucro Real | 2.500 | 3.515 | 5.800 |

Duas coisas movem o preço. O **regime de tributação** pesa mais do que o ramo: passar do Simples ao Lucro Real triplica a mensalidade do comércio de dez empregados, porque há mais livros a fechar e mais declarações a entregar. O volume vem depois. Um escritório que atende por regime e volume está na regra do mercado: em 2026, 87% disseram usar o primeiro critério e 83% o segundo (Omie, 2026).

Os valores têm dois anos e meio. De julho de 2024 a novembro de 2026, o índice oficial de preços subiu 11,4% (Banco Central do Brasil, 2026). Corrigidos, R$ 1.000 viram R$ 1.110, e R$ 3.200 viram R$ 3.570. Nem todo contrato acompanhou o índice. Use a faixa como ponto de partida da negociação.

## O que costuma vir à parte
A pesquisa mostra três grupos.

**O honorário anual adicional.** 78% dos escritórios cobram uma parcela a mais por ano (Sescon-SP, 2024, p. 13). Ela remunera o fechamento do balanço e as declarações anuais. A pesquisa não informa o valor. Na prática de contratos, costuma repetir a mensalidade, e é essa a premissa das contas abaixo.

**As escriturações digitais.** Empresas do Presumido e do Real entregam à Receita a contabilidade do ano e a apuração do imposto de renda em arquivos próprios. Quem cobra à parte pede R$ 500 por cada um, na mediana. Quase metade dos escritórios (48%) incluiu o serviço na mensalidade ou não soube informar.

**Os atos avulsos.** Alteração de contrato social, R$ 1.200. Abertura, R$ 1.412. Ata anual de contas, R$ 805. Baixa da empresa, R$ 1.800. Imposto de renda de pessoa física, R$ 300. Hora de atendimento à fiscalização, R$ 200. Taxas da Junta e do cartório não estão nesses valores.

Há um quarto item, menos visível: o retrabalho. Um terço dos escritórios não cobra por refazer um lançamento. Os demais cobram pela complexidade (30%), pela repetição (27%) ou por hora (9%). Quem manda documento fora do prazo paga por isso, cedo ou tarde.

## A conta do ano inteiro
Voltemos à loja, com a mediana de R$ 1.000. No ano, ela muda de endereço, entrega o imposto de renda de dois sócios, responde a um formulário do IBGE e pede duas guias recalculadas.

GRAF|Gráfico 1 – A mensalidade explica 79% do que a loja paga no ano|Custo anual do escritório B, em R$|elaboração própria, com medianas do Sescon-SP (2024).
: Doze mensalidades = 100 | 12.000 | *
: Alteração do contrato social = 10 | 1.200
: Décimo terceiro honorário = 8 | 1.000
: Imposto de renda de dois sócios = 5 | 600
: Formulário do IBGE = 3 | 350
: Duas guias recalculadas = 1 | 40

O total é de R$ 15.190, ou 27% acima das doze mensalidades. O escritório A, com R$ 1.250 e tudo incluído, custa R$ 15 mil. A proposta que parecia R$ 3 mil mais cara sai R$ 190 mais barata.

Uma prestadora de serviços no Presumido, também com dez empregados, tem diferença parecida. Doze vezes R$ 1.500 são R$ 18 mil. Somados o honorário anual, as duas escriturações, uma alteração, a ata e dois impostos de renda, o ano fecha em R$ 23.105, 28% a mais. Se o contrato incluir as duas escriturações, cai para R$ 22.105.

AD

## Quando o preço separado é melhor
A conclusão muda com um único dado. Se a loja não alterar o contrato social naquele ano, o escritório B custa R$ 13.990 e ganha do A por R$ 1.010. Empresa estável, que quase não mexe em sócios, endereço ou atividade, paga menos no modelo separado. Empresa que abre filial, troca sócio e recebe fiscalização paga menos no pacote.

O modelo separado tem outra vantagem: mostra quanto custa cada pedido, e isso desestimula o pedido desnecessário. O pacote tem o risco contrário. Com preço fixo, o escritório ganha mais quanto menos for procurado. Peça no contrato um número mínimo de reuniões.

Nos Estados Unidos, o costume é mais parecido com o do escritório B. Uma pesquisa de 2017 encontrou 71% dos profissionais cobrando a mais por arquivos desorganizados ou incompletos, e 22% por informação entregue depois do prazo (CPA Practice Advisor, 2017). Lá, a cobrança por hora ainda é comum. Aqui, 73% recebem valor fixo por mês (Omie, 2026), o que esconde o custo da desorganização até a renovação do contrato.

## O que a pesquisa não diz
Os números são de São Paulo, respondidos pelos próprios escritórios. Em cidade menor, a mensalidade tende a ser mais baixa, e não há pesquisa pública com o mesmo cuidado para conferir. A amostra também não mede qualidade. Uma guia errada pode custar mais do que um ano de diferença entre duas propostas.

2027 traz uma incerteza a mais. Com a CBS cobrada a partir de março, a apuração ganha etapas novas. Metade dos escritórios já relatava pressão sobre os preços (Omie, 2026). É razoável esperar pedidos de reajuste, e cabe perguntar o que entrou no serviço.

## Como comparar duas propostas nesta semana
A norma do Conselho exige contrato escrito com serviços, honorários, prazo, reajuste e responsabilidades (Conselho Federal de Contabilidade, 2020, art. 2º). Use isso a seu favor. Peça a cada escritório três linhas por escrito:

1. o que está na mensalidade, com limite de lançamentos e de empregados;
2. o preço de cada serviço fora dela, inclusive o honorário anual;
3. o índice e o mês do reajuste.

Depois liste o que a empresa pediu nos últimos doze meses e monte o total de cada proposta. Escolha com esse número e com a resposta a uma pergunta: quem assina, e em quanto tempo responde. Se a dúvida for de contrato ou de defesa, o profissional é outro, como mostra o texto sobre [contador ou advogado tributarista](/artigos/contador-ou-advogado-tributarista-qual-a-diferenca/). Se a decisão for mudar de escritório, leia antes [como exigir os arquivos](/artigos/trocar-de-contador-como-exigir-os-arquivos/). E se o regime estiver em dúvida, compare primeiro [Presumido e Real](/artigos/lucro-presumido-ou-lucro-real-2027/), porque ele define a maior parte do preço.
''',
    refs=["BANCO CENTRAL DO BRASIL. **Sistema Gerenciador de Séries Temporais**: IPCA mensal (série 433), jul. 2024 a nov. 2026. Brasília, DF, 2026. Disponível em: <https://api.bcb.gov.br/dados/serie/bcdata.sgs.433/dados?formato=json>. Acesso em: 1 jan. 2027.", "CONSELHO FEDERAL DE CONTABILIDADE. **Resolução CFC nº 1.590, de 19 de março de 2020**. Contrato de prestação de serviços contábeis. Brasília, DF: CFC, 2020. Disponível em: <https://www.normaslegais.com.br/legislacao/resolucao-cfc-1590-2020.htm>. Acesso em: 1 jan. 2027.", "CPA PRACTICE ADVISOR. **Survey shows average fees for accounting and tax firm services for 2017**. 31 jan. 2017. Disponível em: <https://www.cpapracticeadvisor.com/2017/01/31/survey-shows-average-fees-for-accounting-tax-firm-services-for-2017/24464/>. Acesso em: 1 jan. 2027.", "OMIE. **Sondagem com empresas contábeis sobre a reforma tributária e os custos da contabilidade**. São Paulo: Omie; Sescon-SP, 2026. Disponível em: <https://www.omie.com.br/blog/sondagem-reforma-tributaria-custos-contabilidade/>. Acesso em: 1 jan. 2027.", "SESCON-SP. **Pesquisa de preços e serviços praticados pelas organizações contábeis do Estado**. São Paulo: Sescon-SP; Vox Populi, 2024. Disponível em: <https://sescon.org.br/wp-content/uploads/2024/10/PESQUISA-PRECOS-E-SERVICOS-ERRATA.pdf>. Acesso em: 1 jan. 2027."],
    pitch='Comparamos propostas de contabilidade pelo custo de doze meses e indicamos o que o contrato precisa dizer antes da assinatura.',
    msg='Olá! Li o artigo sobre o custo do contador e quero comparar as propostas que recebi.',
    chamada='Você envia o contrato atual e as propostas, e recebe o custo de doze meses de cada uma e as cláusulas a ajustar.',
    faq=[
        ('O décimo terceiro honorário do contador é obrigatório?', 'Só quando está no contrato. Nenhuma lei obriga a empresa a pagar uma parcela a mais ao escritório. Ela se tornou comum porque o fim do exercício concentra o balanço, as declarações anuais e a folha de décimo terceiro, e 78% dos escritórios paulistas ouvidos em 2024 a cobram. Verifique três pontos: se o valor está escrito, quando vence e o que remunera. Se a proposta fala apenas em "honorários mensais", a cobrança em dezembro precisa de acordo. Uma alternativa é somar tudo e dividir por doze, o que deixa o pagamento igual todo mês e facilita a comparação entre escritórios.'),
        ('Quanto custa um contador para empresa do Simples?', 'Na pesquisa de 2024 do sindicato paulista, a mediana foi de R$ 700 por mês para um comércio com cinco empregados e 300 lançamentos, R$ 1.000 com dez empregados e 600 lançamentos, e R$ 1.950 com cinquenta empregados e mil lançamentos. Nos serviços, os valores foram de R$ 560, R$ 900 e R$ 1.888. Corrigidos pela inflação até novembro de 2026, sobem 11,4%. Some os serviços à parte para saber o custo do ano. Sem empregados e com poucas notas, o preço fica abaixo dessas faixas, que a pesquisa não mede.'),
        ('A empresa pode ficar sem contador?', 'O microempreendedor individual pode, porque a lei o dispensa da escrituração. As demais empresas precisam de contabilidade assinada por profissional registrado, inclusive no Simples. Sem ela, o dono perde mais do que a conformidade: não consegue provar o lucro distribuído aos sócios, não tem balanço para mostrar ao banco e fica sem base para pedir recuperação judicial. Empresa muito pequena pode contratar um serviço on-line, mais barato, desde que os seus casos sejam comuns. Quem tem estoque, filial, importação ou empregados em turnos costuma precisar de atendimento que a plataforma não oferece.'),
        ('Como o escritório pode reajustar o honorário?', 'Pelo índice e na data que o contrato fixar. Sem cláusula, o reajuste depende de acordo, e o aumento de trabalho também. Peça que o contrato separe as duas situações: a correção anual pela inflação e a revisão por mudança de tamanho. Se a proposta cobre até 600 lançamentos e a empresa passa a ter 900, o preço pode subir, mas a partir de quando e quanto precisa estar escrito. Registrar o número de lançamentos e de empregados do primeiro mês evita a discussão. A cada seis meses, compare esse número com o atual.'),
        ('Vale pagar mais por um contador consultivo?', 'Depende do que a empresa fará com a informação. Um relatório mensal de margem por produto, com reunião para decidir preço, pode render mais do que custa. O mesmo relatório arquivado sem leitura é despesa. Peça um exemplo real, com os nomes apagados, e pergunte que decisão ele mudou no cliente. Em 2024, a hora de consultoria de um sócio de escritório paulista tinha mediana de R$ 350. Comece com um trabalho fechado, como rever os preços de dez produtos, e compare o resultado com o que foi pago. Se compensar, inclua na mensalidade.'),
    ],
    fontes=[],
    leia=['contador-ou-advogado-tributarista-qual-a-diferenca', 'trocar-de-contador-como-exigir-os-arquivos', 'lucro-presumido-ou-lucro-real-2027'],
    casos=[
        ('Recebi duas propostas e não sei comparar', 'Montamos o custo de doze meses de cada escritório com os serviços que a sua empresa usou no último ano, e mostramos qual contrato deixa dúvida.', 'Olá! Li o artigo sobre o custo do contador. Recebi duas propostas e quero comparar o total do ano.'),
        ('Pago mensalidade e sempre aparece um extra', 'Lemos o contrato, separamos o que já deveria estar incluído e preparamos a proposta de aditivo com lista de serviços e preço de cada um.', 'Olá! Li o artigo sobre o custo do contador. Recebo cobranças à parte e quero rever o contrato.'),
        ('O escritório pediu reajuste por causa da Reforma', 'Verificamos que tarefas novas entraram, o que o contrato permite reajustar e que valor faz sentido para o volume da empresa.', 'Olá! Li o artigo sobre o custo do contador. Recebi um pedido de reajuste e quero avaliar.'),
    ],
    venda={'h': 'A mensalidade é de R$ 1.000, e o ano custa R$ 15.190', 'abre': 'Quem compara só a mensalidade escolhe pelo número que menos informa. O custo real depende do que a sua empresa pede em um ano e do que o contrato deixa de fora. Nós fazemos essa comparação com os seus dados e sem vínculo com nenhum dos escritórios:', 'faz': ['calculamos o total de doze meses de cada proposta, com os serviços que você já usou;', 'marcamos as cláusulas sem preço, sem limite ou sem índice de reajuste;', 'escrevemos o pedido de ajuste para você enviar antes de assinar.'], 'manda': 'Envie as propostas e o contrato atual. Se tiver, mande também os boletos do último ano.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre o custo do contador e quero o total de doze meses das minhas propostas.'},
)
TEMA = 'contabilidade-e-resultados'
OUTROS_TEMAS = []
SUBTEMA = 'contador-e-auditoria'
AREA = 'contabilidade-consultiva-e-financas'
ANCORA = 'Quanto custa um contador'
CONVITE = ('Recebeu uma proposta de contabilidade? Envie o texto, e calculamos o custo de doze meses.', None)
CAPA = ("consult", lambda c: f'{c.doc(150, 170, 230, 320, 6)}{c.arrow(420, 330, 530, 330)}{c._cal(560, 170, "MESES", "12")}{c.coin(1010, 330, 125, "R$", fs=92)}')
