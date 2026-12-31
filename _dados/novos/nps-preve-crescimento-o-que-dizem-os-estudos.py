# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='nps-preve-crescimento-o-que-dizem-os-estudos',
    data='2027-01-29',
    chip=('consult', 'Clientes'),
    crumb='NPS e crescimento',
    title='NPS prevê crescimento? O teste de quem não vende a métrica',
    h1='NPS prevê crescimento? O que encontraram os estudos independentes e quantas respostas a sua nota precisa ter',
    desc='Um estudo com 21 empresas não achou vantagem do NPS; outro achou, com condições. Veja quais e por que 50 respostas deixam margem de 19 pontos.',
    alt='Escala de barras crescentes ao lado de uma moeda com nota nove',
    llms='Net Promoter Score e crescimento de vendas: tese de Reichheld (2003), crítica de Keiningham e outros (2007, 21 empresas norueguesas), Morgan e Rego (2006), Baehre e outros (2022, sete marcas esportivas dos EUA), replicação de Sauro (2018); cálculo da margem de erro do NPS por número de respostas e regra para não premiar equipe por ruído.',
    curta='só em certas condições, e nunca sozinho. Estudos independentes não confirmaram que o NPS seja melhor do que uma boa pergunta de satisfação. O resultado favorável mais recente vale para a variação da nota, medida entre todos os possíveis compradores, e para o trimestre seguinte. Em empresa pequena há um obstáculo anterior: com 50 respostas, a nota oscila 19 pontos para cada lado por acaso.',
    corpo='''
## A nota subiu dez pontos, e a venda ficou igual
Uma rede de óticas pergunta a cada cliente, depois da entrega: “de zero a dez, quanto você recomendaria a nossa loja?”. No último trimestre, a nota foi de 48 para 58. O gerente pediu bônus. O dono olhou o faturamento, que não se moveu, e ficou sem saber em qual dos dois acreditar.

A pergunta dele interessa a quem paga plataforma de pesquisa, define meta de atendimento ou lê a nota em reunião de sócios: o número prevê crescimento, como diz quem o vende? Há estudos de quem não vende a métrica, e eles respondem com mais cuidado.

## Como se chega à nota
**NPS** é a sigla em inglês de índice líquido de promotores. Quem responde 9 ou 10 é promotor. Quem responde de 0 a 6 é detrator. Os que dão 7 ou 8 ficam fora da subtração. A nota é a porcentagem de promotores menos a de detratores, e vai de -100 a 100. Com 60% de promotores e 10% de detratores, o NPS é 50.

Há duas formas de perguntar, e a diferença vai decidir a resposta deste texto. A mais comum ouve só quem já é cliente. A outra ouve qualquer pessoa que poderia comprar, inclusive quem prefere o concorrente.

## O que a promessa original mediu
Frederick Reichheld apresentou o índice em 2003, em artigo de revista de negócios, como o número de que a empresa precisa para crescer. Jeff Sauro, que pesquisa métricas de experiência, refez a conta e notou um detalhe de calendário. As notas eram de 2001 e 2002, e o crescimento comparado era o de 1999 a 2002. O índice acompanhava o passado (Sauro, 2018).

Quando Sauro comparou as mesmas notas com os anos seguintes, a relação continuou, mais fraca. O índice explicava, em média, 76% da diferença de crescimento já ocorrido, 38% da diferença nos dois anos seguintes e 30% em quatro anos. Em alguns setores, o poder de explicação ficou abaixo de 10%.

## Três testes independentes
TAB|Estudos sobre NPS e desempenho da empresa|Morgan e Rego (2006, resumo), Keiningham et al. (2007) e Baehre et al. (2022).
| Estudo | O que comparou | Resultado |
| Morgan e Rego (2006) | Medidas de satisfação e de recomendação, com o desempenho futuro | Satisfação média previu melhor; índice de promotores previu pouco ou nada |
| Keiningham et al. (2007) | 21 empresas da Noruega, mais de 15.500 entrevistas | Nenhuma medida teve relação significativa com o crescimento dentro do setor |
| Baehre et al. (2022) | Sete marcas esportivas dos EUA, 38.644 pessoas, 2013 a 2017 | A variação da nota previu a venda do trimestre seguinte, em uma das duas formas de perguntar |

O segundo estudo também refez gráficos do próprio Reichheld. Em dois de três setores, o índice americano de satisfação acompanhava o crescimento melhor do que o NPS. Os autores são prudentes: dizem que não dá para chamar o NPS de superior, sem afirmar que ele é inútil (Keiningham et al., 2007).

O terceiro é o mais útil para quem decide hoje, porque separou as duas formas de perguntar. A nota tirada só de clientes não previu nada. A nota tirada de todos os possíveis compradores previu a venda, com três condições: só a mudança da nota conta; o efeito aparece no trimestre seguinte, sem alcançar os dois ou três adiante; e o ganho de precisão foi pequeno, perto de 3 pontos percentuais sobre o que o modelo já explicava (Baehre et al., 2022). Perguntar se a pessoa considera comprar da marca funcionou tão bem quanto.

A explicação faz sentido no balcão. Quem já é cliente e ficou insatisfeito para de responder antes de parar de comprar. E crescimento vem, em boa parte, de quem ainda não compra.

## Quantas respostas a sua nota tem
Os estudos trabalham com milhares de entrevistas. A ótica tinha 50 por trimestre. Quanto da subida de 48 para 58 pode ser sorte de quem respondeu?

A conta usa a fórmula da margem de erro. Com 60% de promotores e 10% de detratores, a soma das partes é 0,70, e o quadrado da nota é 0,25. A diferença, 0,45, dividida por 50 respostas, dá 0,009. A raiz é 0,095. Multiplicada por 1,96, que corresponde a 95% de confiança, a margem é de 18,6 pontos para cada lado.

GRAF|Gráfico 1 – Margem de erro do NPS conforme o número de respostas|Pontos para mais ou para menos, com 95% de confiança, para uma nota de 50|elaboração própria, com 60% de promotores e 10% de detratores em amostra aleatória
: 30 respostas = 24.0 | 24,0
: 50 respostas = 18.6 | 18,6 | *
: 100 respostas = 13.1 | 13,1
: 200 respostas = 9.3 | 9,3
: 400 respostas = 6.6 | 6,6
: 700 respostas = 5.0 | 5,0

Para comparar dois trimestres, a margem é ainda maior, porque os dois números oscilam: 26 pontos, com 50 respostas em cada um. A alta de 10 da ótica cabe inteira no acaso. Não prova que nada melhorou. Prova que a pesquisa não consegue dizer.

Se a nota só fica legível com 700 respostas, a loja que recebe 200 por ano tem duas saídas: juntar os trimestres e olhar uma vez por ano, ou trocar a nota pela leitura dos motivos.

AD

## O bônus que compra nota
Ligar dinheiro à nota cria um segundo problema. O atendente passa a pedir o dez, a escolher para quem envia a pesquisa e a deixar de fora o cliente que saiu irritado. A nota sobe e perde o que tinha de informação. Indicador ajuda quando leva a corrigir o trabalho, como nas fábricas que [mudaram a rotina de gestão](/artigos/pratica-de-gestao-produtividade-estudo-fabricas/). Quem quer premiar atendimento deve usar algo que o vendedor não controla sozinho: recompra em seis meses, troca por erro de medida, reclamação resolvida no prazo.

Há também um limite jurídico. A pesquisa usa telefone ou e-mail do cliente, que são dados pessoais. A lei exige finalidade informada e coleta do mínimo necessário (Brasil, 2018, art. 6º, I e III). Perguntar a nota não autoriza usar a resposta para outra campanha.

## O que perguntar no lugar, ou junto
Mantenha a pergunta de zero a dez se ela já existe, porque trocar de régua apaga a comparação com o passado. Acrescente uma: “o que faria você dar um ponto a mais?”. Em 50 respostas, a nota não se sustenta, mas dez pessoas citando atraso na entrega já indicam onde agir.

Depois, cruze com o que o caixa registra. Separe os clientes que deram 9 ou 10 e os que deram até 6 há um ano, e conte quantos voltaram a comprar. Se a diferença for grande, a nota serve para a sua empresa, mesmo que não sirva para outras. Se for pequena, você economiza a assinatura da plataforma. O cuidado para não confundir duas linhas que sobem juntas está em [correlação na planilha de vendas](/artigos/correlacao-na-planilha-de-vendas-engana/).

Quando a queixa é de falha sua, responder bem vale mais do que medir de novo: veja o que ocorreu quando um hospital passou a [assumir o erro diante do paciente](/artigos/assumir-o-erro-reduz-processos-estudo-michigan/).

## Use a nota para achar o problema
Nenhum dos estudos foi feito com pequenas empresas brasileiras, e o resultado favorável saiu de um único setor nos Estados Unidos. Com o que existe, a conclusão é modesta. O NPS é uma pergunta barata que mostra insatisfação, quando há respostas suficientes ou quando alguém lê os motivos. Antes da próxima reunião, anote ao lado da nota quantas pessoas responderam. Se forem menos de 200, discuta os comentários e deixe a variação para o fim do ano.
''',
    graficos=[],
    refs=["BAEHRE, S. et al. The use of Net Promoter Score (NPS) to predict sales growth: insights from an empirical investigation. **Journal of the Academy of Marketing Science**, v. 50, n. 1, p. 67-84, 2022. Disponível em: <https://d-nb.info/124323461X/34>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei nº 13.709, de 14 de agosto de 2018**. Lei Geral de Proteção de Dados Pessoais. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>. Acesso em: 31 dez. 2026.", "KEININGHAM, T. L. et al. A longitudinal examination of net promoter and firm revenue growth. **Journal of Marketing**, v. 71, n. 3, p. 39-51, 2007. Disponível em: <https://scispace.com/pdf/a-longitudinal-examination-of-net-promoter-and-firm-revenue-2rlbpc4iak.pdf>. Acesso em: 31 dez. 2026.", "MORGAN, N. A.; REGO, L. L. The value of different customer satisfaction and loyalty metrics in predicting business performance. **Marketing Science**, v. 25, n. 5, p. 426-439, 2006. Disponível em: <https://ideas.repec.org/a/inm/ormksc/v25y2006i5p426-439.html>. Acesso em: 31 dez. 2026.", "SAURO, J. **The one number you need to grow**: a replication. MeasuringU, 12 dez. 2018. Disponível em: <https://measuringu.com/?p=507>. Acesso em: 31 dez. 2026."],
    pitch='Cruzamos a nota com recompra, margem e reclamação e dizemos se ela serve para decidir na sua empresa.',
    msg='Olá! Li o artigo sobre NPS e quero saber se a nota da minha empresa serve para decidir.',
    chamada='Você envia as respostas dos últimos doze meses e as vendas por cliente, e recebe a margem de erro e o cruzamento com a recompra.',
    faq=[
        ('Qual é um NPS bom?', 'Não existe um número que sirva para todos, porque a nota muda com o setor, o país e a forma de perguntar. Quem pergunta no balcão recebe nota maior do que quem pergunta por mensagem uma semana depois. Comparar a sua nota com a de uma marca famosa mistura essas diferenças. A comparação útil é com você mesmo, com a mesma pergunta, no mesmo momento e com número parecido de respostas. O estudo que achou relação com venda usou a variação da nota de cada marca, e o nível não previu nada (Baehre et al., 2022).'),
        ('Posso usar NPS com menos de cem clientes?', 'Pode, desde que não dê peso à variação. Com 30 respostas e nota 50, a margem é de 24 pontos para cada lado: o valor real pode ser 26 ou 74. Nesse tamanho, vale mais ligar para dez clientes e perguntar o que quase os fez desistir. Se você tem 80 clientes no total e 60 respondem, a situação é melhor do que a conta indica, porque ouviu a maior parte deles. O risco passa a ser outro: saber quem são os 20 que não responderam.'),
        ('Devo pagar bônus da equipe pelo NPS?', 'Evite como critério principal. Em loja com 50 respostas por trimestre, a diferença entre dois períodos precisa passar de 26 pontos para não ser atribuída ao acaso, e a equipe acabaria premiada ou punida por sorte. Existe ainda o incentivo para pedir nota alta. Se quiser manter o atendimento na remuneração, use dois ou três indicadores que o caixa registra, como recompra e troca por erro, com regra escrita e período longo. Bônus habitual também exige cuidado com o que passa a fazer parte do salário.'),
        ('Satisfação de um a cinco funciona melhor?', 'Os estudos independentes não dão vitória clara a nenhuma, mas a média de satisfação foi a medida com maior poder de previsão em Morgan e Rego (2006). Ela tem uma vantagem técnica: usa todas as respostas, enquanto o NPS descarta quem deu 7 ou 8 e trata 0 e 6 como iguais. Com poucas respostas, essa perda de informação faz diferença. Se você ainda não mede nada, comece pela satisfação e por uma pergunta aberta. Se já mede NPS há anos, mantenha as duas por alguns meses antes de trocar.'),
        ('Que número prevê crescimento em empresa pequena?', 'Os que estão mais perto da compra. Pedidos de orçamento por semana, taxa de orçamento aprovado e parte dos clientes que volta em até seis meses aparecem no caixa antes do faturamento e não dependem de quem aceitou responder. Escolha dois e acompanhe por doze meses, comparando cada mês com o mesmo mês do ano anterior, para tirar o efeito da época. A opinião do cliente entra para explicar o motivo da mudança. Assim, a pesquisa responde ao que ela sabe responder.'),
    ],
    fontes=[],
    leia=['correlacao-na-planilha-de-vendas-engana', 'assumir-o-erro-reduz-processos-estudo-michigan', 'preco-ou-volume-1-por-cento-lucro-operacional'],
    casos=[
        ('A nota subiu e a venda não acompanhou', 'Com poucas respostas, dez pontos cabem no acaso. Calculamos a margem de erro da sua pesquisa e cruzamos a nota com a recompra, para saber se houve melhora.', 'Olá! Li o artigo sobre NPS. Minha nota subiu, a venda não, e quero entender o motivo.'),
        ('Quero pagar bônus pela nota de atendimento', 'A nota pode ser pedida, escolhida ou sorteada. Montamos um critério com dados do caixa e a regra escrita do bônus, para premiar resultado e não virar disputa trabalhista.', 'Olá! Li o artigo sobre NPS. Quero definir o bônus do atendimento e preciso de um critério seguro.'),
        ('Pago uma plataforma e não sei se ela serve', 'Se quem deu 10 não compra mais do que quem deu 5, a assinatura não ajuda a decidir. Fazemos esse teste com os clientes de um ano atrás e dizemos o que manter.', 'Olá! Li o artigo sobre NPS. Pago uma plataforma de pesquisa e quero saber se ela serve para a minha empresa.'),
    ],
    venda={'h': 'Com 50 respostas, sua nota pode variar 18,6 pontos por acaso', 'abre': 'Na ótica do exemplo, a alta de dez pontos viraria bônus, meta nova e elogio em reunião, sem prova de que algo mudou. Decisão tomada em cima de ruído custa o bônus deste ano e a meta errada do próximo. Nós testamos a nota com os seus dados:', 'faz': ['calculamos a margem de erro da sua pesquisa e quantas respostas ela precisa ter;', 'cruzamos a nota de um ano atrás com recompra, margem e reclamação de cada cliente;', 'escrevemos o critério de bônus do atendimento, com indicadores que o caixa registra.'], 'manda': 'Envie primeiro a planilha de respostas, mesmo incompleta. Devolvemos a margem de erro e dizemos se vale cruzar com as vendas.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre NPS e quero saber se a nota da minha empresa serve para decidir.'},
)
TEMA = 'economia-e-comportamento'
OUTROS_TEMAS = []
SUBTEMA = 'como-o-cliente-decide'
AREA = 'gestao-administrativa-e-processos'
ANCORA = 'NPS prevê crescimento? O que dizem os estudos'
CONVITE = ('Quantas pessoas responderam à sua última pesquisa? Envie o número, e dizemos o que a nota consegue provar.', None)
CAPA = ("consult", lambda c: f'{c._barras(230, 500, [90, 130, 170, 210, 250, 290, 330], (5, 6), 62, 16)}{c.coin(980, 290, 120, "9", fs=130)}')
