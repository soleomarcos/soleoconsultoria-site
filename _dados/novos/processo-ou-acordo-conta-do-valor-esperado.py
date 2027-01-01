# -*- coding: utf-8 -*-
# contas: mapa_mil/B049/contas.py, bloco 8. 300.000 x 70% x 80% = 168.000; / 1,1137^3 = 121.620; + 1.824 - 4.500 - 20.000 - 6.515 = 92.429
ARTIGO = dict(slug="processo-ou-acordo-conta-do-valor-esperado", data="2027-02-12", chip=("preco", "Cobrança"), crumb="Processo ou acordo",
 title="Vale a pena entrar na Justiça? A conta do valor esperado",
 h1="Processo ou acordo: como calcular quanto vale a sua causa, com chance, prazo e custo",
 desc="Uma dívida de R$ 300 mil com 70% de chance de vitória pode valer R$ 92 mil hoje. Veja a conta do valor esperado, passo a passo, e compare com a proposta.",
 alt="Balança entre um processo e uma pilha de moedas",
 llms="vale a pena entrar na Justiça: cálculo do valor esperado de uma causa de R$ 300 mil (70% de chance de ganhar, 80% de receber, três anos, 11,37% ao ano, custas de 1,5%, honorários de 10% para quem perde) = R$ 92.429; faixa de acordo entre R$ 92 mil e R$ 190 mil; efeito de cada variável; Kiser, Asher e McShane (2008), 61,2% dos credores erraram ao recusar; CPC, arts. 82, 85 e 90; Justiça em Números 2026.",
 curta="multiplique o valor pela chance de ganhar e pela chance de receber, desconte o tempo de espera e tire os custos. Uma dívida de R$ 300 mil, com 70% de chance de vitória, 80% de chance de receber e três anos de processo, vale cerca de R$ 92 mil hoje. Oferta acima disso merece conversa. Abaixo, o processo pode valer mais, desde que as chances estejam estimadas com documentos.",
 corpo="""
## “São R$ 300 mil, e ele oferece R$ 150 mil”
A dona de uma distribuidora de peças tem um crédito de R$ 300 mil contra uma oficina que fechou duas lojas. Tem nota, pedido e parte dos comprovantes de entrega. A oferta do devedor é pagar metade à vista. Ela se ofende e quer processar.

Pode ter razão, ou pode perder dinheiro tendo razão. Metade parece pouco quando se compara com o valor da nota. A comparação correta é outra: quanto vale hoje o direito de processar? Este texto faz essa conta, que serve também, pelo avesso, para quem está do lado do devedor.

## O que é valor esperado
Valor esperado é o resultado médio de uma aposta, levando em conta a chance de cada desfecho. Se uma moeda paga R$ 100 em cara e nada em coroa, a aposta vale R$ 50. Ninguém recebe R$ 50 numa única jogada. O número serve para comparar com uma oferta certa.

Valor presente é quanto vale hoje um dinheiro que só chega depois. Custas são as taxas da Justiça. Honorários de sucumbência são os que o juiz manda o perdedor pagar ao advogado do vencedor.

Steven Shavell (2003) descreve a decisão assim: o mínimo que interessa a quem cobra é o ganho esperado menos o custo do processo, e o máximo que interessa a quem deve é a perda esperada mais o custo dele. Entre os dois números existe um espaço em que o acordo é melhor para ambos.

## As regras que entram na conta
Quem processa adianta as custas, e quem perde devolve o que o outro gastou (Brasil, 2015, art. 82, § 2º). O perdedor paga ainda de 10% a 20% de honorários ao advogado da outra parte (art. 85, § 2º). Em São Paulo, a taxa inicial é de 1,5% do valor (Tribunal de Justiça de São Paulo, 2026).

Se houver acordo antes da sentença, as partes ficam dispensadas das custas que faltavam (art. 90, § 3º). A lei quis dar desconto a quem encerra cedo.

A dívida cresce durante o processo, com correção e juros que, na falta de outro índice no contrato, acompanham a Selic (Brasil, 2002, arts. 389 e 406). Quem está sem o dinheiro, porém, toma crédito mais caro. Essa distância é o preço da espera.

## Oito linhas para R$ 300 mil
As chances abaixo são suposições da distribuidora, feitas com o advogado a partir dos documentos. O custo próprio do processo foi suposto em R$ 20 mil.

TAB|Quanto vale hoje o processo da distribuidora|elaboração própria, com base no CPC (Brasil, 2015), em Tribunal de Justiça de São Paulo (2026) e Banco Central do Brasil (2026).
| Passo | Conta | Resultado |
| 1. Valor discutido | notas em aberto | R$ 300.000 |
| 2. Chance de ganhar | × 70% | R$ 210.000 |
| 3. Chance de receber, se ganhar | × 80% | R$ 168.000 |
| 4. Três anos de espera | ÷ 1,1137, três vezes | R$ 121.620 |
| 5. Custas que voltam, se ganhar e receber | + | R$ 1.824 |
| 6. Custas pagas no início | − 1,5% | R$ 4.500 |
| 7. Custo próprio do processo | − | R$ 20.000 |
| 8. Honorários do outro lado, se perder | − 30% de R$ 30 mil, daqui a três anos | R$ 6.515 |
| Valor esperado hoje | | R$ 92.429 |

O passo 4 usa 11,37% ao ano, diferença entre o crédito de giro, de 25,12%, e a Selic, de 13,75%. Os três anos são uma estimativa prudente: os processos encerrados em 2025 levaram, em média, dois anos e quatro meses, e a cobrança após a sentença costuma demorar mais (Justiça..., 2026).

O resultado surpreende porque nenhum dos fatores é ruim. Setenta por cento é uma boa chance. O valor cai por multiplicação, e cada “quase certo” tira um pedaço. Diante de R$ 92 mil, a oferta de R$ 150 mil à vista é vantajosa.

AD

## O outro lado da mesa
O devedor também deveria fazer a conta. Com a mesma chance de 70%, ele espera pagar a dívida, os honorários de R$ 30 mil e as custas, tudo daqui a três anos, mais o próprio advogado. Dá R$ 189.508 de hoje, se ele tiver bens para pagar.

Entre R$ 92 mil e R$ 190 mil, qualquer acordo deixa os dois melhor do que o processo. A faixa some quando os dois são otimistas. Se a credora acredita em 90% e o devedor acha que ela só tem 30%, ela não aceita menos de R$ 132 mil, e ele não paga mais de R$ 93 mil. O caso vai ao juiz porque um dos dois, ao menos, avaliou mal.

## Qual número muda mais o resultado?
GRAF|Receber e esperar pesam tanto quanto ter razão|Valor esperado hoje de uma causa de R$ 300 mil, em R$ mil|elaboração própria; muda-se uma suposição por vez, menos na primeira linha
: 90% de chance, recebimento certo, 15 meses = 212.4 | 212
: Recebimento certo = 123.3 | 123
: Exemplo da distribuidora = 92.4 | 92 | *
: Cinco anos em vez de três = 69.8 | 70
: Chance de ganhar de 50% = 52.8 | 53
: Chance de receber de 50% = 46.1 | 46
: Chance de ganhar de 30% = 13.2 | 13

O Gráfico 1 mostra por que ter razão é só uma parte da conta. Se o pagamento for incerto, com 50% de chance, a causa cai para R$ 46 mil. Se a sentença é que for incerta, na mesma medida, cai para R$ 53 mil. A chance de receber, porém, quase nunca é discutida na primeira conversa. Antes de estimar a chance de ganhar, pesquise se o devedor tem imóvel, veículo, conta com movimento e outras cobranças.

## As pessoas erram para um lado previsível
Randall Kiser, Martin Asher e Blakeley McShane (2008) compararam, em 2.054 processos da Califórnia, a última oferta recusada com o que a sentença deu. Quem cobrava errou ao recusar em 61,2% das vezes. Quem era cobrado errou em 24,3%. Mas o erro do credor custou, em média, 43 mil dólares, e o do réu, 1,14 milhão.

A diferença tem lógica. O credor recusa uma quantia razoável e recebe um pouco menos. O réu recusa pagar uma quantia razoável e, de vez em quando, é condenado a algo muito maior. Nos Estados Unidos, com regras de custo e júri que não temos, os valores não servem para o Brasil. A lição que aproveitamos é a de conferir a própria certeza com alguém que não esteja com raiva.

Aqui, cerca de 11 em cada 100 processos terminam em acordo homologado (Justiça..., 2026). Muitos outros devem ser fechados fora dos autos, e a estatística não os enxerga.

## Quando processar mesmo com conta ruim
O valor esperado é uma média, e uma empresa vive cada caso uma vez. Se perder R$ 300 mil quebra o negócio, um acordo menor e certo vale mais do que a conta diz. Se a empresa tem 200 cobranças iguais, a média funciona bem, e a pressa de fechar todas por metade sai cara.

Há casos em que a decisão vale mais do que o dinheiro: impedir o uso de uma marca, formar um precedente para muitos contratos ou mostrar aos clientes que o atraso tem consequência. Some esse ganho numa linha própria, com um número, ou ele vira desculpa para qualquer processo.

E há a situação em que a conta nem começa. Com o prazo para cobrar perto do fim, o primeiro passo é proteger o direito, e só depois negociar.

## Faça a sua em meia hora
A causa vale o que se pode ganhar, vezes a chance de ganhar, vezes a chance de receber, menos o tempo e os custos. Quem leva esse número à mesa negocia com calma.

Escreva as oito linhas com os seus dados. Peça ao advogado a chance em porcentagem e o documento que a sustenta. Refaça com um número pior em cada linha e veja se a decisão muda. A duração no seu estado está em [tempo para cobrar um contrato](/artigos/tempo-para-cobrar-contrato-na-justica-por-estado/). O passo anterior ao processo, em [como cobrar por notificação](/artigos/cliente-nao-pagou-como-cobrar-notificacao-extrajudicial/). Se a dívida é antiga, comece por [dívida prescrita](/artigos/divida-prescrita-ainda-pode-ser-cobrada/).
""",
 refs=["BANCO CENTRAL DO BRASIL. **Sistema Gerenciador de Séries Temporais**: séries 432 e 20722. Brasília, DF, 2026. Disponível em: <https://www3.bcb.gov.br/sgspub/>. Acesso em: 31 dez. 2026.","BRASIL. **Lei nº 10.406, de 10 de janeiro de 2002**. Institui o Código Civil. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm>. Acesso em: 31 dez. 2026.","BRASIL. **Lei nº 13.105, de 16 de março de 2015**. Código de Processo Civil. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13105.htm>. Acesso em: 31 dez. 2026.","JUSTIÇA em Números 2026. **Projuris**, 2026. Dados do relatório Justiça em Números 2026, do Conselho Nacional de Justiça. Disponível em: <https://www.projuris.com.br/blog/justica-em-numeros-2026/>. Acesso em: 31 dez. 2026.","KISER, R. L.; ASHER, M. A.; McSHANE, B. B. Let's not make a deal: an empirical study of decision making in unsuccessful settlement negotiations. **Journal of Empirical Legal Studies**, v. 5, n. 3, p. 551-591, 2008. Disponível em: <https://www.cccba.org/flyer/2019-spectacular-materials/7.pdf>. Acesso em: 31 dez. 2026.","SHAVELL, S. **Economic analysis of litigation and the legal process**. Cambridge, MA: NBER, 2003. (Working Paper, 9697). Disponível em: <https://www.nber.org/papers/w9697.pdf>. Acesso em: 31 dez. 2026.","TRIBUNAL DE JUSTIÇA DE SÃO PAULO. **Taxa judiciária**. São Paulo, 2026. Disponível em: <https://www.tjsp.jus.br/indicestaxasjudiciarias/despesasprocessuais/taxajudiciaria>. Acesso em: 31 dez. 2026."], pitch="", msg="", chamada="",
 faq=[("Vale a pena entrar na Justiça por R$ 20 mil?", "Depende do custo fixo, que pesa mais em valor pequeno. Se o processo custar R$ 5 mil à empresa, um quarto da dívida já foi gasto antes da primeira audiência. Veja se a empresa pode usar o Juizado Especial, que atende microempresa e empresa de pequeno porte e dispensa custas na primeira fase. Se houver nota, comprovante de entrega e um devedor com movimento, protesto e notificação costumam vir antes. Faça a multiplicação do texto com os seus números. Se o resultado for menor do que a proposta à vista que está na mesa, feche e guarde o tempo para vender."),
      ("Como estimar a chance de ganhar?", "Peça ao advogado três coisas: o fato que precisa ser provado, o documento que prova cada um e o que a outra parte vai alegar. A nota sem comprovante de entrega, por exemplo, perde força. Com a lista pronta, peça a chance em porcentagem, e não em palavras: “boa” pode significar 60% para um e 90% para outro. Consulte uma segunda pessoa que não tenha participado da venda. Num estudo com 2.054 processos, 61,2% dos credores que recusaram a última oferta receberam menos na sentença (Kiser; Asher; McShane, 2008). Desconfiar um pouco da própria certeza é prudente."),
      ("Devo aceitar metade da dívida à vista?", "Compare com o valor esperado, e não com o valor da nota. No exemplo, metade eram R$ 150 mil, e o processo valia R$ 92 mil, de modo que a oferta era boa. Se o devedor tem bens, a prova é completa e o prazo é curto, a mesma dívida pode valer R$ 212 mil, e metade seria pouco. Antes de responder, peça uma lista de bens ou o balanço: quem oferece metade à vista pode conseguir 65%. Ponha no acordo que o desconto só vale se o pagamento cair na data e que, no atraso, volta a dívida inteira."),
      ("Quanto pago se perder o processo?", "As custas que adiantou, o seu próprio custo e os honorários do advogado do outro lado, de 10% a 20% do valor, conforme o trabalho e a complexidade (Brasil, 2015, art. 85, § 2º). Numa causa de R$ 300 mil, isso significa de R$ 30 mil a R$ 60 mil só de honorários da outra parte, com correção. Se houver recurso, o tribunal pode aumentar o percentual dentro do limite. Por isso, pedir mais do que se pode provar também custa: quem ganha só uma parte paga honorários sobre a parte que perdeu. Peça o que o documento sustenta."),
      ("O acordo no meio do processo ainda compensa?", "Costuma compensar, e cada mês muda a conta. As custas e o trabalho já feitos não voltam, então ficam fora: compare a oferta com o que ainda falta gastar, esperar e arriscar. Acordo antes da sentença dispensa as custas restantes (Brasil, 2015, art. 90, § 3º). Depois de uma sentença favorável, a chance de ganhar sobe, e o acordo deve subir junto. Leve ao juiz para homologar: se o pagamento falhar, a cobrança começa direto, sem discutir a dívida outra vez. Refaça as oito linhas a cada fato novo, como perícia, testemunha ou bem encontrado.")],
 fontes=[], leia=["tempo-para-cobrar-contrato-na-justica-por-estado", "cliente-nao-pagou-como-cobrar-notificacao-extrajudicial", "divida-prescrita-ainda-pode-ser-cobrada"],
 casos=[("Recebi uma proposta de acordo", "Preenchemos as oito linhas com os seus documentos, comparamos com a oferta e escrevemos a contraproposta, com prazo e efeito do atraso.", "Olá! Li o artigo sobre processo ou acordo. Recebi uma proposta."),
  ("Estou decidindo se processo um cliente", "Avaliamos as provas e pesquisamos os bens do devedor, calculamos o valor esperado e indicamos o caminho: notificação, protesto, acordo ou ação.", "Olá! Li o artigo sobre processo ou acordo. Estou decidindo se processo um cliente."),
  ("Minha empresa está sendo processada", "Calculamos quanto custa seguir até o fim e qual é o valor máximo de acordo que ainda protege o caixa, antes da próxima audiência.", "Olá! Li o artigo sobre processo ou acordo. Minha empresa está sendo processada.")],
 venda=dict(h="A causa de R$ 300 mil valia R$ 92 mil. E a sua?", abre="A distribuidora quase recusou R$ 150 mil por comparar a oferta com a nota fiscal. Com chance, recebimento, prazo e custo na mesma folha, a decisão deixou de depender da raiva. Fazemos essa folha com você:",
  faz=["lemos contrato, notas e comprovantes e damos a chance em porcentagem, com o motivo;", "pesquisamos bens e outras cobranças do devedor para estimar o recebimento;", "calculamos o valor da causa e preparamos a contraproposta, o acordo ou a ação."],
  manda="Envie primeiro a nota ou o contrato e a última proposta recebida. Depois do contato, marcamos a primeira reunião e mostramos a conta pronta.", prazo=None,
  msg="Olá! Li o artigo sobre processo ou acordo. Quero calcular quanto vale a minha causa."))
TEMA = "processos-e-cobranca"
OUTROS_TEMAS = ["economia-e-comportamento"]
SUBTEMA = "cobrar-na-justica"
AREA = "contratos-empresariais"
ANCORA = "Processo ou acordo: a conta do valor esperado"
CONVITE = ("Tem uma proposta de acordo na mesa? Envie o valor e os documentos, e calculamos quanto vale a causa.", None)
CAPA = ("preco", lambda c: f'{c.doc(200, 150, 260, 350, 7)}{c.arrow(510, 330, 650, 330)}{c._pilha(760, 500, 9, c.GOLD)}{c._pilha(930, 500, 3, c.GOLD)}')
