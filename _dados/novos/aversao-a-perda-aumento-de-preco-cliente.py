# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='aversao-a-perda-aumento-de-preco-cliente',
    data='2027-02-18',
    chip=('preco', 'Números'),
    crumb='Aversão à perda',
    title='Aumento de preço: o cliente reage mais do que a um desconto?',
    h1='Aversão à perda e aumento de preço: o que sobrou da teoria depois dos testes novos e quanto cabe no reajuste',
    desc='Perder pesa mais do que ganhar, mas quanto? As estimativas vão de 1,31 a 2,25. Veja o que isso muda em um reajuste de 8% e quantos clientes dá para perder.',
    alt='Balança em que a perda pesa mais do que um ganho do mesmo valor',
    llms='aversão à perda e reajuste: Kahneman e Tversky; Tversky e Kahneman (1992), 2,25; Ruggeri e outros (2020), 19 países, 4.098 pessoas, 94% dos itens confirmados, 77% dos efeitos menores; Brown e outros (2024), média de 1,8 a 2,1 em 607 estimativas; Walasek, Mullett e Stewart (2024), 1,31; Bell e Lattin (2000) e Neumann e Böckenholt (2014) para preço de produto; conta de reajuste de 8% com margem de R$ 20 e perda limite de 16,7%.',
    curta='em geral sim, porém menos do que se costuma repetir. O efeito foi confirmado em 19 países, e as estimativas do seu tamanho variam de 1,3 a 2,2 vezes o peso de um ganho igual. Em preço de produto, parte dele some quando se separa quem já era sensível a preço. Calcule quantos clientes pode perder e teste o reajuste em um grupo pequeno.',
    corpo='''
## O desconto de ontem é o preço de hoje
Uma padaria vendia a cesta de café da manhã por R$ 50. Em janeiro, passou para R$ 54. O dono esperava a mesma reação de quando fizera o caminho inverso, de R$ 54 para R$ 50, dois anos antes: alguns clientes a mais, nada de extraordinário.

Não foi assim. A baixa rendeu poucos elogios, e a alta rendeu conversa no balcão durante semanas. Os R$ 4 eram os mesmos.

Há uma explicação famosa para isso, a aversão à perda. Ela aparece em cursos de venda com um número pronto: perder doeria duas vezes mais do que ganhar. Antes de usar o número para decidir um reajuste, vale perguntar se ele resistiu aos testes feitos desde então, e o que muda na conta se for menor.

## Referência, perda e o multiplicador
**Preço de referência** é o valor que o cliente traz na cabeça, quase sempre o último que pagou. Ele não compara os R$ 54 com o custo da padaria. Compara com R$ 50.

**Perda** é tudo o que fica pior do que essa referência. **Aversão à perda** é a tendência de dar mais peso à perda do que a um ganho do mesmo tamanho.

O peso extra costuma ser resumido em um **multiplicador**, representado pela letra grega lambda. Se vale 2, perder R$ 4 incomoda tanto quanto ganhar R$ 8 agrada. Se vale 1, não existe aversão. Para quem vende, o multiplicador é uma medida da distância entre a reação à alta e a reação à baixa.

## Um número que foi encolhendo
Daniel Kahneman e Amos Tversky propuseram a ideia em 1979. Em 1992, estimaram o multiplicador em 2,25, valor que virou referência de manual.

O fenômeno resistiu. Em 2020, uma equipe repetiu as perguntas originais com 4.098 pessoas de 19 países. Das 17 comparações, 16 deram o mesmo sentido de 1979. Ao mesmo tempo, 77% dos efeitos saíram menores do que os originais (Ruggeri et al., 2020).

Já o tamanho depende de quem soma. Uma revisão de 607 estimativas, tiradas de 150 artigos, chegou a uma média entre 1,8 e 2,1 (Brown et al., 2024). Outra, que refez as contas com os dados brutos de cada experimento, encontrou 1,31, com intervalo de 1,10 a 1,53 (Walasek; Mullett; Stewart, 2024).

GRAF|Gráfico 1 – Quanto a perda pesa em relação a um ganho igual|Multiplicador de aversão à perda; 1 = mesmo peso|Tversky e Kahneman (1992 apud Walasek; Mullett; Stewart, 2024); Brown et al. (2024), ponto médio da faixa de 1,8 a 2,1; Walasek, Mullett e Stewart (2024).
: Estimativa de 1992 = 2.25 | 2,25
: Revisão de 607 estimativas = 1.95 | 1,95
: Dados brutos refeitos = 1.31 | 1,31 | *

As barras ficam todas acima de 1. A perda pesa mais, e nisso os estudos concordam. Discordam do quanto, e a diferença entre a primeira e a última barra é grande o bastante para mudar uma decisão, como mostra a conta mais abaixo.

## Da aposta para a prateleira
Quase todos esses números vêm de apostas em laboratório. Comprar café da manhã é outra situação.

Bell e Lattin (2000) examinaram compras de suco de laranja e de outras onze categorias. Quando separaram os clientes por sensibilidade ao preço, o efeito diminuiu e, em muitas categorias, deixou de ser significativo. A razão é simples: quem liga para preço paga menos, tem referência mais baixa e enxerga perda com mais frequência. Sem separar os grupos, o pesquisador confunde um cliente sensível com um cliente avesso à perda.

Uma reunião de 33 estudos, com 109 medidas, confirma a aversão à perda na escolha de produtos e mostra que ela varia muito conforme o item, o público e o método (Neumann; Böckenholt, 2014). Portanto, o multiplicador do livro não pode ser transferido para a sua loja sem teste.

AD

## Um reajuste de 8%, três respostas
Voltemos à cesta, com números de exemplo. O preço é R$ 50, o custo é R$ 30, e a padaria vende mil por mês: margem de R$ 20.000. Com o preço em R$ 54, a margem por cesta vai a R$ 24.

O limite sai de uma divisão. Para manter os R$ 20.000, bastam 20.000 ÷ 24 = 833 cestas. A padaria pode perder **16,7%** das vendas e empatar.

Imagine que, para uma baixa de 8%, as vendas subiriam 12%. Sem aversão à perda, uma alta de 8% as reduziria nos mesmos 12%. Com ela, a queda é multiplicada.

TAB|Resultado do reajuste de R$ 50 para R$ 54 conforme o multiplicador|cálculo próprio; a queda de 12% é hipótese, e os multiplicadores vêm das fontes do Gráfico 1.
| Multiplicador | Queda nas vendas | Cestas vendidas | Margem do mês |
| 1,00 (sem aversão) | 12,0% | 880 | R$ 21.120 |
| 1,31 | 15,7% | 843 | R$ 20.227 |
| 1,80 | 21,6% | 784 | R$ 18.816 |
| 2,25 | 27,0% | 730 | R$ 17.520 |

Com 1,31, o reajuste ainda rende um pouco mais do que os R$ 20.000. Com 2,25, tira quase R$ 2.500 por mês. A virada acontece em 1,39, dentro do intervalo de dúvida da própria pesquisa.

A conta aplica à venda um multiplicador medido em apostas, e por isso é uma simplificação. Ela serve para mostrar que **ninguém decide esse reajuste com um número de livro**. O que decide é a queda medida na própria padaria.

## Quando o efeito aumenta ou some
Três condições mudam o resultado. A primeira é a margem. Com custo de R$ 40 em vez de R$ 30, a mesma alta de R$ 4 eleva a margem de R$ 10 para R$ 14, e a padaria poderia perder 28,6% das vendas.

A segunda é a memória. Item comprado toda semana tem referência forte. Serviço contratado a cada três anos quase não tem, e o cliente o compara com o concorrente.

A terceira é o motivo. Uma alta ligada a custo conhecido é recebida de outro modo do que uma alta que parece aproveitar a falta do produto. No consumo, aliás, a elevação sem justa causa é prática abusiva (Brasil, 1990, art. 39, X), e guardar a planilha de custos atende às duas exigências. Em 2027, a mudança dos impostos sobre a venda é um desses motivos, desde que se saiba [quanto dela cabe no preço](/artigos/quem-paga-o-imposto-empresa-ou-cliente-repasse/).

## Um teste antes da tabela nova
Comece pelo limite: margem atual dividida pela margem nova, e a diferença para 100% é a queda que você suporta. Se o resultado for 5%, o reajuste pede cautela. Se for 30%, há folga.

Depois, aplique o preço novo em uma linha, unidade ou grupo de contratos por quatro semanas e compare com o período igual do ano anterior. O grupo de teste precisa de regra que se possa explicar, como mostramos no texto sobre [preço diferente para cada cliente](/artigos/preco-personalizado-cobrar-diferente-de-cada-cliente/). A conta de [preço e volume](/artigos/preco-ou-volume-1-por-cento-lucro-operacional/) ajuda a ler o que aparecer.

Evite criar perda sem necessidade. Anunciar R$ 54 com desconto de R$ 4 até o fim do mês muda a referência: o valor cheio passa a ser conhecido, e a volta a ele não é novidade. O desconto precisa ser verdadeiro e ter data para terminar. Decida com a queda medida no teste na mão, e não com a lembrança de que perder dói o dobro.
''',
    refs=["BELL, D. R.; LATTIN, J. M. Looking for loss aversion in scanner panel data: the confounding effect of price response heterogeneity. **Marketing Science**, v. 19, n. 2, p. 185-200, 2000. Resumo. Disponível em: <https://ideas.repec.org/a/inm/ormksc/v19y2000i2p185-200.html>. Acesso em: 1 jan. 2027.", "BRASIL. **Lei nº 8.078, de 11 de setembro de 1990**. Código de Defesa do Consumidor. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm>. Acesso em: 1 jan. 2027.", "BROWN, A. L. et al. Meta-analysis of empirical estimates of loss aversion. **Journal of Economic Literature**, v. 62, n. 2, p. 485-516, 2024. Resumo. Disponível em: <https://ideas.repec.org/p/osf/metaar/hnefr.html>. Acesso em: 1 jan. 2027.", "NEUMANN, N.; BÖCKENHOLT, U. A meta-analysis of loss aversion in product choice. **Journal of Retailing**, v. 90, n. 2, p. 182-197, 2014. Resumo. Disponível em: <https://ideas.repec.org/a/eee/jouret/v90y2014i2p182-197.html>. Acesso em: 1 jan. 2027.", "RUGGERI, K. et al. Replicating patterns of prospect theory for decision under risk. **Nature Human Behaviour**, v. 4, 2020. Disponível em: <https://gwern.net/doc/psychology/cognitive-bias/2020-ruggeri.pdf>. Acesso em: 1 jan. 2027.", "WALASEK, L.; MULLETT, T. L.; STEWART, N. A meta-analysis of loss aversion in risky contexts. **Journal of Economic Psychology**, v. 103, 102740, 2024. Resumo. Disponível em: <https://wrap.warwick.ac.uk/185745>. Acesso em: 1 jan. 2027."],
    pitch='Calculamos quantos clientes a empresa pode perder em cada reajuste, montamos o teste e escrevemos o comunicado com a memória dos custos.',
    msg='Olá! Li o artigo sobre aversão à perda e quero calcular o reajuste dos meus preços.',
    chamada='Você envia preço, custo e vendas dos principais itens, e recebe a queda que cada reajuste suporta.',
    faq=[
        ('É melhor um aumento grande ou vários pequenos?', 'Os estudos citados aqui não resolvem essa dúvida, e a resposta prática depende da frequência da compra. Cada alta cria uma perda em relação ao último preço, e por isso três aumentos no ano dão três motivos de reclamação. Um aumento só, maior, pode passar do limite que o cliente aceita. Em contrato, siga a data e o índice combinados. No balcão, uma boa regra é reajustar quando o custo mudar o bastante para justificar a conversa, com intervalo de alguns meses. Calcule o limite de perda para cada opção: 4% duas vezes não dá a mesma margem, mês a mês, que 8% de uma vez.'),
        ('Reduzir o tamanho do produto em vez de subir o preço funciona?', 'Muitas empresas fazem isso porque o cliente nota menos a quantidade do que o preço. No Brasil, a mudança precisa ser informada de modo claro na embalagem, e escondê-la fere o direito à informação sobre quantidade e preço (Brasil, 1990, art. 6º, III). O risco comercial também existe: quando descobre, o cliente enxerga duas perdas, a da quantidade e a da confiança. Uma saída mais segura é oferecer os dois formatos, o antigo com preço novo e um menor com preço próximo do anterior. Assim a escolha é dele, e a empresa aprende quantos preferem pagar menos por menos.'),
        ('Como comunicar o aumento sem perder clientes?', 'Avise antes, diga o valor novo e a data, e explique o motivo em uma ou duas frases verdadeiras, com o custo que mudou. Não peça desculpas longas nem culpe o governo de modo genérico. Ofereça uma alternativa a quem não puder pagar: plano menor, prazo diferente, pedido maior com preço anterior. Treine quem atende, porque a pergunta chega primeiro ao balcão. Para clientes de contrato, envie por escrito e cite a cláusula de reajuste. Depois acompanhe por quatro semanas quantos saíram e compare com o limite calculado. Se a perda passar dele, reveja o valor antes de estender a todos.'),
        ('O cliente antigo deve manter o preço velho?', 'Pode ser uma boa transição, desde que tenha prazo. Manter o preço anterior por 60 ou 90 dias reduz a perda percebida e premia a relação. Sem data para acabar, porém, a empresa cria duas tabelas, e a diferença cresce a cada reajuste até ficar impossível de corrigir. Calcule o custo: se 200 clientes pagam R$ 4 a menos, a transição custa R$ 800 por mês. Informe a data final já no primeiro aviso, por escrito. E confira se existe contrato com preço fixo ou índice definido, porque nesse caso a regra é a do contrato, e não a da política comercial.'),
        ('A aversão à perda serve para vender mais?', 'Serve com moderação. Dizer o que o cliente perde ao adiar pode chamar mais atenção do que listar vantagens, mas o efeito é menor do que se divulga e varia por produto. O limite é a verdade: prazo que não existe, estoque falso e ameaça vaga são publicidade enganosa (Brasil, 1990, art. 37) e custam a confiança que a empresa quer vender. Um uso honesto é mostrar uma conta, como o valor que deixa de ser recuperado a cada mês sem corrigir um erro. Nesse caso a perda é real, o número pode ser conferido, e o cliente decide com a informação na mão.'),
    ],
    fontes=[],
    leia=['quem-paga-o-imposto-empresa-ou-cliente-repasse', 'preco-personalizado-cobrar-diferente-de-cada-cliente', 'preco-ou-volume-1-por-cento-lucro-operacional'],
    casos=[
        ('Adiei o reajuste por medo de perder clientes', 'Calculamos quantas saídas cada item suporta e quanto a empresa deixou de receber por mês com o preço parado, antes de propor valor e data.', 'Olá! Li o artigo sobre aversão à perda. Adiei o reajuste e quero saber quantos clientes posso perder.'),
        ('Aumentei e as vendas caíram', 'Comparamos a queda com o limite da sua margem e com o mesmo período do ano anterior, para saber se o preço deve ficar, recuar ou mudar por item.', 'Olá! Li o artigo sobre aversão à perda. Aumentei o preço, as vendas caíram e quero saber se devo recuar.'),
        ('Preciso reajustar contratos de serviço', 'Lemos a cláusula de reajuste, conferimos índice e data, e preparamos o aviso com a memória de custos e uma alternativa para quem pedir.', 'Olá! Li o artigo sobre aversão à perda. Preciso reajustar contratos de serviço e quero preparar o aviso.'),
    ],
    venda={'h': 'O reajuste de 8% empatava com 16,7% de clientes a menos', 'abre': 'Sem esse limite, o dono reajusta com medo, recua na primeira reclamação ou espera mais um ano com a margem encolhendo. “Meu cliente não aceita” só se responde com a queda medida, item por item. O trabalho reúne:', 'faz': ['limite de perda de clientes para cada produto, com a margem antes e depois;', 'teste de quatro semanas em uma linha ou grupo, com o que medir e quando parar;', 'comunicado do reajuste e memória de custos para sustentar o motivo.'], 'manda': 'Envie primeiro preço, custo e quantidade vendida dos dez principais itens. Devolvemos o limite de cada um e a ordem dos reajustes.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre aversão à perda e quero o limite de perda de clientes por produto.'},
)
TEMA = 'economia-e-comportamento'
OUTROS_TEMAS = ['preco-e-margem']
SUBTEMA = 'como-o-cliente-decide'
AREA = 'contabilidade-consultiva-e-financas'
ANCORA = 'Aumento de preço: quantos clientes dá para perder'
CONVITE = ('Quantos clientes o seu reajuste suporta perder? Envie preço, custo e vendas, e calculamos o limite por item.', None)
CAPA = ("preco", lambda c: f'{c.coin(330, 400, 120, "R$ 50", fill="url(#cream)", fs=62)}{c.arrow(480, 360, 700, 300)}{c.coin(880, 290, 150, "R$ 54", fs=78)}')
