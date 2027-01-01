# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='plano-de-assinatura-taxa-de-cancelamento-maxima',
    data='2027-02-19',
    chip=('preco', 'Assinatura'),
    crumb='Plano de assinatura',
    title='Plano de assinatura: a taxa de cancelamento que o inviabiliza',
    h1='Plano de assinatura: que taxa de cancelamento torna a receita recorrente inviável?',
    desc='Com 20 clientes novos por mês, o plano do exemplo só fecha se menos de 6,7% cancelarem. Veja a fórmula, a tabela por taxa de saída e o caixa até o lucro.',
    alt='Calendário de mensalidades, seta de clientes entrando e seta de clientes saindo',
    llms='plano de assinatura e receita recorrente: taxa máxima de cancelamento igual a clientes novos vezes margem dividido por custos fixos e de captação, exemplo de clube com mensalidade de R$ 120 e teto de 6,7% ao mês, base estável, meses até o lucro e caixa consumido, academias dos Estados Unidos (DellaVigna e Malmendier, 2006), retenção dirigida (Ascarza, 2018).',
    curta='a taxa máxima é o número de clientes novos por mês dividido pelo número de clientes que pagam as contas. Se entram 20 por mês e o plano precisa de 300 para empatar, o teto é 6,7% de cancelamento ao mês. Acima disso a base para de crescer antes do empate, e vender mais meses não resolve.',
    corpo='''
## Uma regra de uma linha
Todo plano de assinatura tem um tamanho em que para de crescer. Ele é alcançado quando os cancelamentos do mês igualam as vendas do mês. Com 20 clientes novos e 5% de saída, isso acontece em 400 clientes, porque 5% de 400 são 20.

**tamanho máximo = clientes novos por mês / taxa de cancelamento**

Esse é o limite da **receita recorrente**, a que se repete sem nova venda. Falta compará-lo com a quantidade de clientes de que o plano precisa para pagar suas contas. Se o limite fica abaixo, o plano nunca dará lucro, por mais tempo que se espere.

## O clube de banho e tosa
Uma loja para animais cria um plano de R$ 120 por mês. Cada cliente consome R$ 48 em produtos, comissão e impostos, e deixa R$ 72 de **margem**. Há dois custos que não dependem do número de clientes: R$ 18.000 de equipe e estrutura reservadas ao plano, e R$ 3.600 de captação, já que cada cliente novo custa R$ 180 em anúncio e desconto de entrada.

O plano precisa cobrir R$ 21.600 por mês. Divididos por R$ 72, são 300 clientes. Com 20 entradas mensais, a taxa máxima de saída é 20 dividido por 300, ou **6,7% ao mês**.

TAB|O mesmo plano com taxas de cancelamento diferentes|elaboração própria; 20 clientes novos por mês, margem de R$ 72 e custos de R$ 21.600.
| Cancelam por mês | Tamanho máximo | Resultado mensal no máximo | Mês em que empata | Caixa consumido até lá |
| 3% | 667 | +R$ 26.400 | 20 | R$ 180 mil |
| 4% | 500 | +R$ 14.400 | 23 | R$ 195 mil |
| 5% | 400 | +R$ 7.200 | 28 | R$ 216 mil |
| 6% | 333 | +R$ 2.400 | 38 | R$ 249 mil |
| 8% | 250 | -R$ 3.600 | nunca | sem limite |

A última coluna costuma ser esquecida. Mesmo o melhor caso consome R$ 180 mil antes de empatar. Quem lança o plano com R$ 60 mil em caixa quebra no meio do caminho, com clientes satisfeitos e vendas em alta.

Os cálculos supõem entrada constante e a mesma taxa para todos. Na vida real, o cliente novo cancela mais do que o antigo. Por isso o começo é pior do que a tabela, e a base madura pode ser melhor.

## Vender mais ou perder menos
Com 8% de saída, a loja perde R$ 3.600 por mês no tamanho máximo. Há dois caminhos. O dono pode dobrar as vendas, com o dobro do gasto em captação, ou pode cortar os cancelamentos pela metade.

GRAF|Gráfico 1 – Reduzir a saída rende mais do que dobrar a entrada|Resultado mensal no tamanho máximo, em R$|elaboração própria, com os valores do exemplo.
: 20 novos, 8% de saída = 25 | -3.600
: 40 novos, 8% de saída = 75 | +10.800
: 20 novos, 4% de saída = 100 | +14.400 | *

Nos dois caminhos a base chega a 500 clientes. Mas o primeiro paga por 40 clientes novos todo mês, para sempre, e o segundo continua pagando por 20. Por isso a retenção vale mais, a menos que custe mais de R$ 3.600 mensais. Esse é o orçamento máximo para segurar clientes nesse caso.

## Preço alto pelo que não se usa
Há um motivo de cancelamento que o dono raramente vê: o cliente paga e quase não usa. Um estudo acompanhou 7.752 membros de três academias dos Estados Unidos por três anos. Quem escolhia a mensalidade, acima de US$ 70, ia 4,3 vezes por mês. Cada visita saía por mais de US$ 17, e havia passe avulso de US$ 10. Mesmo assim, no contrato mensal a chance de ficar mais de um ano era 17% maior do que no anual (DellaVigna; Malmendier, 2006).

O cliente esquecido continua pagando, e por algum tempo isso ajuda quem vende. Essa receita some no mês em que ele confere a fatura do cartão. O consumidor brasileiro pode ter hábitos diferentes dos frequentadores de academia dos anos 2000, mas o indicador a observar é o mesmo: uso por cliente. Quem usou o plano uma vez ou nenhuma nos últimos 60 dias é o próximo cancelamento.

AD

## A quem oferecer desconto para ficar
A reação comum é dar desconto a quem tem maior risco de sair. Ascarza (2018) testou essa ideia e concluiu que ela pode falhar. Parte desses clientes sairá de qualquer forma, e a outra parte nem pensava nisso até receber a oferta. Rende mais dirigir a ação a quem muda de comportamento por causa dela, o que se descobre com teste: metade do grupo recebe a oferta, metade não recebe, e compara-se a saída dois meses depois.

No clube do exemplo, um desconto de R$ 30 por três meses custa R$ 90. Ele se paga se o cliente ficar ao menos dois meses a mais do que ficaria. Ofereça antes o que não tira margem: pausa de um mês, troca por um plano menor ou mudança da data de cobrança.

E separe a saída por vontade da saída por cartão vencido ou recusado. A segunda é problema de cobrança. Resolve-se com nova tentativa, aviso e Pix, sem desconto.

## Quando o teto muda
- **Plano anual pago à vista.** O dinheiro entra antes e o caixa consumido cai. Em troca, a empresa deve doze meses de serviço, e a receita precisa ser dividida por eles. Veja [quando reconhecer a receita](/artigos/quando-reconhecer-receita-assinatura-e-contrato-longo/).
- **Estrutura que já existe.** Se o plano ocupa horas vazias de uma equipe que a loja pagaria de qualquer modo, os R$ 18.000 caem, e o teto sobe. Com R$ 10.800 de custo próprio, bastam 200 clientes, e o plano aguenta 10% de saída.
- **Uso ilimitado.** Quando o cliente fiel usa muito, a margem de R$ 72 diminui justo em quem fica. Calcule a margem dos clientes com mais de um ano, em separado.
- **Mercado pequeno.** Manter 20 novos por mês durante três anos exige 720 compradores. Num bairro, pode não haver.

## O teste antes do lançamento
Escreva quatro números: margem por cliente, custo mensal próprio do plano, clientes novos por mês e custo para trazer cada um. Calcule o teto. Se ele ficar abaixo de 4% ao mês, mude o preço ou o custo antes de vender o primeiro plano, porque a folga é pequena demais para um começo.

Se o plano já existe, conte quantos dos clientes de janeiro continuam em fevereiro e calcule a taxa dos últimos seis meses. Compare com o teto. Acima dele, pare de gastar com anúncio por um mês e use o valor para descobrir por que as pessoas saem. O efeito de cada real de preço está em [preço ou volume](/artigos/preco-ou-volume-1-por-cento-lucro-operacional/), e as cláusulas do plano, em [contrato de prestação de serviços](/artigos/contrato-de-prestacao-de-servicos-modelo-e-clausulas/).
''',
    refs=["ASCARZA, Eva. Retention futility: targeting high-risk customers might be ineffective. **Journal of Marketing Research**, v. 55, n. 1, p. 80-98, 2018. Resumo. Disponível em: <https://www.ama.org/2019/04/24/escarzas-retention-futility-targeting-high-risk-customers-might-be-ineffective-wins-2018-award/>. Acesso em: 1 jan. 2027.", "DELLAVIGNA, Stefano; MALMENDIER, Ulrike. Paying not to go to the gym. **American Economic Review**, v. 96, n. 3, p. 694-719, 2006. Resumo. Disponível em: <https://ideas.repec.org/a/aea/aecrev/v96y2006i3p694-719.html>. Acesso em: 1 jan. 2027."],
    pitch='Calculamos a taxa de cancelamento que o seu plano suporta, o caixa necessário até o empate e o preço que dá folga.',
    msg='Olá! Li o artigo sobre plano de assinatura e quero saber que taxa de cancelamento o meu suporta.',
    chamada='Você envia preço, custos e a lista de entradas e saídas, e recebe o teto de cancelamento, o mês do empate e o caixa necessário.',
    faq=[
        ('Como calcular a taxa de cancelamento?', 'Divida os clientes que saíram no mês pelos que estavam ativos no primeiro dia. Se havia 250 e saíram 15, a taxa é 6%. Não inclua na conta quem entrou no próprio mês, porque isso reduz o percentual sem melhorar nada. Meça também em dinheiro: some as mensalidades perdidas e divida pela receita mensal do início. Se a taxa em dinheiro é maior do que a de clientes, os que pagam mais estão saindo. Acompanhe por turma de entrada, comparando quantos dos clientes de março continuam em junho. É a forma mais clara de ver se o plano melhorou.'),
        ('Qual é uma boa taxa de cancelamento?', 'A que fica bem abaixo do teto do seu plano. Referências de outros setores confundem, porque um software para empresas e um clube de vinhos têm margens, contratos e clientes diferentes. Uma taxa de 3% ao mês parece pequena e significa perder perto de 31% dos clientes em um ano. Uma taxa de 6% leva mais da metade. Use como meta inicial dois terços do teto: se o plano suporta 6,7%, trabalhe para ficar em 4,5%. Essa folga absorve um mês ruim de vendas ou um aumento de custo sem levar o plano ao prejuízo.'),
        ('Plano mensal ou anual: qual é melhor para a empresa?', 'O anual traz dinheiro antes e adia o cancelamento para a renovação. O mensal vende com mais facilidade, porque o cliente arrisca pouco, e mostra cedo se o serviço agrada. No estudo das academias citado no texto, o contrato mensal manteve mais gente depois de um ano do que o anual. Uma saída é oferecer os dois, com desconto no anual menor do que a perda esperada com cancelamentos. Se 5% saem por mês, o cliente mensal paga em média pouco mais de nove das doze mensalidades do primeiro ano. Cobrar dez no anual já é vantagem.'),
        ('Quanto posso gastar para conquistar um assinante?', 'Divida o custo de captação pela margem mensal para saber em quantos meses ele volta. No exemplo, R$ 180 divididos por R$ 72 dão dois meses e meio. Depois compare com o tempo médio que o cliente fica, que é 1 dividido pela taxa de cancelamento: com 5%, são 20 meses. Há folga. O erro está em parar aí, porque os custos fixos do plano também precisam ser pagos por esses clientes. Use o teto de cancelamento, que inclui as duas coisas. Se o gasto com anúncio aumentar, refaça a conta antes de aprovar a campanha.'),
        ('Posso dificultar o cancelamento para reduzir a saída?', 'No comércio pela internet, o decreto 7.962, de 2013, exige atendimento eletrônico que permita ao consumidor pedir o cancelamento (art. 4º, V). Criar obstáculos gera reclamação, contestação no cartão e processo. Há ainda o efeito na conta: quem quer sair e não consegue deixa de usar, reclama em público e não volta. O dinheiro de dois ou três meses não compensa. Facilite a saída e pergunte o motivo em uma tela só, com quatro opções. Essa resposta mostra se o problema é preço, uso, atendimento ou mudança de vida, e só os três primeiros têm conserto.'),
    ],
    fontes=[],
    leia=['preco-ou-volume-1-por-cento-lucro-operacional', 'contrato-de-prestacao-de-servicos-modelo-e-clausulas', 'quando-reconhecer-receita-assinatura-e-contrato-longo'],
    casos=[
        ('Vou lançar um plano e quero saber se fecha', 'Calculamos o teto de cancelamento, o mês do empate e o caixa que o lançamento vai consumir, com três hipóteses de venda.', 'Olá! Li o artigo sobre plano de assinatura. Vou lançar um plano e quero testar os números antes.'),
        ('Vendo todo mês e a base não cresce', 'Medimos a saída por turma e por motivo, comparamos com o teto e indicamos se o ajuste é em preço, uso ou cobrança.', 'Olá! Li o artigo sobre plano de assinatura. Minha base parou de crescer e quero entender o motivo.'),
        ('O plano cresce, mas o caixa piora', 'Separamos captação, custo próprio e receita adiantada, e mostramos em que mês o plano começa a se pagar com a saída atual.', 'Olá! Li o artigo sobre plano de assinatura. O plano cresce e o caixa piora. Quero rever a conta.'),
    ],
    venda={'h': 'Acima de 6,7% de saída, o plano do exemplo não se paga', 'abre': 'O plano de assinatura é vendido como receita certa. Ele só é certa até o cliente cancelar, e a maioria das empresas descobre a taxa de saída depois de contratar equipe. Nós fazemos essa conta antes, com os seus números:', 'faz': ['calculamos o teto de cancelamento e o caixa necessário até o empate;', 'revisamos preço, limites de uso e custo de captação;', 'redigimos o contrato do plano, com reajuste, pausa e cancelamento.'], 'manda': 'Envie o preço, o custo por cliente e quantos entraram e saíram nos últimos seis meses. Respondemos com o seu teto.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre plano de assinatura e quero calcular o teto de cancelamento do meu.'},
)
TEMA = 'preco-e-margem'
OUTROS_TEMAS = []
SUBTEMA = 'lucro-e-metas'
AREA = 'contabilidade-consultiva-e-financas'
ANCORA = 'Taxa de cancelamento máxima do plano de assinatura'
CONVITE = ('Quantos clientes cancelam o seu plano por mês? Envie as entradas e saídas, e calculamos o limite.', None)
CAPA = ("preco", lambda c: f'{c._cal(170, 170, "TODO MÊS", "120")}{c._pessoa(600, 330)}{c._pessoa(740, 330)}{c.arrow(850, 420, 1000, 420)}{c.coin(1040, 250, 105, "-6,7%", fs=58)}')
