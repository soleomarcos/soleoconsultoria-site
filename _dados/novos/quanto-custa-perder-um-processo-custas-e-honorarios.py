# -*- coding: utf-8 -*-
# contas: /mnt/project-files/mapa_mil/B011/contas.py
ARTIGO = dict(slug="quanto-custa-perder-um-processo-custas-e-honorarios", data="2027-01-05", chip=("preco", "Processos"), crumb="Custo de perder o processo",
 title="Honorários de sucumbência e custas: quanto custa perder",
 h1="Quanto custa perder um processo: custas, perícia e honorários de sucumbência em uma ação de R$ 100 mil",
 desc="Perder uma ação de R$ 100 mil em São Paulo custa de R$ 17.500 a R$ 31.500, fora o seu advogado. Veja a conta, as custas por Estado e a chance que compensa.",
 alt="Balança com pilhas de moedas e uma sentença, para comparar o custo de ganhar e de perder",
 llms="custo de perder uma ação: arts. 82, 85, 86, 90, 95 e 98 do CPC, honorários de 10% a 20%, conta de uma causa de R$ 100 mil no TJSP em 2027, custas por Estado (CNJ), novas custas da Justiça Federal da Lei 15.498/2026, chance mínima de vitória que compensa processar, Tema 1.076 do STJ, Tema 1.255 do STF e estudo de Hughes e Snyder na Flórida.",
 curta="conte com 10% a 20% do valor em disputa para o advogado da outra parte, mais as custas do tribunal e a perícia, se houver. Em uma causa de R$ 100 mil em São Paulo, a derrota custa de R$ 17.500 a R$ 31.500. O seu próprio advogado fica fora dessa conta. O cálculo leva cinco linhas e deve ser feito antes da petição.",
 corpo="""
## A pergunta que falta na reunião com o advogado
Uma empresa de software quer cobrar R$ 100 mil de um cliente que diz não ter recebido o serviço combinado. A conversa sobre a ação gira em torno das chances. Pouca gente pergunta quanto sai do caixa se o juiz der razão ao outro lado.

Honorários de sucumbência é o nome do que o vencido paga ao advogado de quem venceu. Eles se somam às custas, que são a taxa do tribunal, e às despesas, como a perícia. O exemplo é nosso, em São Paulo, com os valores que passam a valer em 2027.

## A derrota em cinco linhas

TAB|Quanto a empresa que processou gasta se perder uma causa de R$ 100 mil no TJSP (em R$)|elaboração própria, com base em Brasil (2015, arts. 82, 85 e 95) e Tribunal de Justiça de São Paulo (2026); perícia de R$ 6 mil é premissa do exemplo.
| Item | Perde na sentença | Recorre e perde outra vez | De onde sai |
| Taxa para abrir a ação | 1.500 | 1.500 | 1,5% do valor da causa |
| Perícia técnica | 6.000 | 6.000 | Adiantada por quem a pede |
| Taxa da apelação | 0 | 4.000 | 4% do valor da causa |
| Honorários do advogado do vencedor | 10.000 | até 20.000 | 10% a 20%, fixados pelo juiz |
= Total | 17.500 | até 31.500 | Sem o seu advogado |

O recurso tem dois custos. A taxa é visível. O outro é o aumento dos honorários, que o tribunal deve fazer quando o recurso é rejeitado, até o teto de 20% (Brasil, 2015, art. 85, § 11). Recorrer sem argumento novo pode dobrar essa linha.

Para quem é processado e perde, some a condenação. São os R$ 100 mil, mais os R$ 17.500 da coluna do meio, porque o vencido devolve o que o vencedor adiantou (art. 82, § 2º). O total fica em R$ 117.500, antes de juros e correção.

## Que chance de ganhar compensa processar?
A conta permite inverter a pergunta. Suponha que o seu advogado custe R$ 10 mil em qualquer resultado. Se ganhar, a empresa recebe R$ 100 mil e recupera o que adiantou. Se perder, gasta R$ 27.500, somando os R$ 17.500 da tabela.

O ponto de equilíbrio está em 23,4%. A conta divide R$ 27.500 pela soma de R$ 100 mil com R$ 17.500. Abaixo dessa chance, processar perde dinheiro em média. Acima, compensa, desde que o devedor tenha como pagar. Se só metade do valor é recuperável, a chance mínima sobe para 40,7%. Quase nunca a dúvida é apenas jurídica.

A mesma conta dá o preço do acordo. Suponha 60% de chance. Em média, a ação rende R$ 60 mil, menos R$ 7 mil da parte que se perde nas derrotas e R$ 10 mil do advogado. Sobram R$ 43 mil. Uma proposta acima disso, paga à vista, vence o processo no papel. E a comparação ainda ignora os anos de espera, que reduzem o valor do dinheiro futuro.

O devedor pode fazer o cálculo do lado dele. Com 60% de chance de perder R$ 117.500, a exposição média é de R$ 70.500, fora o próprio advogado. Entre R$ 43 mil e R$ 70.500 existe uma faixa em que o acordo é melhor para os dois. Quem conhece a faixa negocia sem adivinhar.

A probabilidade é uma estimativa, e ninguém a conhece com uma casa decimal. O exercício serve para trocar o palpite por uma ordem de grandeza e para refazer o número quando aparece uma prova nova.

AD

## Abrir o mesmo processo custava quase quinze vezes mais em outro Estado
Cada tribunal estadual tem a própria tabela. O Conselho Nacional de Justiça comparou o que se pagava para abrir uma ação de R$ 100 mil.

GRAF|Gráfico 1 – Abrir uma ação de R$ 100 mil custava R$ 599 no Distrito Federal e R$ 8.882 no Piauí|Custas iniciais, em R$|Conselho Nacional de Justiça (2025), dados de 2022; confira a tabela atual do tribunal
: Distrito Federal = 599.25 | R$ 599
: Minas Gerais = 1364.30 | R$ 1.364
: Santa Catarina = 2800 | R$ 2.800
: Rio de Janeiro = 3427.33 | R$ 3.427
: Ceará = 4643.67 | R$ 4.644
: Bahia = 5586.70 | R$ 5.587
: Piauí = 8881.89 | R$ 8.882 | *

O Gráfico 1 traz valores de 2022, publicados em 2025, e alguns Estados já mudaram as tabelas. São Paulo ficou de fora por isso: a taxa subiu em 2024 para 1,5%. A ordem de grandeza orienta a escolha do foro no contrato, assunto que costuma passar em branco.

Na Justiça Federal, a mudança é recente. Desde 1º de janeiro de 2027, a Lei nº 15.498/2026 cobra de 2% a 3% conforme o valor (Brasil, 2026). Uma ação de R$ 100 mil contra a Caixa ou a União paga 2,75%, ou R$ 2.750.

## As situações em que a conta diminui
A lei abre várias saídas. O acordo antes da sentença dispensa as custas que faltam (Brasil, 2015, art. 90, § 3º). O réu que reconhece o pedido e paga na mesma hora deve metade dos honorários (§ 4º); no exemplo, R$ 5 mil em vez de R$ 10 mil. Se cada parte ganha um pouco, as despesas são divididas na proporção (art. 86).

No Juizado Especial, que aceita micro e pequenas empresas, não há custas nem honorários na primeira instância (Brasil, 1995, arts. 54 e 55). A empresa sem recursos pode pedir gratuidade, mas precisa provar com balanço e extratos (arts. 98 e 99). Na Justiça do Trabalho, os honorários vão de 5% a 15% (Brasil, 1943, art. 791-A).

## O juiz pode fixar honorários menores?
Em causas de valor alto, 10% pode parecer demais. O Superior Tribunal de Justiça decidiu, no Tema 1.076, que o juiz deve respeitar o percentual e só pode fixar valor por equidade quando o ganho é irrisório ou impossível de medir. O Supremo Tribunal Federal analisa a questão no Tema 1.255, mas restringiu o debate às causas com o poder público (Migalhas, 2025). Entre empresas, conte com o percentual cheio.

## Quem perde paga: isso evita processos ruins?
Nos Estados Unidos, a regra geral é cada um pagar o próprio advogado. A Flórida testou a regra oposta em processos por erro médico, entre 1980 e 1985. Hughes e Snyder (1995) observaram três efeitos: mais acordos, mais vitórias dos autores nos julgamentos e indenizações médias maiores. A leitura deles é que as ações fracas deixaram de avançar.

O estudo é de outro tempo e de um tipo específico de causa. Ele combina, porém, com a conta desta página. O custo da derrota filtra as ações sem prova. Também pode afastar uma empresa pequena de uma cobrança justa, quando ela não tem fôlego para o risco. As duas coisas são verdade, e por isso o cálculo vem antes da decisão.

## Faça a sua conta hoje
Anote o valor da causa, a taxa do tribunal, a perícia provável, 10% e 20% de honorários e o preço do seu advogado. Divida a perda pelo total em jogo e pergunte se a sua prova sustenta aquela chance. Se a prova for o ponto fraco, a [produção antecipada](/artigos/producao-antecipada-de-provas-quando-evita-o-processo/) custa menos do que descobrir isso na sentença. Se o devedor aceita conversar, compare com a [conciliação no Cejusc](/artigos/cejusc-conciliacao-pre-processual-para-empresa/). E inclua o [tempo de cobrança do seu Estado](/artigos/tempo-para-cobrar-contrato-na-justica-por-estado/).
""",
 graficos=[],
 refs=["BRASIL. **Decreto-Lei nº 5.452, de 1º de maio de 1943**. Aprova a Consolidação das Leis do Trabalho. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452.htm>. Acesso em: 31 dez. 2026.",
  "BRASIL. **Lei nº 9.099, de 26 de setembro de 1995**. Dispõe sobre os Juizados Especiais Cíveis e Criminais. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l9099.htm>. Acesso em: 31 dez. 2026.",
  "BRASIL. **Lei nº 13.105, de 16 de março de 2015**. Código de Processo Civil. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13105.htm>. Acesso em: 31 dez. 2026.",
  "BRASIL. **Lei nº 15.498, de 4 de setembro de 2026**. Dispõe sobre as custas devidas na Justiça Federal. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/l15498.htm>. Acesso em: 31 dez. 2026.",
  "CONSELHO NACIONAL DE JUSTIÇA. **Diagnóstico das custas processuais praticadas nos tribunais**. Brasília, DF, jan. 2025. Tabela 1, p. 18. Disponível em: <https://www.cnj.jus.br/wp-content/uploads/2025/01/diagnosticos-das-custas-processuais-28012025.pdf>. Acesso em: 31 dez. 2026.",
  "HUGHES, J. W.; SNYDER, E. A. Litigation and settlement under the English and American rules: theory and evidence. **Journal of Law and Economics**, v. 38, n. 1, p. 225-250, 1995. Resumo. Disponível em: <https://ideas.repec.org/a/ucp/jlawec/v38y1995i1p225-50.html>. Acesso em: 31 dez. 2026.",
  "MIGALHAS. **STF limita debate sobre honorários por equidade a causas da Fazenda**. 12 mar. 2025. Disponível em: <https://www.migalhas.com.br/quentes/426091/stf-limita-debate-sobre-honorarios-por-equidade-a-causas-da-fazenda>. Acesso em: 31 dez. 2026.",
  "TRIBUNAL DE JUSTIÇA DE SÃO PAULO. **Taxa judiciária**. São Paulo, 2026. Disponível em: <https://www.tjsp.jus.br/indicestaxasjudiciarias/despesasprocessuais/taxajudiciaria>. Acesso em: 31 dez. 2026."],
 pitch="", msg="", chamada="",
 faq=[("Honorário de sucumbência é o mesmo que o do meu advogado?", "Não. O honorário contratual é o que você combina com o seu advogado e paga ganhando ou perdendo, conforme o contrato. O de sucumbência é fixado pelo juiz e pago pela parte vencida ao advogado da vencedora (Brasil, 2015, art. 85). Quem ganha, portanto, não recupera automaticamente o que pagou ao próprio advogado: o valor da sucumbência pertence a ele. Alguns contratos abatem uma quantia da outra, e isso precisa estar escrito. Na hora de estimar o custo, some os dois quando pensar na derrota e apenas o contratual quando pensar na vitória."),
      ("Se eu desistir da ação, pago alguma coisa?", "Em regra, sim. Quem desiste paga as despesas e os honorários da outra parte (Brasil, 2015, art. 90). O momento faz diferença. Antes de o réu ser citado, não há advogado do outro lado a remunerar, e o prejuízo tende a ficar na taxa já recolhida. Depois da contestação, a desistência ainda depende da concordância dele. Se a prova se mostrou fraca, um acordo em que cada parte paga o seu advogado costuma sair melhor do que a desistência unilateral. O acordo deve dizer isso com clareza, porque o silêncio faz a lei dividir as despesas por igual (art. 90, § 2º)."),
      ("Pedi R$ 100 mil e ganhei R$ 30 mil. Quem paga o quê?", "Cada parte venceu e perdeu um pedaço, e as despesas são distribuídas na proporção (Brasil, 2015, art. 86). Os honorários também: o advogado do réu recebe sobre os R$ 70 mil que você não ganhou, e o seu, sobre os R$ 30 mil. Com 10% nos dois casos, a sua empresa deve R$ 7 mil e o réu deve R$ 3 mil, sem compensação entre eles (art. 85, § 14). O pedido inflado, portanto, sai caro. Calcule o valor com base em documentos e deixe fora o que não consegue provar. Em alguns pedidos de dano moral, a regra é diferente e convém conferir."),
      ("Dá para parcelar ou adiar as custas?", "O juiz pode autorizar o parcelamento das despesas que a parte precisa adiantar, ou conceder desconto e gratuidade parcial (Brasil, 2015, art. 98, §§ 5º e 6º). A empresa deve demonstrar a dificuldade com balanço, extratos e fluxo de caixa, porque a presunção de falta de recursos só vale para pessoa física. Alguns Estados preveem recolhimento no fim em certos tipos de causa. Peça já na petição inicial e tenha o valor reservado para o caso de recusa: o prazo para recolher é curto, e a falta de pagamento encerra a ação antes de começar."),
      ("O perdedor sempre paga ao vencedor o que ele gastou?", "A sentença manda pagar; receber é outra etapa. Os reembolsos entram no cumprimento da decisão, junto com o valor principal, e dependem de o vencido ter bens. Algumas despesas ficam de fora, como o tempo da equipe, viagens que não constam do processo e o honorário contratual. Guarde as guias e os recibos, porque só o que está comprovado nos autos é reembolsado. Se o vencido tiver gratuidade da justiça, a cobrança fica suspensa por cinco anos e só avança se a situação dele melhorar (Brasil, 2015, art. 98, § 3º). Por isso a pesquisa de patrimônio vem antes da ação.")],
 fontes=[], leia=["tempo-para-cobrar-contrato-na-justica-por-estado", "cliente-nao-pagou-como-cobrar-notificacao-extrajudicial", "cumprimento-de-sentenca-como-receber-o-valor-ganho"],
 casos=[("Quero processar e tenho receio do custo", "A decisão depende da prova e do patrimônio do devedor. Montamos a conta com a tabela do seu tribunal e a chance mínima que faz a ação valer a pena.", "Olá! Quero entrar com uma ação e preciso estimar quanto custa se eu perder."),
        ("Fui processado e penso em acordo", "Reconhecer e pagar logo reduz os honorários à metade, e acordo antes da sentença dispensa custas. Calculamos o valor até o qual a proposta é melhor do que seguir.", "Olá! Minha empresa foi processada e quero comparar o custo de um acordo com o de continuar."),
        ("Perdi e não sei se recorro", "O recurso tem taxa e pode elevar os honorários até 20%. Comparamos o custo com o que ainda pode ser revertido e com o prazo que resta.", "Olá! Perdi uma ação e quero saber quanto custa recorrer antes de decidir.")],
 venda=dict(h="R$ 17.500 ou R$ 31.500: você sabe quanto custa perder a sua ação?",
  abre="O advogado avalia as chances; o caixa precisa do valor. Sem essa conta, a empresa recusa um acordo razoável ou desiste de uma cobrança boa por medo de um número que ninguém calculou. No exemplo, bastava uma chance acima de 23,4% para a ação compensar. Nós preparamos a sua:",
  faz=["calculamos custas, perícia e honorários com a tabela atual do seu tribunal, na sentença e no recurso;", "estimamos a chance mínima de vitória e o valor de acordo equivalente, com o patrimônio conhecido do devedor;", "revisamos o pedido para tirar o que não tem prova e que aumentaria os honorários da outra parte."],
  manda="Envie primeiro o contrato e o valor que pretende cobrar ou a ação que recebeu. Diga em que Estado corre ou correrá o processo. Devolvemos a conta com três resultados: ganhar, perder e fechar acordo.",
  prazo=None,
  msg="Olá! Quero saber quanto minha empresa gasta se perder um processo antes de decidir."))
TEMA = "clientes-e-responsabilidade"
AREA = "contabilidade-consultiva-e-financas"
ANCORA = "Quanto custa perder uma ação de R$ 100 mil: a conta em cinco linhas"
CONVITE = ("Vai processar ou recebeu uma ação? Fazemos a conta de ganhar, perder e fechar acordo no seu tribunal.", None)
CAPA = ("preco", lambda c: f'{c.doc(190,140,280,380,8)}{c._pilha(600,500,4,c.GOLD)}{c._pilha(790,500,9,c.GOLD)}{c.coin(1000,300,104,"20%",fs=74)}')
