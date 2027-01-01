# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='desconto-para-pagamento-a-vista-quanto-dar',
    data='2027-02-11',
    chip=('preco', 'Preço'),
    crumb='Desconto à vista',
    title='Desconto para pagamento à vista: quanto dar sem perder',
    h1='Desconto para pagamento à vista: qual é o maior percentual que a empresa pode dar sem perder dinheiro?',
    desc='Trocar 30 dias por pagamento na hora vale de 1,1% a 3,3% de desconto, conforme o juro que você paga. Veja a tabela, a fórmula e quem não deve receber.',
    alt='Calendário com prazo de 30 dias, seta e moeda com desconto de 3%',
    llms='desconto para pagamento à vista na venda a prazo entre empresas e ao consumidor: fórmula do desconto máximo, tabela por prazo com Selic, desconto de duplicatas e capital de giro (BCB, nov/2026), perda com inadimplência, custo de dar desconto a quem já pagaria à vista, Lei 13.455/2017, desconto condicional na base do IBS e da CBS (LC 214, art. 12), Klapper, Laeven e Rajan (2011).',
    curta='no máximo o que o prazo lhe custa: o juro do período mais a perda média com quem não paga. Para 30 dias, isso dá 1,1% se o dinheiro ficaria aplicado, 1,9% se a empresa usa capital de giro e 3,3% se, além disso, 1,5% das vendas a prazo não é recebido. E ofereça só a quem compra a prazo, porque quem já pagaria na hora leva o desconto de graça.',
    corpo='''
## A tabela para deixar ao lado do caixa
Comece pela resposta. Procure a linha do dinheiro que você usa hoje e a coluna do prazo que o cliente abriria mão.

TAB|Maior desconto que empata com vender a prazo, em % do preço|elaboração própria, com taxas de novembro de 2026 (Banco Central do Brasil, 2026).
| Se o dinheiro antecipado | 30 dias | 60 dias | 90 dias |
| Ficaria aplicado, a 13,75% ao ano | 1,1 | 2,1 | 3,2 |
| Evita descontar duplicata, a 18,17% ao ano | 1,4 | 2,7 | 4,1 |
| Evita capital de giro, a 25,12% ao ano | 1,9 | 3,7 | 5,5 |
| Evita capital de giro, e 1,5% das vendas a prazo não é pago | 3,3 | 5,1 | 6,9 |

Um desconto de 5% para receber hoje o que venceria em 30 dias está fora da tabela inteira. Só faria sentido para quem paga juros acima de 85% ao ano, e quem está nessa situação precisa antes de uma [renegociação com o banco](/artigos/renegociar-divida-com-banco-como-ler-a-proposta/).

## De onde saem os números
Vender a prazo é emprestar. O **custo do prazo** é o juro do dinheiro que ficou com o cliente, mais a parte das vendas que nunca é paga. O **desconto à vista** compra de volta esse dinheiro. Ele compensa enquanto custar menos do que o empréstimo.

A fórmula cabe em uma célula:

**desconto máximo = 1 - (1 - perda) / (1 + juro do mês) ^ meses**

Com capital de giro a 25,12% ao ano, o juro mensal é de 1,885%. Para dois meses e perda de 1,5%: 0,985 dividido por 1,01885 ao quadrado dá 0,9489. O desconto máximo é de 5,1%.

O caminho contrário também ajuda. Um desconto de 3% por 30 dias parece pequeno. Como quem recebe R$ 97 hoje abre mão de R$ 100 daqui a um mês, o juro embutido é de 3,09% ao mês, ou 44% ao ano. É mais do que o capital de giro médio. Klapper, Laeven e Rajan (2011, p. 12-13) estudaram quase 30 mil contratos de fornecedores com grandes compradores estrangeiros, e só 13% traziam esse tipo de desconto. Ele era de 2% em média, e o juro embutido chegava a 54% ao ano.

## Por que alguém paga 54% ao ano
A taxa alta tem explicação. Estudo com empresas americanas associa as condições de prazo a um problema de informação: o comprador quer testar o produto antes de pagar, e o vendedor quer saber se o comprador é bom pagador (Ng; Smith; Smith, 1999). O desconto separa os dois grupos. Quem tem dinheiro aproveita. Quem recusa 3% em 30 dias está dizendo que não consegue dinheiro mais barato.

Use isso como sinal. Um cliente que sempre aceitava o desconto e deixou de aceitar merece um limite de crédito menor, antes do primeiro atraso.

## O desconto que você dá de graça
A tabela vale para a venda que mudou de prazo. Falta o resto: todo desconto anunciado chega também a quem já pagaria à vista.

Uma distribuidora vende R$ 300 mil por mês. Desse total, 40% já são pagos na hora. Ela paga 25,12% ao ano no giro, perde 1,5% das vendas a prazo e dá 60 dias. O limite é de 5,1%. Anuncia 3%, com folga, para todos.

GRAF|Gráfico 1 – O ganho some conforme o desconto alcança quem já pagava à vista|Resultado mensal, em R$, com desconto de 3%|elaboração própria, com os valores do exemplo.
: Metade dos clientes a prazo muda = 47 | -1.700
: Três em cada quatro mudam = 21 | -750
: Todos mudam = 6 | +200
: Oferta só a clientes a prazo; metade muda = 53 | +1.900 | *

A conta do anúncio geral é esta. Os R$ 120 mil que já entravam à vista recebem 3% de desconto: R$ 3.600 a menos, sem nada em troca. Cada R$ 100 convertidos rendem R$ 2,11, a diferença entre 5,1% e 3%. Para cobrir os R$ 3.600, seria preciso converter R$ 170 mil dos R$ 180 mil vendidos a prazo. Não acontece.

A oferta dirigida inverte o resultado, e com a mesma quantidade de clientes convertidos. Ela pode ser um campo no boleto: "pague até a data tal e deduza 3%". Quem compra à vista continua no preço da tabela, que já é o dele.

AD

## Duas leis que mudam o texto da oferta
**Preço diferente é permitido.** A empresa pode cobrar valores distintos conforme o prazo ou o meio de pagamento, e cláusula de contrato que proíba isso é nula (Brasil, 2017, art. 1º). Na venda ao consumidor, o desconto precisa estar informado em local e formato visíveis (art. 2º).

**O imposto depende da forma do desconto.** O IBS e a CBS não incidem sobre desconto incondicional, aquele que aparece na nota e não depende de nada que aconteça depois. Já o desconto sob condição continua dentro da base (Brasil, 2025, art. 12, § 1º, III, § 2º, III, e § 3º).

Veja o efeito em uma venda de R$ 10 mil com 5% de desconto:

- pagamento na hora, nota de R$ 9.500: a CBS incide sobre R$ 9.500;
- nota de R$ 10 mil, com dedução se pagar até o vencimento: a CBS incide sobre R$ 10 mil, embora entrem R$ 9.500.

Com a alíquota de 10,4% prevista para março de 2027, são R$ 52 de imposto sobre dinheiro que não entrou. Isso pesa meio ponto na conta do desconto, e vale para empresas do regime regular. Se o cliente decide antes da emissão, emita a nota já pelo valor menor. Se ele só decide no vencimento, reduza o desconto máximo para compensar. O cálculo do preço com os dois tributos está em [como precificar com CBS e IBS](/artigos/como-precificar-com-cbs-e-ibs/).

## Quando dar mais do que a tabela permite
Há três situações em que passar do limite pode estar certo. A primeira é falta de caixa com data marcada: se a alternativa é atrasar a folha, compare com o custo desse atraso. A segunda é o cliente com risco acima da média. Para quem tem 10% de chance de não pagar, o limite em 30 dias salta para 11,7%. A terceira é estoque que perde valor.

E há uma em que nem 1% se justifica. Se a empresa tem dinheiro sobrando e clientes que pagam em dia, o prazo é a aplicação mais segura que ela tem, desde que o preço a prazo já traga o juro embutido. Se não traz, o primeiro ajuste é na tabela de preços. O efeito de um desconto sobre o lucro, mesmo pequeno, está em [preço ou volume](/artigos/preco-ou-volume-1-por-cento-lucro-operacional/).

As taxas mudam todo mês. As da tabela são médias do país em novembro de 2026, e a sua pode ser bem diferente. Troque pela taxa do último contrato.

## A decisão em quinze minutos
Abra o extrato do banco e anote o juro que a empresa paga hoje. Na lista de contas a receber, calcule quanto das vendas a prazo do último ano não entrou. Coloque os dois na fórmula.

Depois separe os clientes em dois grupos, à vista e a prazo, e ofereça o desconto só ao segundo, com percentual abaixo do limite e data para terminar. No fim do mês, confira quantos mudaram. Se quase ninguém mudou, o prazo vale mais para eles do que o desconto, e a oferta pode acabar.
''',
    refs=["BANCO CENTRAL DO BRASIL. **Sistema Gerenciador de Séries Temporais**: Selic (série 432) e juros de desconto de duplicatas e de capital de giro (séries 20719 e 20722), nov. 2026. Brasília, DF, 2026. Disponível em: <https://api.bcb.gov.br/dados/serie/bcdata.sgs.20719/dados/ultimos/12?formato=json>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei Complementar nº 214, de 16 de janeiro de 2025**. Institui o IBS, a CBS e o Imposto Seletivo. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei nº 13.455, de 26 de junho de 2017**. Dispõe sobre a diferenciação de preços em função do prazo ou do instrumento de pagamento. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2017/lei/l13455.htm>. Acesso em: 31 dez. 2026.", "KLAPPER, L.; LAEVEN, L.; RAJAN, R. **Trade credit contracts**. Cambridge, MA: National Bureau of Economic Research, 2011. (Working Paper n. 17146). Disponível em: <https://www.nber.org/papers/w17146.pdf>. Acesso em: 31 dez. 2026.", "NG, C. K.; SMITH, J. K.; SMITH, R. L. Evidence on the determinants of credit terms used in interfirm trade. **The Journal of Finance**, v. 54, n. 3, p. 1109-1129, 1999. Resumo. Disponível em: <https://ideas.repec.org/a/bla/jfinan/v54y1999i3p1109-1129.html>. Acesso em: 31 dez. 2026."],
    pitch='Calculamos o seu desconto máximo por prazo e por cliente, separamos quem deve receber a oferta e escrevemos a condição de pagamento.',
    msg='Olá! Li o artigo sobre desconto para pagamento à vista e quero calcular o limite da minha empresa.',
    chamada='Você envia a taxa do banco e a lista de contas a receber, e recebe a tabela de desconto por prazo e o texto da oferta.',
    faq=[
        ('Qual é o desconto normal para pagamento à vista?', 'Não existe percentual oficial. Entre empresas, a pesquisa de contratos citada no texto encontrou média de 2%. No varejo brasileiro são comuns ofertas de 5% e 10%, que em geral saem de um preço a prazo já aumentado ou substituem a taxa do cartão parcelado. O percentual adequado é o da sua conta: juro do período, perda com inadimplência e taxa do cartão que você deixa de pagar. Some os três e ofereça menos do que o total. Se o concorrente dá mais, verifique o preço cheio dele antes de copiar o desconto.'),
        ('Desconto no Pix e no dinheiro segue a mesma regra?', 'Segue a mesma lógica, com uma parcela a mais. Quando o cliente troca o cartão pelo Pix, a loja economiza a taxa da maquininha e recebe na hora. O limite passa a ser a taxa do cartão mais o juro do prazo de recebimento. Para crédito à vista recebido em 30 dias, com taxa média de 1,9% e giro de 1,885% ao mês, o teto fica perto de 3,7%. Para débito, que custa por volta de 1% e cai no dia seguinte, fica perto de 1%. Dê percentuais diferentes para cada troca, e informe ambos em local visível.'),
        ('O cliente pode exigir o desconto à vista?', 'Só quando a empresa o anunciou ou o colocou em contrato. A lei permite diferenciar o preço e não obriga a fazer isso. Anunciado o desconto ao consumidor, ele vale nas condições informadas, e por isso a oferta deve dizer percentual, prazo, produtos e formas de pagamento aceitas. Outro caso é o do consumidor que quer quitar antes um parcelamento com juros: aí existe direito à redução proporcional dos juros, pelo Código de Defesa do Consumidor. Esse abatimento é do juro ainda não corrido, e difere do desconto comercial, que depende da vontade de quem vende.'),
        ('Como registrar o desconto na contabilidade?', 'O desconto dado na própria nota reduz a receita de vendas, e a empresa já registra o valor menor. O desconto concedido depois, para quem paga antes do vencimento, aparece em outro lugar: é despesa financeira, porque remunera a antecipação do dinheiro. A separação interessa à gestão. Se tudo cai em uma conta só, não se sabe se a margem caiu por negociação do vendedor ou por pressa de receber. Peça ao contador duas contas distintas e compare a segunda, todo mês, com os juros que o banco cobraria pelo mesmo valor e prazo.'),
        ('Vale antecipar boletos no banco em vez de dar desconto?', 'Compare as duas taxas pelo mesmo prazo. Em novembro de 2026, o desconto de duplicatas custava em média 18,17% ao ano, ou 1,4% por 30 dias, segundo o Banco Central. Se o cliente só antecipa com 3%, o banco sai mais barato. Inclua na comparação tarifas por título e o IOF, e veja quem assume a falta de pagamento, porque na duplicata descontada o banco normalmente cobra da empresa se o cliente não pagar. O desconto ao cliente tem essa vantagem: o dinheiro entra e o risco termina. Para clientes duvidosos, isso pode valer mais do que a diferença de taxa.'),
    ],
    fontes=[],
    leia=['preco-ou-volume-1-por-cento-lucro-operacional', 'como-precificar-com-cbs-e-ibs', 'custo-do-cartao-quanto-sobra-de-cada-r-100'],
    casos=[
        ('Dou 5% à vista e a margem sumiu', 'Calculamos quanto do desconto foi para quem já pagava na hora e qual seria o limite. A oferta volta menor, dirigida e com prazo.', 'Olá! Li o artigo sobre desconto para pagamento à vista. Dou 5% e minha margem caiu. Quero rever.'),
        ('Um cliente grande pede desconto e prazo juntos', 'Convertemos os dois pedidos em um número só, em reais, e comparamos com a margem dele. Você leva à reunião o máximo que pode ceder.', 'Olá! Li o artigo sobre desconto para pagamento à vista. Um cliente quer desconto e prazo, e preciso do limite.'),
        ('Preciso de caixa nas próximas semanas', 'Comparamos o custo de antecipar com o cliente, com o banco e com a maquininha, no mesmo prazo. Começamos pela fonte mais barata.', 'Olá! Li o artigo sobre desconto para pagamento à vista. Preciso de caixa e quero comparar as opções.'),
    ],
    venda={'h': 'Desconto de 3% por 30 dias custa 44% ao ano', 'abre': 'O desconto costuma ser decidido no balcão, por hábito, e alcança justamente quem pagaria o preço cheio. Uma regra escrita, com limite por prazo e por cliente, encerra a negociação caso a caso. Nós montamos essa regra com os seus números:', 'faz': ['calculamos o desconto máximo por prazo, com o seu juro e a sua perda com inadimplência;', 'separamos os clientes que já pagam à vista dos que mudariam de prazo;', 'redigimos a condição de pagamento, com a nota fiscal emitida pelo valor correto.'], 'manda': 'Envie primeiro a taxa do último empréstimo e a lista de vendas a prazo de doze meses. Respondemos com o seu limite.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre desconto para pagamento à vista e quero criar a regra de desconto da minha empresa.'},
)
TEMA = 'preco-e-margem'
OUTROS_TEMAS = ['caixa-credito-e-dividas']
SUBTEMA = 'formar-preco'
AREA = 'contabilidade-consultiva-e-financas'
ANCORA = 'Quanto dar de desconto à vista'
CONVITE = ('O seu desconto à vista custa mais do que o banco? Envie a taxa e a lista de vendas a prazo, e calculamos o limite.', None)
CAPA = ("preco", lambda c: f'{c._cal(170, 170, "PRAZO", "30")}{c.arrow(480, 330, 680, 330)}{c.coin(880, 330, 165, "-3%", fs=120)}')
