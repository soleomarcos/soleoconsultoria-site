# -*- coding: utf-8 -*-
# contas: mapa_mil/B036/contas.py, bloco 1. Selic de 1,08% ao mês constante; parcela k = P x (1 + 1,08% x (k-2) + 1%), k >= 2
ARTIGO = dict(slug="parcelamento-simples-nacional-parcelas-valor-minimo-cancelamento", data="2027-02-03", chip=("credito", "Tributário"), crumb="Parcelamento do Simples",
 title="Parcelamento do Simples Nacional: parcelas e cancelamento",
 h1="Parcelamento do Simples Nacional: quantas parcelas cabem e o que cancela o acordo?",
 desc="Até 60 parcelas, mínimo de R$ 300 e três faltas para perder o acordo. Veja quanto custa cada prazo e por que o DAS novo é o maior risco.",
 alt="Calendário de parcelas ao lado de uma pilha de moedas",
 llms="Parcelamento ordinário do Simples Nacional na Receita e na PGFN: de 2 a 60 parcelas, mínimo de R$ 300, Selic mais 1% no mês do pagamento; rescisão com três parcelas não pagas, consecutivas ou não; inclusão de dívida nova exige desistir e pagar 10% ou 20% do total; simulação de R$ 48 mil em 12, 24 e 60 meses.",
 curta="são até 60 parcelas, cada uma de no mínimo R$ 300. O acordo termina com três parcelas não pagas, seguidas ou espalhadas pelos anos, ou quando sobra saldo depois do último vencimento. O maior risco está no DAS do mês: imposto novo em atraso não entra no acordo em curso, e incluí-lo exige começar outro, com entrada de 10% ou 20% do total.",
 corpo="""
## R$ 48 mil de atraso e um DAS que não para de vencer
Uma confeitaria passou o segundo semestre pagando fornecedor e folha e deixou o DAS para depois. Em fevereiro, somados multa e juros, a dívida com a Receita chegou a R$ 48 mil. O sistema oferece 60 parcelas. A primeira, de R$ 800, parece resolver.

O imposto do mês continua vencendo, perto de R$ 6 mil. Quantas parcelas pedir, quanto custa o prazo longo e que atraso derruba o acordo? A resposta interessa a quem quer sair da cobrança sem perder o Simples.

## O que você confessa quando pede o acordo
Parcelamento é um pedido para pagar em prestações um imposto já declarado e vencido. A consolidação é a soma da dívida com multa e juros na data do pedido. Essa soma, dividida pelo número de meses, dá a parcela básica.

O pedido vale como confissão: a empresa reconhece a dívida e não pode discuti-la depois como se não existisse (Brasil, 2006, art. 21, § 20). Por isso a conferência do valor vem antes do pedido. Um DAS calculado na tabela errada, ou com receita já tributada na indústria, deve ser corrigido na declaração antes de virar parcela.

Enquanto o acordo está em dia, a cobrança fica suspensa. Essa suspensão mantém a empresa no Simples, já que débito em aberto é motivo de exclusão (Brasil, 2006, art. 17, V).

## Os limites que vêm da lei
A lei admite até 60 parcelas mensais. Cada uma é corrigida pela Selic acumulada desde o mês seguinte ao da consolidação, mais 1% no mês do pagamento (Brasil, 2006, art. 21, §§ 16 e 17). A Receita fixa o mínimo de R$ 300 por parcela, valor que limita o prazo das dívidas pequenas: R$ 9 mil cabem em 30 meses, e só a partir de R$ 18 mil se chega aos 60.

A primeira parcela precisa ser paga até o vencimento impresso na guia, ou o pedido fica sem efeito. As outras vencem no último dia útil do mês (Receita Federal do Brasil, 2024). Dívida já inscrita em dívida ativa segue o mesmo desenho, com pedido no Regularize (Procuradoria-Geral da Fazenda Nacional, 2026).

O motivo da correção mensal é simples de entender: sem ela, parcelar ficaria mais barato do que pagar em dia.

## Quanto custa cada prazo para a mesma dívida
A simulação usa a dívida de R$ 48 mil e Selic de 1,08% ao mês, equivalente aos 13,75% ao ano de janeiro de 2027, mantida até o fim. É uma premissa: se a taxa cair, os prazos longos ficam mais baratos.

TAB|Custo do parcelamento de R$ 48 mil conforme o prazo|elaboração própria, com as regras do art. 21 da LC 123/2006 e Selic constante de 1,08% ao mês.
| Prazo | Primeira parcela | Última parcela | Total pago | Correção |
| 12 meses | R$ 4.000 | R$ 4.472 | R$ 50.816 | R$ 2.816 |
| 24 meses | R$ 2.000 | R$ 2.495 | R$ 53.925 | R$ 5.925 |
| 60 meses | R$ 800 | R$ 1.309 | R$ 63.255 | R$ 15.255 |

A parcela de 60 meses começa em R$ 800 e termina em R$ 1.309. O orçamento montado sobre a primeira guia fica curto no terceiro ano, quando ela passa de R$ 1.100. Entre 24 e 60 meses, a diferença é de R$ 9.330.

{grafico}

O Gráfico 1 mostra o outro lado. Quem escolhe 24 meses precisa de R$ 2 mil por mês desde o começo, além dos R$ 6 mil do DAS. Se a confeitaria só tem R$ 1.500 de folga, o prazo barato termina em rescisão, e o caro é o que se paga até o fim.

AD

## Três faltas em cinco anos, contadas uma a uma
O acordo é rescindido pela falta de três parcelas, consecutivas ou não, ou de uma só quando todas as outras estão pagas (Brasil, 2006, art. 21, § 24). Faltar em março, em outubro e em maio do ano seguinte tem o mesmo efeito de faltar três meses seguidos. Parcela paga pela metade conta como não paga (Receita Federal do Brasil, 2024).

O risco maior vem de fora do acordo. Só há um parcelamento ativo por vez na Receita, e imposto novo não entra nele. Suponha que, depois de 20 parcelas, restem R$ 32 mil e a confeitaria deixe de pagar três DAS de R$ 6 mil. Para juntar tudo, ela desiste do acordo, consolida R$ 50 mil, sem contar a correção, e paga de entrada 10%, ou R$ 5 mil. Se já tinha feito isso antes, a entrada sobe para 20%, ou R$ 10 mil.

A conclusão muda conforme a causa do atraso. Com um semestre ruim já superado, o parcelamento resolve. Quando o DAS do mês não cabe na margem atual, ele só adia, e o trabalho começa por [preço](/artigos/como-precificar-com-cbs-e-ibs/) e [custos fixos](/artigos/cortar-custos-fixos-aluguel-energia-folha-por-onde-comecar/).

Um ponto segue incerto. A Receita informa que o sistema calcula sozinho o maior número de parcelas, sem escolha, e o manual do serviço descreve um campo para número menor. Confira na tela antes de confirmar.

## Outro jeito de calcular a prestação
No Reino Unido, a administração tributária costuma pedir cerca de metade do que sobra no mês depois das despesas básicas, sem prazo máximo fixado. Se uma prestação falha, ela procura o devedor e pode refazer o plano (Reino Unido, 2026). Lá, a parcela nasce da capacidade de pagamento examinada caso a caso. Aqui, nasce da divisão da dívida, e a rescisão independe do motivo da falta. O empresário brasileiro precisa fazer sozinho a conta que o fiscal britânico pede.

Sobre quem fica até o fim, um estudo acompanhou 40.565 empresas de um programa especial federal de 2017. Ao fim de 2021, 47,48% ainda pagavam, 35,06% haviam quitado e 1,23% tinham sido excluídas por falta de pagamento (Romão; Borrego; Liz, 2026). Aquele programa dava descontos que o parcelamento comum não dá, e os números servem como referência de permanência, sem prometer o mesmo resultado.

## O pedido que se sustenta
O prazo deve sair da sobra de caixa depois do DAS do mês. No exemplo, 60 meses custam R$ 15.255 de correção, e 24 meses, R$ 5.925, desde que haja R$ 2 mil livres.

Antes de pedir, imprima a lista de débitos, corrija declarações erradas e projete doze meses de caixa. Marque três datas no calendário: o vencimento da primeira guia, o último dia útil de cada mês e o dia 20 do DAS. Se já existe aviso de exclusão, o prazo é outro e está no [termo de exclusão](/artigos/termo-de-exclusao-do-simples-nacional/). Se a dívida está na PGFN, compare antes com a [transação](/artigos/transacao-pgfn-divida-ativa-desconto/).
""",
 graficos=[{"titulo": "Valor da parcela mês a mês, em 24 e em 60 meses", "sub": "Em R$, para dívida de R$ 48 mil", "x": "Mês do acordo", "eixo_x": [0, 12, 24, 36, 48, 60], "eixo_y": [0, 1000, 2000, 3000], "rot": ("mês {}", "R$ {}"),
  "fonte": "elaboração própria, com os dados da Tabela 1.", "esq": 56,
  "linhas": [("Acordo de 24 meses", "r", [(1, 2000), (12, 2236), (24, 2495)], [(24, 2495, (-6, -12, "end"))]),
   ("Acordo de 60 meses", "l", [(1, 800), (12, 894), (24, 998), (36, 1102), (48, 1205), (60, 1309)], [(60, 1309, (-4, -12, "end"))])]}],
 refs=["BRASIL. **Lei Complementar nº 123, de 14 de dezembro de 2006**. Institui o Estatuto Nacional da Microempresa e da Empresa de Pequeno Porte. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm>. Acesso em: 31 dez. 2026.","PROCURADORIA-GERAL DA FAZENDA NACIONAL. **Parcelar débitos do Simples Nacional inscritos em dívida ativa da União**. Brasília, DF, 2026. Disponível em: <https://www.gov.br/pt-br/servicos/parcelar-debitos-do-simples-nacional-inscritos-em-divida-ativa-da-uniao>. Acesso em: 31 dez. 2026.","RECEITA FEDERAL DO BRASIL. **Parcelamento Simples Nacional**: perguntas e respostas. Brasília, DF, 5 fev. 2024. Disponível em: <https://www.gov.br/receitafederal/pt-br/assuntos/orientacao-tributaria/pagamentos-e-parcelamentos/parcelamento-simples-nacional/perguntas-e-respostas>. Acesso em: 31 dez. 2026.","REINO UNIDO. HM Revenue & Customs. **If you cannot pay your tax bill on time**: how much you'll pay. Londres, 2026. Disponível em: <https://www.gov.uk/difficulties-paying-hmrc/how-much-you-pay>. Acesso em: 31 dez. 2026.","ROMÃO, A. L.; BORREGO, P.; LIZ, J. A. K. Evaluation of the Special Tax Recovery Program of the Federal Revenue Service of Brazil. **Revista Contabilidade & Finanças**, v. 37, n. 101, e2133, 2026. Disponível em: <https://new.scielo.br/j/rcf/a/XRMnVhHdxBfNSCxxfpCqQMD/?ilang=en>. Acesso em: 31 dez. 2026."], pitch="", msg="", chamada="",
 faq=[("Paguei uma parcela com atraso. Ela conta como falta?", "A regra fala em falta de pagamento de três parcelas. Enquanto a parcela atrasada não é paga, ela conta; depois de paga, deixa de estar em falta, na leitura que fazemos do texto da lei. O sistema permite emitir a guia da parcela vencida, e ela sai junto com a do mês corrente. O cuidado está no acúmulo: com duas parcelas em aberto, qualquer novo atraso encerra o acordo. Também conta a parcela paga em valor menor do que o da guia. Se faltar dinheiro para as duas, quite uma por inteiro em vez de pagar metade de cada (Receita Federal do Brasil, 2024)."),
      ("O que fica de fora desse parcelamento?", "Fica de fora tudo o que não é tributo apurado dentro do Simples. A Receita cita a multa por obrigação acessória, como a de declaração entregue fora do prazo, a contribuição patronal das empresas do Anexo IV, os valores descontados de empregados e os débitos do MEI, que têm serviço próprio. Também não entram dívida com cobrança suspensa e a que já foi para a dívida ativa, que se negocia na PGFN. Uma empresa de limpeza ou de construção, por isso, pode precisar de dois acordos ao mesmo tempo, um do DAS e outro da folha. Peça ao contador a lista separada por órgão antes de somar as parcelas."),
      ("Fui excluído do Simples. Ainda posso parcelar?", "Pode. O serviço da Receita se destina aos débitos do Simples, mesmo que a empresa já tenha saído do regime. Vale também para empresa baixada, com pedido em nome do titular ou de um dos sócios (Receita Federal do Brasil, 2024). O parcelamento, sozinho, não traz a empresa de volta: a exclusão por débito só é evitada quando a regularização ocorre dentro do prazo do termo recebido. Passado esse prazo, resta discutir a exclusão na via própria ou esperar a próxima janela de opção, em setembro, com os débitos resolvidos. Guarde o recibo do pedido e o comprovante da primeira parcela, porque são eles que mostram a data."),
      ("Vale trocar o acordo atual por um novo?", "Depende do que motivou a troca. Para incluir imposto novo, o caminho é desistir e pedir outra vez, com entrada de 10% do total, ou de 20% se já houve reparcelamento. Para apenas alongar o prazo, a entrada costuma custar mais do que o alívio mensal. Faça a conta com o saldo de hoje: R$ 32 mil divididos em 60 meses dão R$ 533, contra os R$ 972 da vigésima primeira parcela no exemplo do artigo, mas exigem R$ 3.200 na assinatura. Some ainda a contagem de faltas, que recomeça do zero no acordo novo, e o fato de que a segunda troca dobra a entrada."),
      ("A dívida ativa do Simples tem regra diferente?", "O desenho é parecido: até 60 parcelas, mínimo de R$ 300, Selic e 1% no mês do pagamento. Mudam o lugar do pedido, que é o portal Regularize, e a forma de contar as faltas. A PGFN rescinde com três parcelas em aberto, consecutivas ou não, ou com até duas quando as demais estão quitadas ou a última já venceu (Procuradoria-Geral da Fazenda Nacional, 2026). A diferença mais importante é a existência de editais de transação, que podem dar desconto conforme a capacidade de pagamento da empresa. Por isso, antes de parcelar na PGFN, consulte se há edital aberto para o Simples e simule os dois caminhos.")],
 fontes=[], leia=["termo-de-exclusao-do-simples-nacional", "transacao-pgfn-divida-ativa-desconto", "turnaround-primeiros-100-dias-empresa-em-crise"],
 casos=[("Vou pedir o parcelamento agora", "Conferimos se os valores declarados estão certos, projetamos o caixa com o DAS do mês e montamos o pedido com um prazo que a empresa consegue cumprir até o fim.", "Olá! Li o artigo sobre parcelamento do Simples. Quero conferir a dívida antes de pedir."),
  ("Já tenho duas parcelas em aberto", "Verificamos quantas faltas estão registradas, organizamos o pagamento da próxima data e comparamos manter o acordo com começar outro, já com a entrada na conta.", "Olá! Li o artigo sobre parcelamento do Simples. Estou com duas parcelas em atraso."),
  ("O DAS novo também atrasou", "Quando o imposto do mês não cabe, o problema está no preço, no custo ou no anexo usado. Revisamos os três e só depois refazemos o acordo.", "Olá! Li o artigo sobre parcelamento do Simples. O imposto do mês também está atrasando.")],
 venda=dict(h="R$ 9.330 separam o prazo de 24 do prazo de 60 meses", abre="No exemplo, o prazo menor economiza R$ 9.330, e só funciona com R$ 2 mil livres por mês além do DAS. Quem decide apenas pela primeira guia descobre isso no terceiro ano. Conferimos a dívida, o caixa e a causa do atraso antes do pedido, porque depois dele o valor está confessado:",
  faz=["revisamos as declarações que geraram a dívida e apontamos o que pode ser corrigido antes da confissão;", "projetamos doze meses de caixa com o DAS corrente e indicamos o prazo que se sustenta;", "comparamos o parcelamento com a transação na PGFN quando a dívida já foi inscrita."],
  manda="Envie primeiro a relação de débitos do e-CAC e os três últimos DAS. Depois do contato, marcamos a primeira reunião e mostramos o custo de cada prazo.", prazo=None,
  msg="Olá! Li o artigo sobre parcelamento do Simples Nacional. Quero escolher o prazo com a conta na mão."))
TEMA = "caixa-credito-e-dividas"
OUTROS_TEMAS = ["simples-nacional-e-regimes"]
SUBTEMA = "divida-de-tributos"
AREA = "consultoria-tributaria"
ANCORA = "parcelamento do Simples Nacional"
CONVITE = ("Vai parcelar o Simples? Envie a relação de débitos, e mostramos quanto custa cada prazo.", None)
CAPA = ("credito", lambda c: f'{c._cal(200, 170, "MESES", "60")}{c.arrow(540, 330, 670, 330)}<g filter="url(#sh)">{c._pilha(780, 470, 3, c.GOLD)}{c._pilha(930, 470, 6, c.GOLD)}</g>')
