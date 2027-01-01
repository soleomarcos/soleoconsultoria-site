# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='rota-de-entregas-quanto-a-ordem-reduz-o-percurso',
    data='2027-02-23',
    chip=('tool', 'Gestão'),
    crumb='Rota de entregas',
    title='Rota de entregas: quanto a ordem das paradas economiza',
    h1='O problema do caixeiro-viajante na sua van: quanto uma ordem melhor reduz o percurso',
    desc='Doze entregas rodam 167 km na ordem dos pedidos e 65 km na melhor ordem. Veja a conta, quando o ganho some e como testar na sua empresa em uma semana.',
    alt='Van de entregas com pontos ligados por uma linha curta',
    llms='problema do caixeiro-viajante aplicado a entregas: exemplo de 12 paradas com 167,1 km na ordem do pedido, 66,0 km pela parada mais próxima e 65,3 km no ótimo; horário marcado eleva para 86,0 km; simulação de 4 a 30 paradas; UPS Orion (Holland et al., 2017); rotas da Amazon (Ghosh et al., 2021); CLT, art. 62, I.',
    curta='se a van sai na ordem em que os pedidos chegaram, reordenar doze paradas pode cortar cerca de metade do percurso. Se o motorista já escolhe sempre a parada mais próxima, sobra pouco, perto de 9% em média na nossa simulação. O ganho maior, nesse caso, está em negociar horários: dois clientes com hora marcada aumentaram a rota do exemplo em 32%.',
    corpo='''
## Uma lista impressa às seis da manhã
Uma distribuidora de produtos de limpeza entrega para doze clientes por dia com uma van. O sistema imprime a lista na ordem em que os pedidos entraram. O motorista novo segue a folha. Roda 167 km e volta depois das seis da tarde. O antigo, que conhecia a cidade, voltava às três e meia.

Ninguém comprou outra van nem mudou de cliente. Só a ordem é diferente. Quanto uma ordem melhor reduz o percurso, e quando vale pagar por um programa que a calcule?

A pergunta serve a quem entrega com frota própria, faz visita técnica ou coleta: distribuidora, padaria, laboratório, assistência técnica. Quem contrata transportadora por entrega paga o frete de outra forma e ganha menos com a resposta.

## O caixeiro-viajante e as duas maneiras de responder
O **problema do caixeiro-viajante** pergunta qual é o caminho mais curto que passa uma vez por cada ponto e volta à origem. **Parada** é cada cliente da rota. **Percurso** é a soma dos quilômetros, do depósito ao depósito.

Há dois jeitos de resolver. O **cálculo exato** compara todas as ordens que importam e acha a melhor. A **regra prática** segue uma instrução simples, como ir sempre à parada mais próxima, e aceita um resultado bom. A diferença entre os dois é o que um programa pode acrescentar à experiência do motorista.

## Por que ninguém acerta de cabeça
Com seis paradas, existem 360 voltas diferentes. Com doze, quase 240 milhões. Com vinte, mais de um quintilhão. Cada parada nova multiplica as opções, e por isso a intuição funciona no bairro e falha na cidade inteira.

O desperdício, porém, tem uma forma visível: a linha que cruza a si mesma. Se a van passa duas vezes pela mesma região, existe ordem mais curta. Desenhar a rota de ontem no mapa já mostra o problema, sem nenhuma conta.

Há uma regra trabalhista que se liga a essa escolha. O empregado externo só fica fora do controle de jornada quando a atividade é incompatível com a fixação de horário (Brasil, 1943, art. 62, I). Um aplicativo que registra saída, parada e chegada torna o horário conhecido. A empresa que o adota precisa contar com o registro de ponto e com as horas extras que aparecerem.

## Doze entregas, três ordens
Colocamos os doze clientes em um mapa de cerca de 14 por 14 km, com o depósito no centro. A distância entre dois pontos é a linha reta multiplicada por 1,3, para imitar o desvio das ruas. Essa é a premissa mais frágil: rio, viaduto e mão única mudam o fator em cada cidade.

TAB|Percurso diário das doze entregas, em km, e custo do quilômetro em R$|elaboração própria. Custo de R$ 1,80 por km rodado (combustível, pneu e manutenção), 22 dias por mês.
| Ordem das paradas | km por dia | Custo por mês | Contra a melhor ordem |
| Ordem em que os pedidos chegaram | 167,1 | 6.617 | 156% a mais |
| Sempre a parada mais próxima | 66,0 | 2.614 | 1% a mais |
| Melhor ordem, pelo cálculo exato | 65,3 | 2.586 | |
| Melhor ordem, com dois clientes atendidos primeiro | 86,0 | 3.406 | 32% a mais |

O salto está entre a primeira e a segunda linha: 101 km por dia, perto de R$ 4 mil por mês. Nenhum programa foi necessário, só uma instrução ao motorista. Da segunda para a terceira, o cálculo exato economiza R$ 28 por mês. Nesse mapa, pagar assinatura por essa diferença daria prejuízo.

A última linha é a mais útil para quem vende. Dois clientes em lados opostos pediram entrega logo cedo. A van cruza a cidade para atendê-los e roda 21 km a mais todos os dias, ou R$ 820 por mês. Se os dois aceitarem o período da tarde, o custo some. Se não aceitarem, esse é o valor mínimo a considerar no preço deles.

AD

## O que muda com o número de paradas
Um mapa pode dar sorte. Por isso sorteamos 200 mapas para cada quantidade de paradas e repetimos a comparação.

{grafico}

O Gráfico 1 mostra que o prejuízo de seguir a ordem dos pedidos cresce rápido: com quatro paradas, a média da economia é de 15%; com doze, 50%; com trinta, 69%. A linha de baixo mede quanto a regra da parada mais próxima perde para uma rota ajustada: 4% com quatro paradas, 9% com doze, 14% com trinta. O programa começa a fazer sentido perto de vinte paradas, ou com várias vans, quando a conta passa a incluir quem leva o quê.

O ganho some em três casos. Se quase todos os clientes têm hora marcada, a agenda decide a ordem. Se a van para quinze minutos em cada cliente e anda cinco entre eles, o tempo está na descarga, e ali se deve mexer. E, se ela sai meio vazia, vale mais juntar dias de entrega por região.

## A UPS economizou, e os motoristas da Amazon discordaram
A UPS, nos Estados Unidos, criou um sistema que calcula a rota de cerca de 55 mil motoristas. Custou mais de US$ 295 milhões e tinha economia esperada de US$ 300 milhões a US$ 400 milhões por ano (Holland et al., 2017). Dá algo como US$ 5,4 mil por motorista para implantar, valor que só se dilui nessa escala.

O estudo de Ghosh et al. (2021) traz o outro lado. Com 6.112 rotas reais da Amazon em cidades americanas, os autores viram que os motoristas levavam, no teste, 18% mais tempo do que a ordem mais curta indicaria. Parte do desvio é erro. Parte é conhecimento que o mapa não tem: a doca que só abre às dez, a rua sem onde parar. Por isso o método deles aprende com as rotas dos próprios motoristas.

A lição para uma empresa de uma van é mais barata: use a ordem calculada como proposta e peça ao motorista que anote por que mudou. Três semanas de anotações corrigem o cadastro. Medir antes de mandar também funcionou em [fábricas que adotaram controles simples](/artigos/pratica-de-gestao-produtividade-estudo-fabricas/).

## O teste de uma semana
Separe as listas de cinco dias e o hodômetro de cada um. Refaça a ordem de cada lista em um aplicativo de mapas ou pela regra da parada mais próxima, e compare os quilômetros. Se a diferença passar de 20%, mude a rotina já na semana seguinte: a lista sai por região, e não por horário do pedido.

Se ficar abaixo de 10%, deixe a rota como está e examine os horários prometidos. Anote, para cada cliente com hora marcada, quantos quilômetros ele acrescenta. Com esse número na mão, o vendedor negocia o período, a empresa acerta [os custos que se repetem todo mês](/artigos/cortar-custos-fixos-aluguel-energia-folha-por-onde-comecar/) e a decisão de comprar programa ou outra van deixa de depender de impressão.
''',
    graficos=[
        {'titulo': 'Quanto mais paradas, mais cara fica a ordem dos pedidos', 'sub': 'Diferença de percurso, em %, média de 200 mapas sorteados para cada número de paradas', 'x': 'Paradas por rota', 'esq': 40, 'eixo_x': [4, 8, 12, 20, 30], 'eixo_y': [0, 20, 40, 60, 80], 'rot': ('{} paradas', '{}%'), 'fonte': 'elaboração própria, por simulação, com clientes sorteados em área de 14 por 14 km.', 'linhas': [('Economia ao trocar a ordem dos pedidos por uma rota ajustada', 'l', [(4, 15), (6, 28), (8, 38), (12, 50), (20, 62), (30, 69)], [(4, 15, (6, -10, 'start')), (12, 50, (-4, -10, 'end')), (30, 69, (0, -10, 'end'))]), ('Quanto a parada mais próxima ainda perde', 'r', [(4, 4), (6, 7), (8, 7), (12, 9), (20, 12), (30, 14)], [(12, 9, (0, -8, 'middle')), (30, 14, (0, -8, 'end'))])]},
    ],
    refs=["BRASIL. **Decreto-lei nº 5.452, de 1º de maio de 1943**. Consolidação das Leis do Trabalho. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452.htm>. Acesso em: 1 jan. 2027.","GHOSH, M. et al. **Learn global and optimize local**: a data-driven methodology for last-mile routing. [S. l.]: arXiv, 2021. (arXiv, 2112.01937). Disponível em: <https://arxiv.org/abs/2112.01937>. Acesso em: 1 jan. 2027.","HOLLAND, C. et al. UPS optimizes delivery routes. **Interfaces**, v. 47, n. 1, p. 8-23, 2017. Resumo disponível em: <https://ideas.repec.org/a/inm/orinte/v47y2017i1p8-23.html>. Acesso em: 1 jan. 2027."],
    pitch='No exemplo, trocar a ordem dos pedidos pela da parada mais próxima corta R$ 4 mil por mês, sem comprar programa. Nós medimos as suas rotas, achamos o que custa caro e escrevemos a rotina de saída.',
    msg='Olá! Li o artigo sobre rota de entregas e quero medir quanto a minha empresa pode economizar.',
    chamada='Você envia as listas de entrega de uma semana e o hodômetro, e recebe a comparação das rotas e a rotina nova de saída.',
    faq=[
        ('Um aplicativo comum de mapas resolve, ou preciso de programa próprio?', 'Para uma van e até umas dez ou doze paradas, comece pelo que é gratuito. No nosso exemplo, a regra da parada mais próxima ficou a 1% da melhor ordem, e um aplicativo de mapas ajuda a testar trocas. O programa pago passa a valer quando há mais de vinte paradas, várias vans, limite de peso ou muitos horários marcados, porque a pergunta deixa de ser só a ordem e inclui qual veículo leva cada pedido. Antes de assinar, peça um teste com as suas listas antigas e compare os quilômetros com o hodômetro.'),
        ('O motorista não quer seguir a rota do sistema. O que fazer?', 'Pergunte o motivo antes de exigir. Estudo com rotas da Amazon mostra que motoristas se afastam da ordem calculada com frequência, e parte disso reflete informação que o sistema não tem (Ghosh et al., 2021). Crie um campo simples de anotação: rua fechada, doca que abre tarde, cliente que demora a receber. Depois de três semanas, corrija o cadastro e compare os quilômetros. Se a diferença continuar sem explicação, aí é caso de orientação. Seguir a rota pode ser ordem de trabalho, desde que ela respeite limite de velocidade, descanso e jornada.'),
        ('Usar aplicativo de rota obriga a controlar a jornada do motorista?', 'Na prática, aproxima muito. A dispensa de controle vale para atividade externa incompatível com a fixação de horário (Brasil, 1943, art. 62, I). Se o aplicativo registra saída, cada parada e chegada, fica difícil dizer que o horário não podia ser conhecido, e os próprios registros servem de prova em uma ação. O caminho seguro é assumir o controle: ponto pelo aplicativo, intervalo marcado e horas extras pagas ou compensadas em acordo. Calcule isso junto com a economia de quilômetros, porque a rota mais curta também reduz as horas.'),
        ('Como calculo o custo por quilômetro da minha van?', 'Some o que aumenta quando a van roda mais: combustível, pneus, óleo, manutenção e perda de valor ligada à quilometragem. Divida pelos quilômetros do mesmo período, de preferência três meses. Seguro, IPVA e salário do motorista não mudam quando a rota encurta, então ficam fora desta conta, embora entrem no custo total da entrega. Nos exemplos desta página usamos R$ 1,80 por km como premissa. Troque pelo seu número: a economia em reais sobe ou desce na mesma proporção, e a comparação em porcentagem entre as rotas continua igual.'),
        ('Posso cobrar mais do cliente que exige horário?', 'Pode, desde que ele saiba antes. Na venda entre empresas, preço e condições de entrega são livres e entram na proposta: período da tarde sem custo, hora marcada com acréscimo. No exemplo, dois clientes com entrega cedo somam R$ 820 por mês, e esse é o ponto de partida da conversa. Muitos aceitam mudar quando veem a diferença. Na venda ao consumidor, informe o acréscimo no momento da compra, separado do preço do produto. Evite cobrar depois da entrega, porque o cliente não teve a chance de escolher outra opção.'),
    ],
    fontes=[],
    leia=['cortar-custos-fixos-aluguel-energia-folha-por-onde-comecar','pratica-de-gestao-produtividade-estudo-fabricas','divida-com-fornecedor-como-negociar-sem-perder-abastecimento'],
    casos=[
        ('Minha van roda o dia inteiro e atrasa', 'Comparamos a semana real com a melhor ordem possível e mostramos se o tempo se perde no caminho, na descarga ou no horário prometido ao cliente.', 'Olá! Li o artigo sobre rotas. A minha van atrasa e quero saber onde se perde o tempo.'),
        ('Penso em comprar um programa de rotas', 'Testamos as suas listas antigas com a regra simples e com o cálculo, e dizemos em reais quanto o programa acrescentaria por mês antes de você assinar.', 'Olá! Li o artigo sobre rotas. Quero saber se vale a pena comprar um programa.'),
        ('Prometo horário a quase todo cliente', 'Calculamos quantos quilômetros cada horário marcado acrescenta e montamos a tabela de períodos e acréscimos para o vendedor usar na negociação.', 'Olá! Li o artigo sobre rotas. Tenho muitos clientes com hora marcada e quero rever isso.'),
    ],
    venda={'h': 'A mesma van, os mesmos clientes, 101 km a menos por dia', 'abre': 'A economia do exemplo veio de mudar a ordem da lista impressa, e o segundo ganho, de conversar com dois clientes sobre horário. Fazemos essa medição com as suas entregas e deixamos a rotina funcionando:', 'faz': ['comparamos os quilômetros da sua semana com a melhor ordem de cada lista;', 'calculamos quanto custa cada horário marcado e cada região atendida;', 'escrevemos a rotina de saída, o registro das mudanças e o controle de horas do motorista.'], 'manda': 'Você envia as listas de cinco dias, os endereços e o hodômetro. Devolvemos a comparação em quilômetros e em reais, com a rotina proposta.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre rota de entregas e quero a comparação das minhas listas de uma semana.'},
)
TEMA = 'abrir-e-organizar'
OUTROS_TEMAS = []
SUBTEMA = 'processos-e-gestao'
AREA = 'gestao-administrativa-e-processos'
ANCORA = 'A ordem das entregas pode cortar metade do percurso da van'
CONVITE = ('Quantos quilômetros a sua van roda à toa? Comparamos uma semana de listas.', None)
CAPA = ("tool", lambda c: f'<g filter="url(#sh)"><path d="M210 470 L330 210 L560 160 L760 250 L980 190 L1040 430 L800 500 L520 400 Z" fill="none" stroke="{c.GOLD}" stroke-width="12" stroke-linejoin="round" stroke-dasharray="26 14"/>' + ''.join(f'<path d="M{x} {y} q-38 -46 -38 -76 a38 38 0 0 1 76 0 q0 30 -38 76 z" fill="url(#cream)"/><circle cx="{x}" cy="{y-76}" r="15" fill="{c.INK}"/>' for x, y in ((330, 210), (560, 160), (760, 250), (980, 190), (1040, 430), (800, 500), (520, 400))) + f'<path d="M110 430 h130 v-60 h60 l44 48 v62 h-234 z" fill="#fff"/><path d="M256 384 h38 l28 32 h-66 z" fill="{c.INK}" opacity=".8"/><circle cx="160" cy="484" r="25" fill="{c.GOLD}"/><circle cx="292" cy="484" r="25" fill="{c.GOLD}"/></g>')
