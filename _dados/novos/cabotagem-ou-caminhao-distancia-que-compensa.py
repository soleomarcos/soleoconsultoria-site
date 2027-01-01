# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='cabotagem-ou-caminhao-distancia-que-compensa',
    data='2027-02-17',
    chip=('preco', 'Transporte'),
    crumb='Cabotagem ou caminhão',
    title='Cabotagem ou caminhão: a partir de que distância compensa',
    h1='Cabotagem ou caminhão: em que distância o navio passa a custar menos',
    desc='Com 100 km de caminhão nas pontas, o navio vence acima de 482 km. Longe do porto, só perto de 946 km. Veja a conta que inclui o estoque parado.',
    alt='Três barras crescentes e uma moeda com o número 482',
    llms='cabotagem para empresa média: distâncias de equilíbrio de 482, 714 e 946 km (Costa, UFRJ, 2024), teto de cotação porta a porta calculado com o piso da ANTT de 2026 e o custo do estoque em trânsito, AFRMM de 8% e a Lei 15.599/2026, e comparação com estudos europeus.',
    curta='o navio fica mais barato a partir de 482 km quando a carga roda 100 km de caminhão nas pontas, de 714 km quando roda 200 e de 946 km quando roda 300, segundo estudo da UFRJ de 2024. Esses números olham só o transporte. Mercadoria cara perde a vantagem no caminho, porque fica mais dias parada: na rota de Santos a Suape, uma economia de 30% no frete desaparece quando a carga vale perto de R$ 1,3 milhão.',
    corpo='''
## Um contêiner por semana para o Nordeste
Uma indústria do interior paulista manda um contêiner por semana a um distribuidor em Pernambuco. Sempre foi de carreta: 2.731 km por estrada, menos de três dias de viagem. O vendedor de uma empresa de navegação oferece levar por mar, com retirada na fábrica e entrega na porta do cliente, por um preço menor e um prazo maior.

A dúvida costuma parar no preço do frete. Para decidir, faltam duas informações: a distância entre a fábrica e o porto, e quanto custa deixar a mercadoria mais dez dias sem ser vendida.

## O que se contrata quando se contrata o navio
**Cabotagem** é a navegação entre portos do mesmo país. Na modalidade **porta a porta**, a empresa de navegação também contrata os caminhões que buscam e entregam o contêiner, e cobra um valor só. O contratante lida com um fornecedor, mas paga por quatro operações: caminhão até o porto, embarque, mar e caminhão do porto ao cliente.

É por isso que existe uma distância mínima. O mar custa pouco por quilômetro, enquanto as pontas e a movimentação no porto custam quase o mesmo em uma viagem curta ou longa. Quanto maior o trecho marítimo, mais esse custo fixo se dilui.

## Três distâncias de equilíbrio, conforme as pontas
Costa (2024), em dissertação da UFRJ, comparou rotas que saem de Santos. O ponto em que a cabotagem passa a custar menos depende do quanto se roda de caminhão antes e depois do porto:

GRAF|Gráfico 1 – Cada 100 km a mais nas pontas empurram o equilíbrio em 232 km|Distância a partir da qual a cabotagem custa menos, em km|elaboração própria, com base em Costa (2024)
: 100 km de caminhão nas pontas = 482 | 482 km | *
: 200 km de caminhão nas pontas = 714 | 714 km
: 300 km de caminhão nas pontas = 946 | 946 km

Com 100 km de caminhão nas pontas, o navio empata aos 482 km. Fábrica e cliente perto do porto podem pensar em navio já em rotas de 500 a 700 km. Quem roda 300 km de caminhão para usar o porto só deve pedir cotação quando a rota passa de mil quilômetros. Na rota do exemplo, de 2.731 km, o navio passa com folga em qualquer das três linhas.

O autor não detalha como chegou aos valores de equilíbrio, e os custos vêm de um simulador público de 2024. Use os três números para decidir se vale pedir cotação. A decisão final pede preço real.

## Quanto posso pagar, no máximo, pelo navio
O teste abaixo inverte a pergunta. Em vez de adivinhar o preço da cabotagem, calcula o maior valor que ela pode cobrar sem perder para o caminhão. O preço do caminhão é o piso da ANTT para contêiner em veículo de seis eixos: R$ 7,4986 por quilômetro mais R$ 662,01 por viagem, sem pedágio (ANTT, 2026). Do piso se desconta o custo do dinheiro parado nos dias a mais.

As premissas são três. O custo do capital da empresa é de 18% ao ano, valor hipotético. A espera pelo próximo navio é de 3,5 dias em média, estimativa do Blog dos Transportes (2026) para linhas com uma saída por semana. E as duas pontas tomam mais dois dias. Os tempos de mar e de estrada são os de Costa (2024).

TAB|Teto da cotação porta a porta, saindo de Santos, em R$|elaboração própria, com base em ANTT (2026), Blog dos Transportes (2026) e Costa (2024).
| Destino e distância por estrada | Piso do caminhão | Dias a mais | Teto com carga de 300 mil | Teto com carga de 3 milhões |
| Itaguaí, 475 km | 4.224 | 7,3 | 3.151 | Nenhum |
| Salvador, 2.064 km | 16.139 | 8,6 | 14.863 | 3.379 |
| Suape, 2.731 km | 21.141 | 9,9 | 19.674 | 6.469 |
| Pecém, 3.194 km | 24.613 | 11,5 | 22.917 | 7.660 |
| Manaus, 3.960 km | 30.356 | 15,5 | 28.069 | 7.487 |

Com carga de R$ 300 mil, o navio para Suape serve se custar até R$ 19.674. O estoque em trânsito come só R$ 1.467. Com carga de R$ 3 milhões, como eletrônicos ou medicamentos, o mesmo atraso custa R$ 14.671, e a cotação teria de ficar abaixo de R$ 6.469. Em Itaguaí, a mercadoria cara nem chega a ter teto: o custo da espera passa do frete inteiro.

AD

A virada pode ser calculada. Se o navio custar 30% menos do que o caminhão na rota de Suape, a economia some quando a carga vale perto de R$ 1,3 milhão. Abaixo disso, a economia supera o custo do tempo. Acima, a empresa troca frete por juros.

Duas premissas mexem muito no resultado. Com capital a 12% ao ano, a carga de equilíbrio sobe para cerca de R$ 1,9 milhão. E uma semana de atraso no porto acrescenta perto de R$ 1.036 para a carga de R$ 300 mil, o que ainda não muda a escolha.

## O adicional de 8% que pode entrar no frete
O transporte por água paga o Adicional ao Frete para a Renovação da Marinha Mercante, o **AFRMM**. Na cabotagem a alíquota é de 8% sobre o frete marítimo (Brasil, 2022). Cargas com origem ou destino em portos do Norte e do Nordeste ficaram fora da cobrança por um prazo que a Lei nº 15.599 estendeu até 8 de janeiro de 2027 (Brasil, 2026). Um projeto aprovado na Câmara leva o benefício até 2032 e, na última notícia consultada, aguardava o Senado (Jornal O Polo, 2026).

Peça que a cotação mostre o adicional em linha separada. Sobre um frete marítimo de R$ 8 mil, ele vale R$ 640, e a diferença precisa constar do contrato, com a regra para o caso de a cobrança mudar durante o ano.

A mesma lei de 2022, conhecida como BR do Mar, ampliou as possibilidades de afretar embarcações estrangeiras, inclusive para atender contratos de longo prazo. O objetivo declarado é aumentar a oferta e a concorrência. Para quem embarca toda semana, isso dá argumento para negociar volume anual em vez de preço por viagem.

## Na Europa, o ponto de equilíbrio varia entre 400 e 1.050 km
Santos e outros (2022) reuniram estudos europeus sobre o transporte marítimo de curta distância. Os pontos de equilíbrio encontrados foram de 400, 500 e 1.050 km. A faixa contém os três valores brasileiros, e a razão da variação é a mesma: a posição dos portos em relação às fábricas e a frequência dos navios.

A diferença está na frequência. Onde há saída diária, a espera quase desaparece e cargas de valor maior entram na conta. Com saída semanal, um contêiner que perde o navio de terça-feira só viaja na outra terça.

## Um teste com um contêiner, em seis semanas
Escolha a rota mais longa e a mercadoria de menor valor por contêiner. Peça duas cotações de porta a porta, compare com o teto da tabela e embarque uma unidade por semana durante seis semanas, mantendo o estoque de segurança do cliente alto no começo. Anote a data de saída da fábrica e a de chegada.

Ao final, substitua os 9,9 dias da conta pelo prazo medido. Se a entrega oscilar muito, o estoque extra do cliente precisa entrar no custo. Confira também o contrato, porque a responsabilidade por avaria muda entre estrada e mar, como explica o artigo sobre o [contrato de transporte de carga](/artigos/contrato-de-transporte-de-carga-roubo-avaria-atraso/). Quem usa frota própria deve refazer a comparação com o seu [custo por quilômetro](/artigos/frete-proprio-ou-terceirizado-custo-por-quilometro/), e quem busca cortar despesas pode começar pela lista de [custos fixos](/artigos/cortar-custos-fixos-aluguel-energia-folha-por-onde-comecar/).
''',
    graficos=[],
    refs=["ANTT. Agência Nacional de Transportes Terrestres. **Portaria SUROC nº 22, de 28 de setembro de 2026**. Atualiza os coeficientes dos pisos mínimos de frete. Brasília, DF: ANTT, 2026. Disponível em: <https://www.contadores.cnt.br/legislacoes/portaria-suroc-no-22-de-28-09-2026.html>. Acesso em: 1 jan. 2027.","BLOG DOS TRANSPORTES. **Cabotagem porta a porta**: carga doméstica cai 1,9% no 3º tri. 23 nov. 2026. Disponível em: <https://blogdostransportes.com.br/cabotagem-porta-a-porta-custo-espera/>. Acesso em: 1 jan. 2027.","BRASIL. **Lei nº 14.301, de 7 de janeiro de 2022**. Institui o Programa de Estímulo ao Transporte por Cabotagem (BR do Mar). Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_Ato2019-2022/2022/Lei/L14301.htm>. Acesso em: 1 jan. 2027.","BRASIL. **Lei nº 15.599, de 28 de dezembro de 2026**. Prorroga a não incidência do AFRMM. Caxias do Sul: Efficienza, 2026. Disponível em: <https://efficienza.com.br/lei-no-15-599-de-28-de-dezembro-de-2026/>. Acesso em: 1 jan. 2027.","COSTA, P. M. R. M. **Cabotagem**: uma alternativa sustentável ao transporte de carga brasileiro. Dissertação (Mestrado em Engenharia de Transportes) – COPPE, Universidade Federal do Rio de Janeiro, Rio de Janeiro, 2024. Disponível em: <https://pet.coppe.ufrj.br/images/documentos/dissertacoes/2024/Dissertacao_Paulo_Marcelo_Raposo_Machado_Costa.pdf>. Acesso em: 1 jan. 2027.","JORNAL O POLO. **Câmara aprova prorrogação de benefício sobre AFRMM até 2032**. 31 ago. 2026. Disponível em: <https://www.jornalopolo.com.br/camara-aprova-prorrogacao-de-beneficio-sobre-afrmm-ate-2032-medida-afeta-logistica-da-zona-franca-de-manaus/>. Acesso em: 1 jan. 2027.","SANTOS, T. A.; FONSECA, M. A.; MARTINS, P.; SOARES, C. G. Integrating short sea shipping with trans-European transport networks. **Journal of Marine Science and Engineering**, v. 10, n. 2, art. 218, 2022. Disponível em: <https://www.mdpi.com/2077-1312/10/2/218/html>. Acesso em: 1 jan. 2027."],
    pitch='Na rota de Santos a Suape, o navio serve até R$ 19.674 para uma carga de R$ 300 mil e só até R$ 6.469 para uma de R$ 3 milhões. Nós calculamos o teto das suas rotas e revisamos o contrato antes do primeiro embarque.',
    msg='Olá! Li o artigo sobre cabotagem e quero calcular o teto de frete das minhas rotas.',
    chamada='Você envia origem, destino, valor médio da carga e o frete atual, e recebe o teto da cotação por rota.',
    faq=[
        ('Cabotagem serve para empresa pequena ou média?', 'Serve quando a empresa fecha ao menos um contêiner por rota com alguma regularidade e consegue planejar a venda com duas semanas de antecedência. Quem manda volumes menores pode usar carga consolidada, em que vários donos dividem o contêiner, com prazo maior e mais manuseio. O porte pesa menos do que três fatores: distância entre os portos, caminho de caminhão nas pontas e valor da mercadoria. Uma empresa média com produto de baixo valor e rota de 2 mil quilômetros tem um caso melhor do que uma grande com produto caro e rota de 600.'),
        ('Quanto tempo a mais leva?', 'Nas rotas do estudo da UFRJ, Santos a Salvador leva cinco dias de mar contra 45 horas de estrada, e Santos a Manaus leva quatorze dias contra 97 horas (Costa, 2024). Some a espera pelo navio e as duas pontas de caminhão. Na conta deste artigo, a diferença total vai de 7,3 dias na rota mais curta a 15,5 dias na de Manaus. O prazo anunciado pela empresa de navegação costuma contar de porto a porto, então pergunte quando a mercadoria sai da fábrica e quando chega ao cliente.'),
        ('O piso mínimo de frete da ANTT vale para o navio?', 'O piso é uma regra do transporte rodoviário, e não alcança o trecho marítimo. Ele aparece nas pontas, porque os caminhões que levam e trazem o contêiner estão sujeitos à tabela. Neste artigo, o piso serve como referência do preço do caminhão na rota inteira. O valor de mercado pode estar acima, o que aumenta o teto para o navio. Use a tabela em vigor na data: os números daqui são os da portaria de setembro de 2026, e a agência costuma atualizar os coeficientes em janeiro e julho.'),
        ('O que é o AFRMM e quem paga?', 'É um adicional cobrado sobre o frete do transporte por água, destinado a financiar a marinha mercante. Na cabotagem a alíquota é de 8% do frete marítimo (Brasil, 2022), e quem recebe a mercadoria costuma arcar com ele, direta ou indiretamente. Para portos do Norte e do Nordeste havia uma dispensa com data final em 8 de janeiro de 2027 (Brasil, 2026). Antes de fechar o contrato, confirme a situação na data do embarque e escreva quem suporta a diferença se a dispensa acabar ou for renovada.'),
        ('E o risco de roubo, muda alguma coisa?', 'O trecho por mar reduz as horas de estrada, e isso costuma ajudar no custo do seguro e na negociação do gerenciamento de risco. As pontas continuam expostas, sobretudo perto dos grandes portos. Peça à seguradora uma cotação para a rota combinada, com a lista de exigências de cada trecho, e compare com a apólice atual. Uma economia de seguro entra na conta do teto: se o prêmio cair R$ 500 por embarque, o navio pode custar R$ 500 a mais e ainda empatar com o caminhão.'),
    ],
    fontes=[],
    leia=['frete-proprio-ou-terceirizado-custo-por-quilometro','contrato-de-transporte-de-carga-roubo-avaria-atraso','cortar-custos-fixos-aluguel-energia-folha-por-onde-comecar'],
    casos=[
        ('Mando carga toda semana para outra região', 'Calculamos o teto da cotação por rota, com o valor da sua mercadoria e o seu custo de capital, e dizemos em quais vale pedir preço de navio.', 'Olá! Li o artigo sobre cabotagem. Mando carga toda semana e quero comparar com o navio.'),
        ('Recebi uma proposta de porta a porta', 'Conferimos prazo real, adicional de 8%, responsabilidade por avaria e multa por contêiner parado, e devolvemos a lista do que renegociar.', 'Olá! Li o artigo sobre cabotagem. Recebi uma proposta porta a porta e quero conferir antes de assinar.'),
        ('Meu produto é caro e o frete pesa', 'Medimos quanto o estoque em trânsito custa por dia e comparamos com outras saídas, como lote menor, estoque regional e contrato anual de frete rodoviário.', 'Olá! Li o artigo sobre cabotagem. Minha carga é de alto valor e quero reduzir o custo do frete.'),
    ],
    venda={'h': 'Acima de 482 km, o navio já pode custar menos', 'abre': 'A distância abre a possibilidade, e o valor da carga decide. Na rota de Suape, o mesmo navio que economiza para uma carga de R$ 300 mil dá prejuízo para uma de R$ 3 milhões. Com os seus números, a resposta cabe em uma tabela:', 'faz': ['calculamos o teto da cotação de cada rota, com prazo e custo do estoque;', 'comparamos as propostas porta a porta, com o adicional de 8% em separado;', 'revisamos prazo, avaria e reajuste no contrato de transporte.'], 'manda': 'Você envia as rotas, o valor médio das cargas e os fretes dos últimos três meses. Devolvemos a tabela com o teto de cada uma.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre cabotagem e quero saber em quais rotas o navio compensa.'},
)
TEMA = 'setores-regulados'
OUTROS_TEMAS = ['preco-e-margem']
SUBTEMA = 'transporte'
AREA = 'contabilidade-consultiva-e-financas'
ANCORA = 'Cabotagem ou caminhão: as três distâncias em que o navio passa a vencer'
CONVITE = ('Qual é o teto de frete do navio na sua rota? Calculamos com o valor da sua carga.', None)
CAPA = ("preco", lambda c: f'{c._barras(230, 500, [150, 225, 300], (0,), 110, 34)}{c.arrow(700, 320, 820, 320)}{c.coin(980, 320, 118, "482", fs=70)}')
