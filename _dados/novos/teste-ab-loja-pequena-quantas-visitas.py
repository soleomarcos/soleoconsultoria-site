# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='teste-ab-loja-pequena-quantas-visitas',
    data='2027-02-08',
    chip=('tool', 'Números'),
    crumb='Teste A/B',
    title='Teste A/B em loja pequena: quantas visitas para decidir?',
    h1='Teste A/B em loja pequena: quantas visitas são precisas para decidir, com tabela e simulação de 30 dias',
    desc='Para ver um ganho de 20% em loja que converte 2%, são 19.600 visitas por versão. Veja a tabela, o erro de espiar o placar e o que testar com pouco.',
    alt='Duas páginas lado a lado com um sinal de escolha entre elas',
    llms='teste A/B com pouco tráfego: fórmula n = 16 x p x (1-p) / d², tabela de visitas por versão (2% de conversão e ganho de 20% = 19.600), meses necessários com 6 mil visitas, simulações próprias (24% de falsos vencedores olhando todo dia; ganho exibido de 55% quando o real é 20%), Miller (2010), Kohavi e outros (2007), Kohavi e Thomke (2017), Koning e outros (2022), Lei 10.962 para teste de preço.',
    curta='mais do que parece. Em uma loja virtual que vende para 2 de cada 100 visitantes, confirmar um ganho de 20% pede 19.600 visitas em cada versão. Com 6 mil visitas por mês, são seis meses e meio. Para uma mudança que dobre as vendas, bastam 780. Quem tem pouco movimento deve testar mudanças grandes, ou medir um passo anterior à venda.',
    corpo='''
## O botão verde que venceu por 12 a 8
Uma loja virtual trocou a cor do botão de compra. Metade dos visitantes viu o azul, metade o verde. Depois de uma semana, com 500 visitas em cada, o placar marcava 8 vendas contra 12.

"Cinquenta por cento a mais!" O verde ficou.

Três meses depois as vendas eram iguais às de antes. O que houve? Com esse tamanho, duas páginas **idênticas** produzem uma diferença de quatro vendas ou mais, para um lado ou para o outro, em cerca de quatro de cada dez testes. O placar era sorteio.

Teste A/B é a comparação de duas versões mostradas ao acaso a públicos parecidos, no mesmo período. É simples e honesto, desde que se saiba antes quantas visitas ele precisa.

## A conta em uma linha
A fórmula prática é: **16 × p × (1 − p) ÷ d²** (Miller, 2010). O p é a conversão atual. O d é a diferença que você quer enxergar, em pontos. O resultado é o número de visitas em **cada** versão.

Exemplo: conversão de 2% e interesse em um ganho de 20%, isto é, chegar a 2,4%. O p é 0,02 e o d é 0,004. A conta dá 19.600 visitas por versão, 39.200 no total.

Os 16 embutem duas escolhas comuns: aceitar 5% de chance de ver vencedor onde não há e 80% de chance de enxergar o ganho, se ele existir.

TAB|Visitas necessárias em cada versão, conforme a conversão atual e o ganho procurado|elaboração própria, com a fórmula de Miller (2010). Valores arredondados.
| Conversão hoje | Ganho de 10% | Ganho de 20% | Ganho de 50% | Dobro |
| 1% | 158.400 | 39.600 | 6.340 | 1.580 |
| 2% | 78.400 | 19.600 | 3.140 | 780 |
| 3% | 51.730 | 12.930 | 2.070 | 520 |
| 5% | 30.400 | 7.600 | 1.220 | 300 |
| 20% | 6.400 | 1.600 | 260 | 60 |

Leia a Tabela 1 na horizontal. Procurar metade do ganho custa quatro vezes mais visitas. É por isso que gigantes testam cor de botão e a loja de bairro não deveria.

Quem tem muito movimento vê longe. No Bing, uma mudança no título dos anúncios aumentou a receita em 12%, e a ideia estava parada havia meses, porque ninguém apostava nela (Kohavi; Thomke, 2017). Os autores recomendam alguns milhares de usuários ativos por dia para começar com esse tipo de teste.

## Quanto tempo isso leva na sua loja
GRAF|Gráfico 1 – Meses de teste em uma loja com 6 mil visitas por mês|Conversão atual de 2%, visitas divididas entre duas versões|elaboração própria, com os valores da Tabela 1
: Ganho de 10% = 100 | 26,1 meses
: Ganho de 20% = 25 | 6,5 meses
: Ganho de 30% = 11 | 2,9 meses
: Ganho de 50% = 4 | 1,0 mês | *
: Dobro = 1 | 0,3 mês | *

Um teste acima de oito semanas já corre outro risco: passa por feriado, promoção e troca de estoque, e a mesma pessoa volta de outro aparelho e vê as duas versões. O **limite prático** é esse. Se a tabela pede mais do que dois meses, não faça o teste assim. Mude a pergunta.

## Espiar o placar estraga o teste
Simulamos 30 dias de loja, com 200 visitas por dia e duas versões iguais. Quem olhou só no fim achou um vencedor falso em 4,9% das vezes, como manda a teoria. Quem olhou toda semana e parou no primeiro sinal positivo, em 12,9%. Quem olhou todo dia, a partir do terceiro, em **24%**.

Uma em cada quatro "descobertas" não existia. Miller (2010) chega a número parecido, 26,1%, e dá o conselho que resume o assunto: fixe o tamanho antes e não olhe até chegar lá.

Kohavi e Thomke (2017) contam que, no Google e no Bing, só de 10% a 20% dos testes trazem resultado positivo. Quando a maioria das ideias não funciona, um método que inventa vencedor em 24% dos casos produz mais ilusão do que ganho.

AD

## O vencedor pequeno mente sobre o tamanho
Há um efeito menos conhecido. Simulamos uma melhora real de 20%, com 3.000 visitas por versão, seis vezes menos do que o necessário. O teste só percebeu a melhora em 18,4% das vezes.

E, quando percebeu, exibiu um ganho médio de **55%**. O motivo é aritmético: com pouca amostra, só diferenças exageradas passam pelo filtro. Quem investe esperando 55% recebe 20%.

Em outros 13,5% dos sorteios, a versão pior terminou na frente. Trocar a página com base nesse placar teria piorado a loja.

## Medir receita exige mais do que medir venda
A tentação é comparar o faturamento de cada versão. Uma compra enorme desequilibra tudo. Com valores reais de pedidos de uma loja de discos (Fader; Hardie, 2001), refizemos o teste de 19.600 visitas. Pela conversão, o ganho apareceu em 78% das vezes. Pela receita por visita, em 48%.

Kohavi, Henne e Sommerfield (2007) relatam o mesmo em escala maior: um teste que pedia menos de 500 mil usuários pela conversão passava de 1,6 milhão pela receita. Escolha o vencedor pela conversão e use a receita como freio: se o valor de cada pedido caiu muito, a vitória pode ser desconto disfarçado. A mediana ajuda nessa leitura, como mostramos em [por que o tíquete médio engana](/artigos/ticket-medio-engana-media-mediana/).

## Seis saídas para quem tem pouca visita
**Teste mudança grande.** Página nova, frete incluído no preço, parcelamento, outra foto principal. Se o efeito esperado é de 50%, a amostra cabe no mês.

**Meça antes da venda.** Se 8% dos visitantes clicam no WhatsApp, um ganho de 30% nesse clique aparece com 2.044 visitas por versão, contra 8.710 na venda. Confira depois se os cliques viraram pedidos.

**Teste onde a taxa é alta.** Proposta enviada com 20% de aceite pede 710 envios por versão para um ganho de 30%, e 260 para 50%. E-mail para a base também serve.

**Alterne por semana.** Sem ferramenta, use a versão A nas semanas ímpares e a B nas pares, por oito semanas. É mais fraco que o sorteio, porque as semanas diferem. Compare sempre semanas vizinhas.

**Corrija sem testar.** Erro na página, prazo de entrega escondido, formulário com quinze campos. O que incomoda qualquer um não precisa de estatística.

**Ouça cinco clientes.** Cinco pessoas comprando na sua frente mostram onde travam. Isso indica o que testar, sem provar quanto vale.

## O teste de preço tem regra própria
Mostrar dois preços do mesmo produto, na mesma loja e ao mesmo tempo, traz um problema legal. Havendo divergência entre os sistemas de informação de preços do estabelecimento, o consumidor paga o menor (Brasil, 2004, art. 5º). O caminho mais limpo é alternar o preço por período, com o mesmo valor para todos, ou variar a composição: kit, prazo, frete. O preço também precisa cobrir os [tributos de 2027](/artigos/como-precificar-com-cbs-e-ibs/) nas duas versões.

## O roteiro de uma página
Escreva antes de começar: a mudança, a medida que decide, a conversão atual, o ganho mínimo que pagaria o trabalho, o número de visitas por versão e a data do fim. Assine e guarde.

Depois, rode semanas inteiras, porque sábado compra diferente de terça. Olhe o painel no meio apenas para saber se algo quebrou. No fim, só há três respostas: venceu, perdeu ou **não deu para saber**. A terceira é a mais frequente em loja pequena e tem um uso: a diferença, se existe, é pequena demais para o seu tamanho, e você pode escolher a versão mais barata de manter.

Testar com método parece compensar. Um estudo com start-ups encontrou desempenho de 30% a 100% maior depois de um ano de uso de testes (Koning; Hasan; Chatterji, 2022). A pesquisa acompanhou empresas digitais jovens, e o número não se transfere direto para uma loja. O hábito de escrever a pergunta antes da resposta, porém, está ao alcance de quem tem cem visitas por dia. Comece pelo passo com maior taxa e calcule o [lucro que cada ponto traz](/artigos/preco-ou-volume-1-por-cento-lucro-operacional/) antes de decidir se vale procurar por ele.
''',
    refs=["BRASIL. **Lei nº 10.962, de 11 de outubro de 2004**. Dispõe sobre a oferta e as formas de afixação de preços. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2004/lei/l10.962.htm>. Acesso em: 31 dez. 2026.", "FADER, P. S.; HARDIE, B. G. S. Forecasting repeat sales at CDNOW: a case study. **Interfaces**, v. 31, n. 3, p. S94-S107, 2001. Disponível em: <https://brucehardie.com/abstracts/abstract-cdnow.html>. Acesso em: 31 dez. 2026.", "KOHAVI, R.; HENNE, R. M.; SOMMERFIELD, D. Practical guide to controlled experiments on the web. *In*: ACM SIGKDD, 13., 2007, San Jose. **Proceedings** [...]. Nova York: ACM, 2007. Disponível em: <https://cdn.elezea.com/pdf/GuideControlledExperiments.pdf>. Acesso em: 31 dez. 2026.", "KOHAVI, R.; THOMKE, S. The surprising power of online experiments. **Harvard Business Review**, v. 95, n. 5, p. 74-82, 2017. Disponível em: <https://web-docs.stern.nyu.edu/executive/The%20Surprising%20Power%20of%20Online%20Experiments.pdf>. Acesso em: 31 dez. 2026.", "KONING, R.; HASAN, S.; CHATTERJI, A. Experimentation and start-up performance: evidence from A/B testing. **Management Science**, v. 68, n. 9, p. 6434-6453, 2022. Resumo. Disponível em: <https://econpapers.repec.org/RePEc:inm:ormnsc:v:68:y:2022:i:9:p:6434-6453>. Acesso em: 31 dez. 2026.", "MILLER, E. **How not to run an A/B test**. 2010. Disponível em: <https://www.evanmiller.org/how-not-to-run-an-ab-test.html>. Acesso em: 31 dez. 2026."],
    pitch='Escolhemos o que testar com o movimento que você tem, calculamos a amostra e lemos o resultado sem confundir sorte com ganho.',
    msg='Olá! Li o artigo sobre teste A/B e quero saber o que dá para testar com as visitas da minha loja.',
    chamada='Você informa visitas, conversão e valor do pedido, e recebe o teste que cabe no seu tamanho, com data para terminar.',
    faq=[
        ('Quantas visitas preciso se minha loja converte 1%?', 'Para enxergar um ganho de 20%, cerca de 39.600 visitas em cada versão, ou 79.200 no total. Para um ganho de 50%, 6.340 por versão. Se a mudança for capaz de dobrar a conversão, 1.580 já bastam. Quanto menor a taxa de partida, maior a amostra, porque as vendas são raras e o acaso pesa mais. Com 1%, costuma valer mais a pena medir um passo anterior, como o início do pagamento ou o clique para conversar, que acontecem com mais frequência. Depois confira, em um período maior, se a melhora nesse passo também chegou à venda.'),
        ('Posso parar o teste quando a diferença ficar grande?', 'Se o tamanho foi fixado antes, espere chegar a ele. Nas nossas simulações com duas versões iguais, parar no primeiro sinal positivo, olhando todos os dias, criou falso vencedor em 24% dos casos. A exceção é o prejuízo claro: se uma versão quebra o pagamento ou derruba as vendas a quase zero, interrompa e corrija. Existem métodos feitos para acompanhar em tempo real, que ajustam o critério a cada olhada, e algumas ferramentas os oferecem. Eles pedem amostra maior no pior caso. Se a sua ferramenta anuncia vencedor todo dia, descubra qual método ela usa antes de confiar no aviso.'),
        ('Funciona em loja física?', 'Funciona com adaptações, porque não dá para sortear cada pessoa. Use a alternância: vitrine A em uma semana, B na outra, por oito semanas, contando entradas e vendas. Quem tem duas lojas parecidas pode mudar uma e deixar a outra igual, comparando a variação das duas no mesmo período. A taxa de compra de quem entra costuma ser alta, de 20% ou 30%, o que reduz a amostra: com 20%, um ganho de metade aparece com 260 pessoas por versão. O cuidado principal é anotar chuva, feriado e promoção, que mudam o movimento e podem ser confundidos com o efeito.'),
        ('Teste A/B precisa de consentimento do visitante?', 'O teste em si, mudando texto ou posição de um botão, não pede nada especial. A ferramenta que registra a pessoa entre visitas usa identificadores, e esse tratamento de dados precisa estar descrito no aviso de privacidade, com a base legal escolhida e a opção de recusa quando ela for exigida. Prefira ferramentas que trabalham com números agregados e guarde o mínimo. Lembre ainda que quem recusa os cookies fica fora da contagem, nas duas versões. Se a recusa for alta, o número real de visitas aproveitadas é menor que o do painel, e o prazo do teste aumenta na mesma proporção.'),
        ('O que faço quando o teste não mostra vencedor?', 'Registre como resultado, porque ele informa algo: se há diferença, ela é menor do que a que você decidiu procurar. Fique com a versão mais simples ou mais barata. Resista a repetir o mesmo teste até dar certo, já que, em vinte repetições sem efeito nenhum, uma tende a parecer vitória. Volte aos clientes, descubra uma objeção maior e teste algo que responda a ela. Mantenha uma lista com data, mudança, tamanho e resultado de cada teste. Depois de um ano, essa lista vale mais do que qualquer vencedor isolado, porque mostra em que tipo de mudança o seu público reage.'),
    ],
    fontes=[],
    leia=['ticket-medio-engana-media-mediana', 'preco-ou-volume-1-por-cento-lucro-operacional', 'regra-80-20-clientes-pequena-empresa'],
    casos=[
        ('Minha loja tem menos de 200 visitas por dia', 'Calculamos qual ganho o seu movimento permite enxergar em até oito semanas e escolhemos uma mudança grande o bastante, medida na venda ou no contato.', 'Olá! Li o artigo sobre teste A/B. Minha loja tem poucas visitas e quero saber o que dá para testar.'),
        ('A agência diz que o teste já tem vencedor', 'Conferimos visitas, conversões, data de início e regra de parada. Se faltar amostra, você recebe quantas visitas ainda são necessárias antes de pagar pela mudança.', 'Olá! Li o artigo sobre teste A/B. A agência apontou um vencedor e quero conferir os números.'),
        ('Quero testar dois preços', 'Montamos o teste por período ou por composição, com o mesmo preço para todos em cada fase, e calculamos a margem de cada versão com os tributos de 2027.', 'Olá! Li o artigo sobre teste A/B. Quero testar preços sem criar problema com o consumidor.'),
    ],
    venda={'h': 'Um em cada quatro vencedores era sorte: 24% de alarme falso', 'abre': 'Trocar página, preço ou frete por causa de um placar pequeno custa duas vezes: no serviço pago e na venda que some. Antes de contratar mudança, vale saber se o seu movimento permite provar alguma coisa e em quantas semanas. Nós fazemos essa conta e acompanhamos o teste:', 'faz': ['calculamos o menor ganho que as suas visitas permitem enxergar em oito semanas;', 'escolhemos a mudança e a medida que decide, com o tamanho e a data escritos antes;', 'lemos o resultado e dizemos quanto ele vale em margem, ou se foi só acaso.'], 'manda': 'Informe primeiro as visitas por mês, a conversão e o valor do pedido comum. Respondemos com o teste que cabe.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre teste A/B e quero planejar um teste para a minha loja.'},
)
TEMA = 'economia-e-comportamento'
OUTROS_TEMAS = ['preco-e-margem']
SUBTEMA = 'economia-e-numeros'
AREA = 'gestao-administrativa-e-processos'
ANCORA = 'Teste A/B em loja pequena: quantas visitas?'
CONVITE = ('Quer testar uma mudança na loja? Informe visitas e conversão, e dizemos quanto tempo o teste leva.', None)
CAPA = ("tool", lambda c: f'{c.doc(220, 130, 280, 380, 8)}{c.doc(640, 130, 280, 380, 8)}{c.coin(360, 460, 78, "A", fs=84, fill="url(#cream)")}{c.coin(780, 460, 78, "B", fs=84)}')
