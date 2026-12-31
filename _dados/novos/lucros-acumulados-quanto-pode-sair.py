# -*- coding: utf-8 -*-
# contas: mapa_mil/B029/contas.py, bloco 1. 1.200 de lucros; perdas 180 + 140 = 320; 880; caixa 90 - 60 = 30; 30 + 100 + 100 = 230; 115 por sócio
ARTIGO = dict(slug="lucros-acumulados-quanto-pode-sair", data="2027-02-01", chip=("credito", "Finanças"), crumb="Lucros acumulados",
 title="Lucros acumulados: quanto pode sair para os sócios",
 h1="Lucros acumulados e reservas: quanto do lucro do balanço pode sair?",
 desc="O balanço mostra R$ 1,2 milhão de lucro e a conta tem R$ 90 mil. Veja onde está a diferença e os três limites que definem quanto distribuir.",
 alt="Balanço em papel, seta e uma pilha pequena de moedas",
 llms="lucros acumulados e reservas de lucros em empresa limitada: por que o saldo do balanço não está no caixa, três limites para distribuir (perdas ainda não lançadas, capital social, dinheiro acima do mínimo), empréstimo a sócio, retenção de 10% acima de R$ 50 mil por mês, Código Civil arts. 1.009 e 1.059, Lei das S.A., comparação com o Reino Unido.",
 curta="pode sair o menor de três valores: o lucro acumulado depois de descontadas as perdas que o balanço ainda não mostra, o que mantém o capital social inteiro e o dinheiro que sobra acima do caixa mínimo. O saldo do balanço soma lucros de vários anos, e quase todo ele já virou estoque, máquina e venda a prazo. No exemplo abaixo, de R$ 1,2 milhão, R$ 30 mil podem sair hoje.",
 corpo="""
## O sócio que encontrou R$ 1,2 milhão no papel
Uma distribuidora de material elétrico, com dois sócios, fechou 2026 com R$ 1,2 milhão na linha de lucros acumulados. Um deles leu o balanço, dividiu por dois e perguntou quando receberia os R$ 600 mil. No mesmo dia, a conta do banco tinha R$ 90 mil, e a folha vencia na semana seguinte.

Se a empresa lucrou tudo isso, onde está o dinheiro, e quanto dele pode ser distribuído? A resposta interessa a toda empresa com alguns anos de lucro sem retirada integral, sobretudo quando um sócio quer sair, quando entra um herdeiro ou quando o banco pede o balanço.

## O que a linha de lucros acumulados soma
O patrimônio líquido é o que sobra quando se tiram as dívidas dos bens e direitos da empresa. Ele tem duas partes principais: o capital social, que os sócios puseram, e os lucros que ficaram. Cada ano com lucro aumenta essa segunda parte, e cada distribuição a diminui. Lucros acumulados são, portanto, um histórico.

Reserva é o lucro que ganhou um destino escrito, como expansão ou cobertura de perdas. A palavra engana, porque sugere um cofre. Tanto a reserva quanto o lucro acumulado aparecem do lado direito do balanço, que conta de onde veio o recurso. Para onde ele foi está do lado esquerdo: mercadoria na prateleira, venda a receber, máquina, dinheiro no banco.

Por isso as duas perguntas têm respostas em lugares diferentes. O lado direito informa quanto lucro existe para distribuir. O lado esquerdo informa quanto há para pagar.

## O que a lei permite distribuir
Na sociedade limitada, a regra parte do contrato social. O Código Civil acrescenta dois freios. A distribuição de lucro fictício torna responsáveis quem a fez e quem a recebeu sabendo da irregularidade (Brasil, 2002, art. 1.009). E o sócio devolve o que retirou, a qualquer título, quando o pagamento diminuiu o capital, mesmo com autorização no contrato (art. 1.059).

Na sociedade anônima, a lei detalha mais. Separa 5% do lucro para a reserva legal, até ela chegar a 20% do capital, e só permite pagar dividendos com lucro do exercício, lucros acumulados e reservas de lucros (Brasil, 1976, arts. 193 e 201). O lucro que não foi para nenhuma reserva precisa ser distribuído (art. 202, § 6º). A limitada pode adotar essas regras se o contrato assim disser (Brasil, 2002, art. 1.053).

O motivo é proteger quem vendeu a prazo para a empresa. O capital funciona como a parte que os sócios prometeram deixar no negócio, e lucro é o que passa dela. Aí entra uma terceira regra, a do imposto: a empresa retém 10% quando paga a uma mesma pessoa física mais de R$ 50 mil de lucros no mês, sobre o valor total (Brasil, 1995, art. 6º-A).

## Três limites para o mesmo R$ 1,2 milhão
A Tabela 1 mostra o balanço do exemplo. A última coluna estima o que cada item vale de fato, trabalho que se faz com a lista de clientes em atraso e a contagem do estoque.

TAB|Onde está o lucro da distribuidora (em R$ mil)|elaboração própria, com os dados do exemplo.
| Item | No balanço | Valor provável |
| Dinheiro no banco | 90 | 90 |
| Vendas a receber | 620 | 440 |
| Estoque | 780 | 640 |
| Máquinas e veículos | 410 | 410 |
| Empréstimo a um sócio | 100 | 100 |
| Dívidas da empresa | −600 | −600 |
| Capital social | −200 | −200 |
= Lucro acumulado | 1.200 | 880 |

O primeiro limite sai da última coluna. Há R$ 180 mil de clientes que não devem pagar e R$ 240 mil de mercadoria parada que só vende por R$ 100 mil. As perdas somam R$ 320 mil, e o lucro cai para R$ 880 mil. Distribuir com base no R$ 1,2 milhão seria repartir um valor que já se perdeu.

O segundo limite é o capital. Uma retirada de R$ 1 milhão deixaria o patrimônio em R$ 80 mil depois das perdas, abaixo dos R$ 200 mil de capital. Os sócios teriam de repor R$ 120 mil.

O terceiro é o caixa. A empresa precisa de R$ 60 mil para atravessar o mês. Dos R$ 90 mil, sobram R$ 30 mil.

GRAF|Gráfico 1 – Do lucro no papel ao dinheiro disponível|em R$ mil|elaboração própria, com os dados do exemplo.
: Lucro acumulado no balanço = 1200 | R$ 1,2 milhão
: Depois das perdas prováveis = 880 | R$ 880 mil
: Dinheiro após seis meses de ajuste = 230 | R$ 230 mil | *
: Dinheiro que sobra hoje = 30 | R$ 30 mil

AD

O Gráfico 1 mostra que o menor limite é o do dinheiro, 40 vezes menor do que o saldo do balanço. Ele também é o único que a administração consegue aumentar em meses.

## Como o limite sobe sem empréstimo
Duas medidas mudam o terceiro limite. Vender a mercadoria parada pelos R$ 100 mil que ela vale e receber de volta o empréstimo de R$ 100 mil levam o disponível a R$ 230 mil em seis meses. A devolução pode ser feita por encontro de contas com a parte daquele sócio, se a distribuição for aprovada e documentada.

A data do pagamento também pesa. Os R$ 230 mil são R$ 115 mil por sócio. Pagos em um só mês, sofrem retenção de R$ 11,5 mil para cada um. Em três meses, são cerca de R$ 38 mil por mês, sem retenção mensal. Quem soma mais de R$ 600 mil de renda no ano ainda precisa ver o ajuste anual, explicado em [dividendos acima de R$ 50 mil](/artigos/tributacao-de-dividendos-acima-de-50-mil/).

A conclusão se inverte quando a empresa deve caro. Se há dívida bancária a 25% ao ano, cada R$ 100 mil distribuídos custam R$ 25 mil anuais de juros que poderiam ser evitados. Nesse caso, o lucro pode sair pela lei e deve ficar pela conta.

A estimativa das perdas é o ponto incerto. Outro avaliador daria ao estoque valor diferente, e por isso convém registrar o critério usado.

## O que as empresas maiores fazem com o lucro antigo
Entre indústrias americanas com ações em bolsa, de 1973 a 2002, pagavam dividendos 3,6% das que tinham lucro acumulado negativo e 81% daquelas em que ele formava 90% ou mais do patrimônio (DeAngelo; DeAngelo; Stulz, 2006). O estudo mostra associação, em companhias grandes, com acesso a crédito que uma limitada não tem.

No Reino Unido, a lei só admite distribuir lucros acumulados e realizados, já descontadas as perdas realizadas (Reino Unido, 2006). Realizado, ali, afasta o ganho que só existe no papel. A limitada brasileira não tem regra com esse detalhe, e o teste de valor da Tabela 1 cumpre papel parecido.

## O que levar à próxima reunião de sócios
Pode sair o menor dos três limites: R$ 880 mil pelo lucro depois das perdas, o que preserva os R$ 200 mil de capital, e R$ 30 mil pelo dinheiro. Vale o último.

Antes de votar a distribuição, peça ao contador o balanço, a lista de vendas vencidas há mais de 90 dias e a contagem do estoque sem giro. A aprovação das contas de 2026 deve ocorrer até abril de 2027, nos quatro meses após o fim do exercício (Brasil, 2002, art. 1.078). Registre na ata o valor, a data de cada pagamento e o destino do que ficar. Para a remuneração mensal, veja [pró-labore](/artigos/pro-labore-o-que-e-como-calcular/). Se um sócio estiver saindo, a conta é outra, em [cálculo de haveres](/artigos/saida-de-socio-como-calcular-haveres/). Para ler o restante do balanço, continue em [as três contas que mostram risco](/artigos/balanco-patrimonial-como-ler-tres-contas/).
""",
 refs=["BRASIL. **Lei nº 6.404, de 15 de dezembro de 1976**. Dispõe sobre as sociedades por ações. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l6404consol.htm>. Acesso em: 31 dez. 2026.","BRASIL. **Lei nº 9.250, de 26 de dezembro de 1995**. Altera a legislação do imposto de renda das pessoas físicas. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l9250.htm>. Acesso em: 31 dez. 2026.","BRASIL. **Lei nº 10.406, de 10 de janeiro de 2002**. Institui o Código Civil. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm>. Acesso em: 31 dez. 2026.","DeANGELO, H.; DeANGELO, L.; STULZ, R. M. Dividend policy and the earned/contributed capital mix: a test of the life-cycle theory. **Journal of Financial Economics**, v. 81, n. 2, p. 227-254, 2006. Versão de trabalho disponível em: <https://www.nber.org/system/files/working_papers/w10599/w10599.pdf>. Acesso em: 31 dez. 2026.","REINO UNIDO. **Companies Act 2006**, section 830: distributions to be made only out of profits available for the purpose. Londres, 2006. Disponível em: <https://www.legislation.gov.uk/ukpga/2006/46/section/830>. Acesso em: 31 dez. 2026."], pitch="", msg="", chamada="",
 faq=[("Lucros acumulados são o mesmo que dinheiro em caixa?", "Não. Lucros acumulados somam o resultado de todos os anos, menos o que já foi distribuído. O caixa é o dinheiro que está na conta hoje. Os dois só seriam iguais em uma empresa que vendesse à vista, não tivesse estoque, máquina nem dívida e nunca tivesse investido um real. No exemplo do artigo, a diferença é de R$ 1,11 milhão, que está em vendas a receber, mercadoria, veículos e no empréstimo a um sócio. Para saber quanto pode ser pago, olhe o saldo do banco, as contas dos próximos 30 dias e o mínimo que a empresa precisa manter."),
      ("A empresa limitada é obrigada a formar reserva legal?", "Em regra, não. A reserva de 5% do lucro, até 20% do capital, está na Lei das S.A. (Brasil, 1976, art. 193). A limitada segue o próprio contrato social, que pode criar reservas ou mandar aplicar as regras da sociedade anônima nos pontos em que ele se cala (Brasil, 2002, art. 1.053). Mesmo sem obrigação, uma reserva escrita ajuda: ela define quanto do lucro fica, por quê e quem decide usá-la. Sem isso, cada distribuição vira nova discussão, e o sócio minoritário não sabe o que esperar. Leia a cláusula de lucros do contrato antes da reunião que aprova as contas."),
      ("Posso distribuir lucros de anos anteriores?", "Pode, se houver saldo na contabilidade, se os sócios aprovarem e se o pagamento não atingir o capital. O lucro antigo continua disponível até ser distribuído, incorporado ao capital ou consumido por prejuízo. O imposto, porém, depende da data. Lucros apurados até 2025 só ficaram fora da retenção de 10% se a distribuição foi aprovada até 31 de dezembro de 2025, com as demais condições da lei (Brasil, 1995, art. 6º-A, § 3º). Os aprovados depois entram na regra comum: retenção quando a empresa paga mais de R$ 50 mil no mês à mesma pessoa. Confira a ata, porque é ela que prova a data."),
      ("O que acontece se a empresa distribuir mais do que podia?", "O sócio que recebeu pode ter de devolver. O Código Civil manda repor lucros e quantias retiradas quando o pagamento foi feito com prejuízo do capital, ainda que o contrato autorizasse (Brasil, 2002, art. 1.059). Se o lucro era fictício, respondem os administradores que distribuíram e os sócios que receberam conhecendo ou devendo conhecer a irregularidade (art. 1.009). Na prática, a cobrança costuma vir de um credor não pago, do administrador judicial ou de um sócio que não recebeu. O balanço, a lista de perdas estimadas e a ata mostram que a decisão foi tomada com a informação disponível naquele dia."),
      ("Vale a pena incorporar os lucros acumulados ao capital?", "Vale quando a decisão é deixar o dinheiro na empresa por muito tempo. O capital maior melhora a leitura do balanço por bancos e licitações e encerra a cobrança de sócios sobre aquele saldo. Em troca, o valor deixa de estar disponível para distribuição: reduzir o capital depois exige alteração do contrato e abre prazo para os credores se oporem. No exemplo, incorporar R$ 500 mil deixaria R$ 380 mil de lucro distribuível depois das perdas, ainda muito acima do caixa. Antes de assinar, verifique com o contador o efeito no imposto de cada sócio e se as perdas prováveis já foram lançadas.")],
 fontes=[], leia=["tributacao-de-dividendos-acima-de-50-mil", "pro-labore-o-que-e-como-calcular", "saida-de-socio-como-calcular-haveres"],
 casos=[("O sócio quer receber o lucro acumulado", "O saldo do balanço pode ser alto e o disponível, pequeno. Calculamos os três limites com os números da sua empresa e propomos um valor e um calendário de pagamento.", "Olá! Li o artigo sobre lucros acumulados. Um sócio quer receber e precisamos saber quanto pode sair."),
  ("Há empréstimo a sócio no balanço", "O empréstimo antigo pode ser compensado com a parte do sócio na distribuição, se houver lucro, aprovação e documento. Revisamos o saldo e preparamos o acerto com o seu contador.", "Olá! Li o artigo sobre lucros acumulados. Temos empréstimo a sócio no balanço e queremos acertar."),
  ("O contrato não fala de reservas", "Sem regra escrita, cada fim de ano recomeça a discussão. Redigimos a cláusula de lucros, com percentual de retenção, caixa mínimo e data de pagamento.", "Olá! Li o artigo sobre lucros acumulados. Nosso contrato social não tem regra de reservas.")],
 venda=dict(h="De R$ 1,2 milhão no balanço, R$ 30 mil podiam sair", abre="No exemplo, seis meses de trabalho no estoque parado e no empréstimo ao sócio levaram o valor disponível de R$ 30 mil para R$ 230 mil, sem banco. O contador informa o saldo. Decidir quanto sai, quando e com qual registro cabe aos sócios, e nós preparamos essa decisão:",
  faz=["calculamos os três limites com o seu balanço, a lista de atrasos e a contagem do estoque;", "montamos o calendário de pagamento por sócio, com o imposto de cada mês;", "redigimos a ata e a cláusula de lucros e reservas do contrato social."],
  manda="Envie primeiro o último balanço e a lista de vendas vencidas. Depois do contato, marcamos a primeira reunião e mostramos qual dos três limites está segurando a distribuição.", prazo=None,
  msg="Olá! Li o artigo sobre lucros acumulados. Quero saber quanto a minha empresa pode distribuir."))
TEMA = "contabilidade-e-resultados"
OUTROS_TEMAS = ["socios-e-sucessao"]
SUBTEMA = "lucro-e-retirada"
AREA = "contabilidade-consultiva-e-financas"
ANCORA = "Lucros acumulados: quanto pode sair"
CONVITE = ("O balanço mostra lucro que não está na conta? Envie o último balanço, e indicamos quanto pode ser distribuído.", None)
CAPA = ("credito", lambda c: f'{c.doc(220, 130, 300, 390, 9)}{c.arrow(560, 330, 700, 330)}{c._pilha(860, 450, 2, c.GOLD)}')
