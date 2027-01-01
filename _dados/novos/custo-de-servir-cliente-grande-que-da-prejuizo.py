# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='custo-de-servir-cliente-grande-que-da-prejuizo',
    data='2027-02-11',
    chip=('contratos', 'Clientes'),
    crumb='Custo de servir',
    title='Custo de servir: o cliente grande que dá prejuízo',
    h1='Custo de servir: como somar entrega, prazo e atendimento e descobrir se o maior cliente dá prejuízo',
    desc='O maior cliente deixa 19% de margem e custa 20,6% para ser atendido. Veja como somar entrega, pedido, prazo, devolução e verba, e o que renegociar.',
    alt='Pilha alta de moedas, figura de um cliente e moeda com 1,6% negativo',
    llms='custo de servir (cost to serve): entrega, pedido, prazo de pagamento, devolução, verba e promotor por cliente; exemplo de distribuidora em que o cliente de R$ 120 mil por mês perde R$ 1.895 e quarenta pequenos de mesma receita somam R$ 19.774; custo por minuto (Kaplan), efeito de dispensar o cliente, ajustes de contrato, IMA (2010), Campbell e Frei (2004), Código Civil art. 473 e Lei 12.529/2011 art. 36.',
    curta='pegue a margem do cliente e desconte o que só existe por causa dele: entregas, pedidos, juros do prazo, devoluções, verbas e promotor. No exemplo, o cliente de R$ 120 mil por mês deixa R$ 22.800 de margem e consome R$ 24.695. Perde R$ 1.895. Antes de dispensá-lo, renegocie entrega e prazo, porque sair dele de um dia para o outro custaria mais.',
    corpo='''
## Dois clientes de R$ 120 mil
Uma distribuidora de alimentos vende R$ 120 mil por mês a uma rede de supermercados. Vende os mesmos R$ 120 mil a quarenta mercearias, somadas. A rede tem gerente de conta, telefone direto e convite para a festa de fim de ano. As mercearias têm um vendedor e um formulário.

Veja quem paga a festa.

TAB|Da venda ao resultado, por grupo de clientes, em R$ por mês|elaboração própria, com valores de exemplo. Juro do prazo: 25,12% ao ano (Banco Central do Brasil, 2026).
| Linha | Rede | Quarenta mercearias |
| Receita | 120.000 | 120.000 |
| Margem depois da mercadoria e do imposto | 22.800 (19%) | 32.400 (27%) |
| Entregas: 24 a R$ 260; 62 a R$ 120 | -6.240 | -7.440 |
| Pedidos: 24 a R$ 95; 62 a R$ 38 | -2.280 | -2.356 |
| Juro do prazo: 75 dias; 28 dias | -5.735 | -2.110 |
| Devoluções: 1,2%; 0,6% | -1.440 | -720 |
| Verba de propaganda, 3% | -3.600 | 0 |
| Promotor na loja | -5.400 | 0 |
= Resultado | -1.895 | 19.774 |

A rede perde em quase todas as linhas ao mesmo tempo. Nenhuma delas parece grande. Juntas, somam 20,6% da venda, contra uma margem de 19%.

## O que é custo de servir
**Custo de servir** é tudo o que a empresa gasta para atender um cliente depois que o produto está pronto: separar, entregar, financiar, trocar, visitar, cobrar. Ele quase nunca aparece no relatório de vendas, porque o relatório para na margem. As despesas estão em outras contas, somadas para todos: frete, juros, pessoal.

O efeito de não medir é um subsídio que ninguém decidiu dar. Com preço igual e custo de atendimento desigual, o cliente barato de servir paga pelo caro, e nenhum dos dois sabe.

Quanto isso pesa? O instituto americano de contadores gerenciais resume estudos de Kaplan e Narayanan: perto de 20% dos clientes geram de 150% a 300% do lucro, cerca de 70% empatam e 10% consomem o que os primeiros deixaram (Institute of Management Accountants, 2010, p. 2). Entre os que dão prejuízo costumam estar os maiores. Um cliente pequeno não compra o bastante para causar um rombo (Murphy, 2003).

## Como chegar ao custo de um pedido
Entrega, juro e devolução saem de notas e boletos. O difícil é o trabalho interno. Robert Kaplan propõe medir em minutos: descubra quanto custa a hora da equipe e quanto tempo cada tarefa toma (Kaplan, 2005).

Na distribuidora, a equipe de vendas interna custa R$ 57 por hora. O pedido da mercearia chega por mensagem e toma 40 minutos entre digitação, separação e cobrança: R$ 38. O da rede passa pelo portal do cliente, exige agendamento de doca e conferência de três documentos. São 100 minutos, R$ 95.

Cronometre dez pedidos de cada tipo. Errar por cinco minutos não muda a decisão. A diferença entre quarenta e cem muda.

O **juro do prazo** usa outra régua. Receber em 75 dias é emprestar R$ 120 mil por dois meses e meio. Com capital de giro a 25,12% ao ano, são R$ 5.735, que o sistema de vendas não mostra.

Devoluções e verbas pedem só atenção ao contrato. A devolução custa a mercadoria perdida e a viagem de volta. A verba de propaganda costuma vir descontada do boleto, e por isso some dentro de "descontos financeiros". Procure ali antes de concluir que ela não existe.

AD

## Dispensar o cliente pioraria o mês
Resultado negativo sugere uma solução óbvia, e ela está errada. Se a rede sair amanhã, desaparecem as entregas, o juro, as devoluções e a verba: R$ 17.015. O promotor e a equipe de pedidos continuam na folha. A distribuidora deixa de ganhar R$ 22.800 de margem e fica R$ 5.785 pior por mês. Mesmo depois de encerrar o contrato do promotor, ainda perde R$ 385.

A rede dá prejuízo na conta completa e ajuda a pagar despesas que já existem. As duas frases são verdadeiras. Dispensar só compensa quando há outro uso para o caminhão, para o dinheiro e para a equipe.

Kaplan (2005) recomenda uma ordem: primeiro reduza o custo interno de atender, depois cobre pelos serviços extras, e deixe a saída para o fim.

## Quatro ajustes, do mais fácil ao mais difícil
GRAF|Gráfico 1 – O que cada ajuste faz com o resultado da rede|R$ por mês, com a mesma receita de R$ 120 mil|elaboração própria, com os valores da Tabela 1.
: Hoje = 28 | -1.895
: Prazo de 75 para 45 dias = 6 | +431
: De 24 para 10 entregas = 38 | +2.575
: Os dois juntos = 73 | +4.901 | *
: Os dois, e verba de 1,5% = 100 | +6.701 | *

O ajuste de entregas rende mais, e o cliente também ganha com ele: menos recebimento, menos doca ocupada. Cada viagem fica mais cara, R$ 310, porque o caminhão vai mais cheio, e ainda assim o total cai pela metade.

Para chegar ao mesmo resultado por preço, seria preciso subir 7,2%. Um reajuste de 1,6% apenas zera a conta. Leve as duas opções à reunião. O comprador que não pode aceitar aumento muitas vezes pode aceitar pedido mínimo, entrega quinzenal ou pagamento em 45 dias.

O caminho tem um limite, e convém calculá-lo antes. Se a rede aceitar só a redução de prazo, o resultado é de R$ 431, perto de zero. Qualquer novo [desconto](/artigos/desconto-para-pagamento-a-vista-quanto-dar/) volta a deixá-lo negativo.

## Cobrar diferente de cada cliente é permitido?
É, e a diferença precisa de explicação. A lei de concorrência proíbe discriminar compradores por preço ou condição de venda quando isso prejudica a concorrência ou é abuso de quem domina o mercado (Brasil, 2011, art. 36, § 3º, X). Uma distribuidora pequena dificilmente está nessa posição. Ainda assim, a planilha do custo de servir é a melhor justificativa para preços diferentes: pedido mínimo, entrega extra e prazo longo têm valor em reais.

Se a decisão for encerrar, o aviso prévio do contrato vale. Quando a outra parte fez investimento considerável para a relação, a saída sem motivo só produz efeito depois de prazo compatível com esse investimento (Brasil, 2002, art. 473, parágrafo único). O contrato de promotor ou representante tem [regras próprias de rescisão](/artigos/representacao-comercial-comissao-e-rescisao/).

Há ainda um motivo para não decidir com um mês só. Campbell e Frei (2004) acompanharam clientes de uma instituição financeira e concluíram que boa parte do lucro de um cliente no ano seguinte não é explicada pelo lucro do ano atual. A rede pode ter tido um trimestre ruim de devoluções. Use seis a doze meses.

## A reunião que precisa acontecer
Faça a tabela para os dez maiores clientes, com a média de seis meses. Ordene pelo resultado.

Para cada um que ficar abaixo de zero, leve à negociação dois pedidos de condição e um de preço, com o valor de cada um. Escreva o que for combinado em um aditivo, com número de entregas, [prazo e encargos](/artigos/cliente-nao-pagou-como-cobrar-notificacao-extrajudicial/) e pedido mínimo. Marque a revisão para seis meses depois. Se nada mudar até lá, você já terá tido tempo de preencher o espaço no caminhão.
''',
    refs=["BANCO CENTRAL DO BRASIL. **Sistema Gerenciador de Séries Temporais**: taxa média de juros do capital de giro com prazo de até 365 dias (série 20722), nov. 2026. Brasília, DF, 2026. Disponível em: <https://api.bcb.gov.br/dados/serie/bcdata.sgs.20722/dados/ultimos/12?formato=json>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei nº 10.406, de 10 de janeiro de 2002**. Institui o Código Civil. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm>. Acesso em: 1 jan. 2027.", "BRASIL. **Lei nº 12.529, de 30 de novembro de 2011**. Estrutura o Sistema Brasileiro de Defesa da Concorrência. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2011/lei/l12529.htm>. Acesso em: 1 jan. 2027.", "CAMPBELL, D.; FREI, F. The persistence of customer profitability: empirical evidence and implications from a financial services firm. **Journal of Service Research**, v. 7, n. 2, p. 107-123, 2004. Resumo. Disponível em: <https://www.scilit.com/publications/9b64bf0e2cb441ea565b482524dd1db7>. Acesso em: 31 dez. 2026.", "INSTITUTE OF MANAGEMENT ACCOUNTANTS. **Customer profitability management**. Montvale: IMA, 2010. Disponível em: <http://www.imachina.org.cn/Uploads/File/2019/02/21/u5c6e75b44c404.pdf>. Acesso em: 31 dez. 2026.", "KAPLAN, R. S. **A balanced scorecard approach to measure customer profitability**. Boston: Harvard Business School Working Knowledge, 8 ago. 2005. Disponível em: <https://www.library.hbs.edu/working-knowledge/a-balanced-scorecard-approach-to-measure-customer-profitability>. Acesso em: 31 dez. 2026.", "MURPHY, J. V. **Are your biggest and most loyal customers making you money? Maybe not**. SupplyChainBrain, 1 abr. 2003. Disponível em: <https://www.supplychainbrain.com/articles/5091-are-your-biggest-and-most-loyal-customers-making-you-money-maybe-not>. Acesso em: 31 dez. 2026."],
    pitch='Montamos o resultado dos seus maiores clientes com entrega, prazo e atendimento, e escrevemos o aditivo com as novas condições.',
    msg='Olá! Li o artigo sobre custo de servir e quero saber se o meu maior cliente dá lucro.',
    chamada='Você envia vendas, entregas e prazos dos dez maiores clientes, e recebe o resultado de cada um e a proposta de renegociação.',
    faq=[
        ('Quais gastos entram no custo de servir?', 'Os que mudariam se o cliente comprasse o mesmo volume de outro jeito: número de entregas, pedidos, visitas, prazo de pagamento, devoluções, embalagem especial, verba de propaganda, promotor, multa por atraso na entrega e horas de atendimento. Ficam de fora a mercadoria, que já está na margem, e o que existe com ou sem aquele cliente, como aluguel e diretoria. Em serviços, a lista muda: reuniões, retrabalho, relatórios exigidos pelo cliente e horas de sócio. Comece por cinco itens, os maiores. Uma conta com cinco linhas certas ajuda mais do que uma com vinte estimadas.'),
        ('Como calcular o custo do prazo de pagamento?', 'Multiplique a venda pelo juro do período. Com capital de giro a 25,12% ao ano, 30 dias custam cerca de 1,9% da venda, 60 dias custam 3,8% e 90 dias, 5,8%. Use a taxa que a sua empresa paga de fato, que está no contrato do banco. Se ela não deve nada, use o rendimento que o dinheiro teria aplicado. Conte o prazo real, da entrega até o crédito em conta, porque clientes grandes costumam pagar em dia fixo do mês ou contar o prazo a partir da conferência da nota. Essa diferença pode somar duas semanas.'),
        ('Cliente pequeno também pode dar prejuízo?', 'Pode, e com frequência dá, só que a perda de cada um é pequena. O motivo habitual é o pedido mínimo baixo: uma entrega de R$ 120 em um pedido de R$ 300 com margem de 27% já consome mais do que os R$ 81 ganhos. No exemplo do texto, as mercearias funcionam porque cada entrega leva em média R$ 1.935. O conserto é coletivo. Um pedido mínimo, dias fixos por bairro ou retirada no depósito resolvem centenas de casos com uma regra. Já o cliente grande pede conversa individual, porque o prejuízo vem de uma combinação feita só para ele.'),
        ('Posso cobrar taxa de entrega de um cliente e de outro não?', 'Entre empresas, as condições são negociadas, e a diferença é aceita quando tem razão econômica: distância, volume, frequência. Escreva a regra de forma que qualquer cliente possa cumpri-la, como entrega sem custo a partir de determinado valor. Isso evita a acusação de tratamento arbitrário e facilita a explicação do vendedor. O frete cobrado pelo fornecedor entra no valor da operação para o IBS e a CBS, então deve constar da nota. Na venda ao consumidor, a taxa precisa ser informada antes da compra. Se já existe contrato com entrega incluída, mude por aditivo assinado.'),
        ('E se o cliente grande for importante para a imagem da empresa?', 'Dê um preço a essa importância. Se a rede perde R$ 1.895 por mês, a imagem custa R$ 22.740 por ano. Compare com o que o mesmo dinheiro compraria em propaganda ou em um vendedor. Algumas relações valem: o cliente que abre portas para outros três, que testa produto novo ou que enche o caminhão em mês fraco. Peça que alguém cite os contratos que vieram por causa dele nos últimos doze meses. Se a lista estiver vazia, o argumento é costume. Se houver nomes, some o resultado deles na conta e decida com o total.'),
    ],
    fontes=[],
    leia=['desconto-para-pagamento-a-vista-quanto-dar', 'representacao-comercial-comissao-e-rescisao', 'preco-ou-volume-1-por-cento-lucro-operacional'],
    casos=[
        ('O maior cliente pede mais desconto', 'Calculamos o resultado dele com entrega, prazo e verba antes da resposta. Você chega à reunião com o limite e com trocas que custam menos.', 'Olá! Li o artigo sobre custo de servir. Meu maior cliente quer desconto e preciso saber até onde ir.'),
        ('Vendo muito e sobra pouco', 'Ordenamos os dez maiores clientes pelo resultado e mostramos onde o dinheiro de cada um fica: frete, prazo, devolução ou atendimento.', 'Olá! Li o artigo sobre custo de servir. Vendo bastante e sobra pouco. Quero entender por cliente.'),
        ('Quero encerrar um contrato que dá prejuízo', 'Lemos o aviso prévio, a multa e o que foi investido por causa do contrato. Depois simulamos o mês seguinte sem ele, para escolher a data.', 'Olá! Li o artigo sobre custo de servir. Quero encerrar um contrato que dá prejuízo e preciso de orientação.'),
    ],
    venda={'h': 'O cliente de R$ 120 mil perdia R$ 1.895 por mês', 'abre': 'O relatório de vendas mostra quem compra mais. Quem dá lucro só aparece quando entrega, prazo e atendimento são lançados na conta de cada cliente. Com esse número, a renegociação deixa de ser pedido e vira proposta. Nós fazemos as duas partes:', 'faz': ['calculamos o resultado dos dez maiores clientes com cinco a oito custos de atendimento;', 'indicamos as trocas de condição que mais rendem, com o valor de cada uma;', 'escrevemos o aditivo com entregas, pedido mínimo, prazo e encargos.'], 'manda': 'Envie primeiro as vendas por cliente de seis meses e o contrato do maior. Respondemos com o resultado dele.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre custo de servir e quero calcular o resultado dos meus maiores clientes.'},
)
TEMA = 'contabilidade-e-resultados'
OUTROS_TEMAS = ['preco-e-margem']
SUBTEMA = 'custos-e-estoque'
AREA = 'contabilidade-consultiva-e-financas'
ANCORA = 'Custo de servir: quando o cliente grande dá prejuízo'
CONVITE = ('O seu maior cliente dá lucro depois do frete e do prazo? Envie as vendas e o contrato dele, e calculamos.', None)
CAPA = ("contratos", lambda c: f'{c._pilha(270, 510, 11, c.GOLD)}{c._pessoa(560, 330)}{c.arrow(680, 230, 800, 420)}{c.coin(980, 400, 130, "-1,6%", fs=64)}')
