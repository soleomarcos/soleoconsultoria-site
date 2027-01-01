# -*- coding: utf-8 -*-
# contas: mapa_mil/B098/contas.py, A7. Nota de R$ 80 mil, lucro presumido: IRPJ 4,8%, CSLL 2,88%, ISS 5%, CBS 10,4%; sem adicional de IRPJ
ARTIGO = dict(slug="servico-cancelado-depois-da-nota-imposto-pago", data="2027-03-08", chip=("consult", "Nota fiscal"), crumb="Serviço cancelado",
 title="Serviço cancelado depois da nota: como reaver o imposto",
 h1="O cliente cancelou o serviço depois da nota: e o imposto já pago?",
 desc="Cancelar a nota não devolve o dinheiro sozinho. Veja o caminho de cada tributo, no regime de caixa e no de competência, em uma nota de R$ 80 mil.",
 alt="Nota de serviço cancelada com imposto voltando para a empresa",
 llms="Serviço desfeito depois da nota: cancelar a NFS-e no prazo do município (padrão do sistema nacional: 730 dias; se já houve recolhimento, pode exigir análise fiscal). IRPJ e CSLL: a venda cancelada sai da receita (DL 1.598, art. 12). ISS: restituição em até cinco anos, com prova de quem suportou o imposto (CTN, arts. 166 e 168). CBS: documento de cancelamento ou devolução e estorno do débito (Decreto 12.955/2026, art. 57). No regime de caixa, sem recebimento não há IRPJ e CSLL a recuperar.",
 curta="cancele a nota dentro do prazo do município e trate cada tributo em seu lugar. IRPJ e CSLL saem da receita do trimestre, a CBS é estornada na apuração e o ISS é pedido de volta à prefeitura. Quem está no regime de caixa e não recebeu não chegou a pagar IRPJ nem CSLL, mas pode ter pago ISS e CBS.",
 corpo="""
## Maio: o cliente desistiu do projeto de março
A nota foi emitida em 10 de março, no valor de R$ 80 mil, para um treinamento que começaria em maio. Em abril, a empresa recolheu ISS, CBS e o imposto do trimestre. Na primeira semana de maio, o cliente mandou um e-mail: reestruturação interna, projeto suspenso, favor cancelar a nota.

Como recuperar o imposto no caixa e na competência? A dúvida é de quem emite a nota antes de executar o serviço, costume comum em consultoria, tecnologia, treinamento e eventos.

## Três situações que parecem a mesma
Cancelamento, para a CBS, é o negócio desfeito antes de o serviço ser prestado. Devolução é o negócio desfeito depois (Brasil, 2026, art. 57, § 1º). Inadimplência é outra coisa: o serviço foi feito, o cliente aceitou e não pagou. Nesse último caso, a nota está correta, não deve ser cancelada, e o caminho está em [cliente não pagou e o imposto foi recolhido](/artigos/cliente-nao-pagou-imposto-da-venda-recuperar/).

Também importa o regime. Na competência, a receita conta na data do serviço ou da nota. No caixa, conta quando o dinheiro entra. A escolha existe no lucro presumido. No Simples, o regime de caixa acabou em janeiro de 2027. E ela só afeta IRPJ e CSLL: ISS e CBS têm regras próprias de data.

## Quanto imposto havia dentro da nota
Considere uma empresa do lucro presumido, com presunção de 32%, ISS de 5%, CBS de 10,4% e sem o adicional de 10% do imposto de renda.

GRAF|Gráfico 1 – Tributos pagos sobre a nota de R$ 80 mil, em R$|Lucro presumido, regime de competência; CBS de março de 2027|elaboração própria, com Brasil (1977; 1995; 2003; 2026).
: CBS = 8320 | 8.320 | *
: ISS = 4000 | 4.000
: IRPJ = 3840 | 3.840
: CSLL = 2304 | 2.304

Os valores do Gráfico 1 somam R$ 18.464. No regime de caixa, se o cliente não pagou nada, IRPJ e CSLL nem foram recolhidos: R$ 6.144 continuam na empresa. Restam ISS e CBS, R$ 12.320, que não esperam o recebimento.

Aqui está a parte que muda a decisão. Se o cliente pagou R$ 20 mil como multa pela desistência, ou por uma etapa já entregue, a nota inteira não pode desaparecer. A parcela do serviço feito continua tributada: R$ 4.616 permanecem devidos, e R$ 13.848 podem voltar. Multa por desistência pede análise separada, porque não remunera um serviço prestado, mas é receita para o IRPJ.

AD

## O caminho de volta, tributo por tributo
TAB|Como recuperar o imposto de um serviço desfeito|elaboração própria, com base em Brasil (1966, arts. 165 a 168; 1977, art. 12; 2026, art. 57) e CGNFS-e (2026, itens 9.2 e 9.4).
| Tributo | No regime de competência | No regime de caixa, sem recebimento | Documento que prova |
| IRPJ e CSLL | A venda cancelada sai da receita | Nada foi pago | Nota cancelada e distrato |
| CBS | Estorno do débito na apuração | Igual: não segue o caixa | Documento fiscal de cancelamento |
| ISS | Pedido à prefeitura ou abatimento, conforme a lei local | Igual: não segue o caixa | Guia paga, nota cancelada e distrato |
| PIS e Cofins de antes de março | Ajuste das declarações do mês | Nada foi pago | Declaração retificada |

A primeira linha da Tabela 1 é a mais simples. A lei do imposto de renda manda diminuir da receita as vendas canceladas (Brasil, 1977, art. 12, § 1º). Como o trimestre de março já fechou, a prática mais comum é deduzir no trimestre em que o negócio foi desfeito. Se não houver receita suficiente em maio e junho, ou se a nota nunca deveria ter sido emitida, avalia-se retificar o trimestre antigo.

Na CBS, o sistema cuida da conta, desde que receba o documento certo. O prestador emite o cancelamento, e o débito é estornado. Se o imposto foi separado no próprio pagamento, a devolução em dinheiro ocorre em até três dias úteis depois do registro ou do estorno do crédito do cliente (Brasil, 2026, art. 57, § 4º). Há uma trava: não se cancela a operação que o cliente já confirmou no sistema (§ 7º). Peça que ele não confirme, ou combine a devolução.

O ISS é o mais lento. O município pode exigir prova de que a empresa suportou o imposto, ou autorização do cliente, quando ele estava embutido no preço (Brasil, 1966, art. 166). O distrato resolve, se disser que o valor foi devolvido ou nunca foi pago.

## O botão de cancelar sumiu
No [sistema nacional da nota de serviço](/artigos/nota-fiscal-de-servico-nacional-o-que-muda/), o prazo para cancelar é o que o município definir. Se ele não definir, são 730 dias. Mas há um segundo filtro: a prefeitura pode bloquear o cancelamento de nota com imposto já pago. Aparece o erro E0827, e o pedido vai para análise fiscal (CGNFS-e, 2026, item 9.2). A nota continua valendo até a resposta.

Não use a substituição para trocar o cliente nem para zerar o valor. Ela serve para corrigir dados, e o sistema recusa a mudança de quem contratou. E não emita nota nova “negativa”: isso não existe na nota de serviço.

Peça a análise no dia em que o cliente desistir. Anexe o e-mail, o distrato assinado, o contrato e a prova de que o serviço não começou. Se a empresa esperar o fim do ano, a prefeitura perguntará por que um serviço não prestado ficou meses com nota válida.

## O que pode dar errado
O cliente pode ter usado o crédito da CBS. Nesse caso, ele tem de estornar, e, se já gastou o crédito, passa a dever o mesmo valor. Até ele pagar, parte do seu dinheiro espera (Brasil, 2026, art. 57, § 2º). Por isso o distrato deve obrigar cada parte a fazer o ajuste no mês da assinatura.

Outro risco é cancelar para esconder inadimplência. Se o serviço foi executado, existem e-mails, acessos e relatórios que mostram isso. A nota cancelada vira omissão de receita. E há uma zona de dúvida: serviços com etapas, em que parte foi entregue sem aceite formal. Nossa leitura é manter tributada a parte que o cliente usou.

## Honduras mostra que nem todo imposto parado muda o negócio
Em 2017, Honduras reduziu de 50% para 10% a retenção feita por meios de pagamento digitais, o que diminuiu os créditos acumulados por empresas mais expostas. O estudo não encontrou efeito perceptível sobre investimento, salários ou crescimento (Pineda Pinto; Bermúdez; Scot, 2023). Lemos a versão de 2023, em discussão. É um contraponto útil: recuperar R$ 18 mil melhora o mês, mas o que evita a repetição é mudar o momento da nota.

## Emita depois, ou por etapa
Para o caso de maio, a decisão é pedir o cancelamento já, com distrato, e fazer os ajustes no mesmo mês. Se houve etapa entregue, cancela-se e emite-se a nota do valor certo.

Para os próximos contratos, emita a nota por etapa concluída ou no vencimento de cada parcela. Inclua no [contrato](/artigos/contrato-de-prestacao-de-servicos-modelo-e-clausulas/) o que acontece com o imposto se o cliente desistir, e um prazo de aviso que termine antes do fechamento do mês. Guarde nota, guia, distrato e protocolo juntos: o direito de pedir a devolução acaba em cinco anos do pagamento.
""",
 graficos=[], refs=["BRASIL. **Lei nº 5.172, de 25 de outubro de 1966**. Código Tributário Nacional. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l5172compilado.htm>. Acesso em: 1º jan. 2027.", "BRASIL. **Decreto-Lei nº 1.598, de 26 de dezembro de 1977**. Altera a legislação do imposto sobre a renda. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/decreto-lei/del1598.htm>. Acesso em: 1º jan. 2027.", "BRASIL. **Lei nº 9.249, de 26 de dezembro de 1995**. Altera a legislação do imposto de renda das pessoas jurídicas. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l9249.htm>. Acesso em: 1º jan. 2027.", "BRASIL. **Lei Complementar nº 116, de 31 de julho de 2003**. Dispõe sobre o imposto sobre serviços de qualquer natureza. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp116.htm>. Acesso em: 1º jan. 2027.", "BRASIL. **Decreto nº 12.955, de 2026**. Regulamento da CBS. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/d12955.htm>. Acesso em: 1º jan. 2027.", "CGNFS-E. Comitê Gestor da Nota Fiscal de Serviço Eletrônica. **Perguntas frequentes**. Brasília, DF, 2026. Disponível em: <https://www.gov.br/nfse/pt-br/perguntas-frequentes>. Acesso em: 1º jan. 2027.", "PINEDA PINTO, D.; BERMÚDEZ, J. C.; SCOT, T. **VAT refunds and firms' performance**: evidence from a withholding reform in Honduras. Cambridge, MA: National Bureau of Economic Research, 2023. Texto para discussão. Disponível em: <https://conference.nber.org/conf_papers/f191655/f191655.pdf>. Acesso em: 1º jan. 2027."], pitch="", msg="", chamada="",
 faq=[("Posso cancelar a nota sem o acordo do cliente?", "Tecnicamente, em muitos municípios o sistema permite. Na prática, é arriscado. O cliente pode ter registrado a despesa, usado crédito e feito retenções. Quando a nota desaparece, os dados dele deixam de bater com os seus, e os dois recebem perguntas. Se ele já confirmou a operação no sistema da CBS, o cancelamento é proibido. Peça ao menos um e-mail em que ele reconheça a desistência e informe se usou o crédito. Se ele se recusa a responder, guarde as tentativas de contato e leve o pedido à análise fiscal com as provas de que o serviço não foi feito."),
      ("O cliente reteve imposto da nota cancelada. E agora?", "Primeiro, verifique se ele já recolheu. Se não recolheu, basta que cancele o lançamento e devolva o valor ao preço. Se recolheu, a correção depende do tributo. No IR e na CSLL, ele retifica a declaração e o crédito é acertado entre vocês ou com a Receita. No INSS, a retenção sem serviço também é indevida. No ISS, quem recolheu pede a devolução, ou autoriza você a pedir. Combine no distrato quem fará cada pedido. Sem isso, um espera pelo outro, e o prazo de cinco anos corre para os dois."),
      ("Empresa do Simples recupera do mesmo jeito?", "A lógica é parecida, e o caminho é outro. A empresa retira a receita cancelada do PGDAS-D. Se o cancelamento ocorreu no mesmo mês da nota, nada é pago. Se foi depois, a venda desfeita é deduzida da receita, e o que tiver sido recolhido a mais no DAS é compensado ou devolvido pelo Portal do Simples Nacional. Lembre que a receita cancelada também sai da soma de doze meses, que define a faixa. Uma nota grande cancelada pode reduzir o percentual dos meses seguintes. Corrija o mês de origem antes de recalcular os outros."),
      ("Emiti a nota com valor errado, mas o serviço foi feito. Cancelo?", "Não necessariamente. Quando o serviço existiu e só o valor está errado, a correção pode ser feita por substituição, desde que o sistema aceite a mudança para o seu regime. Para empresas do Simples, a nota substituta não pode alterar o valor do serviço, e o caminho passa a ser cancelar e emitir outra. Para as demais, confira a regra do município. Na CBS, há um ajuste próprio para erro que reduz o imposto destacado. Escolha um único caminho: cancelar e, ao mesmo tempo, emitir documento de redução corrige o mesmo erro duas vezes."),
      ("Quanto tempo a prefeitura leva para devolver o ISS?", "Não há um prazo nacional. Cada município tem o seu processo, e alguns permitem abater o valor nas guias seguintes, o que costuma ser mais rápido do que esperar o dinheiro. Pergunte por essa opção antes de protocolar a restituição. Se o pedido for negado, existe um prazo de dois anos para discutir a negativa em juízo, previsto no Código Tributário. Anote a data do protocolo e cobre andamento. A correção do valor deve seguir o mesmo índice que a prefeitura usa para cobrar os atrasados, conforme a mudança feita no Código em 2026.")],
 fontes=[], leia=["cliente-nao-pagou-imposto-da-venda-recuperar", "contrato-de-prestacao-de-servicos-modelo-e-clausulas", "cbs-e-ibs-na-nota-fiscal-campos-cst"],
 casos=[("O cliente desistiu neste mês", "Preparamos o distrato, o pedido de cancelamento à prefeitura e os ajustes de cada tributo antes do próximo vencimento do mês.", "Olá! Li o artigo sobre serviço cancelado depois da nota. O cliente desistiu agora."),
  ("A nota é antiga e o imposto foi pago", "Conferimos prazo e provas, calculamos quanto ainda pode voltar e fazemos o pedido à prefeitura e também à Receita Federal.", "Olá! Li o artigo sobre serviço cancelado depois da nota. A nota já é antiga."),
  ("Parte do serviço foi entregue", "Separamos o que continua tributado do que foi desfeito e ajustamos nota, contrato e declarações pelo valor correto de cada etapa.", "Olá! Li o artigo sobre serviço cancelado depois da nota. Parte do serviço foi entregue.")],
 venda=dict(h="Uma nota de R$ 80 mil desfeita guarda R$ 18.464 de tributos", abre="No exemplo, são quatro tributos, dois governos e prazos diferentes. Cancelar a nota resolve o documento, e o dinheiro só volta com o pedido certo em cada lugar. Nós cuidamos da sequência para que nada fique esquecido:",
  faz=["redigimos o distrato com a regra do imposto e das retenções;", "pedimos o cancelamento e a devolução à prefeitura;", "ajustamos IRPJ, CSLL e CBS e revemos o momento de emitir as próximas notas."],
  manda="Conte a data e o valor da nota, o regime da empresa, se houve recebimento e se alguma parte do serviço foi feita.", prazo=None,
  msg="Olá! Li o artigo sobre serviço cancelado depois da nota. A nota é de "))
TEMA = "credito-e-nota-fiscal"
OUTROS_TEMAS = ["prestadores-de-servicos"]
SUBTEMA = "nota-fiscal"
AREA = "consultoria-tributaria"
ANCORA = "serviço cancelado depois da nota"
CONVITE = ("Um cliente desistiu depois da nota? Diga a data, o valor e o regime da empresa.", None)
CAPA = ("consult", lambda c: f'{c.doc(230, 130, 260, 360, 7)}{c.coin(470, 430, 60, "x", fs=50)}{c.arrow(860, 310, 590, 310)}{c.coin(970, 310, 90, "R$")}')
