# -*- coding: utf-8 -*-
# contas: /mnt/project-files/mapa_mil/B011/contas.py
ARTIGO = dict(slug="acordo-parcelado-nao-pago-divida-volta-inteira", data="2027-01-05", chip=("credito", "Dívidas"), crumb="Acordo que não foi pago",
 title="Acordo parcelado não foi pago: a dívida inteira volta?",
 h1="O acordo parcelado quebrou no meio: quanto se pode cobrar e o que cada cláusula muda",
 desc="Dívida de R$ 80 mil, acordo de R$ 56 mil, cinco parcelas pagas. O saldo pode ser R$ 7 mil ou R$ 54 mil, conforme a cláusula. Veja o que a lei e o STJ limitam.",
 alt="Contrato de acordo com oito parcelas, cinco marcadas como pagas e três em aberto",
 llms="efeito do descumprimento de acordo parcelado: arts. 361, 408, 411 a 413 e 844 do Código Civil, arts. 523 e 922 do CPC, conta de uma dívida de R$ 80 mil renegociada por R$ 56 mil, REsp 1.898.738 (redução da pena), REsp 1.968.015 (multa de 10% e honorários de 10% em acordo homologado), modelo de cláusulas e estudo de Burlando e outros sobre planos de pagamento.",
 curta="só volta se o acordo disser isso. Sem cláusula, o credor cobra a parcela atrasada e espera o vencimento das outras. Com vencimento antecipado, cobra todo o saldo do acordo. Com a cláusula de retorno, pode exigir a dívida original menos o que recebeu. Nesse caso, o juiz pode reduzir a diferença quando boa parte já foi paga.",
 corpo="""
## Cinco parcelas pagas, três em aberto
Uma transportadora devia R$ 80 mil a uma oficina de caminhões. As duas fecharam em R$ 56 mil, em oito vezes de R$ 7 mil. A devedora pagou cinco, R$ 35 mil no total, e parou.

O dono da oficina quer a dívida antiga de volta, porque o desconto era para quem cumprisse. A transportadora responde que deve só a parcela do mês. Os dois podem ter razão. A resposta está em uma frase que talvez exista no papel que assinaram, em um caso que criamos para mostrar as contas.

## A mesma quebra, quatro valores
Faltam três parcelas, ou R$ 21 mil. Esse é o ponto de partida, e o texto do acordo faz o número subir ou descer.

TAB|Quanto a oficina pode cobrar no dia seguinte à falta da sexta parcela|elaboração própria; juros, correção e honorários não incluídos.
| O que o acordo diz | Conta | Valor |
| Nada sobre atraso | Só a parcela vencida | R$ 7.000 |
| O atraso faz vencer todas as parcelas, com multa de 10% | 21.000 + 10% | R$ 23.100 |
| A dívida original volta, com multa de 20%, e o juiz reduz a pena às parcelas em atraso | 21.000 + 20% | R$ 25.200 |
| A dívida original volta, com multa de 20%, aplicada ao pé da letra | (80.000 − 35.000) + 20% | R$ 54.000 |

GRAF|Gráfico 1 – Uma frase do acordo separa R$ 7 mil de R$ 54 mil|Valor cobrável após a falta da sexta parcela, em milhares de R$|elaboração própria, com os dados do exemplo e o critério do Superior Tribunal de Justiça (2021) na terceira barra
: Sem cláusula = 7 | R$ 7 mil
: Vencimento antecipado e 10% = 23.1 | R$ 23,1 mil
: Retorno reduzido pelo juiz = 25.2 | R$ 25,2 mil
: Retorno e 20%, sem redução = 54 | R$ 54 mil | *

O Gráfico 1 mostra dois erros opostos. O credor que não escreve nada recebe um direito de R$ 7 mil por mês. O credor que escreve a pena mais dura talvez não leve os R$ 54 mil, porque a última palavra é do juiz.

## Por que o juiz pode cortar a pena
O Código Civil trata o retorno da dívida como uma penalidade. Ela pode ser cobrada junto com a prestação (Brasil, 2002, art. 411), não pode superar o valor da obrigação principal (art. 412) e deve ser reduzida quando parte foi cumprida ou quando o montante for excessivo (art. 413). A lei diz "deve", e o acordo não pode afastar essa redução.

O Superior Tribunal de Justiça (2021) julgou um caso muito parecido. Uma dívida de cerca de R$ 50 mil foi renegociada por R$ 32 mil. O atraso faria voltar o valor antigo, com mais 20%. O devedor pagou tudo, mas as duas últimas parcelas saíram pouco mais de dois meses depois. O tribunal paulista manteve a pena inteira. A Terceira Turma a reduziu para 20% das parcelas atrasadas.

A decisão não criou uma tabela. Pesaram o tempo de atraso, a parte já paga, o comportamento do devedor e o equilíbrio entre as empresas. Quem paga cinco de oito e desaparece está em posição pior do que quem quitou com atraso. Por isso a terceira linha da tabela é uma possibilidade.

AD

## Quatro frases que decidem o acordo
Os textos abaixo são modelos nossos. Adapte valores e datas antes de usar.

**Vencimento antecipado.** "O atraso superior a 10 dias em qualquer parcela torna exigível todo o saldo, com multa de 10%." Sem ela, você cobra mês a mês. A tolerância de dez dias evita quebrar um acordo por erro de banco.

**Retorno do desconto.** "O desconto de R$ 24 mil depende do pagamento pontual e será perdido na proporção das parcelas não pagas." A proporção é a diferença em relação aos modelos comuns. Com três de oito parcelas em aberto, voltariam R$ 9 mil, e o saldo iria a R$ 30 mil. Uma perda calculada desse modo tem mais chance de ser mantida, porque já faz a conta que o juiz faria.

**Manutenção da dívida.** "Este acordo não substitui a obrigação original, que apenas confirma." A troca de uma dívida por outra apaga garantias antigas, e só acontece se houver intenção clara (Brasil, 2002, art. 361). A frase fecha a discussão.

**Assinatura do fiador.** O acordo entre credor e devedor libera o fiador que não participou (art. 844, § 1º). Se havia fiança, ele precisa assinar de novo.

## Acordo homologado cobra mais 10% e mais 10%
Se o acordo foi homologado por um juiz, o atraso abre o cumprimento de sentença. O devedor é intimado, tem 15 dias úteis e, se não pagar, deve multa de 10% e honorários de 10% (Brasil, 2015, art. 523, § 1º). Os R$ 23.100 da segunda linha chegariam a R$ 27.720.

A regra vale também para o acordo feito dentro de uma execução. Foi o que decidiu a Terceira Turma em um débito de R$ 21 mil, dividido em oito vezes, do qual só a primeira foi paga (Conjur, 2023). O devedor quis quitar o resto dois anos depois, sem acréscimo, e perdeu.

Se a execução já existia, há outra saída: pedir que o juiz a suspenda durante o parcelamento (art. 922). Quebrado o acordo, ela volta de onde parou, com as penhoras feitas.

## Quebrou: cobrar tudo ou refazer?
A cláusula dura permite cobrar mais, o que não significa receber mais. Antes de exigir o saldo inteiro, a oficina deve olhar para o motivo da falha. Se a transportadora perdeu um cliente e continua rodando, um aditivo com parcelas de R$ 3.500 em seis meses devolve os mesmos R$ 21 mil. Em troca, a oficina pede uma garantia que não tinha, como um caminhão ou o aval de um sócio.

Se o devedor parou de responder ou está vendendo a frota, cada semana de conversa piora a posição do credor. Aí a cobrança do saldo, com a multa que o texto permite, deve sair logo.

## Parcelar ajuda a receber, com limites
Burlando e outros (2025) testaram o parcelamento com quase quatro mil clientes atrasados de um credor digital na África Subsaariana. Metade dos grupos recebeu lembretes; outra parte recebeu a proposta de dividir a dívida em quatro parcelas semanais. A oferta aumentou em 57% a proporção de pessoas que pagaram alguma coisa. A quitação em 60 dias também subiu, mas continuou sendo exceção.

São empréstimos pequenos, de pessoas físicas, em outra economia. O ponto que interessa a uma empresa é a diferença entre começar a pagar e terminar. Quem recebe a primeira parcela comemora cedo. O acordo precisa ser escrito para a sexta.

## O que conferir hoje
Se você é credor, leia o acordo e procure as quatro frases. Se faltar a do vencimento antecipado, proponha um aditivo na primeira conversa sobre atraso, em troca de prazo. Se você é devedor, avise antes de falhar: um atraso explicado, com pagamento parcial, pesa a favor na redução da pena.

A cobrança que já virou sentença segue as etapas do [cumprimento de sentença](/artigos/cumprimento-de-sentenca-como-receber-o-valor-ganho/). Se ainda não há acordo, a [conciliação no Cejusc](/artigos/cejusc-conciliacao-pre-processual-para-empresa/) permite homologar o termo sem abrir processo. E, quando há mais de um garantidor, veja o efeito do [acordo com um só avalista](/artigos/renegociacao-com-um-dos-avalistas-os-outros-continuam/).
""",
 graficos=[],
 refs=["BRASIL. **Lei nº 10.406, de 10 de janeiro de 2002**. Institui o Código Civil. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm>. Acesso em: 31 dez. 2026.",
  "BRASIL. **Lei nº 13.105, de 16 de março de 2015**. Código de Processo Civil. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13105.htm>. Acesso em: 31 dez. 2026.",
  "BURLANDO, A.; KUHN, M. A.; PRINA, S.; WILSON, B. M. **Rehabilitating delinquent digital borrowers**. Documento de trabalho, 24 maio 2025. Disponível em: <https://www.povertyactionlab.org/sites/default/files/research-paper/Working%20Paper_Rehabilitating%20Delinquent%20Digital%20Borrowers.pdf>. Acesso em: 31 dez. 2026.",
  "CONJUR. **Descumprir acordo em execução de título extrajudicial gera multa**. REsp 1.968.015. Consultor Jurídico, 21 set. 2023. Disponível em: <https://www.conjur.com.br/2023-set-21/descumprir-acordo-execucao-titulo-extrajudicial-gera-multa/>. Acesso em: 31 dez. 2026.",
  "SUPERIOR TRIBUNAL DE JUSTIÇA. **Redução da cláusula penal por pagamento tardio deve ser proporcional e equitativa**. REsp 1.898.738. Brasília, 24 maio 2021. Disponível em: <https://www.stj.jus.br/sites/portalp/Paginas/Comunicacao/Noticias/24052021-Reducao-da-clausula-penal-por-pagamento-tardio-deve-ser-proporcional-e-equitativa-.aspx>. Acesso em: 31 dez. 2026."],
 pitch="", msg="", chamada="",
 faq=[("Posso protestar a parcela atrasada?", "Pode, se o acordo estiver em documento com valor, vencimento e assinatura do devedor. O protesto torna o atraso público, dificulta crédito e costuma provocar resposta rápida. Proteste o valor que o texto permite cobrar: só a parcela, quando não há vencimento antecipado, ou o saldo, quando há. Protestar a mais expõe a empresa a pedido de indenização. Antes, envie um aviso curto com a parcela, a data e a conta para pagamento, porque parte das falhas é de organização. Pago o débito, entregue a carta de anuência ao devedor, para que ele cancele o registro no cartório."),
      ("O devedor quer retomar os pagamentos. Devo aceitar?", "Aceitar o dinheiro é quase sempre bom; o cuidado está no que se escreve. Receber uma parcela atrasada em silêncio, várias vezes, permite ao devedor dizer que você tolerava o atraso e que não pode cobrar a pena de surpresa. Dê recibo com a frase \"recebido por conta do saldo, sem renúncia à multa e ao vencimento antecipado\". Se quiser dar nova chance, assine um aditivo com data, valor e o efeito da próxima falha. Aproveite para pedir uma garantia que não existia, como um avalista ou a cessão de um recebível. O segundo acordo vale a pena quando traz algo além de novas datas."),
      ("A prescrição recomeça com o acordo?", "O reconhecimento da dívida pelo devedor interrompe a prescrição e faz a contagem começar outra vez, o que só pode acontecer uma vez (Brasil, 2002, art. 202, VI). Depois da quebra, conte o prazo da data em que cada valor se tornou exigível e do tipo de documento: cinco anos, em regra, para a dívida líquida em contrato assinado. Se o acordo previa vencimento antecipado, há discussão sobre o ponto de partida, a última parcela ou a data da falha. Na dúvida, adote a data mais antiga. Se já existia uma interrupção anterior, como um protesto, o novo acordo pode não dar um prazo inteiro."),
      ("Quem pagou parte pode pedir a redução da multa?", "Pode, e o juiz deve reduzi-la quando a obrigação foi cumprida em parte ou quando a pena é excessiva (Brasil, 2002, art. 413). O pedido fica mais forte com números: quantas parcelas foram pagas, quantos dias durou o atraso, por que ele ocorreu e quando a empresa avisou o credor. A redução não apaga o principal nem os juros. Também não é automática na proporção exata do que foi pago. No caso julgado em 2021, a pena caiu para 20% das parcelas em atraso porque a dívida havia sido quitada por inteiro, com demora de pouco mais de dois meses."),
      ("O acordo verbal ou por mensagem tem o mesmo efeito?", "Ele existe e pode ser provado, mas vale menos na cobrança. Uma conversa mostra que o devedor reconheceu a dívida e aceitou parcelar. Raramente mostra o que acontece se uma parcela falhar, e aí o credor fica na primeira linha da tabela: cobra o que venceu. Para chegar às outras linhas, passe o combinado para um termo com as cláusulas de atraso, assinado pelas duas empresas e por duas testemunhas ou pelos advogados. Esse papel permite execução direta (Brasil, 2015, art. 784, III e IV). A homologação judicial é o passo seguinte, útil quando o valor é alto.")],
 fontes=[], leia=["renegociacao-com-um-dos-avalistas-os-outros-continuam", "divida-com-fornecedor-como-negociar-sem-perder-abastecimento", "multa-contratual-quanto-pode-cobrar"],
 casos=[("Fiz acordo e o cliente parou de pagar", "O valor cobrável depende da cláusula. Lemos o termo, calculamos o saldo de cada leitura e indicamos a que resiste ao pedido de redução do devedor.", "Olá! Fiz acordo parcelado com um cliente, ele parou de pagar e quero saber quanto posso cobrar."),
        ("Atrasei e o credor cobra a dívida antiga", "O que você pagou precisa ser descontado, e a pena pode ser reduzida. Conferimos a conta e negociamos o retorno antes da ação.", "Olá! Atrasei parcelas de um acordo e o credor quer a dívida original inteira. Quero conferir o valor."),
        ("Vou assinar um acordo agora", "É a hora de acertar vencimento antecipado, perda proporcional do desconto e garantias. Redigimos o termo e dizemos se compensa homologar.", "Olá! Vou fechar um acordo parcelado e quero as cláusulas certas para o caso de atraso.")],
 venda=dict(h="R$ 7 mil ou R$ 54 mil: qual desses valores está no seu acordo?",
  abre="Os dois extremos saem da mesma dívida e das mesmas cinco parcelas pagas. O credor sem cláusula recebe a prazo o que já estava vencido, e o que exagera na pena discute a redução por anos. Um termo de uma página resolve o ponto, e o melhor momento para escrevê-lo é antes da primeira falha:",
  faz=["calculamos o saldo nas quatro leituras da tabela, com o que já foi pago e a data de cada parcela;", "redigimos o termo ou o aditivo com vencimento antecipado, perda proporcional do desconto e assinatura do fiador ou avalista;", "definimos o caminho da cobrança: protesto, execução do termo ou cumprimento do acordo homologado."],
  manda="Envie primeiro o acordo e os comprovantes das parcelas pagas. Se a combinação foi por mensagem, mande a conversa. Respondemos com o saldo que o texto permite cobrar e com a cláusula que falta.",
  prazo=None,
  msg="Olá! Tenho um acordo parcelado com parcelas em atraso e quero saber o saldo que pode ser cobrado."))
TEMA = "caixa-credito-e-dividas"
AREA = "reestruturacao-e-credito"
ANCORA = "Acordo parcelado que quebrou: a tabela que vai de R$ 7 mil a R$ 54 mil"
CONVITE = ("Um acordo da sua empresa parou no meio? Calculamos o saldo que o texto assinado permite cobrar.", None)
CAPA = ("credito", lambda c: f'{c.doc(180,140,290,380,8)}{c._barras(530,500,[190]*8,(0,1,2,3,4),38,12)}{c.coin(1040,300,86,"5/8",fs=60)}')
