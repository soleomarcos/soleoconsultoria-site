# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='ciclo-financeiro-quantos-dias-a-empresa-financia-o-cliente',
    data='2027-02-19',
    chip=('preco', 'Caixa'),
    crumb='Ciclo financeiro',
    title='Ciclo financeiro: quantos dias você financia o cliente',
    h1='Ciclo financeiro: quantos dias a empresa financia o cliente, e que ajuste libera mais dinheiro?',
    desc='Estoque mais prazo do cliente, menos prazo do fornecedor. Numa fábrica com 67 dias, cortar dez do cliente libera R$ 66,7 mil. Veja até quanto pagar por isso.',
    alt='Calendário com 67 dias, seta e pilha de moedas parada entre a compra e o recebimento',
    llms='ciclo financeiro (ciclo de conversão de caixa): cálculo em dias, valor de cada dia no estoque, no cliente e no fornecedor, preço máximo de cada ajuste (0,63% para dez dias a 25,12% ao ano), prazo médio de 66 dias no Brasil (Coface, 2026), MRV (Zeidan e Shapir, 2017), 318 empresas fechadas (Zeidan e Vanzin, 2019), regra europeia de 60 dias.',
    curta='some os dias de estoque aos dias que o cliente leva para pagar e subtraia os dias que o fornecedor lhe dá. O resultado é o tempo em que o seu dinheiro fica fora. O prazo do cliente costuma liberar mais dinheiro por dia cortado, porque é medido pelo preço de venda, e estoque e fornecedor são medidos pelo custo. Mas só vale cortar se o ajuste custar menos do que o juro.',
    corpo='''
## Do tecido ao depósito do cliente: 67 dias
Uma fábrica de uniformes recebe o tecido no dia 1. Paga o fornecedor no dia 26. A peça pronta sai para o cliente no dia 52, e ele paga 41 dias depois, no dia 93. Entre o dia 26 e o dia 93, a fábrica já desembolsou e ainda não recebeu. São 67 dias.

Esse intervalo é o **ciclo financeiro**. Ele junta três prazos médios:

- **estoque**: 52 dias entre a chegada do material e a venda;
- **recebimento**: 41 dias entre a venda e o dinheiro na conta;
- **fornecedor**: 26 dias entre a compra e o pagamento, que se subtraem dos outros dois.

Quem vende pouco a prazo, gira rápido e paga depois pode ter ciclo negativo, como alguns supermercados. Aí o fornecedor é que financia a empresa.

## Quanto vale um dia em cada ponta
Para virar reais, cada prazo é multiplicado pelo que a empresa movimenta por dia. A fábrica vende R$ 200 mil por mês, e o que vende lhe custa R$ 120 mil.

TAB|Os 67 dias da fábrica em dinheiro|elaboração própria; juro de 25,12% ao ano para capital de giro (Banco Central do Brasil, 2026).
| Ponta | Dias | Valor de um dia | Dinheiro parado | Juro por mês |
| Estoque, pelo custo | 52 | R$ 4.000 | R$ 208.000 | R$ 3.921 |
| Cliente, pelo preço de venda | 41 | R$ 6.667 | R$ 273.333 | R$ 5.153 |
| Fornecedor, pelo custo | -26 | R$ 4.000 | -R$ 104.000 | -R$ 1.960 |
| Total | 67 | | R$ 377.333 | R$ 7.113 |

A empresa financia R$ 377 mil o tempo todo, e isso custa R$ 7.113 por mês ao juro médio do capital de giro em novembro de 2026. Se as vendas crescerem 20% com os mesmos prazos, serão precisos mais R$ 75 mil antes de o lucro novo aparecer. O total que a empresa precisa ter em mãos, com impostos e folha, é outra conta. Aqui interessa saber em que ponta mexer.

Uma ressalva sobre a linha do cliente: parte dos R$ 273 mil é margem ainda não recebida, que nunca saiu da conta. Para o caixa a diferença não importa, porque o valor inteiro entra quando o cliente paga.

## O ajuste que libera mais, e o preço dele
Cortar dez dias no cliente libera R$ 66,7 mil. Os mesmos dez dias no estoque ou no fornecedor liberam R$ 40 mil. Só que nenhum ajuste vem de graça, e é preciso comparar com o que ele economiza.

GRAF|Gráfico 1 – O mesmo corte rende ou dá prejuízo conforme o preço pago por ele|Ganho mensal, em R$, depois do custo do ajuste|elaboração própria, com os valores do exemplo.
: Emitir a nota no dia da entrega (6 dias a menos) = 75 | +754 | *
: Dez dias a mais no fornecedor, com alta de 0,5% = 15 | +154
: Dez dias a menos no cliente, com 1% de desconto geral = 74 | -743

O primeiro caso é o melhor e não custa nada. A fábrica entregava e só emitia a nota na sexta-feira. Como o prazo do cliente corre da nota, seis dias eram dados sem que ninguém tivesse pedido.

No segundo, o fornecedor aceita mais dez dias e sobe o preço em 0,5%. São R$ 600 a mais em R$ 120 mil de compras, contra R$ 754 de juro economizado. Compensa por pouco.

No terceiro, um desconto de 1% para todos os clientes custa R$ 2.000 por mês e economiza R$ 1.257. A empresa paga para receber antes.

A regra por trás é simples: a 25,12% ao ano, **dez dias valem 0,63% do valor negociado**. Esse é o teto, tanto de desconto ao cliente quanto de aumento no fornecedor. Com dinheiro próprio aplicado a 13,75%, o teto cai para 0,36%. O estoque tem um limite parecido, em vendas perdidas: se a falta de peça tirar mais de R$ 1.885 de venda por mês, com margem de 40%, os dez dias cortados deixam de valer.

## O que a comparação com outras empresas ensina
O prazo médio concedido no Brasil era de 66 dias em 2026, contra 56 na média da América Latina, em levantamento da seguradora de crédito Coface (2026). Foram 272 empresas de seis países, e 79% delas relataram atraso. Os 41 dias da fábrica estão abaixo disso, o que não prova que estejam bons. O prazo que importa é o do seu ramo.

Duas pesquisas mostram o tamanho do efeito. Com 318 empresas brasileiras de capital fechado, entre 2009 e 2017, ciclo menor apareceu junto com retorno maior sobre os ativos, sem o mesmo efeito sobre o retorno dos sócios (Zeidan; Vanzin, 2019). Na construtora MRV, o ciclo caiu de 508 para 351 dias entre 2012 e 2015, com US$ 1,02 bilhão a menos de capital empatado (Zeidan; Shapir, 2017). Construção de imóveis tem ciclo longo por natureza, e o número da MRV não serve de meta para uma fábrica. O caminho serve: processo interno antes de desconto.

Na União Europeia, a lei limita o prazo. Entre empresas, a regra é de até 60 dias, salvo acordo expresso que não seja abusivo, e o atraso gera juros automáticos mais 40 euros de ressarcimento (Comissão Europeia, 2026). No Brasil, o prazo entre empresas privadas depende do contrato. Se ele não está escrito no seu, o comprador decide.

AD

## Onde o corte sai caro
Três cuidados mudam a conclusão. O primeiro é o cliente que compra de você por causa do prazo. Se ele sair, a margem perdida passa do juro em poucas semanas. O segundo é o fornecedor pequeno: esticar o prazo de quem depende de você pode terminar em falta de material. O terceiro é a média, que esconde extremos. Os 41 dias podem ser a soma de trinta clientes que pagam em 28 e de um que paga em 95. Nesse caso basta uma conversa com um cliente, sem política nova para os outros trinta.

O exemplo também supõe vendas iguais todo mês. Se as suas mudam muito, calcule o ciclo no pico e no vale. Os [meses fracos](/artigos/sazonalidade-de-vendas-como-atravessar-meses-fracos/) pedem outra análise.

## A ordem para esta semana
Peça ao sistema três relatórios dos últimos doze meses: estoque médio, contas a receber e contas a pagar. Divida cada saldo pelo valor diário correspondente e some os dias.

Depois siga esta ordem. Primeiro, meça quantos dias passam entre a entrega e a nota, e entre a nota e o boleto. Segundo, liste os cinco clientes que mais somam dias e valor. Terceiro, procure no estoque o que não gira, tema de [estoque parado](/artigos/estoque-parado-quanto-custa-por-mes-liquidar-ou-esperar/). Só no fim negocie prazo com dinheiro, usando o teto de 0,63% por dez dias, ou o do seu próprio juro. Se ainda faltar capital, compare as linhas de crédito pelo [custo total](/artigos/financiamento-ou-capital-de-giro-custo-total/).
''',
    refs=["BANCO CENTRAL DO BRASIL. **Sistema Gerenciador de Séries Temporais**: Selic (série 432) e juros de capital de giro até 365 dias (série 20722), nov. 2026. Brasília, DF, 2026. Disponível em: <https://api.bcb.gov.br/dados/serie/bcdata.sgs.20722/dados/ultimos/12?formato=json>. Acesso em: 1 jan. 2027.", "COFACE. **Latin America**: companies are tightening credit in the face of rising late payments. Paris, 16 jun. 2026. Disponível em: <https://www.coface.com/news-economy-and-insights/latin-america-companies-are-tightening-credit-in-the-face-of-rising-late-payments>. Acesso em: 1 jan. 2027.", "COMISSÃO EUROPEIA. **Late payment**. Bruxelas, 2026. Disponível em: <https://single-market-economy.ec.europa.eu/smes/challenges-and-resilience/late-payment_en>. Acesso em: 1 jan. 2027.", "ZEIDAN, Rodrigo; SHAPIR, Offer Moshe. Cash conversion cycle and value-enhancing operations: theory and evidence for a free lunch. **Journal of Corporate Finance**, v. 45, p. 203-219, 2017. Resumo. Disponível em: <https://ideas.repec.org/a/eee/corfin/v45y2017icp203-219.html>. Acesso em: 1 jan. 2027.", "ZEIDAN, Rodrigo; VANZIN, Christiano. Gestão do ciclo financeiro, rentabilidade e restrições financeiras. **Brazilian Review of Finance**, v. 17, n. 4, p. 77-90, 2019. Resumo. Disponível em: <https://periodicos.fgv.br/rbfin/article/view/80018>. Acesso em: 1 jan. 2027."],
    pitch='Medimos o seu ciclo financeiro por cliente, produto e fornecedor, e calculamos que ajuste libera mais dinheiro pelo menor custo.',
    msg='Olá! Li o artigo sobre ciclo financeiro e quero saber quantos dias a minha empresa financia os clientes.',
    chamada='Você envia estoque, contas a receber e contas a pagar de doze meses, e recebe o ciclo em dias, o valor de cada um e a ordem dos ajustes.',
    faq=[
        ('Qual é a diferença entre ciclo financeiro e ciclo operacional?', 'O ciclo operacional vai da chegada da mercadoria até o dinheiro da venda. No exemplo do texto, são 93 dias: 52 de estoque e 41 de prazo do cliente. O ciclo financeiro desconta o prazo dado pelo fornecedor, e por isso fica em 67 dias. O primeiro mostra quanto tempo o negócio demora para transformar compra em dinheiro. O segundo mostra por quanto desse tempo a empresa paga a conta sozinha. Melhorar o processo reduz os dois. Negociar com o fornecedor reduz só o segundo, e o primeiro continua mostrando a lentidão.'),
        ('Como calcular o prazo médio de estoque e de recebimento?', 'Para o estoque, divida o saldo médio pelo custo das vendas do mês e multiplique por 30. Estoque de R$ 208 mil com custo mensal de R$ 120 mil dá 52 dias. Para o recebimento, divida o saldo de contas a receber pelas vendas do mês, também vezes 30. Use saldo médio de vários meses, porque o do último dia pode estar distorcido por uma entrega grande. Se parte das vendas é à vista, ela entra no total e reduz a média. Calcule também o prazo só das vendas a prazo, que mostra o comportamento de quem compra fiado.'),
        ('Ciclo financeiro negativo é sempre bom?', 'É confortável enquanto a empresa vende. Com ciclo negativo, o cliente paga antes de o fornecedor cobrar, e o caixa cresce junto com as vendas. Quando elas caem, acontece o contrário: as contas de ontem vencem, e o dinheiro de hoje é menor. Muitas empresas confundem essa sobra com lucro e a gastam em reforma ou retirada. Se for o seu caso, separe em conta própria o valor que já pertence aos fornecedores. Uma queda de 20% nas vendas exige devolver perto de 20% do que eles financiam, em um único ciclo.'),
        ('Antecipar recebíveis reduz o ciclo financeiro?', 'Reduz os dias no relatório, mas com custo. Ao descontar uma duplicata ou antecipar cartão, a empresa recebe antes e paga juro por isso, como em qualquer empréstimo. Em geral também continua responsável se o cliente não pagar. Por isso calcule o ciclo de duas formas: com e sem os títulos antecipados. Se a diferença cresce a cada mês, a empresa está usando banco para cobrir um prazo que concedeu na venda. A antecipação serve para uma necessidade com data de fim. Como hábito, ela apenas transfere a margem para o banco.'),
        ('Com que frequência devo recalcular?', 'Uma vez por mês, com o fechamento, e sempre pelos mesmos critérios. O valor isolado diz pouco, e a sequência mostra a tendência. Anote ao lado o que mudou: cliente novo com prazo maior, compra de oportunidade, fornecedor trocado. Se o ciclo aumentou dois meses seguidos, procure a ponta responsável antes de buscar crédito. Recalcule também antes de aceitar um contrato grande, com os prazos dele. Um pedido de R$ 100 mil que será pago em 90 dias pode exigir mais dinheiro do que a empresa tem, mesmo com boa margem.'),
    ],
    fontes=[],
    leia=['financiamento-ou-capital-de-giro-custo-total', 'estoque-parado-quanto-custa-por-mes-liquidar-ou-esperar', 'sazonalidade-de-vendas-como-atravessar-meses-fracos'],
    casos=[
        ('Vendo bem e vivo no limite do banco', 'Calculamos quantos dias e quantos reais ficam em cada ponta e apontamos qual ajuste reduz o uso do limite primeiro.', 'Olá! Li o artigo sobre ciclo financeiro. Vendo bem, mas uso sempre o limite do banco. Quero entender por quê.'),
        ('Um cliente grande quer 90 dias', 'Transformamos o prazo pedido em percentual sobre o preço e mostramos quanto capital o contrato exige antes do primeiro pagamento.', 'Olá! Li o artigo sobre ciclo financeiro. Um cliente pede 90 dias de prazo e quero calcular o custo.'),
        ('Quero crescer sem tomar empréstimo', 'Estimamos o dinheiro que o crescimento vai prender e quanto dele sai do próprio ciclo, com a ordem dos ajustes.', 'Olá! Li o artigo sobre ciclo financeiro. Quero crescer usando o dinheiro que já está na operação.'),
    ],
    venda={'h': 'Seis dias de nota atrasada prendiam R$ 40 mil', 'abre': 'A maior parte do dinheiro parado não aparece em relatório nenhum. Está no dia em que a nota sai, no cliente que paga depois da média e no material comprado cedo demais. Nós medimos isso com os dados que o seu sistema já tem:', 'faz': ['calculamos o ciclo em dias e em reais, por cliente, produto e fornecedor;', 'definimos o teto de desconto e de aumento que cada prazo suporta;', 'escrevemos a política de prazo e acompanhamos o resultado por três fechamentos.'], 'manda': 'Envie os saldos de estoque, contas a receber e contas a pagar dos últimos doze meses. Respondemos com o seu ciclo.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre ciclo financeiro e quero descobrir quanto dinheiro está parado na minha operação.'},
)
TEMA = 'caixa-credito-e-dividas'
OUTROS_TEMAS = ['contabilidade-e-resultados']
SUBTEMA = 'caixa-e-negociacao'
AREA = 'contabilidade-consultiva-e-financas'
ANCORA = 'Ciclo financeiro: quantos dias você financia o cliente'
CONVITE = ('Quantos dias a sua empresa espera entre pagar e receber? Envie os saldos, e calculamos o valor de cada dia.', None)
CAPA = ("preco", lambda c: f'{c._cal(170, 170, "DIAS", "67")}{c.arrow(480, 330, 680, 330)}{c._pilha(800, 510, 7, c.GOLD)}{c._pilha(1000, 510, 4, c.CREAM)}')
