# -*- coding: utf-8 -*-
# contas: 12.000 + 15.000 + 4.800 + 2.600 + 4.000 = 38.400; sem nome 8.800; 20% = 1.760; 27,5% = 2.420; soma 4.180; multa 75% = 3.135; total 7.315
ARTIGO = dict(slug="retirada-de-socio-como-lancar", data="2027-01-04", chip=("consult", "Sócios"), crumb="Retirada de sócio",
 title="Retirada de sócio: pró-labore, lucro ou empréstimo?",
 h1="Retirada de sócio: como nomear cada saída de dinheiro e que comprovante guardar",
 desc="Pró-labore, lucro, empréstimo ou reembolso: cada retirada tem imposto e prova próprios. Em R$ 8.800 sem nome, a cobrança vai de zero a R$ 7.315.",
 alt="Uma pessoa, quatro setas e documentos",
 llms="como classificar retirada de sócio: pró-labore, distribuição de lucro, empréstimo e reembolso de despesa; imposto, INSS e comprovante de cada uma; cartão corporativo usado para gasto pessoal, decisão do Carf de 2026, presunção portuguesa e rotina mensal de conta corrente de sócio.",
 curta="pergunte por que o dinheiro saiu. Pelo trabalho do sócio, é pró-labore, com INSS e imposto de renda. Pelo resultado, é lucro, com balanço ou limite presumido. Se vai voltar, é empréstimo, com contrato. Se o sócio pagou algo da empresa, é reembolso, com nota. Sem resposta escrita, o Fisco pode tratar o valor como remuneração.",
 corpo="""
## O extrato de um mês comum
Dia 5, transferência de R$ 12 mil para o sócio. Dia 10, mais R$ 15 mil. Dia 14, fatura de cartão com R$ 4.800 de mercado, escola e farmácia. Dia 20, R$ 2.600 de passagem e hotel para visitar um cliente. Dia 27, R$ 4 mil no Pix, com a descrição "ajuste". Total: R$ 38.400.

O contador recebe o arquivo e pergunta o que é cada linha. Muitas vezes a resposta é "tudo retirada". Dessa palavra saem três problemas: imposto a mais, imposto a menos e sócio que não sabe quanto o outro recebeu.

A empresa é de serviços, está no Lucro Presumido, tem balanço e dois sócios que trabalham nela. O exemplo serve também para comércio e indústria. No Simples, muda a contribuição da empresa sobre o pró-labore, conforme o anexo.

## Quatro nomes, quatro perguntas
Pró-labore remunera o trabalho. A pergunta é: o sócio receberia isso se trabalhasse e não fosse dono?

Lucro remunera o capital. A pergunta é: existe resultado apurado, e ele foi dividido conforme o contrato social?

Empréstimo é dinheiro que volta. Há prazo, forma de pagamento e juros combinados?

Reembolso devolve ao sócio um gasto que era da empresa. Existe nota, e ela mostra a relação com o negócio?

Uma quinta resposta aparece com frequência: nenhuma das anteriores. É a despesa pessoal paga com o cartão da empresa. Ela precisa virar uma das quatro no mesmo mês, e o caminho mais comum é descontá-la do lucro daquele sócio.

## O que a lei pede de cada nome
A remuneração do sócio que trabalha paga contribuição previdenciária: 20% da empresa e a parte dele, até o teto (Brasil, 1991, arts. 22, III, e 28, III). Há também a tabela do imposto de renda.

O lucro é isento até R$ 50 mil por mês, da mesma empresa para o mesmo sócio. Acima disso, há retenção de 10% sobre o total (Brasil, 1995, art. 6º-A). Sem balanço, vale ainda [o limite do lucro presumido](/artigos/distribuir-lucro-sem-contabilidade-limite-lucro-presumido/).

O empréstimo segue o Código Civil, com contrato e devolução (Brasil, 2002, arts. 586 e 591). Entre empresa e sócio, a falta de juros, forma e prazo autoriza o Fisco a tratá-lo como adiantamento tributável (Brasil, 2018, art. 678, § 2º).

No outro extremo está a confusão patrimonial. O pagamento repetido de contas do sócio pela empresa é um dos fatos que permitem ao juiz alcançar os bens pessoais por dívidas dela (Brasil, 2002, art. 50, § 2º, I). O administrador que usa dinheiro da sociedade sem autorização escrita dos sócios responde por isso (art. 1.017).

## O mesmo extrato, com nome e papel
A Tabela 1 classifica as cinco saídas.

TAB|As cinco saídas do mês e a prova de cada uma|elaboração própria, com os dados do exemplo.
| Saída (em R$) | Nome | Prova | Tributo |
| 12.000 no dia 5 | Pró-labore | Recibo e folha | INSS e imposto de renda |
| 15.000 no dia 10 | Lucro | Balancete e decisão dos sócios | Isento até R$ 50 mil no mês |
| 4.800 no cartão | Pessoal | Fatura marcada item a item | Isento, se sair do lucro |
| 2.600 em viagem | Reembolso | Notas, cliente e motivo | Nenhum para o sócio |
| 4.000 em "ajuste" | Falta | Falta | Depende do nome |

Dois lançamentos ficaram sem nome: o cartão e o ajuste, que somam R$ 8.800. Se a empresa tem lucro disponível e registra os dois como parte dele, o sócio recebeu R$ 23.800 de lucro no mês, abaixo do limite de retenção. Imposto adicional: zero.

Se nada for registrado e a fiscalização entender que o dinheiro remunerou o trabalho, a empresa deve 20% de contribuição, R$ 1.760, e há R$ 2.420 de imposto de renda, a 27,5%. O pró-labore de R$ 12 mil já passou do teto do INSS do sócio. São R$ 4.180, mais multa de 75%, R$ 3.135. Total de R$ 7.315 por um mês, antes dos juros.

{grafico}

AD

## Quando a fatura do cartão chega ao tribunal administrativo
Em junho de 2026, o Conselho Administrativo de Recursos Fiscais, o Carf, julgou o caso de uma companhia que pagava despesas de diretores com cartão corporativo. Ela apresentou faturas e mensagens de viagem. O colegiado manteve a contribuição previdenciária, porque faltavam planilhas que ligassem cada gasto ao serviço prestado. A empresa ganhou apenas a parte antiga, já fora do prazo de cobrança (Carf, 2026).

O julgado trata de diretores sem vínculo de emprego em uma empresa grande, e outro caso pode ter provas melhores. O critério serve para a pequena: fatura prova o pagamento e não prova o motivo.

A lei portuguesa resolveu a dúvida com uma presunção. Valor lançado a favor do sócio na conta corrente da sociedade é tratado como lucro ou adiantamento de lucro, salvo prova de que veio de empréstimo, trabalho ou cargo (Portugal, 2026, art. 6º, n. 4). No Brasil, não há presunção geral desse tipo. O resultado depende da prova de cada lançamento, e a falta dela abre espaço para a leitura mais cara.

## Chamar tudo de lucro também dá errado
Se o lucro é isento e o pró-labore não, por que não zerar o segundo? "Meu contador disse que pode" é resposta frequente. O sócio que trabalha é segurado obrigatório, e o Fisco compara a função exercida com o valor declarado. Além disso, sem pró-labore não há contribuição para aposentadoria nem para auxílio por doença.

A tentação existe em outros países. Alstadsæter e Jacob (2016) usaram dados suecos de 2000 a 2011. Depois do corte do imposto sobre dividendos em 2006, donos de empresas fechadas não aumentaram a renda total, mas passaram a declarar parte do salário como dividendo. O estudo descreve o comportamento e não diz se cada caso era irregular. Autoridades fiscais conhecem o padrão, e o sócio brasileiro deve supor que a daqui também conhece.

Há uma zona cinzenta honesta. Celular, carro e almoço misturam uso pessoal e de trabalho. Fixe um critério, como 70% da conta do telefone, escreva o motivo e repita todo mês. Critério razoável e estável é defensável; percentual que muda conforme o caixa, não.

## Quinze minutos no fim do mês
Abra uma conta corrente contábil para cada sócio. No último dia útil, dê nome a cada saída, anexe o comprovante e zere o que sobrar contra o lucro ou com devolução. Mande os dois extratos aos dois sócios. Isso evita mais brigas do que imposto.

Comece por definir o valor do [pró-labore](/artigos/pro-labore-o-que-e-como-calcular/). Depois, escreva no [acordo de sócios](/artigos/acordo-de-socios-o-que-incluir/) o limite do cartão e quem aprova exceções. Se as retiradas de lucro passam de R$ 50 mil, veja como funciona a [retenção de 10%](/artigos/tributacao-de-dividendos-acima-de-50-mil/).
""",
 graficos=[{
  "titulo": "Quanto custa a retirada sem nome", "sub": "Cobrança possível se for tratada como remuneração, em R$",
  "x": "Valor sem nome no mês (R$ mil)", "eixo_x": [0, 2, 4, 6, 8, 10], "eixo_y": [0, 2000, 4000, 6000, 8000, 10000], "esq": 62,
  "rot": ("R$ {} mil sem nome", "R$ {}"), "fonte": "elaboração própria: 20% de contribuição da empresa, 27,5% de imposto de renda e multa de 75%, sem juros.",
  "linhas": [
   ("Com multa de 75%", "l", [(0, 0), (10, 8312.5)], [(4, 3325, (-6, -10, "end")), (8.8, 7315, (-8, -8, "end"))]),
   ("Só o tributo", "r", [(0, 0), (10, 4750)], [(4, 1900, (8, 18, "start")), (8.8, 4180, (6, 20, "middle"))]),
  ]}],
 refs=["ALSTADSÆTER, A.; JACOB, M. Dividend taxes and income shifting. **Scandinavian Journal of Economics**, v. 118, n. 4, p. 693-717, 2016. Resumo disponível em: <https://ideas.repec.org/a/bla/scandj/v118y2016i4p693-717.html>. Acesso em: 31 dez. 2026.",
  "BRASIL. **Decreto nº 9.580, de 22 de novembro de 2018**. Regulamento do Imposto sobre a Renda. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/decreto/d9580.htm>. Acesso em: 31 dez. 2026.",
  "BRASIL. **Lei nº 8.212, de 24 de julho de 1991**. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l8212cons.htm>. Acesso em: 31 dez. 2026.",
  "BRASIL. **Lei nº 9.250, de 26 de dezembro de 1995**. Texto atualizado, com as alterações da Lei nº 15.270, de 2025. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l9250.htm>. Acesso em: 31 dez. 2026.",
  "BRASIL. **Lei nº 10.406, de 10 de janeiro de 2002**. Código Civil. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm>. Acesso em: 31 dez. 2026.",
  "CARF. CONSELHO ADMINISTRATIVO DE RECURSOS FISCAIS. **Acórdão nº 2201-012.744**. Processo 19515.720479/2015-17. Brasília, DF, 2 jun. 2026. Disponível em: <https://rotadajurisprudencia.com.br/wp-content/uploads/2026/06/Decisao_19515720479201517.pdf>. Acesso em: 31 dez. 2026.",
  "PORTUGAL. Autoridade Tributária e Aduaneira. **Código do IRS**: artigo 6º, presunções relativas a rendimentos da categoria E. Lisboa, 2026. Disponível em: <https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs6.aspx>. Acesso em: 31 dez. 2026."],
 pitch="", msg="", chamada="",
 faq=[("Posso pagar conta pessoal com o cartão da empresa?", "O pagamento em si pode ser corrigido no mês, desde que não vire hábito sem registro. Marque a despesa como pessoal na fatura, lance na conta corrente do sócio e desconte do lucro ou peça a devolução. Não a registre como despesa da empresa: isso reduz o resultado de forma errada e, no Lucro Real, diminui imposto indevidamente. O ideal é ter um cartão pessoal para esse fim. Em sociedade com mais de um dono, combine por escrito o limite e a data do acerto, porque a conta de um é paga com dinheiro dos dois."),
      ("O que escrever na descrição da transferência?", "Use o nome e o período: \"pró-labore dezembro 2026\", \"lucro 4º trimestre 2026\", \"reembolso viagem Curitiba, relatório 12\" ou \"empréstimo, contrato de 10/01/2027\". A descrição ajuda, mas não substitui o documento. Se ela disser lucro e não houver balancete, a prova continua faltando. Evite \"ajuste\", \"diversos\" e \"retirada\", porque obrigam alguém a adivinhar anos depois. Faça uma transferência para cada nome. Um Pix único de R$ 27 mil que junta pró-labore e lucro dá mais trabalho para explicar do que dois."),
      ("Reembolso de quilometragem do carro do sócio paga imposto?", "O reembolso que cobre gasto real a serviço da empresa não é renda do sócio. O risco está no valor fixo mensal, sem relatório, que se parece com remuneração. Anote data, destino, cliente, quilômetros e o valor por quilômetro, com o cálculo que levou a ele: combustível, pneus, manutenção e desgaste. Guarde os comprovantes principais. Se o carro roda muito para a empresa, compare com a alternativa de um veículo no nome dela, com despesas e regras de uso próprias."),
      ("Como corrigir as retiradas de 2026 que ficaram sem nome?", "Liste todas as saídas para cada sócio e para terceiros em nome dele. Separe o que tem nota, o que tem contrato e o que não tem nada. Com o balanço de 2026 ainda aberto, verifique se há lucro para absorver a parte pessoal e se o total por mês passou de R$ 50 mil. Valor que remunerou trabalho deve ser tratado como tal, com as guias em atraso. Não crie contrato de empréstimo com data antiga. Um documento feito agora deve ter a data de agora e contar o que aconteceu."),
      ("Sócio que não trabalha pode receber pró-labore?", "O pró-labore paga trabalho, e o sócio que só investiu recebe lucro. Pagar remuneração a quem não presta serviço gera contribuição sem motivo e distorce a divisão entre os sócios. Quando a família quer dar renda fixa a um sócio que não atua, o caminho é antecipar lucro em valor mensal, com balancete e previsão no contrato social. Se o resultado do ano não cobrir o que foi pago, a diferença precisa ser devolvida ou compensada com lucros seguintes, conforme o que os sócios decidirem por escrito.")],
 fontes=[],
 leia=["pro-labore-o-que-e-como-calcular", "distribuir-lucro-sem-contabilidade-limite-lucro-presumido", "tributacao-de-dividendos-acima-de-50-mil"],
 casos=[
  ("Pago contas pessoais pela empresa", "Separamos, no extrato, o que é pessoal, o que é da empresa e o que tem lucro para absorver. A rotina passa a ser mensal, com limite de cartão por escrito.", "Olá! Li o artigo sobre retirada de sócio. Pago contas pessoais pela empresa e quero organizar os lançamentos."),
  ("Só retiro lucro, sem pró-labore", "Sócio que trabalha precisa de remuneração, e a falta dela expõe todas as retiradas. Definimos um valor defensável e o efeito no INSS e no imposto de renda.", "Olá! Li o artigo sobre retirada de sócio. Trabalho na empresa, só retiro lucro e quero definir o pró-labore."),
  ("Meu sócio retira mais do que eu", "Levantamos a conta corrente de cada um, mês a mês, e propomos o acerto: compensar no lucro, devolver ou formalizar como empréstimo.", "Olá! Li o artigo sobre retirada de sócio. O meu sócio retira mais do que eu e quero levantar os valores e propor um acerto."),
 ],
 venda=dict(
  h="De zero a R$ 7.315: o preço de R$ 8.800 sem nome em um mês",
  abre="O mesmo dinheiro, no mesmo dia, custa zero quando é lucro comprovado e R$ 7.315 quando a empresa não sabe dizer o que foi. Em doze meses parecidos, passa de R$ 87 mil. O contador lança o que recebe. Nós organizamos o que chega a ele e o acordo entre os sócios:",
  faz=["classificamos as retiradas de 2026 por sócio, com a prova que existe e a que falta;", "definimos pró-labore, calendário de lucro e regra de reembolso, com os modelos de recibo e relatório;", "redigimos o limite do cartão e das retiradas em ata ou acordo de sócios."],
  manda="Envie primeiro o extrato bancário e a fatura do cartão da empresa de um mês. Na primeira reunião, devolvemos cada saída com nome, prova e tributo.",
  prazo=None,
  msg="Olá! Li o artigo sobre retirada de sócio. Quero dar nome às retiradas da minha empresa e acertar os documentos."))
TEMA = "socios-e-sucessao"
AREA = "contabilidade-consultiva-e-financas"
ANCORA = "Retirada de sócio: que nome dar a cada saída"
CONVITE = ("Tem retirada sem nome no extrato? Traga um mês, e dizemos o que é cada linha e que prova guardar.", None)
CAPA = ("consult", lambda c: f'{c._pessoa(240, 340, 1.4)}{c.arrow(420, 240, 590, 190)}{c.arrow(420, 420, 590, 470)}{c.doc(660, 130, 200, 170, 3)}{c.coin(780, 470, 78, "R$", fs=54)}{c.doc(940, 220, 200, 260, 6)}')
