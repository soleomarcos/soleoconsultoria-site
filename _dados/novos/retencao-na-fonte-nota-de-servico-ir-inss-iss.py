# -*- coding: utf-8 -*-
# contas: mapa_mil/B098/contas.py, A3. Nota de R$ 10 mil; ISS de 5% (3% no Simples); contribuição da folha de 22%
ARTIGO = dict(slug="retencao-na-fonte-nota-de-servico-ir-inss-iss", data="2027-03-08", chip=("consult", "Nota fiscal"), crumb="Retenção na nota",
 title="Retenção na fonte em nota de serviço: IR, INSS e ISS",
 h1="Quem retém IR, INSS e ISS na nota de serviço, e como recuperar?",
 desc="Uma nota de R$ 10 mil pode render R$ 8.200 ou o valor cheio. Veja quem desconta cada tributo, quanto, e onde o prestador usa o que ficou retido.",
 alt="Nota de serviço com partes do valor separadas para tributos",
 llms="Nota de serviço entre empresas em 2027: IR de 1,5% (serviços profissionais) ou 1% (limpeza, segurança, mão de obra); CSLL de 1%; INSS de 11% na cessão de mão de obra; ISS conforme lei municipal e LC 116, art. 6º. Prestador do Simples não sofre IR nem CSLL; no Anexo IV pode sofrer 11% de INSS. PIS/Cofins saem da retenção com a LC 214. Recuperação: abatimento no trimestre, na folha do mês ou na guia do ISS.",
 curta="quem paga a nota desconta e recolhe em nome do prestador. Entre empresas, o IR é de 1,5% ou 1%, a CSLL é de 1%, o INSS é de 11% quando há cessão de mão de obra, e o ISS depende da lei do município. O prestador abate cada valor do tributo correspondente. Quem está no Simples não sofre IR nem CSLL.",
 corpo="""
## Emitiu R$ 10 mil e caíram R$ 8.200
O extrato não bate com a nota. Uma empresa de limpeza faturou R$ 10 mil para um cliente e recebeu R$ 8.200. Na mesma semana, uma consultoria emitiu nota do mesmo valor e recebeu R$ 9.750. Nenhum dos dois clientes pagou a menos.

Quem retém o quê, e como o prestador recupera? A questão aparece para quem vende serviço a outra empresa e também para quem contrata, porque o cliente que deixa de reter responde pelo valor.

## Reter é antecipar o imposto do outro
Retenção na fonte é a parte do preço que o cliente não entrega ao prestador, e sim ao governo, em nome dele. Prestador é quem executa o serviço. Tomador é quem contrata e paga. O imposto continua sendo do prestador, e por isso ele abate depois o que já foi recolhido.

O governo faz assim porque é mais fácil conferir um pagador do que vários recebedores. A consequência para o caixa é dupla: o dinheiro entra menor, e a recuperação depende de o prestador anotar. O que não é anotado é pago duas vezes.

## Quatro descontos, quatro regras
TAB|Retenções na nota de serviço entre empresas, a partir de março de 2027|elaboração própria, com base em Brasil (1991, art. 31; 2003a, art. 6º; 2003b, arts. 30 a 36; 2018, arts. 714 a 718) e Fiscoplan (2026).
| Tributo | Percentual | Quando o cliente desconta | Onde o prestador usa |
| IR | 1,5% | Serviços profissionais, comissões e propaganda | IRPJ do trimestre |
| IR | 1% | Limpeza, conservação, segurança e locação de mão de obra | IRPJ do trimestre |
| CSLL | 1% | Quase os mesmos serviços, exceto comissões e propaganda | CSLL do trimestre |
| INSS | 11% | Cessão de mão de obra | Contribuições sobre a folha |
| ISS | 2% a 5% | Quando a lei do município manda | Guia do ISS, que deixa de ser paga |

A Tabela 1 tem uma ausência importante. Até o ano passado, o desconto de CSLL vinha junto com PIS e Cofins, em 4,65%. Com a CBS, a lei passou a mandar reter só a CSLL, de 1% (Brasil, 2025, art. 509). A Receita adaptou as regras para 2027, mas não explicou o que fazer com a parte de PIS e Cofins em janeiro e fevereiro, meses em que essas contribuições ainda existiam (Barbieri Advogados, 2026). Se um cliente descontou 4,65% naquele bimestre, guarde o comprovante: o valor é seu e serve para abater os mesmos tributos.

Valores de até R$ 10 não são retidos. Nas duas primeiras linhas, a lista de serviços profissionais é fechada e traz 40 atividades, como advocacia, engenharia, contabilidade e consultoria. Serviço fora da lista não sofre o desconto.

O INSS é o maior e o mais discutido. Só cabe quando o prestador coloca pessoas à disposição do cliente, de forma contínua, no endereço que ele indicar (Brasil, 1991, art. 31, § 3º). Um conserto pontual, feito pela própria oficina, não é cessão de mão de obra.

No ISS, cada município escolhe quem retém, dentro da lei nacional. Há um teste rápido: o cliente só pode reter se o imposto for da cidade dele. No emissor nacional, o sistema impede marcar a retenção quando o ISS é do município do prestador (CGNFS-e, 2026, item 7.9). Para saber de quem é o imposto, veja [em qual município o ISS é devido](/artigos/iss-qual-municipio-prestador-ou-cliente/).

AD

## O valor que chega à conta, caso a caso
Considere notas de R$ 10 mil, ISS de 5% retido na limpeza e de 3% quando o prestador está no Simples.

GRAF|Gráfico 1 – Valor recebido de uma nota de R$ 10 mil, em R$|ISS retido só nos serviços de limpeza; 5% no regime geral e 3% no Simples|elaboração própria, com base na Tabela 1.
: Limpeza, regime geral = 8200 | 8.200 | *
: Limpeza, no Simples = 8600 | 8.600
: Consultoria, geral = 9750 | 9.750
: Consultoria, no Simples = 10000 | 10.000

O Gráfico 1 mostra que a retenção pesa por tipo de serviço, mais do que por porte. Na limpeza, saem R$ 100 de IR, R$ 100 de CSLL, R$ 1.100 de INSS e R$ 500 de ISS. Na consultoria, apenas R$ 150 e R$ 100.

O prestador do Simples não sofre IR nem CSLL (Brasil, 2003b, art. 32). Nas atividades do Anexo IV, que pagam a contribuição da folha por fora do DAS, o desconto de 11% continua. E o ISS é retido pelo percentual efetivo que a própria empresa informa na nota. Se não informar, o cliente aplica 5% (Brasil, 2006, art. 21, § 4º). Um campo vazio custa, no exemplo, R$ 200.

## Quando a retenção vira dinheiro parado
Uma empresa de limpeza fatura R$ 100 mil por mês e tem R$ 11.000 de INSS retidos. Sua folha é de R$ 40 mil, e a contribuição sobre ela, de 22%, é de R$ 8.800. Sobram R$ 2.200 por mês, ou R$ 26.400 em um ano, que não têm onde ser usados.

O ponto de equilíbrio é uma folha de R$ 50 mil: metade do faturamento. Acima disso, a retenção é toda consumida no mês. Abaixo, forma-se um saldo que precisa ser pedido de volta, porque a lei permite a restituição do que não couber na compensação (Brasil, 1991, art. 31, § 2º). Nessa conta, não incluímos o desconto dos empregados, que também pode ser pago com a retenção e reduz a sobra.

Material e equipamento previstos em contrato podem reduzir a base dos 11%, desde que apareçam separados na nota. É uma cláusula simples que muda o caixa todo mês. Vale escrevê-la já no [contrato de prestação de serviços](/artigos/contrato-de-prestacao-de-servicos-modelo-e-clausulas/).

## O que a Costa Rica descobriu sobre quem não recupera
Um estudo com cerca de 400 mil empresas da Costa Rica mediu o efeito da retenção. Dobrar o percentual aumentou em 33% o pagamento do imposto sobre vendas das empresas atingidas. Parte do aumento veio de menos omissão. Outra parte veio de empresas que não abateram tudo o que tinha sido retido (Brockmeyer; Hernandez, 2016). Lemos o resumo. O segundo motivo é o que interessa aqui: muita gente perde o crédito por falta de controle.

## Rotina para não pagar duas vezes
Crie uma planilha com número da nota, valor bruto, cada retenção e valor recebido. Uma vez por mês, confira se a soma dos recebimentos bate com o líquido das notas. Uma vez por trimestre, leve IR e CSLL para a apuração. Todo mês, leve o INSS para a DCTFWeb e o ISS para a guia municipal.

Peça ao cliente o informe anual de retenções e compare com a planilha. Se houver saldo de INSS por três meses seguidos, prepare o pedido de restituição. Se o cliente descontou o que não devia, a correção começa por ele, com a nota em mãos. E se as notas antigas nunca foram conferidas, os últimos cinco anos ainda podem ter [crédito a recuperar](/artigos/recuperacao-de-creditos-tributarios-empresas/).
""",
 graficos=[], refs=["BARBIERI ADVOGADOS. **Retenção de PIS e Cofins em janeiro e fevereiro de 2027**. 2026. Disponível em: <https://www.barbieriadvogados.com/retencao-pis-cofins-janeiro-fevereiro-2027/>. Acesso em: 1º jan. 2027.", "BRASIL. **Lei nº 8.212, de 24 de julho de 1991**. Dispõe sobre a organização da seguridade social e institui plano de custeio. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l8212cons.htm>. Acesso em: 1º jan. 2027.", "BRASIL. **Lei Complementar nº 116, de 31 de julho de 2003**. Dispõe sobre o imposto sobre serviços de qualquer natureza. Texto atualizado. Brasília, DF: Presidência da República, 2003a. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp116.htm>. Acesso em: 1º jan. 2027.", "BRASIL. **Lei nº 10.833, de 29 de dezembro de 2003**. Altera a legislação tributária federal. Texto atualizado. Brasília, DF: Presidência da República, 2003b. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/2003/l10.833.htm>. Acesso em: 1º jan. 2027.", "BRASIL. **Lei Complementar nº 123, de 14 de dezembro de 2006**. Estatuto Nacional da Microempresa e da Empresa de Pequeno Porte. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm>. Acesso em: 1º jan. 2027.", "BRASIL. **Decreto nº 9.580, de 22 de novembro de 2018**. Regulamento do imposto sobre a renda. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/decreto/d9580.htm>. Acesso em: 1º jan. 2027.", "BRASIL. **Lei Complementar nº 214, de 16 de janeiro de 2025**. Institui o IBS, a CBS e o Imposto Seletivo. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm>. Acesso em: 1º jan. 2027.", "BROCKMEYER, A.; HERNANDEZ, M. **Taxation, information, and withholding**: evidence from Costa Rica. Washington, DC: World Bank, 2016. (Policy Research Working Paper, 7600). Resumo disponível em: <https://econpapers.repec.org/RePEc:wbk:wbrwps:7600>. Acesso em: 1º jan. 2027.", "CGNFS-E. Comitê Gestor da Nota Fiscal de Serviço Eletrônica. **Perguntas frequentes**. Brasília, DF, 2026. Disponível em: <https://www.gov.br/nfse/pt-br/perguntas-frequentes>. Acesso em: 1º jan. 2027.", "FISCOPLAN. **IN RFB 2.356**: retenção de IR e CSLL em 2027. 18 dez. 2026. Disponível em: <https://www.grupofiscoplan.com.br/in-rfb-2356-retencao-ir-csll-2027/>. Acesso em: 1º jan. 2027."], pitch="", msg="", chamada="",
 faq=[("O cliente reteve e não recolheu. Perco o valor?", "Em regra, o prestador não pode ser cobrado de novo pelo que comprovadamente foi descontado dele. A responsabilidade pelo recolhimento é de quem reteve. O problema é de prova. Guarde a nota com a retenção destacada, o comprovante bancário do valor líquido e o contrato. Peça o informe de rendimentos todo começo de ano. Se o cliente se recusar a entregar, registre o pedido por escrito. Quando a Receita não encontra a retenção nos dados do cliente, ela questiona o abatimento, e são esses três documentos que respondem à dúvida."),
      ("MEI sofre retenção na nota de serviço?", "Não sofre IR nem CSLL, porque está no Simples. O ISS também não é retido pelo percentual da nota, já que o MEI paga um valor fixo mensal no seu DAS. Nos serviços de hidráulica, eletricidade, pintura, alvenaria, carpintaria e manutenção de veículos, a empresa que contrata o MEI tem uma obrigação própria: recolhe a contribuição patronal sobre o valor pago, por conta dela e sem descontar. Se o cliente abateu imposto da nota de um MEI, peça a correção e a devolução. O desconto indevido é comum quando o sistema do cliente trata todo prestador da mesma forma."),
      ("Quando o cliente precisa pagar o valor retido?", "IR e CSLL têm vencimento no mês seguinte ao do pagamento ou do crédito, até o último dia útil do segundo decêndio, perto do dia 20. O INSS de 11% vence no dia 20 do mês seguinte ao da emissão da nota, e não ao do pagamento. Essa diferença pega muita gente: a nota emitida em março e paga em maio já gera recolhimento de INSS em abril. O ISS segue o calendário de cada município. Para quem contrata, a saída é registrar a nota no dia em que ela chega, e não no dia em que é paga."),
      ("Posso pedir que o cliente não retenha?", "Só quando a lei não manda reter. O prestador do Simples entrega uma declaração de que é optante, e com ela o cliente deixa de descontar IR e CSLL. No INSS, a dispensa depende da natureza do serviço, e convém descrever no contrato que não há pessoas à disposição do cliente. Combinar o contrário da lei não protege ninguém: o cliente continua responsável, e a cláusula vale apenas entre as partes. Se houver dúvida real sobre o enquadramento, a empresa pode formular consulta ao município ou à Receita antes de assinar."),
      ("Como registrar as retenções na contabilidade?", "A receita é lançada pelo valor bruto da nota, e não pelo que entrou no banco. Cada retenção vai para uma conta de tributo a recuperar, separada por tipo: IR, CSLL, INSS e ISS. Quando o tributo do período é apurado, o saldo dessa conta é baixado. Se a contabilidade lançar só o líquido, a receita fica menor do que a soma das notas, e a divergência aparece no cruzamento com as declarações. Um saldo que só cresce nessas contas é sinal de crédito esquecido, e merece conferência antes de completar cinco anos.")],
 fontes=[], leia=["iss-qual-municipio-prestador-ou-cliente", "contrato-de-prestacao-de-servicos-modelo-e-clausulas", "recuperacao-de-creditos-tributarios-empresas"],
 casos=[("Recebo sempre menos do que faturo", "Conferimos nota por nota o que foi descontado, se era devido e em qual tributo o valor pode ser usado agora.", "Olá! Li o artigo sobre retenção na nota de serviço. Recebo menos do que faturo."),
  ("Tenho INSS retido acumulado", "Comparamos retenção e folha, calculamos o saldo por mês e preparamos o pedido de restituição do que não cabe na compensação.", "Olá! Li o artigo sobre retenção na nota de serviço. Tenho INSS retido acumulado."),
  ("Contrato serviços e não sei o que reter", "Montamos uma regra por fornecedor, com percentual, vencimento e documento, para a sua empresa não responder pelo imposto do outro.", "Olá! Li o artigo sobre retenção na nota de serviço. Contrato serviços e quero saber o que reter.")],
 venda=dict(h="R$ 26.400 por ano podem estar parados em retenções", abre="É o que sobra na empresa de limpeza do exemplo quando a folha é menor do que metade do faturamento. O dinheiro é dela, mas só volta se alguém pedir. Nós conferimos notas, recebimentos e declarações para mostrar o que já foi usado e o que ficou esquecido:",
  faz=["cruzamos notas, extratos e informes para achar cada retenção;", "levamos o crédito para o tributo certo ou pedimos a restituição;", "ajustamos contrato e nota para reduzir descontos indevidos."],
  manda="Diga que serviço presta, o regime da empresa, o faturamento mensal e uma nota recente com os descontos. O nome do cliente pode ser coberto.", prazo=None,
  msg="Olá! Li o artigo sobre retenção na nota de serviço. Meu serviço é "))
TEMA = "credito-e-nota-fiscal"
OUTROS_TEMAS = ["prestadores-de-servicos"]
SUBTEMA = "nota-fiscal"
AREA = "consultoria-tributaria"
ANCORA = "retenção na fonte em nota de serviço"
CONVITE = ("Recebeu menos do que emitiu? Mande o tipo de serviço e os descontos da nota, e conferimos.", None)
CAPA = ("consult", lambda c: f'{c.doc(230, 130, 260, 360, 7)}{c.arrow(540, 310, 670, 310)}{c.coin(820, 250, 90, "R$")}{c.coin(980, 420, 50, "%", fs=34)}')
