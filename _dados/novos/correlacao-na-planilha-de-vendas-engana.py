# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='correlacao-na-planilha-de-vendas-engana',
    data='2027-01-29',
    chip=('credito', 'Números'),
    crumb='Correlação e vendas',
    title='Correlação de 0,99 entre anúncio e venda pode ser ilusão',
    h1='Correlação na planilha de vendas: por que anúncio e faturamento sobem juntos e a verba pode não estar fazendo nada',
    desc='A planilha dava 0,99 entre anúncio e venda. Tirando o calendário, deu zero. Veja o teste de dez minutos antes de aumentar a verba de anúncio.',
    alt='Duas linhas que sobem juntas sobre uma planilha',
    llms='correlação espúria em planilha de vendas: caso hipotético de loja com r de 0,99 em nível e zero na comparação com o ano anterior; levantamento próprio com sete segmentos do varejo (IBGE, jan/2022 a out/2026), 10 de 21 pares acima de 0,5 em nível e nenhum na variação em 12 meses; Granger e Newbold (1974); experimento do eBay (Blake, Nosko e Tadelis, 2015); teste por região ou semana.',
    curta='porque as duas podem estar seguindo uma terceira coisa: o calendário, a inflação ou o crescimento da cidade. No caso deste texto, a correlação entre anúncio e venda era de 0,99. Comparando cada mês com o mesmo mês do ano anterior, caiu para zero. O teste leva dez minutos na planilha, e a prova final é desligar o anúncio em uma parte do público.',
    corpo='''
## O pedido de dobrar a verba
Marcela tem uma loja de presentes. Em janeiro, o rapaz que cuida dos anúncios chegou com uma planilha e um pedido: passar a verba de R$ 53 mil para R$ 106 mil no ano. O argumento cabia em uma linha. A correlação entre o gasto com anúncio e a venda do mês era de **0,99**, quase perfeita.

Marcela conhece a loja, e algo a incomodava. Dezembro sempre vende mais. E a verba também é maior em dezembro, porque ela mesma manda aumentar. Quem estava puxando quem?

O caso é inventado, com números montados para caber em uma página. A armadilha é real, e aparece sempre que alguém põe duas colunas lado a lado: anúncio e venda, treinamento e produção, visitas e contratos.

## O que o 0,99 mede
**Correlação** é um número de -1 a 1 que diz se duas colunas andam no mesmo sentido. Perto de 1, sobem e descem juntas. Perto de zero, não há padrão em linha reta. No Excel, a função é =CORREL(B2:B13;C2:C13).

O número não informa o motivo. Há quatro possíveis: o anúncio traz venda; a venda alta faz a loja anunciar mais; uma terceira causa move as duas; ou é coincidência. A correlação é a mesma nos quatro casos, e a decisão sobre a verba é diferente em cada um.

## A planilha de Marcela, com uma coluna a mais
O contador da loja pediu os dados do ano anterior e acrescentou uma conta: a diferença entre cada mês e o mesmo mês do ano passado.

TAB|Anúncio e venda da loja, em milhares de reais|dados hipotéticos. Alta: diferença em relação ao mesmo mês do ano anterior.
| Mês | Anúncio | Venda | Alta do anúncio | Alta da venda |
| Janeiro | 3,0 | 82 | 1,0 | 9 |
| Março | 3,1 | 86 | 1,1 | 10 |
| Junho | 3,9 | 92 | 1,2 | 11 |
| Setembro | 4,3 | 96 | 1,8 | 7 |
| Novembro | 6,5 | 128 | 2,8 | 9 |
| Dezembro | 8,0 | 152 | 3,1 | 8 |
= Ano todo | 53,0 | 1.192 | 19,0 | 99 |

Leia as duas últimas colunas. Em janeiro, a verba subiu R$ 1 mil, e a venda, R$ 9 mil. Em dezembro, a verba subiu o triplo disso, e a venda, R$ 8 mil. Com os doze meses, a correlação entre as diferenças é **zero**.

A loja cresceu entre R$ 6 mil e R$ 11 mil em todos os meses, com muito ou com pouco anúncio a mais. Pode ter sido o bairro, o preço, a vitrine. A planilha não diz o que foi. Diz que a verba extra não explica a diferença entre um mês e outro.

## Sete ramos do varejo, a mesma ilusão
Seria uma peculiaridade do exemplo? Fizemos o teste com dados públicos: o volume de vendas de sete segmentos do comércio, mês a mês, de janeiro de 2022 a outubro de 2026 (Banco Central do Brasil, 2026). São 21 pares possíveis.

Com os números puros, 10 dos 21 pares tinham correlação de 0,5 ou mais. Supermercado e loja de roupa pareciam andar de mãos dadas, com 0,71. Comparando cada mês com o do ano anterior, **nenhum** dos 21 passou de 0,5, e supermercado com roupa foi a -0,16. O que unia os dois era o calendário, com dezembro à frente.

GRAF|Gráfico 1 – Correlação antes e depois de tirar o calendário|Números puros e variação em doze meses; resultado abaixo de zero aparece sem barra|elaboração própria, com dados do IBGE em Banco Central do Brasil (2026). Supermercados com móveis e com roupas, jan. 2022 a out. 2026; salário mínimo com farmácias, 2016 a 2026
: Mínimo e farmácia, puro = 93 | 0,93
: Mínimo e farmácia, variação = 0 | -0,08 | *
: Mercado e roupa, puro = 71 | 0,71
: Mercado e roupa, variação = 0 | -0,16 | *
: Mercado e móveis, puro = 69 | 0,69
: Mercado e móveis, variação = 0 | 0,00 | *

O par do alto do gráfico mostra a segunda armadilha, a da tendência. O salário mínimo e a venda das farmácias cresceram por dez anos, cada um pelos seus motivos. Quaisquer duas coisas que crescem por dez anos terão correlação alta.

Isso foi demonstrado em 1974. Clive Granger, que mais tarde recebeu o Nobel, e Paul Newbold sortearam no computador cem pares de séries sem relação alguma. O teste usual apontou ligação em 76 dos cem (Granger; Newbold, 1974). A recomendação deles é a que o contador seguiu: trabalhar com as diferenças.

AD

## O eBay desligou os anúncios para ver
Tirar o calendário elimina a explicação falsa mais comum. Não prova que o anúncio falha. Para isso, é preciso mexer nele.

O eBay fez o teste. A conta tradicional, com os dados históricos, dizia que o anúncio em buscador rendia mais de 4.000%. A empresa então desligou os anúncios em 68 de 210 regiões dos Estados Unidos, por sessenta dias. A venda quase não mudou: o anúncio respondia por 0,66% dela, e o retorno era **negativo**, de -63% (Blake; Nosko; Tadelis, 2015).

O que tinha acontecido? A maior parte de quem clicava já ia comprar. Quando o anúncio do nome da marca sumiu, 99,5% daquelas visitas chegaram pelo resultado comum da busca. Houve exceção: entre pessoas novas ou que compravam raramente, o anúncio trazia venda.

Atenção ao tamanho. O eBay era conhecido por todos, e a loja de Marcela não é. Um negócio novo pode depender do anúncio para ser encontrado. Por isso o resultado do eBay não se copia. O método, sim.

## O teste que cabe na sua loja
TAB|Três testes, do mais simples ao mais seguro|elaboração própria.
| Teste | Como fazer | O que responde |
| Diferença anual | Subtraia o mesmo mês do ano anterior e refaça a correlação | A ligação sobrevive ao calendário? |
| Semana sim, semana não | Sorteie oito semanas, quatro com e quatro sem anúncio | A venda cai quando desliga? |
| Por região | Desligue em bairros ou cidades sorteados por 60 dias | Quanto da venda depende do anúncio? |

Três cuidados mudam o resultado. Sorteie, em vez de escolher: se você desligar na semana fraca, o anúncio parecerá ótimo. Evite datas comemorativas. E conte a venda total da loja, não a que o painel do anúncio atribui a si mesmo, porque quem compraria de qualquer forma também clica.

Marcela sorteou. Ficou com a verba do ano anterior nas semanas normais e pôs o dinheiro novo em um público que nunca tinha comprado. O pedido de dobrar ficou para depois do teste.

## Onde mais isso acontece
Um gerente mostra que as equipes com mais treinamento vendem mais. Talvez as que vendem mais recebam mais treinamento. Uma consultoria mostra que clientes que usam o aplicativo gastam o dobro. Talvez os que gastam o dobro baixem o aplicativo. Há contrato com bônus preso a indicador desse tipo, e a empresa paga por algo que aconteceria sozinho.

Antes de assinar um pagamento por resultado, defina em relação a que ele será medido: ao ano anterior, a uma região sem ação ou a um grupo sorteado. Vale para a agência, para o consultor e para a [comparação entre preço e volume](/artigos/preco-ou-volume-1-por-cento-lucro-operacional/).

## Antes de aumentar a verba, subtraia o ano passado
Correlação serve para levantar suspeita, e é boa nisso. Decisão pede um passo a mais. Abra a planilha, crie a coluna da diferença anual e calcule de novo. Se o número despencar, você acaba de economizar a verba nova. Se resistir, faça o teste do sorteio: aí o aumento terá um motivo, e a [previsão de vendas](/artigos/previsao-de-demanda-qual-metodo-erra-menos/) do ano pode contar com ele.
''',
    refs=["BANCO CENTRAL DO BRASIL. **Sistema Gerenciador de Séries Temporais**: volume de vendas no varejo (séries 1483, 1496, 1509, 1522, 1548, 20099 e 20102, com dados do IBGE), salário mínimo (1619) e taxa de desocupação (24369). Brasília, DF, 2026. Disponível em: <https://api.bcb.gov.br/dados/serie/bcdata.sgs.1509/dados?formato=json&dataInicial=01/01/2016&dataFinal=30/11/2026>. Acesso em: 31 dez. 2026.", "BLAKE, T.; NOSKO, C.; TADELIS, S. Consumer heterogeneity and paid search effectiveness: a large-scale field experiment. **Econometrica**, v. 83, n. 1, p. 155-174, 2015. Disponível em: <https://faculty.haas.berkeley.edu/stadelis/BNT_ECMA_rev.pdf>. Acesso em: 31 dez. 2026.", "GRANGER, C. W. J.; NEWBOLD, P. Spurious regressions in econometrics. **Journal of Econometrics**, v. 2, n. 2, p. 111-120, 1974. Disponível em: <https://gwern.net/doc/economics/1974-granger.pdf>. Acesso em: 31 dez. 2026."],
    pitch='Refazemos a conta do seu anúncio, do bônus ou do treinamento sem o efeito do calendário e montamos o teste.',
    msg='Olá! Li o artigo sobre correlação e quero conferir se o gasto da minha empresa dá resultado.',
    chamada='Você envia a planilha com o gasto e a venda de dois anos, e recebe a conta refeita e o teste a fazer.',
    faq=[
        ('A partir de que valor a correlação é boa?', 'Não há número que sirva para todos os casos, e o exemplo da loja mostra por quê: 0,99 virou zero. Antes de olhar o tamanho, veja quantos meses há na conta e se as duas colunas têm tendência ou estação. Com doze pontos, correlações de 0,5 aparecem por acaso com alguma frequência. Use pelo menos 24 meses, sempre com a diferença em relação ao ano anterior. Depois disso, um valor de 0,4 ou 0,5 já justifica um teste. Mesmo um valor alto não dispensa a pergunta sobre o que mais mudou no período.'),
        ('Minha loja tem menos de dois anos. Como tiro o calendário?', 'Sem ano anterior, compare com algo que sofra a mesma estação. Pode ser o índice de vendas do seu ramo, publicado todo mês pelo IBGE, ou outra loja sua que não recebeu a ação. Divida a sua venda pelo índice e veja se a relação com o gasto continua. Outra saída é encurtar o período: trabalhe por semana e faça o sorteio de semanas com e sem anúncio. Em dois meses, você terá uma resposta melhor do que a de dois anos de planilha, porque foi você quem mexeu na causa.'),
        ('O painel do anúncio mostra as vendas que ele gerou. Não basta?', 'O painel mostra vendas de quem viu ou clicou no anúncio, o que não é igual a vendas causadas por ele. No teste do eBay, quase todas as pessoas que clicavam no anúncio do nome da marca chegaram ao site pelo resultado comum quando ele foi desligado (Blake; Nosko; Tadelis, 2015). Use o painel para comparar um anúncio com outro. Para decidir a verba total, olhe o caixa da loja inteira com e sem a campanha. Se a soma das vendas atribuídas pelas plataformas passar da sua venda real, já há contagem dupla.'),
        ('Posso escrever no contrato que a agência só recebe por venda nova?', 'Pode, e o mais importante é definir o que é venda nova. Uma forma simples é pagar sobre o que exceder o mesmo mês do ano anterior corrigido pelo índice do ramo. Outra é pagar por cliente que nunca comprou, conferido pelo cadastro. Escreva a fonte dos números, a data do fechamento, quem confere e o que ocorre quando houver discordância. Sem isso, a agência apresenta o painel e a empresa apresenta o caixa, e os dois têm razão. As cláusulas estão no [modelo de contrato de prestação de serviços](/artigos/contrato-de-prestacao-de-servicos-modelo-e-clausulas/).'),
        ('Correlação zero significa que o anúncio não funciona?', 'Não. Significa que os seus dados não mostram a ligação. O anúncio pode agir com atraso, trazer cliente que compra dois meses depois ou apenas impedir que a venda caia. Pode também ter variado pouco, e quando a causa quase não muda, o efeito não aparece na conta. Por isso, teste antes de cortar. Desligue em uma parte sorteada do público, por tempo suficiente para o seu ciclo de compra, e compare. Se a venda não cair, corte com tranquilidade e guarde o resultado.'),
    ],
    fontes=[],
    leia=['preco-ou-volume-1-por-cento-lucro-operacional', 'previsao-de-demanda-qual-metodo-erra-menos', 'nps-preve-crescimento-o-que-dizem-os-estudos'],
    casos=[
        ('Gasto com anúncio todo mês e não sei se dá retorno', 'A resposta está em dois anos de planilha e em um teste curto. Refazemos a conta sem o efeito do calendário e escolhemos onde desligar o anúncio para comparar.', 'Olá! Li o artigo sobre correlação. Gasto com anúncio todo mês e quero saber se ele traz venda.'),
        ('Pago bônus ou comissão por um indicador', 'Se o indicador sobe sozinho, a empresa paga pelo calendário. Conferimos a ligação com o resultado e reescrevemos a regra, com base de comparação e fonte dos números.', 'Olá! Li o artigo sobre correlação. Pago bônus por indicador e quero conferir se ele mede resultado.'),
        ('Recebi um relatório que promete retorno alto', 'Antes de assinar, vale saber em relação a que o retorno foi medido. Lemos o relatório, apontamos o que falta e propomos a cláusula de teste para o contrato.', 'Olá! Li o artigo sobre correlação. Recebi uma proposta com promessa de retorno e quero uma leitura dos números.'),
    ],
    venda={'h': 'A correlação era de 0,99 e virou zero em uma coluna', 'abre': 'Dobrar a verba teria custado R$ 53 mil por ano, com base em uma planilha correta e uma conclusão errada. O mesmo erro se repete em bônus, comissão e contrato com agência. Nós conferimos o número antes que ele vire despesa fixa:', 'faz': ['refazemos a conta de dois anos sem o efeito de estação, inflação e crescimento;', 'desenhamos o teste por semana ou região, com sorteio e prazo;', 'escrevemos a cláusula de pagamento por resultado, com base de comparação e fonte.'], 'manda': 'Envie primeiro a planilha com o gasto e a venda por mês, do jeito que está. Devolvemos a leitura e o teste sugerido.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre correlação e quero conferir se o gasto da minha empresa dá resultado.'},
)
TEMA = 'economia-e-comportamento'
OUTROS_TEMAS = ['preco-e-margem']
SUBTEMA = 'como-a-empresa-decide'
AREA = 'contabilidade-consultiva-e-financas'
ANCORA = 'Correlação na planilha: o teste de dez minutos'
CONVITE = ('Seu relatório mostra duas linhas que sobem juntas? Envie a planilha, e dizemos se uma causa a outra.', None)
CAPA = ("tool", lambda c: f'{c.doc(230, 150, 270, 360, 9)}{c._barras(560, 500, [90, 150, 210, 290], (3,), 60, 16)}{c.arrow(870, 420, 1000, 250)}')
