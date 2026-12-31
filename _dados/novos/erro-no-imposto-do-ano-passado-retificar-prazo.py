# -*- coding: utf-8 -*-
# contas: contas.py, bloco 6. 11,33% (4,8 + 2,88 + 0,65 + 3); 60.000 = 6.798; 25.000 = 2.832,50; 80.000 x 1,5% = 1.200; recuperar 4.032,50; saldo 2.765,50
# juros: PIS/Cofins 2.190 venc. 25/09 (4 meses de Selic a 1,079% + 1% = 5,32%) e IRPJ/CSLL 4.608 venc. 30/10 (3 meses + 1% = 4,24%) = 116,4 + 195,2 = 311,6
ARTIGO = dict(slug="erro-no-imposto-do-ano-passado-retificar-prazo", data="2027-02-08", chip=("consult", "Tributário"), crumb="Erro no imposto do ano passado",
 title="Erro no imposto do ano passado: retificar, e até quando",
 h1="Achei um erro no imposto de 2026. Corrijo agora ou espero?",
 desc="Nota esquecida, retenção não abatida, venda cancelada: cada erro pede uma ordem. Veja o prazo de cada declaração e a conta de uma empresa com quatro erros.",
 alt="Declaração com uma marca de correção ao lado de um calendário",
 llms="Retificação de declarações da empresa por iniciativa própria: prazo de cinco anos por declaração (DCTFWeb, EFD-Contribuições, ECF), o que impede a retificação, art. 147, § 1º, do CTN, art. 138, Súmula CARF 203 sobre compensação; exemplo de prestadora no lucro presumido com quatro erros de 2026; comparação com o Reino Unido.",
 curta="corrija agora, se o erro reduziu o imposto. Enquanto não houver procedimento da Receita sobre aquele tributo e período, a empresa retifica, paga a diferença com juros e fica sem multa. O prazo máximo é de cinco anos, mas o que costuma acabar primeiro é a espontaneidade. Se o erro foi a favor do Fisco, há tempo para reunir a prova antes de pedir de volta.",
 corpo="""
## Quatro erros na mesma revisão de fevereiro
Uma prestadora de serviços do lucro presumido fechou 2026 e resolveu conferir as declarações antes de entregar a escrituração anual. Achou quatro divergências. Uma nota de R$ 60 mil, de agosto, ficou fora da apuração. Uma venda de R$ 25 mil foi cancelada e, mesmo assim, tributada. Uma retenção de R$ 1.200, feita por um cliente sobre R$ 80 mil, não foi abatida. E um código de receita saiu trocado, sem mudar valor.

Ninguém cobrou nada. A empresa deve retificar ou esperar? Até quando pode fazer isso sem multa, e por qual erro começa? A situação é a de quem encontrou o próprio engano. Quem já recebeu aviso da Receita está em outra posição, tratada no fim.

## Retificar é substituir a declaração inteira
Retificadora é a declaração que substitui a anterior por completo, com todos os dados, e não apenas com a correção. A DCTFWeb informa os débitos do mês e equivale a uma confissão. A EFD-Contribuições detalha o PIS e a Cofins, cobrados até o fim de 2026. A ECF é a escrituração anual do imposto de renda e da contribuição social.

Essas peças conversam entre si. Uma nota de agosto muda a receita na EFD, o débito na DCTFWeb e, no ano seguinte, a ECF. Corrigir uma e esquecer as outras cria uma divergência nova, visível no cruzamento automático.

Espontaneidade é a condição de quem corrige antes de qualquer procedimento do Fisco sobre aquele assunto. Ela tem data para acabar, só que ninguém sabe qual, porque depende da iniciativa da Receita.

## Os dois prazos que correm juntos
O primeiro prazo é longo e está escrito. A Tabela 1 traz o limite das declarações mais comuns.

TAB|Até quando retificar as declarações federais do ano de 2026|elaboração própria, com Receita Federal do Brasil (2024), Nascimento (2026) e Toexceed (2026).
| Declaração | Os cinco anos contam de | Limite | O que tira o efeito |
| DCTFWeb de 2026 | 1º de janeiro do ano seguinte ao da declaração | 31/12/2031 | Débito já na dívida ativa, fiscalizado ou parcelado, quando se quer reduzir |
| EFD-Contribuições de 2026 | 1º de janeiro de 2027 | 31/12/2031 | Débito já na dívida ativa ou em pedido de compensação; intimação |
| ECF de 2026 | Data prevista de entrega, em 2027 | Mesmo dia, em 2032 | Início de fiscalização; não serve para trocar de regime |

O segundo prazo é a espontaneidade, e decide a multa. O Código dispensa a penalidade, inclusive a de mora, quando o contribuinte confessa a infração e paga o tributo com juros antes do início de procedimento relacionado a ela (Brasil, 1966, art. 138). A regra convida a corrigir: quem se apresenta poupa o trabalho de ser encontrado.

Para diminuir imposto, a exigência é outra. O Código pede a prova do erro e que ainda não tenha havido notificação do lançamento (Brasil, 1966, art. 147, § 1º). Na DCTFWeb, a redução pode ficar retida para análise, e a empresa ser chamada a explicar (Receita Federal do Brasil, 2024, art. 14). Aumentar é simples; diminuir pede documento.

## Quanto vale cada um dos quatro erros
No lucro presumido, um serviço paga 4,8% de imposto de renda, 2,88% de contribuição social, 0,65% de PIS e 3% de Cofins, regras de 2026. São 11,33%, sem o adicional do imposto de renda, premissa do exemplo.

A nota esquecida gera R$ 6.798 a pagar. A venda cancelada devolve R$ 2.832,50. A retenção devolve R$ 1.200. O código trocado vale zero.

GRAF|Gráfico 1 – O valor de cada erro, em R$|Prestadora no lucro presumido, fatos de 2026, antes dos juros|elaboração própria.
: Nota esquecida, a pagar = 6798 | 6.798 | *
: Venda cancelada, a recuperar = 2832.5 | 2.832,50
: Retenção, a recuperar = 1200 | 1.200
: Código trocado = 0 | 0

Somados, dariam um saldo de R$ 2.765,50 contra a empresa. A tentação é pagar só isso, e o Gráfico 1 ajuda a ver por que não convém. São tributos, meses e procedimentos distintos. E há uma regra que decide a ordem: para o tribunal administrativo, a compensação não equivale a pagamento quando se quer afastar a multa (Conselho Administrativo de Recursos Fiscais, 2026). Se a empresa usar o crédito da venda cancelada para quitar a nota esquecida, perde a dispensa.

A sequência segura é pagar os R$ 6.798 em guia, com cerca de R$ 312 de juros, porque PIS e Cofins venceram em setembro e os outros dois em outubro, e retificar no mesmo dia. Depois, com calma, pedir os R$ 4.032,50. O código trocado se corrige junto, sem custo.

AD

## Quando esperar faz sentido
Esperar é razoável em um caso: o erro foi contra a empresa, e falta documento. O direito à devolução dura cinco anos a partir do pagamento (Brasil, 1966, art. 168), e um pedido mal instruído pode ficar retido por mais tempo do que levaria reunir o distrato e a nota de cancelamento.

Quando o erro reduziu o imposto, a espera custa. O valor cresce pela Selic, e uma intimação sobre aquele tributo encerra a chance de pagar sem multa. O percentual passa a 75% se vier auto, cerca de R$ 5.100 no exemplo, com redução à metade se tudo for pago no prazo de defesa (Brasil, 1996, art. 44; Brasil, 1966, art. 142, § 5º).

A conclusão se inverte também se a nota tiver sido declarada na DCTFWeb e apenas não paga. Aí não há o que confessar, porque a dívida já é conhecida, e a multa de mora é devida. A diferença entre as duas situações está no artigo sobre [denúncia espontânea](/artigos/denuncia-espontanea-quando-afasta-a-multa/).

Há um ponto em disputa. Uma orientação interna da Receita, de junho de 2026, considera que o aviso que indica tributo e período já afasta a espontaneidade, e há quem critique essa leitura (Fernandes, 2026). Por prudência, trate qualquer mensagem específica como o fim do prazo sem multa e verifique a caixa postal antes de retificar. Se o aviso já chegou, corrigir no prazo dele ainda vale a pena: na malha da pessoa jurídica, a Receita dispensa a multa de ofício e cobra a de mora, de até 20% (Receita Federal do Brasil, 2026). No exemplo, seriam cerca de R$ 1.360, e não R$ 5.100.

## Erro pequeno se acerta na declaração seguinte, em Londres
No imposto sobre valor agregado do Reino Unido, um erro líquido de até 10 mil libras pode ser ajustado na próxima declaração, sem retificar a antiga. O limite sobe a 50 mil libras quando o erro não passa de 1% das vendas do período, e o prazo é de quatro anos (Reino Unido, 2025). Aqui não existe essa margem: qualquer diferença exige retificadora. O sistema brasileiro dá um ano a mais e cobra mais trabalho por erro pequeno, o que torna útil juntar as correções do mesmo mês em uma entrega só.

A outra ponta também se mede. Nos Estados Unidos, só 37% das empresas com direito a restituição por prejuízo a pediram, em uma amostra de 1,2 milhão de declarações, e um preparador mais experiente aumentou os pedidos entre as pequenas e médias (Zwick, 2021; lemos o resumo). O dado é de outro tributo, mas descreve bem a gaveta em que ficam os R$ 4.032,50.

## Primeiro o que se deve, depois o que se tem a receber
Corrija já os erros que diminuíram o imposto, com pagamento em guia e retificadora no mesmo dia. Os erros contra a empresa podem esperar a prova, dentro dos cinco anos.

Faça uma planilha com cinco colunas: mês, tributo, valor certo, valor declarado e documento. Consulte a caixa postal eletrônica na véspera da entrega. Retifique todas as declarações que o erro alcança, da mensal para a anual, e guarde os recibos. Antes da ECF de 2026, refaça essa revisão, porque ela fecha o ano. Se surgirem créditos de anos anteriores, a [recuperação de tributos](/artigos/recuperacao-de-creditos-tributarios-empresas/) tem método próprio. E quem está em dúvida sobre [a quem pedir a revisão](/artigos/contador-ou-advogado-tributarista-qual-a-diferenca/) pode dividir o trabalho: o contador refaz a apuração, e o advogado define a ordem e a prova.
""",
 graficos=[],
 refs=["BRASIL. **Lei nº 5.172, de 25 de outubro de 1966**. Código Tributário Nacional. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l5172compilado.htm>. Acesso em: 31 dez. 2026.","BRASIL. **Lei nº 9.430, de 27 de dezembro de 1996**. Legislação tributária federal. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l9430.htm>. Acesso em: 31 dez. 2026.","CONSELHO ADMINISTRATIVO DE RECURSOS FISCAIS. **Súmulas CARF**: normas gerais de direito tributário. Brasília, DF, 2026. Disponível em: <https://www.gov.br/carf/pt-br/jurisprudencia/sumulas-carf/normas-gerais-de-direito-tributario>. Acesso em: 31 dez. 2026.","FERNANDES, G. H. G. Denúncia espontânea e o risco da fiscalização antecipada. **Consultor Jurídico**, São Paulo, 17 jun. 2026. Disponível em: <https://conjur.com.br/2026-jun-17/denuncia-espontanea-e-o-risco-da-fiscalizacao-antecipada/>. Acesso em: 31 dez. 2026.","NASCIMENTO, A. L. Prazo para retificação da EFD Contribuições: o guia descomplicado. **e-Auditoria**, Belo Horizonte, 6 out. 2026. Disponível em: <https://www.e-auditoria.com.br/blog/prazo-para-retificacao-da-efd-contribuicoes-o-guia-descomplicado/>. Acesso em: 31 dez. 2026.","RECEITA FEDERAL DO BRASIL. **Instrução Normativa RFB nº 2.237, de 4 de dezembro de 2024**. Dispõe sobre a DCTFWeb. Disponível em: <https://www.normaslegais.com.br/legislacao/in-rfb-2237-2024.htm>. Acesso em: 31 dez. 2026.","RECEITA FEDERAL DO BRASIL. **Malha Fiscal Digital da pessoa jurídica, parâmetro 10.002**: insuficiência de declaração. Atualizado em 1º jul. 2026. Disponível em: <https://www.gov.br/receitafederal/pt-br/assuntos/orientacao-tributaria/declaracoes-e-demonstrativos/revisao-de-declaracao-malha/pj-parametro-10.002>. Acesso em: 31 dez. 2026.","REINO UNIDO. HM Revenue & Customs. **How to correct VAT errors and make adjustments or claims (VAT Notice 700/45)**. Londres, 5 set. 2025. Disponível em: <https://www.gov.uk/guidance/how-to-correct-vat-errors-and-make-adjustments-or-claims-vat-notice-70045>. Acesso em: 31 dez. 2026.","TOEXCEED. **ECF retificadora**: o que é, prazos e como retificar. 23 set. 2026. Disponível em: <https://toexceed.com.br/blog/2026/09/23/ecf-retificadora-o-que-e-prazos-e-como-retificar-passo-a-passo/>. Acesso em: 31 dez. 2026.","ZWICK, E. The costs of corporate tax complexity. **American Economic Journal: Economic Policy**, v. 13, n. 2, p. 467-500, 2021. Resumo disponível em: <https://www.nber.org/papers/w24382>. Acesso em: 31 dez. 2026."], pitch="", msg="", chamada="",
 faq=[("Retificar chama a atenção da Receita?", "A retificadora entra nos mesmos cruzamentos da declaração original. O que chama atenção é a divergência que sobra, como a receita da EFD diferente da soma das notas. Uma correção que alinha todas as declarações reduz esse risco. A que diminui débito pode ficar retida e gerar pedido de explicação, o que é previsto na norma (Receita Federal do Brasil, 2024, art. 14). Por isso, prepare antes a planilha com a origem do erro. Várias retificadoras do mesmo mês, com valores que vão e voltam, passam impressão de descontrole. Vale mais uma entrega única, revisada, do que três em sequência."),
      ("O contador errou. Quem paga a diferença?", "O tributo é da empresa, porque foi ela que vendeu e deixou de recolher. A discussão com o escritório contábil envolve o que se perdeu por causa do erro: multa, juros e honorários para corrigir. Leia o contrato de prestação de serviços, veja se há seguro de responsabilidade e registre o que foi enviado e quando, porque muitas vezes a nota chegou depois do fechamento. A correção espontânea ajuda os dois lados, já que elimina a multa, que é a maior parte do prejuízo. Primeiro resolva a declaração. A conversa sobre a conta fica mais objetiva quando o valor está fechado."),
      ("Dá para corrigir erro de quando eu estava no Simples?", "Dá. O Simples tem declaração própria, transmitida no sistema do regime, e ela admite retificação. As regras de fundo são as mesmas: cinco anos, espontaneidade antes de procedimento e prova quando se reduz o valor. O cuidado extra é a repartição, porque a guia única reúne tributos federais, estadual e municipal. Uma receita lançada na tabela errada altera a parcela de cada um, e o pedido de devolução pode ter de ser feito a mais de um órgão. Verifique ainda se a receita corrigida muda a faixa dos meses seguintes ou ultrapassa o limite anual, o que traria efeito maior do que a diferença do mês."),
      ("Posso mudar do presumido para o real retificando?", "Em regra, a opção pelo regime vale para o ano inteiro, e a retificação não serve para trocá-la. A escrituração anual corrige valores e classificações dentro do regime escolhido (Toexceed, 2026). Quem descobriu que teria pago menos no outro regime usa a informação para o ano seguinte. A conta de 2027 deve ser feita antes do primeiro recolhimento do ano, que costuma marcar a opção. Se o primeiro pagamento de 2027 ainda não ocorreu, há tempo de comparar os regimes com os números corrigidos de 2026. É um bom motivo para revisar o ano anterior em janeiro ou fevereiro, e não em julho."),
      ("Erro sem diferença de imposto também precisa ser corrigido?", "Precisa, porque a informação errada pode gerar multa por si mesma e cobrança indevida por cruzamento. Um código de receita trocado faz o pagamento aparecer em um tributo e o débito em outro, e o sistema mostra uma dívida que não existe. A norma da DCTFWeb prevê valor fixo por grupo de informações incorretas, com redução para quem corrige antes de ser intimado (Receita Federal do Brasil, 2024, art. 11). Em muitos casos, basta um pedido de retificação da guia, sem mexer na declaração. Resolva junto com os outros erros do mesmo mês, para que o extrato fique limpo antes do próximo pedido de certidão.")],
 fontes=[], leia=["denuncia-espontanea-quando-afasta-a-multa", "recuperacao-de-creditos-tributarios-empresas", "contador-ou-advogado-tributarista-qual-a-diferenca"],
 casos=[("O erro reduziu o imposto", "Calculamos tributo e juros, conferimos se a empresa ainda pode corrigir sem multa e organizamos pagamento e retificação para o mesmo dia.", "Olá! Li o artigo sobre erro no imposto do ano passado. O erro reduziu o imposto."),
  ("Paguei imposto a mais", "Reunimos a prova do erro, corrigimos as declarações ligadas a ele e preparamos o pedido de restituição ou de compensação.", "Olá! Li o artigo sobre erro no imposto do ano passado. Paguei a mais em 2026."),
  ("Há erros dos dois tipos no mesmo ano", "Separamos o que se paga do que se recupera e definimos a ordem, para que um acerto não estrague o outro.", "Olá! Li o artigo sobre erro no imposto do ano passado. Achei erros dos dois tipos.")],
 venda=dict(h="R$ 4.032,50 a receber não quitam R$ 6.798 a pagar", abre="A prestadora do exemplo poderia ter juntado tudo em um acerto só e perdido a dispensa da multa. A ordem das correções vale tanto quanto a conta. Revisamos o ano com o seu contador e entregamos a sequência pronta:",
  faz=["comparamos notas, declarações e guias de 2026, mês a mês;", "separamos os erros por efeito, prazo e prova necessária;", "acompanhamos pagamento, retificação e pedido de devolução até o extrato ficar correto."],
  manda="Diga qual declaração tem o erro e de que mês ele é. A partir disso, pedimos os documentos certos e marcamos a conversa.", prazo=None,
  msg="Olá! Li o artigo sobre erro no imposto do ano passado. Quero revisar as declarações de 2026."))
TEMA = "credito-e-nota-fiscal"
OUTROS_TEMAS = ["simples-nacional-e-regimes"]
SUBTEMA = "fiscalizacao-e-defesa"
AREA = "consultoria-tributaria"
ANCORA = "erro no imposto do ano passado"
CONVITE = ("Encontrou um erro em 2026? Conte qual é, e dizemos o que corrigir primeiro.", None)
CAPA = ("consult", lambda c: f'{c._cal(240, 170, "ANO", "2026")}{c.arrow(550, 330, 680, 330)}{c.doc(730, 150, 250, 340, 7)}{c._check(960, 440, 46)}')
