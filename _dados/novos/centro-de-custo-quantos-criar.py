# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='centro-de-custo-quantos-criar',
    data='2027-02-11',
    chip=('consult', 'Gestão'),
    crumb='Centro de custo',
    title='Centro de custo: quantos criar na pequena empresa',
    h1='Centro de custo: quantos criar para decidir melhor, e a partir de qual número a divisão só dá trabalho?',
    desc='De um critério único para cinco centros, o erro no custo cai de R$ 14 para R$ 9 em cada R$ 100. Depois do décimo, quase nada muda. Veja quantos criar.',
    alt='Três folhas lado a lado, seta e moeda com o símbolo do real',
    llms='centro de custo na pequena empresa: o que é, diferença entre gasto próprio e rateio, exemplo de centro automotivo em que o rateio por faturamento mandaria fechar a funilaria, simulação própria com 600 empresas sobre o erro do custo conforme o número de centros, três perguntas para criar um centro, CPC 22, Decreto 9.580/2018 arts. 306 e 308, Labro e Vanhoucke (2007), Balakrishnan, Hansen e Labro (2011).',
    curta='entre três e oito, na maior parte das pequenas empresas: um para cada atividade que traz receita, um para a administração e outros só se houver uma decisão esperando por eles. Na nossa simulação, passar de um critério único para cinco centros reduz o custo lançado no lugar errado de R$ 14 para R$ 9 em cada R$ 100. Do décimo ao vigésimo, a melhora é de três reais.',
    corpo='''
## A funilaria que quase fechou por causa de uma planilha
Um centro automotivo tem mecânica, pneus e funilaria. O contador enviou o resultado do mês por setor, e a funilaria apareceu com prejuízo de R$ 2.862. A sócia pensou em fechá-la.

Antes, pediu para ver como o número tinha sido feito. Os R$ 38 mil de aluguel, administração e sistema foram divididos conforme o faturamento. Ninguém perguntou quais deles sumiriam junto com a funilaria. Nenhum sumiria, porque [cortar custo fixo](/artigos/cortar-custos-fixos-aluguel-energia-folha-por-onde-comecar/) pede outra conversa, com o locador e com a equipe.

TAB|Resultado mensal por setor, em R$|elaboração própria, com valores de exemplo.
| Linha | Mecânica | Pneus | Funilaria | Total |
| Receita | 90.000 | 140.000 | 60.000 | 290.000 |
| Peças e materiais | 31.500 | 98.000 | 15.000 | 144.500 |
| Equipe do setor | 27.000 | 16.000 | 29.000 | 72.000 |
| Outros gastos só do setor | 4.500 | 6.000 | 11.000 | 21.500 |
= Sobra do setor | 27.000 | 20.000 | 5.000 | 52.000 |
| Gastos comuns, divididos pela receita | 11.793 | 18.345 | 7.862 | 38.000 |
= Depois da divisão | 15.207 | 1.655 | -2.862 | 14.000 |

Leia as duas linhas de total. Na primeira, a funilaria contribui com R$ 5 mil para pagar a estrutura. Sem ela, os R$ 38 mil continuam, e o lucro da empresa cai de R$ 14 mil para R$ 9 mil.

A divisão em três setores ajudou. A divisão do aluguel atrapalhou. Saber quantos **centros de custo** criar depende de separar essas duas coisas.

## O que é um centro de custo
É uma caixa para onde vão os gastos de uma parte da empresa: um setor, uma equipe, uma obra, uma linha de produtos. Cada nota recebe duas etiquetas. A conta contábil diz o que foi comprado, como energia ou salário. O centro diz para quem.

Há dois tipos de gasto. **Gasto próprio** desaparece se a caixa deixar de existir, como o pintor da funilaria. **Gasto comum** serve a várias caixas ao mesmo tempo, como o aluguel do galpão. Repartir o segundo por algum critério é o que se chama de **rateio**.

Quanto mais caixas, mais gastos viram próprios e menos sobra para ratear. Mas cada caixa exige etiquetar notas, separar horas e conferir. Em algum ponto, o trabalho passa a valer mais do que a informação.

## Em que ponto parar: a simulação
Nenhuma empresa conhece o próprio custo verdadeiro, então o erro não pode ser medido na prática. Em simulação, pode. Criamos 600 empresas fictícias no computador, cada uma com 20 produtos e 40 gastos comuns de tamanhos desiguais, e sabíamos quanto cada produto consumia de cada gasto. Depois calculamos o custo como uma empresa faria: primeiro com tudo dividido pelo volume, depois com um centro próprio para os maiores gastos e um último para o resto.

GRAF|Gráfico 1 – Dinheiro lançado no produto errado, conforme o número de centros|R$ em cada R$ 100 de gastos comuns|elaboração própria, simulação com 600 empresas fictícias (valor do meio).
: Tudo pelo volume = 100 | 14,0
: 3 centros = 79 | 11,0
: 5 centros = 63 | 8,8 | *
: 8 centros = 51 | 7,2 | *
: 10 centros = 46 | 6,4
: 20 centros = 25 | 3,5
: 30 centros = 12 | 1,7

O erro cai depressa no começo e devagar depois. O motivo está no tamanho dos gastos: os oito maiores, entre quarenta, somam 63% do dinheiro. Dar caixa própria a eles resolve quase tudo o que pode ser resolvido.

Ponha em reais. Em uma empresa com R$ 38 mil de gastos comuns, cada centro criado até o quinto tira R$ 494 por mês do lugar errado. Do sexto ao décimo, R$ 182. Do décimo primeiro ao vigésimo, R$ 110. Se etiquetar e conferir um centro toma quatro horas mensais de alguém que custa R$ 40 por hora, são R$ 160. O sexto ainda compensa, por pouco. O décimo primeiro já custa mais do que corrige.

O resultado combina com a pesquisa. Labro e Vanhoucke (2007) simularam sistemas de custo e concluíram que melhorar uma parte quase sempre melhora o todo, com exceção de casos em que um erro compensava o outro. Balakrishnan, Hansen e Labro (2011) testaram regras práticas e acharam bom desempenho na que usamos aqui em forma simples: separar os gastos grandes e agrupar os que andam juntos.

Nossas empresas são inventadas, e os números exatos mudariam com outras premissas. O formato da curva é o que se aproveita.

AD

## Três perguntas antes de abrir uma caixa
**Que decisão espera por esse número?** Preço, comissão, contratação, fechamento de linha. Se a resposta for "é bom saber", não crie.

**Existe alguém que responde por ela?** Um centro sem dono vira um número que ninguém explica. A pessoa não precisa ser gerente. Precisa poder mudar o gasto.

**Os gastos dela são próprios?** Se dois terços chegarem por rateio, o centro mede o critério de divisão. Junte-o com o vizinho.

Aplicadas ao centro automotivo, as perguntas dão quatro caixas: mecânica, pneus, funilaria e administração. A recepcionista quis separar "marketing". A verba é de R$ 900 por mês e a mesma pessoa aprova tudo. Uma conta contábil resolve, sem centro novo.

Companhias abertas têm uma régua que serve de inspiração. Elas precisam divulgar separadamente o segmento que passa de 10% da receita, do resultado ou do patrimônio, até que os separados somem 75% da receita externa, e a norma sugere um limite prático perto de dez (Comitê de Pronunciamentos Contábeis, 2009, itens 13, 15 e 19). A pequena empresa não está obrigada. Ainda assim, se uma companhia listada explica o negócio ao mercado com menos de dez partes, uma oficina raramente precisa de quinze.

## Onde a lei pede mais do que a gestão
Para a maioria das empresas de serviço e comércio, centro de custo é escolha. Na indústria que apura o imposto pelo lucro real, a divisão tem efeito fiscal.

O produto em fabricação e o acabado são avaliados pelo custo de produção. Para usar o próprio custo, a fábrica precisa de um sistema integrado à contabilidade, com mapas de apropriação ou rateio guardados e saldos ao fim de cada mês (Brasil, 2018, art. 306, §§ 1º e 2º). Sem isso, o estoque acabado é avaliado por 70% do maior preço de venda do período (art. 308, II). Em um produto que custa R$ 40 e é vendido a R$ 100, o estoque sobe para R$ 70, e a diferença aumenta o lucro tributado antes da venda.

Nesse caso, a fábrica precisa de centros de produção mesmo que o dono não os consulte.

O contraponto vem da Itália. Entre 120 pequenas e médias empresas do Vêneto, o uso de contabilidade de custos caía onde faltavam pessoal treinado e tempo, e também nas empresas mais antigas. O tamanho não fazia diferença relevante (Roffia; Benavides; Carrilero, 2024). Ou seja, um sistema pequeno que alguém mantém vale mais do que um completo que morre em março.

## Comece com uma folha e um trimestre
Liste os gastos do último mês, do maior para o menor, e marque os que somam dois terços do total. Escreva ao lado de cada um quem o consome. Os nomes que se repetirem são os seus primeiros centros.

Crie um para a administração e deixe nele tudo o que é comum, sem ratear. Analise a **sobra de cada setor**, antes da divisão. Só faça o rateio quando for [formar preço](/artigos/como-precificar-com-cbs-e-ibs/), e pelo que causa o gasto: metro quadrado para aluguel, número de pessoas para o refeitório.

A mesma lista serve para achar o [faturamento mínimo](/artigos/ponto-de-equilibrio-como-calcular-custo-fixo-e-variavel/) da empresa. Ao fim de três meses, pergunte que decisão cada centro mudou. O que não mudou nenhuma sai do plano em abril.
''',
    refs=["BALAKRISHNAN, R.; HANSEN, S.; LABRO, E. Evaluating heuristics used when designing product costing systems. **Management Science**, v. 57, n. 3, p. 520-541, 2011. Resumo. Disponível em: <https://ideas.repec.org/a/inm/ormnsc/v57y2011i3p520-541.html>. Acesso em: 31 dez. 2026.", "BRASIL. **Decreto nº 9.580, de 22 de novembro de 2018**. Regulamento do Imposto sobre a Renda. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/decreto/d9580.htm>. Acesso em: 1 jan. 2027.", "COMITÊ DE PRONUNCIAMENTOS CONTÁBEIS. **CPC 22**: informações por segmento. Texto revisado. Brasília, DF: CPC, 2009. Disponível em: <https://conteudo.cvm.gov.br/cvm_institucional/export/sites/cvm/menu/regulados/normascontabeis/cpc/CPC_22_rev_08.pdf>. Acesso em: 31 dez. 2026.", "LABRO, E.; VANHOUCKE, M. A simulation analysis of interactions among errors in costing systems. **The Accounting Review**, v. 82, n. 4, p. 939-962, 2007. Resumo. Disponível em: <https://repository.vlerick.com/entities/publication/53427ddc-e418-427c-ac4a-d4181fea3250>. Acesso em: 31 dez. 2026.", "ROFFIA, P.; BENAVIDES, M. M.; CARRILERO, A. Cost accounting practices in SMEs: liability of age and other factors that hinder or burst its implementation in turbulent years. **International Entrepreneurship and Management Journal**, v. 20, p. 115-139, 2024. Disponível em: <https://link.springer.com/article/10.1007/s11365-023-00938-2>. Acesso em: 1 jan. 2027."],
    pitch='Definimos quantos centros a sua empresa precisa, separamos gasto próprio e comum e entregamos o resultado por setor.',
    msg='Olá! Li o artigo sobre centro de custo e quero definir os centros da minha empresa.',
    chamada='Você envia a lista de gastos de um mês, e recebe os centros sugeridos, a regra de rateio e o modelo do relatório por setor.',
    faq=[
        ('Qual a diferença entre centro de custo e plano de contas?', 'O plano de contas responde o que foi gasto: aluguel, energia, salários, peças. O centro de custo responde em qual parte da empresa. Os dois se cruzam, e a mesma conta de energia pode ir para três centros. Quem não faz essa separação acaba criando contas repetidas, como "energia da oficina" e "energia da loja", e o plano cresce sem controle. A regra prática é manter o plano curto, igual para a empresa inteira, e deixar a divisão por setor para o centro. Assim o balanço continua legível, e o relatório de gestão ganha o detalhe que falta.'),
        ('Como ratear o aluguel entre os setores?', 'Pelo que causa o gasto, que no aluguel é a área ocupada. Meça os metros quadrados de cada setor, deixe corredor e recepção na administração e aplique o percentual ao valor da conta. Evite dividir pelo faturamento: o setor que vende mais passa a pagar mais pelo mesmo espaço, e o resultado dele piora sem que nada tenha mudado. Registre o critério por escrito, com a data, e não o altere no meio do ano, porque a comparação entre meses se perde. Para decidir se um setor continua, olhe a sobra dele antes do rateio.'),
        ('Centro de custo e centro de lucro são a mesma coisa?', 'São parecidos, com uma diferença de responsabilidade. O centro de custo reúne só gastos, como administração, cozinha ou manutenção. O centro de lucro reúne gastos e receitas, e por isso mostra uma sobra. Mecânica, pneus e funilaria são centros de lucro. Administração é de custo. A distinção ajuda na cobrança: de quem cuida do primeiro tipo, pede-se um serviço bem feito dentro de um valor combinado. Do segundo, pede-se resultado. Cobrar lucro de um setor que não decide preço nem cliente gera discussão sobre rateio e pouca mudança na empresa.'),
        ('Preciso de um sistema para usar centros de custo?', 'Para três a oito centros, uma coluna a mais na planilha de contas a pagar já resolve. O passo que dá trabalho vem antes do sistema: escolher a etiqueta na hora em que a nota chega. Se a pessoa que lança tiver de adivinhar, o relatório sai errado em qualquer programa. Escreva uma lista com os vinte fornecedores mais comuns e o centro de cada um. Ela cobre a maior parte dos lançamentos. O sistema passa a valer a pena quando há folha de pagamento dividida por setor, requisição de estoque ou filiais, situações em que a digitação manual gera erro todo mês.'),
        ('O contador pode fazer isso com os lançamentos que já tem?', 'Em parte. A contabilidade tem as notas, a folha e os pagamentos, com a conta de cada um. Ela não sabe para qual setor foi a peça nem quem trabalhou em que serviço. Essa informação nasce dentro da empresa. O arranjo que funciona divide a tarefa: a empresa põe a etiqueta na nota e envia a tabela de horas, o escritório lança e devolve o resultado por setor no mesmo mês. Combine o prazo por escrito, porque relatório que chega quarenta dias depois serve para explicar o passado e raramente muda uma compra ou um preço.'),
    ],
    fontes=[],
    leia=['cortar-custos-fixos-aluguel-energia-folha-por-onde-comecar', 'custo-de-servir-cliente-grande-que-da-prejuizo', 'ponto-de-equilibrio-como-calcular-custo-fixo-e-variavel'],
    casos=[
        ('Um setor aparece no vermelho e penso em fechar', 'Refazemos o resultado dele só com os gastos que sumiriam no fechamento. Se sobra dinheiro para a estrutura, o setor fica, e o problema é outro.', 'Olá! Li o artigo sobre centro de custo. Um setor meu está no vermelho e quero saber se devo fechar.'),
        ('O plano tem vinte centros e ninguém usa', 'Cruzamos os centros com as decisões do último ano, juntamos os parecidos e cortamos os que só recebem rateio. O relatório passa a caber em uma página.', 'Olá! Li o artigo sobre centro de custo. Tenho centros demais e quero simplificar.'),
        ('Tenho uma indústria no lucro real', 'Verificamos se a apuração de custos atende às condições do regulamento do imposto de renda e o que falta nos mapas de rateio e no estoque.', 'Olá! Li o artigo sobre centro de custo. Tenho indústria no lucro real e quero conferir o custo do estoque.'),
    ],
    venda={'h': 'A funilaria com R$ 5 mil de sobra aparecia no vermelho', 'abre': 'Um critério de rateio mal escolhido pode mandar fechar o setor que ajuda a pagar o aluguel. Poucos centros, com dono e gasto próprio, evitam essa decisão. Nós desenhamos a divisão e acompanhamos os primeiros fechamentos com a sua equipe e o seu contador:', 'faz': ['listamos os gastos por tamanho e definimos os centros que respondem a uma decisão;', 'separamos gasto próprio e comum e escrevemos o critério de rateio de cada um;', 'montamos o relatório de sobra por setor e conferimos os três primeiros meses.'], 'manda': 'Envie primeiro o relatório de contas pagas do último mês. Devolvemos a lista de centros sugeridos.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre centro de custo e quero organizar o resultado por setor da minha empresa.'},
)
TEMA = 'contabilidade-e-resultados'
OUTROS_TEMAS = []
SUBTEMA = 'custos-e-estoque'
AREA = 'contabilidade-consultiva-e-financas'
ANCORA = 'Quantos centros de custo criar'
CONVITE = ('Um setor da sua empresa dá prejuízo de verdade? Envie os gastos do mês, e refazemos o resultado de cada um.', None)
CAPA = ("consult", lambda c: f'{c.doc(150, 190, 180, 250, 4)}{c.doc(360, 190, 180, 250, 4)}{c.doc(570, 190, 180, 250, 4)}{c.arrow(450, 500, 760, 500)}{c.coin(960, 380, 130, "R$", fs=100)}')
