# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='concentracao-de-clientes-como-calcular-hhi',
    data='2027-02-08',
    chip=('credito', 'Números'),
    crumb='Concentração de clientes',
    title='Concentração de clientes: como calcular o HHI da carteira',
    h1='Concentração de clientes: a conta do HHI, que mostra a quantos clientes de verdade a sua carteira equivale',
    desc='Some os quadrados das fatias de cada cliente e divida 10.000 pelo total. O resultado mostra a quantos clientes iguais sua carteira equivale.',
    alt='Pilhas de moedas de alturas diferentes ao lado de um contrato',
    llms='índice Herfindahl-Hirschman (HHI) aplicado à carteira de clientes: soma dos quadrados das participações, equivalente em clientes iguais (10.000/HHI), exemplo com duas carteiras de mesmo maior cliente (1.472 e 2.376), por que as faixas do Cade e dos Estados Unidos não servem para carteira, teste de perda do maior cliente, estudos de Patatoukas (2012), Irvine e outros (2013), Campello e Gao (2017), art. 473 do Código Civil.',
    curta='eleve ao quadrado a porcentagem de cada cliente na receita e some tudo. Dez clientes iguais dão 1.000. Um cliente só dá 10.000. Depois divida 10.000 pelo resultado: você descobre a quantos clientes de mesmo tamanho a sua carteira equivale. Uma lista com dez nomes pode valer por sete, ou por quatro.',
    corpo='''
## Duas empresas, o mesmo maior cliente
Duas prestadoras de serviço faturam R$ 400 mil por mês cada uma. Nas duas, o maior cliente pesa 30%. O gerente do banco olha esse número e anota o mesmo risco para ambas.

A primeira tem outros nove clientes, de 6% a 10%. A segunda tem mais quatro, e o segundo colocado pesa 28%. Se os dois principais da segunda forem embora, ela perde 58% da receita. Na primeira, os dois maiores somam 40%.

A fatia do primeiro cliente não enxerga essa diferença. Para enxergar, é preciso uma medida que leia a lista inteira.

## A conta, linha por linha
O **índice Herfindahl-Hirschman**, ou HHI, nasceu para medir concentração de mercados. A receita é curta: eleve ao quadrado a participação de cada um, em pontos percentuais, e some. O quadrado faz o trabalho, porque dá peso muito maior a quem é grande.

TAB|HHI de duas carteiras com o mesmo maior cliente|elaboração própria, com valores de exemplo.
| Cliente | Carteira A, fatia | Ao quadrado | Carteira B, fatia | Ao quadrado |
| 1º | 30% | 900 | 30% | 900 |
| 2º | 10% | 100 | 28% | 784 |
| 3º | 10% | 100 | 22% | 484 |
| 4º | 10% | 100 | 12% | 144 |
| 5º | 8% | 64 | 8% | 64 |
| 6º | 8% | 64 | sem cliente | 0 |
| 7º ao 10º | 6% cada | 144 | sem cliente | 0 |
= HHI | 100% | 1.472 | 100% | 2.376 |

Na planilha, com as fatias em porcentagem na coluna B, a fórmula é =SOMAQUAD(B2:B11). Se as células estiverem formatadas como porcentagem, multiplique o resultado por 10.000.

## O número que o sócio entende
Ninguém decide nada com 1.472. Por isso, faça a segunda conta: **10.000 dividido pelo HHI**. O resultado é o número de clientes de mesmo tamanho que daria a mesma concentração.

A carteira A equivale a 6,8 clientes. A carteira B, a 4,2.

GRAF|Gráfico 1 – A quantos clientes iguais cada carteira equivale|Número de clientes de mesmo tamanho|elaboração própria, com os valores da Tabela 1
: Dez clientes iguais = 100 | 10,0
: Carteira A, dez nomes = 68 | 6,8 | *
: Carteira A, com dois do mesmo dono = 51 | 5,1 | *
: Carteira B, cinco nomes = 42 | 4,2 | *

A terceira barra do Gráfico 1 traz o erro mais comum. Imagine que o quinto cliente da carteira A, de 8%, pertence ao mesmo grupo do primeiro. O dono é um só, a crise também será. Somados, eles pesam 38%, o HHI vai a 1.952 e a carteira encolhe para 5,1 equivalentes. Antes de calcular, junte empresas do mesmo grupo, matriz e filiais, e quem compra por meio do mesmo intermediário.

## Por que não usar as faixas do Cade
Quem pesquisa HHI encontra três faixas: até 1.500 pontos, baixa concentração; de 1.500 a 2.500, moderada; acima de 2.500, alta (Conselho Administrativo de Defesa Econômica, 2016). Nos Estados Unidos, a linha de mercado muito concentrado desceu para 1.800 (Estados Unidos, 2023).

Esses cortes respondem à pergunta de uma autoridade: a fusão de duas empresas deixará o consumidor sem alternativa? A sua pergunta é outra: a empresa sobrevive à saída de alguém?

Uma indústria que vende tudo para três montadoras, com contrato de cinco anos, passa de 3.300 pontos e pode dormir tranquila. Um escritório com HHI de 900 e contratos que acabam com aviso de trinta dias talvez não possa. O índice compara a sua carteira com ela mesma, de um semestre para outro. Quem dá o limite é o caixa.

## O teste que dá o limite
Volte à carteira A. Receita de R$ 400 mil, margem de 35% depois dos custos que variam com a venda e custo fixo de R$ 110 mil. O lucro mensal é de R$ 30 mil.

TAB|Resultado mensal da carteira A depois da saída de um cliente, em R$|elaboração própria, com valores de exemplo.
| Situação | Receita | Margem de 35% | Resultado após o custo fixo |
| Hoje | 400.000 | 140.000 | 30.000 |
| Sai um cliente de 10% | 360.000 | 126.000 | 16.000 |
| Sai o cliente de 30% | 280.000 | 98.000 | -12.000 |

Qual é a maior perda suportável? Divida o custo fixo pela margem: 110.000 por 0,35 dá R$ 314 mil. Abaixo dessa receita há prejuízo. A folga é de 21,4%.

Esse é o ponto de virada desta empresa. Qualquer cliente, ou grupo, acima de 21,4% da receita consegue, sozinho, levá-la ao prejuízo. O de 30% consegue. Se o custo fixo cair para R$ 98 mil, a folga sobe para 30%, e o mesmo cliente deixa de ser ameaça. O índice não mudou um ponto. Mudou a estrutura, e o roteiro para mexer nela está em [por onde começar a cortar custos fixos](/artigos/cortar-custos-fixos-aluguel-energia-folha-por-onde-comecar/).

AD

## Concentrar é sempre ruim?
A pesquisa discorda, e a discordância ensina.

Patatoukas (2012) analisou 45.442 relações de fornecimento de empresas americanas entre 1977 e 2006. As que dependiam de poucos clientes grandes tinham margem bruta menor, e ainda assim retorno maior sobre o ativo, porque gastavam menos com venda e giravam o estoque mais depressa.

Irvine, Park e Yıldızhan (2013) refizeram a pergunta incluindo empresas com prejuízo, que tinham ficado fora do estudo anterior. Encontraram uma curva: a concentração prejudica a empresa jovem e aumenta o risco de insolvência, e o sinal se inverte conforme a relação amadurece. No começo, a empresa gasta para atender o cliente grande. Depois colhe.

O banco também olha. Campello e Gao (2017) mostram que fornecedores com clientela concentrada pagam juros mais altos, assinam mais cláusulas restritivas e recebem prazos menores.

As três pesquisas tratam de companhias abertas americanas, em que cada cliente principal pesava em torno de 22%. Para a pequena empresa, a direção vale mais do que o tamanho do efeito.

## O contrato que compra tempo
Quem tem um cliente acima do ponto de virada raramente consegue trocá-lo depressa. Consegue, porém, comprar tempo por escrito.

**Aviso prévio proporcional.** Se repor a receita leva quatro meses, o aviso de trinta dias deixa três descobertos. No exemplo, são R$ 12 mil por mês.

**Investimento feito para aquele cliente.** Quando uma das partes fez investimento considerável para executar o contrato, a denúncia sem motivo só produz efeito depois de um prazo compatível com a natureza e o vulto do que foi investido (Brasil, 2002, art. 473, parágrafo único). Guarde nota, projeto e e-mail que mostrem a compra feita para atendê-lo.

**Volume mínimo.** Uma quantidade mensal com preço definido transforma promessa em compromisso. Se o contrato é longo, inclua a revisão pela [mudança de tributos](/artigos/contratos-longo-prazo-reforma-tributaria-clausulas/).

**Limite de saldo em aberto.** O maior cliente costuma ser também o maior devedor. Fixe um teto para ele e saiba [como cobrar](/artigos/cliente-nao-pagou-como-cobrar-notificacao-extrajudicial/) antes do primeiro atraso.

## Refaça a cada semestre
Calcule o índice em junho e em dezembro, com a receita de doze meses, e anote três números: HHI, clientes equivalentes e folga. Decida pelo terceiro. Se houver alguém acima da folga, a primeira providência é o contrato dele, a segunda é o custo fixo, e a terceira, que leva mais tempo, são clientes novos.
''',
    refs=["BRASIL. **Lei nº 10.406, de 10 de janeiro de 2002**. Institui o Código Civil. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm>. Acesso em: 31 dez. 2026.", "CAMPELLO, M.; GAO, J. Customer concentration and loan contract terms. **Journal of Financial Economics**, v. 123, n. 1, p. 108-136, 2017. Resumo. Disponível em: <https://econpapers.repec.org/RePEc:eee:jfinec:v:123:y:2017:i:1:p:108-136>. Acesso em: 31 dez. 2026.", "CONSELHO ADMINISTRATIVO DE DEFESA ECONÔMICA. **Guia para análise de atos de concentração horizontal**. Brasília, DF: Cade, 2016. Disponível em: <https://cdn.cade.gov.br/Portal/centrais-de-conteudo/publicacoes/guias-do-CADE/guia-para-analise-de-atos-de-concentracao-horizontal.pdf>. Acesso em: 31 dez. 2026.", "ESTADOS UNIDOS. Department of Justice; Federal Trade Commission. **Merger guidelines**: guideline 1. Washington, DC, 2023. Disponível em: <https://www.justice.gov/atr/merger-guidelines/applying-merger-guidelines/guideline-1>. Acesso em: 31 dez. 2026.", "IRVINE, P.; PARK, S. S.; YILDIZHAN, Ç. **Customer-base concentration, profitability and distress across the corporate life cycle**. Munique: MPRA, 2013. (Paper n. 53886). Disponível em: <https://mpra.ub.uni-muenchen.de/53886/1/MPRA_paper_53886.pdf>. Acesso em: 31 dez. 2026.", "PATATOUKAS, P. N. Customer-base concentration: implications for firm performance and capital markets. **The Accounting Review**, v. 87, n. 2, 2012. Resultados resumidos por strategy+business. Disponível em: <https://www.strategy-business.com/article/re00189>. Acesso em: 31 dez. 2026."],
    pitch='Calculamos o índice e a folga da sua carteira, lemos o contrato do maior cliente e escrevemos o aviso prévio e o volume mínimo.',
    msg='Olá! Li o artigo sobre concentração de clientes e quero calcular o HHI e a folga da minha carteira.',
    chamada='Você envia a receita por cliente e o custo fixo, e recebe o índice, o limite de perda e as cláusulas para o maior contrato.',
    faq=[
        ('Qual HHI é considerado seguro para uma pequena empresa?', 'Nenhum estudo que encontramos fixa um corte para carteira de clientes, e as faixas de 1.500 e 2.500 foram feitas para mercados. O limite sai da sua conta: divida o custo fixo pela margem de contribuição e veja quanto a receita pode cair antes do prejuízo. Compare essa folga com o maior cliente, já somadas as empresas do mesmo grupo. Se ele for maior que a folga, há risco, com qualquer HHI. O índice ajuda a acompanhar a direção. Uma alta de 1.200 para 1.800 em um ano pede explicação, ainda que o maior cliente continue com o mesmo peso.'),
        ('Uso receita ou margem para calcular as fatias?', 'Calcule as duas. A receita mostra o tamanho do buraco no faturamento, e é o que o banco pede. A margem mostra o buraco no lucro, que é o que paga o custo fixo. Um cliente de 30% da receita com desconto alto pode responder por 18% da margem, e perdê-lo dói menos do que parece. O contrário também ocorre: o cliente de 12% que paga preço cheio pode sustentar um quarto do lucro. Quando os dois rankings trocam de ordem, o de margem deve guiar a negociação, e o de receita serve para planejar o caixa.'),
        ('Trocar um cliente grande por vários pequenos resolve?', 'Reduz o índice, com custo. Vários pequenos exigem mais vendedores, notas, entregas e cobranças, e a margem pode cair o bastante para reduzir a folga. Faça a conta antes: some o custo de atender os novos e veja se a perda suportável aumentou. Em geral funciona melhor somar clientes sem dispensar o grande, usando a margem dele para pagar a busca. Fixe uma meta de prazo, como levar a fatia de 30% para 22% em dezoito meses, e acompanhe por semestre. A carteira muda devagar, e metas de um trimestre levam a descontos ruins.'),
        ('Como tratar um cliente que compra por meio de várias empresas?', 'Como um só, sempre que a decisão de compra for a mesma. Some matriz, filiais e empresas com sócios em comum. Faça o mesmo com franqueados que obedecem a uma central de compras e com lojas ligadas a uma plataforma de venda. O critério é a causa da saída: se um acontecimento derruba todos juntos, eles são um risco único. No exemplo do texto, juntar dois clientes levou a carteira de 6,8 para 5,1 equivalentes. O quadro de sócios de cada CNPJ é público, na consulta da Receita Federal, e resolve a maior parte das dúvidas.'),
        ('O mesmo cálculo serve para fornecedores?', 'Serve, com a pergunta invertida: quanto da compra depende de cada fornecedor e em quantos dias ele seria trocado. Um HHI de compras alto é aceitável quando há substituto homologado e entrega rápida. É perigoso quando o insumo é feito sob medida, porque a troca para a produção. Inclua uma coluna com o prazo de substituição e cuide primeiro de quem junta fatia grande e prazo longo. O contrato deve prever estoque mínimo, aviso para interromper a entrega e a propriedade de moldes, arquivos e desenhos, para que a mudança seja possível sem recomeçar o projeto.'),
    ],
    fontes=[],
    leia=['regra-80-20-clientes-pequena-empresa', 'contratos-longo-prazo-reforma-tributaria-clausulas', 'juros-por-porte-quanto-a-pequena-empresa-paga-a-mais'],
    casos=[
        ('Um cliente responde por quase um terço da receita', 'Calculamos a folga da empresa e lemos o contrato dele. Se a fatia passa da folga, negociamos aviso prévio, volume mínimo e limite de saldo em aberto.', 'Olá! Li o artigo sobre concentração de clientes. Um cliente pesa muito na minha receita e quero me proteger.'),
        ('O banco questionou a minha carteira', 'Preparamos a página que responde à pergunta: índice, folga, prazo dos contratos e histórico de pagamento dos principais. Ela vai junto com o pedido de crédito.', 'Olá! Li o artigo sobre concentração de clientes. O banco questionou minha carteira e preciso responder.'),
        ('O maior cliente avisou que vai sair', 'Lemos o contrato para saber o prazo de aviso e o que foi investido por causa dele. Ao mesmo tempo, refazemos o custo fixo para a nova receita.', 'Olá! Li o artigo sobre concentração de clientes. Meu maior cliente vai encerrar o contrato e preciso agir.'),
    ],
    venda={'h': 'Folga de 21,4% e cliente de 30%: falta contrato', 'abre': 'Quando o maior cliente pesa mais do que a folga, a saída dele leva a empresa ao prejuízo no mês seguinte. O índice avisa, e o contrato segura o tempo de reagir. Boa parte dos fornecedores descobre o prazo de aviso no dia em que recebe a carta. Nós cuidamos das duas pontas:', 'faz': ['calculamos HHI, clientes equivalentes e a maior perda que o seu caixa suporta;', 'lemos os contratos dos principais e apontamos aviso, multa e investimento sem proteção;', 'escrevemos o aditivo com aviso prévio, volume mínimo e limite de saldo em aberto.'], 'manda': 'Envie primeiro a receita por cliente dos últimos doze meses e o contrato do maior deles. Respondemos com a folga calculada.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre concentração de clientes e quero rever o contrato do meu maior cliente.'},
)
TEMA = 'economia-e-comportamento'
OUTROS_TEMAS = ['contratos', 'contabilidade-e-resultados']
SUBTEMA = 'economia-e-numeros'
AREA = 'contratos-empresariais'
ANCORA = 'Como calcular a concentração da carteira de clientes'
CONVITE = ('Um cliente pesa demais na sua receita? Envie a lista e o contrato dele, e calculamos quanto a empresa aguenta perder.', None)
CAPA = ("contratos", lambda c: f'{c._pilha(260, 510, 11, c.GOLD)}{c._pilha(400, 510, 4, c.CREAM)}{c._pilha(540, 510, 3, c.CREAM)}{c.doc(720, 150, 230, 330, 7)}{c.coin(985, 440, 88, "30%", fs=60)}')
