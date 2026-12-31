# -*- coding: utf-8 -*-
ARTIGO = dict(slug="quitar-emprestimo-antes-abatimento-de-juros-empresa", data="2027-01-29", chip=("credito", "Bancos"), crumb="Quitar o empréstimo antes",
 title="Quitar empréstimo antes: qual abatimento a empresa recebe",
 h1="Quitar o empréstimo antes do prazo: o abatimento de juros e a tarifa que o banco pode cobrar",
 desc="Faltam 20 parcelas de R$ 9.567,76. Quitar hoje abate R$ 36,4 mil, se o banco usar a taxa do contrato. Veja a conta e quando há tarifa para a empresa.",
 alt="Calendário com parcelas riscadas, seta e contrato com carimbo de conferido",
 llms="liquidação antecipada de empréstimo de pessoa jurídica: Resolução 3.516/2007 veda tarifa para microempresa e empresa de pequeno porte; Resolução CMN 5.004/2022, art. 7º, manda calcular o valor presente pela taxa do contrato; exemplo de R$ 240 mil em 36 vezes a 2,1% ao mês, com 20 parcelas restantes, abatimento de R$ 36.407,93.",
 curta="o banco precisa retirar os juros dos meses que não vão passar. Com 20 parcelas de R$ 9.567,76 pela frente, a 2,1% ao mês, a empresa quita com R$ 154.947 em vez de R$ 191.355. Microempresa e empresa de pequeno porte não pagam tarifa por isso. As maiores pagam se o contrato previr. Quitar compensa quando o caixa parado rende menos do que a dívida custa e não fará falta.",
 corpo="""
## O boleto de quitação veio alto
Uma gráfica com faturamento de R$ 3 milhões por ano vendeu um terreno e quer encerrar um empréstimo. Contratou R$ 240 mil em 36 parcelas, a 2,1% ao mês. Já pagou 16 e faltam 20, de R$ 9.567,76 cada uma.

O dono espera pagar menos do que a soma das parcelas, porque os juros são o preço do tempo e o tempo acabou. O banco respondeu com R$ 169.228 e uma tarifa de 2%. Ele tem direito a quanto de abatimento, e a tarifa é devida?

O caso interessa a toda empresa com dinheiro novo e dívida antiga. As respostas mudam conforme o porte da empresa, a taxa fixa ou variável e o que ficou escrito no contrato.

## O que é trazer a parcela a valor presente
Cada parcela futura contém um pedaço de principal e um pedaço de juros. Pagar hoje a parcela que vence daqui a vinte meses significa devolver o dinheiro vinte meses mais cedo. **Valor presente** é quanto essa parcela vale hoje, depois de retirados os juros do período que não vai correr.

A conta desconta cada parcela por uma taxa. **Se a taxa do desconto for a mesma do contrato**, o resultado é o saldo devedor verdadeiro. Se for menor, o desconto encolhe e a empresa paga mais. A escolha da taxa decide quase tudo, e raramente alguém a pergunta.

**Liquidação antecipada** é o nome que os contratos dão à quitação total. A parcial, quando se paga uma parte e a dívida continua, chama-se amortização extraordinária ou antecipação de parcelas.

## O que a norma protege, conforme o porte
Há três regras, e cada uma alcança um grupo.

- **Tarifa.** Desde 10 de dezembro de 2007, os bancos não podem cobrar pela liquidação antecipada de empréstimos a pessoas físicas, microempresas e empresas de pequeno porte (Conselho Monetário Nacional, 2007, art. 1º). O limite de receita desse grupo é de R$ 4,8 milhões por ano.
- **Taxa do desconto.** Para o mesmo grupo, em contrato de taxa fixa, o valor da quitação é calculado pela própria taxa contratada, e o contrato deve trazer essa cláusula (Conselho Monetário Nacional, 2022, art. 7º).
- **Informação.** O banco tem de oferecer ao cliente os dados e os meios para antecipar o pagamento (Conselho Monetário Nacional, 2022, art. 6º).

A lei do consumidor traz direito parecido, com redução proporcional dos juros (Brasil, 1990, art. 52, § 2º). A empresa que usa o crédito na atividade nem sempre consegue invocá-la, por isso as normas do Conselho são o caminho mais firme.

E quem fatura acima do limite? Vale o contrato. O Superior Tribunal de Justiça entendeu que a lista de protegidos é fechada, ao manter a tarifa cobrada de uma entidade filantrópica (Brasil, 2023). Uma média empresa que assinou cláusula de tarifa de 5% tende, portanto, a pagá-la. A hora de negociar esse ponto é antes da assinatura.

## A conta da gráfica, linha por linha
A gráfica fatura R$ 3 milhões, menos do que o limite. As duas proteções valem. A tarifa de 2% cai, e o desconto deve usar 2,1% ao mês.

TAB|Quitação das 20 parcelas restantes (em R$)|elaboração própria, com parcelas de R$ 9.567,76 e base em Conselho Monetário Nacional (2007, 2022).
| Item | Pela taxa do contrato | Proposta do banco |
| Soma das 20 parcelas | 191.355 | 191.355 |
| Taxa usada no desconto | 2,1% ao mês | 1,2% ao mês |
| Valor para quitar | 154.947 | 169.228 |
| Abatimento | 36.408 | 22.127 |

O banco usou 1,2% ao mês, próximo da taxa básica da economia, com o argumento de que é por essa taxa que vai reaplicar o dinheiro. O raciocínio explica o interesse do banco, mas contraria a regra para esse porte de empresa. A diferença é de **R$ 14.281**, bem maior do que a tarifa.

GRAF|Gráfico 1 – Quanto menor a taxa do desconto, mais cara a quitação|Valor para quitar 20 parcelas de R$ 9.567,76, em milhares de reais, conforme a taxa mensal usada|elaboração própria, com as premissas da Tabela 1.
: 1,2% ao mês = 169.2 | 169,2
: 1,5% ao mês = 164.3 | 164,3
: 2,1% (contrato) = 154.9 | 154,9 | *
: 2,5% ao mês = 149.2 | 149,2

O Gráfico 1 serve de teste. Se o valor oferecido ficar acima da barra do contrato, o banco usou taxa menor ou somou algum custo. Para refazer na planilha, use =VP(2,1%;20;-9567,76). Se o resultado divergir em mais do que alguns dias de juros, peça a memória de cálculo.

AD

## Quanto o tempo restante vale
O abatimento diminui conforme o fim se aproxima, porque os últimos pagamentos quase não têm juros.

TAB|Abatimento conforme as parcelas que faltam|elaboração própria, com R$ 240 mil em 36 vezes a 2,1% ao mês.
| Parcelas restantes | Soma das parcelas (R$) | Abatimento (R$) | Redução |
| 30 | 287.033 | 75.666 | 26,4% |
| 20 | 191.355 | 36.408 | 19,0% |
| 10 | 95.678 | 10.182 | 10,6% |
| 5 | 47.839 | 2.872 | 6,0% |

Com cinco parcelas, a economia de R$ 2.872 talvez não justifique ficar sem R$ 45 mil no caixa.

O pagamento parcial também pede escolha. Com R$ 50 mil, a gráfica pode manter a parcela e encurtar o contrato, ou manter o prazo e pagar menos por mês. No primeiro caso restam cerca de 13 parcelas e a economia é de R$ 20.799. No segundo, a parcela cai para R$ 6.480 e a economia é de R$ 11.748. Se o pedido não disser qual das duas quer, o banco escolhe.

## Quando é melhor não quitar
A premissa central é que o dinheiro não tem uso melhor. Aplicado a 0,85% ao mês líquido, o valor da quitação não alcança as parcelas: manter a dívida custaria R$ 20.344 a mais, em dinheiro de hoje. A conclusão só se inverte se o caixa render mais do que 2,1% ao mês ou se a falta dele obrigar a empresa a tomar crédito mais caro. Quem quita um contrato de 2,1% e, dois meses depois, usa o cheque especial perdeu a vantagem.

Nas empresas maiores, a tarifa entra na conta. Cinco por cento sobre R$ 154.947 são R$ 7.747, ou 21% do abatimento. Ainda compensa. Com poucas parcelas restantes, a mesma tarifa pode superar o ganho.

Existe um bom argumento a favor da tarifa. Estudo sobre mais de 21 mil hipotecas nos Estados Unidos concluiu que a multa por quitação permite taxas menores para tomadores de maior risco, porque o credor deixa de perder justamente os clientes que melhoram (Mayer; Piskorski; Tchistyi, 2013). O dado é de financiamento imobiliário, e a troca só beneficia a empresa se a taxa menor aparecer na proposta. Nos empréstimos garantidos pelo governo americano a pequenas empresas, a cobrança tem desenho próprio: só em prazo de 15 anos ou mais, quando a antecipação passa de 25% do saldo, com 5%, 3% e 1% nos três primeiros anos (Estados Unidos, 13 CFR § 120.223). No Brasil, a pequena empresa tem isenção, e a média depende da cláusula.

## O pedido que o banco consegue responder
A gráfica deve quitar por R$ 154.947, sem tarifa, porque tem porte protegido, taxa fixa e dinheiro sem outro destino. Para chegar lá, a ordem é esta:

1. Confirme o enquadramento na data do contrato, com a declaração do Simples ou o balanço.
2. Peça por escrito o saldo para liquidação antecipada em uma data certa, com a taxa usada e a memória de cálculo.
3. Refaça a conta. Se a taxa for outra, responda com o artigo 7º da Resolução 5.004.
4. Reserve no caixa pelo menos os próximos dois meses de despesas. Use só o que passar disso.
5. Depois do pagamento, exija a carta de quitação e a baixa das garantias. A dívida pode ter acabado e o imóvel continuar preso no registro.

Se o dinheiro não chega para quitar, compare com outra saída, a de [renegociar a dívida com o banco](/artigos/renegociar-divida-com-banco-como-ler-a-proposta/). Quem ainda vai contratar deve olhar o ritmo da amortização em [Price, SAC e parcela única](/artigos/tabela-price-sac-ou-parcela-unica-juros-total/), que define o saldo no dia da quitação. E toda cobrança estranha no boleto final merece a conferência de [tarifas da empresa](/artigos/tarifas-bancarias-da-empresa-o-que-pode-ser-cobrado/).
""",
 refs=["BRASIL. **Lei nº 8.078, de 11 de setembro de 1990**. Dispõe sobre a proteção do consumidor. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm>. Acesso em: 31 dez. 2026.", "BRASIL. Superior Tribunal de Justiça. Terceira Turma. **REsp nº 2.015.222**. Entidade filantrópica e tarifa de liquidação antecipada. 6 mar. 2023. Notícia do julgamento. Disponível em: <https://www.lex.com.br/entidade-filantropica-deve-pagar-tarifa-de-liquidacao-antecipada-de-contrato-de-credito/>. Acesso em: 31 dez. 2026.", "CONSELHO MONETÁRIO NACIONAL. **Resolução nº 3.516, de 6 de dezembro de 2007**. Veda a cobrança de tarifa em decorrência de liquidação antecipada. Texto compilado pelo Banco Central. Disponível em: <https://normativos.bcb.gov.br/Lists/Normativos/Attachments/48006/Res_3516_v3_L.pdf>. Acesso em: 31 dez. 2026.", "CONSELHO MONETÁRIO NACIONAL. **Resolução CMN nº 5.004, de 24 de março de 2022**. Dispõe sobre a concessão de crédito e a liquidação antecipada. Disponível em: <https://www.normasbrasil.com.br/norma/resolucao-5004-2022_429287.html>. Acesso em: 31 dez. 2026.", "ESTADOS UNIDOS. **Code of Federal Regulations**, título 13, § 120.223. Subsidy recoupment fee. Ithaca: Legal Information Institute. Disponível em: <https://www.law.cornell.edu/cfr/text/13/120.223>. Acesso em: 31 dez. 2026.", "MAYER, C.; PISKORSKI, T.; TCHISTYI, A. The inefficiency of refinancing: why prepayment penalties are good for risky borrowers. **Journal of Financial Economics**, v. 107, n. 3, p. 694-714, 2013. Disponível em: <https://www.nber.org/papers/w16586>. Acesso em: 31 dez. 2026."],
 casos=[
  ("O valor de quitação veio maior do que o esperado", "Refazemos o cálculo pela taxa do contrato, identificamos a taxa que o banco usou e enviamos o pedido de correção com a norma aplicável.", "Olá! Pedi o valor para quitar um empréstimo e achei alto. Quero conferir a conta."),
  ("O banco cobrou tarifa para receber antes", "Verificamos o porte da empresa na data do contrato, a data de assinatura e a cláusula, e pedimos a devolução quando a cobrança é vedada.", "Olá! O banco cobrou tarifa de liquidação antecipada e quero saber se é devida."),
  ("Sobrou caixa e a dúvida é quitar ou aplicar", "Comparamos o custo de cada dívida com o rendimento da aplicação e com a reserva de caixa e dizemos qual contrato encerrar primeiro.", "Olá! Tenho dinheiro em caixa e quero saber qual dívida da empresa quitar primeiro."),
 ],
 venda=dict(h="R$ 14.281 pela taxa usada no desconto",
  abre="Essa é a diferença entre as duas contas da gráfica, no mesmo contrato e no mesmo dia. O boleto de quitação chega pronto e quase nunca explica a taxa. Antes do pagamento, nós podemos:",
  faz=["refazer o saldo pela taxa do contrato e apontar a diferença;", "conferir se a tarifa é proibida, permitida ou negociável no seu caso;", "tratar com o banco a correção, a carta de quitação e a baixa das garantias."],
  manda="Você envia o contrato, o boleto de quitação e a receita bruta do ano em que assinou.",
  prazo=None, msg="Olá! Li o artigo sobre quitar empréstimo antes e quero conferir o abatimento da empresa."),
 pitch="Conferimos o valor de quitação, a taxa usada no desconto e a tarifa antes do pagamento.",
 msg="Olá! Li o artigo sobre quitar empréstimo antes e quero conferir o abatimento da empresa.",
 chamada="Informe o valor da parcela, quantas faltam, a taxa do contrato e o valor que o banco pediu.",
 faq=[
  ("O banco pode se recusar a receber antes?", "Para pessoa física, microempresa e empresa de pequeno porte, a norma pressupõe esse direito e obriga o banco a informar como exercê-lo (Conselho Monetário Nacional, 2022, art. 6º). Nas empresas maiores, o prazo pode ter sido combinado em favor dos dois lados, e o contrato talvez exija aviso prévio, valor mínimo ou tarifa. Recusa sem explicação deve ser respondida por escrito, primeiro ao gerente e depois à ouvidoria. Guarde o número do protocolo e a data do pedido, porque os juros continuam correndo durante a discussão."),
  ("A regra vale para contrato com juros variáveis?", "A isenção de tarifa alcança os empréstimos da pequena empresa, qualquer que seja a taxa. Já o cálculo pela taxa do contrato foi escrito para operações prefixadas. Quando o juro acompanha um índice, como o CDI, o saldo do dia já está atualizado e a discussão muda de lugar: o que se confere é o índice aplicado, o percentual somado a ele e a data de corte. Peça a evolução da dívida desde a última parcela. Na dúvida, compare com a parcela seguinte já calculada pelo banco."),
  ("Posso antecipar só algumas parcelas?", "Pode, e a escolha das parcelas muda o desconto. A última do contrato carrega mais juros a retirar do que a próxima. No exemplo da gráfica, a parcela que vence em um mês cai de R$ 9.567,76 para R$ 9.370,97 se for paga hoje. A vigésima cai para R$ 6.313,86. Por isso, quem tem pouco dinheiro costuma ganhar mais ao antecipar de trás para a frente. Peça que o recibo identifique as parcelas quitadas pelo número. Sem isso, o banco pode registrar o valor como adiantamento das próximas."),
  ("Vale quitar primeiro a dívida maior ou a mais cara?", "A mais cara, medida pelo custo efetivo ao mês. Cada real usado em uma dívida de 5% ao mês economiza mais do que o mesmo real em uma de 2%, ainda que a segunda tenha saldo maior. Há exceções. Uma dívida com imóvel ou aval pessoal pode ter prioridade para liberar a garantia. Outra, perto do fim, já tem pouco juro a abater. Faça uma lista com saldo, taxa, parcelas restantes e garantia, e aplique o dinheiro na ordem do custo, com essas duas ressalvas."),
 ],
 fontes=[], leia=["tabela-price-sac-ou-parcela-unica-juros-total", "renegociar-divida-com-banco-como-ler-a-proposta", "tarifas-bancarias-da-empresa-o-que-pode-ser-cobrado"])
TEMA = "caixa-credito-e-dividas"
OUTROS_TEMAS = []
SUBTEMA = "banco-e-credito"
AREA = "reestruturacao-e-credito"
ANCORA = "Quitar o empréstimo antes: abatimento e tarifa"
CONVITE = ("O valor para quitar o empréstimo veio alto? Envie o contrato e o boleto, e refazemos o desconto.", None)
CAPA = ("credito", lambda c: f'{c._cal(190, 170, "faltam", "20")}{c.arrow(500, 330, 630, 330)}{c.doc(680, 140, 260, 360, 8)}{c._check(940, 450, 56)}')
