# -*- coding: utf-8 -*-
# contas: mapa_mil/B069/contas.py, ART2. IR mensal de 2026 e teto do INSS de R$ 8.475,55: refazer com as tabelas de 2027
ARTIGO = dict(slug="fator-r-quando-aumentar-pro-labore-compensa", data="2027-02-22", chip=("consult", "Simples"), crumb="Fator R",
 title="Fator R: quando aumentar o pró-labore reduz o imposto",
 h1="Aumentar o pró-labore para usar o Fator R vale a pena?",
 desc="Com um sócio e sem empregados, a troca do Anexo V pelo III deixa de compensar perto de R$ 62 mil por mês. Veja a conta e o preço da espera.",
 alt="Balança entre folha de pagamento e guia do Simples",
 llms="Fator R do Simples Nacional em 2027: folha de doze meses dividida pela receita; 28% leva do Anexo V ao III; folha pelo valor bruto e pelo mês do pagamento (Solução de Consulta Cosit 207/2026); ponto de inversão de R$ 61.750 por mês com um sócio, R$ 75 mil com dois e R$ 89 mil com três; meses para alcançar 28%; aluguel e lucro não contam.",
 curta="vale enquanto a economia no DAS for maior do que o INSS e o imposto de renda do sócio. Em empresa com um sócio, sem empregados e com pró-labore no mínimo, a vantagem existe até perto de R$ 62 mil de receita por mês. Com dois sócios, vai a R$ 75 mil. Quem parte do mínimo ainda espera até doze meses pela mudança de tabela, e essa espera pode custar mais do que o ganho.",
 corpo="""
A troca começa com uma divisão. Some a folha de doze meses, divida pela receita do mesmo período e veja se o resultado chega a 28%. Esse número é o Fator R, e dele depende a tabela que várias empresas de serviço usam no Simples.

Com 28% ou mais, aplica-se o Anexo III, que começa em 6%. Abaixo, o Anexo V, que começa em 15,50% (Brasil, 2006, art. 18, §§ 5º-J e 5º-M). Consultoria, engenharia, publicidade, programação, academias e clínicas estão entre as atividades que alternam. Advocacia, limpeza e construção não entram nessa conta.

## A dúvida da consultora que trabalha sozinha
Uma consultora fatura R$ 30 mil por mês, retira um salário mínimo de pró-labore e recebe o resto como lucro. Disseram a ela que bastava elevar o pró-labore a 28% para cortar o imposto pela metade. A empresa de serviço paga menos se aumentar o pró-labore, e a partir de que ponto?

A pergunta tem dois lados, porque a economia aparece na guia da empresa e o custo aparece no CPF da sócia.

## O que entra nos 28%
TAB|O que conta e o que fica fora da folha do Fator R|Lei Complementar nº 123/2006, art. 18, §§ 24 a 26, e Solução de Consulta Cosit nº 207/2026.
| Entra | Fica fora |
| Salário, férias e 13º, pelo valor bruto | Lucro distribuído |
| Pró-labore de sócios | Aluguel pago ao sócio |
| Autônomo pessoa física informado ao INSS | Nota de prestador com CNPJ |
| FGTS e contribuição patronal recolhidos | Valor devido e ainda não pago |

A segunda coluna da Tabela 1 derruba boa parte dos planos. Uma empresa que trocou empregados por prestadores com CNPJ diminuiu a folha e pode ter caído no Anexo V sem perceber.

Em outubro de 2026, a Receita fechou duas dúvidas: a remuneração entra pelo bruto, antes dos descontos, e no mês em que a pessoa recebe, e não no mês trabalhado (Receita Federal do Brasil, 2026). Pró-labore lançado e não pago, portanto, não ajuda. A partir de março de 2027, a janela de doze meses também passa a terminar um mês antes (Brasil, 2025, art. 517).

## A economia da guia contra o custo do sócio
Com R$ 360 mil em doze meses, a consultora paga 16,75% no Anexo V e pagaria 8,60% no III. São R$ 2.445 por mês de diferença. Para chegar lá, o pró-labore precisa ir de R$ 1.743 para R$ 8.400, e isso custa R$ 1.879 a mais de INSS e imposto de renda. Sobram R$ 566 por mês.

{grafico}

O Gráfico 1 repete a conta para outras receitas, com um e com dois sócios que retiram o mesmo valor. O saldo cresce no começo, atinge o máximo e depois cai. Com um sócio, chega a zero em R$ 61.750 por mês, cerca de R$ 741 mil por ano. Com dois, em R$ 75 mil. Com três, fora do gráfico, em R$ 89 mil.

O motivo está em duas tabelas que andam em sentidos opostos. Quando a receita sobe, a distância entre os Anexos III e V diminui, de 9,5 pontos na primeira faixa para cerca de 6 na quarta. No mesmo caminho, o pró-labore exigido entra na faixa de 27,5% do imposto de renda. Dividir a retirada entre sócios que trabalham usa de novo as faixas baixas e empurra a inversão para a frente.

AD

## Quem já tem empregados parte de outro lugar
A conta acima supõe folha zero além do sócio. Uma empresa de programação com R$ 80 mil por mês precisa de R$ 22.400 de folha. Se empregados, FGTS e pró-labore mínimo já somam R$ 18 mil, faltam R$ 4.400. Elevar o pró-labore nesse valor custa R$ 918 por mês ao sócio e economiza R$ 5.145 na guia. A vantagem, que desaparecia com o sócio sozinho, volta quase inteira.

Nesse caso o Fator R deixa de ser um ajuste do sócio e vira critério de contratação. Um empregado registrado de R$ 3 mil custa menos do que parece quando a folha dele muda a tabela da receita inteira.

## A folha de doze meses demora a subir
Elevar o pró-labore em março não muda a guia de abril. Os onze meses anteriores ainda pesam com o valor antigo. A consultora que passar a retirar R$ 8.400 só alcança 28% no décimo segundo mês. Retirando R$ 12 mil, alcança no oitavo, com custo mensal maior.

Até lá, ela paga o INSS e o imposto de renda novos e continua no Anexo V. Esse período é um investimento, e precisa de prazo de retorno:

TAB|O preço da espera de doze meses, com um sócio sem empregados|elaboração própria, com receita constante e pró-labore inicial de R$ 1.743.
| Receita por mês | Custo nos 12 meses | Saldo mensal depois | Meses para recuperar |
| R$ 15 mil | R$ 3.243 | R$ 1.155 | 3 |
| R$ 20 mil | R$ 7.838 | R$ 1.112 | 7 |
| R$ 30 mil | R$ 22.553 | R$ 566 | 40 |
| R$ 40 mil | R$ 31.866 | R$ 390 | 82 |

A Tabela 2 muda a resposta para a consultora. O ganho de R$ 566 existe, mas ela passa um ano pagando e mais de três anos recuperando. Com R$ 15 mil de receita, a mesma decisão se paga em três meses. Com dois sócios que trabalham e R$ 30 mil, também em três ou quatro. Empresa nova não espera: nos dois primeiros meses, o fator é fixado em 28% (Comitê Gestor do Simples Nacional, 2026, art. 26, § 6º).

Há uma exceção no raciocínio. Dos R$ 1.879 mensais, R$ 732 são INSS, que aumenta a base da aposentadoria até o teto. Quem contribui pelo mínimo pode dar valor a isso, e então o retorno chega antes.

## O mesmo jogo, com o sinal trocado, nos Estados Unidos
Lá, o sócio de uma empresa do tipo S corporation tem interesse em declarar salário pequeno, porque o lucro distribuído não paga contribuição sobre a folha. A Receita americana exige remuneração razoável pelo trabalho antes de qualquer distribuição e pode tratar o lucro como salário, olhando tempo dedicado, função e o que empresas semelhantes pagam (Estados Unidos, 2026). Aqui, o Simples premia quem declara mais remuneração. Os critérios americanos não se aplicam ao Brasil, mas sugerem a prova que convém guardar: função, horas e valor de mercado.

Na Finlândia, um estudo sobre a reforma de 2005 mostrou que donos de empresa trocam salário por dividendo conforme o tamanho do ganho, e reagem menos quando ele é pequeno (Harju; Matikka, 2016). Lemos o resumo. A conclusão combina com a nossa curva: perto da inversão, o ganho não paga o trabalho de controlar a folha.

## A decisão cabe em quatro números
Para a consultora, a mudança rende R$ 566 por mês depois de um ano de espera que custa R$ 22.553. Com R$ 80 mil por mês, um sócio e nenhum empregado, ela tiraria R$ 590 por mês do bolso, mesmo sem contar a espera.

Reúna a receita e a folha paga de doze meses, o pró-labore atual e o número de sócios que trabalham. Se faltar pouco para 28%, ajuste já na próxima folha e confira o percentual antes de cada apuração. Se faltar muito, compare também o [lucro presumido](/artigos/lucro-presumido-ou-lucro-real-2027/). O cálculo do valor de retirada está em [pró-labore](/artigos/pro-labore-o-que-e-como-calcular/), e as mudanças de março em [Simples e Reforma](/artigos/reforma-tributaria-simples-nacional-o-que-muda/).
""",
 graficos=[{"titulo": "Saldo mensal de trocar o Anexo V pelo III", "sub": "Em R$ por mês, economia no DAS menos INSS e imposto de renda do pró-labore", "x": "Receita por mês, em R$ mil", "eixo_x": [0, 25, 50, 75, 100], "eixo_y": [-1000, 0, 1000, 2000], "rot": ("R$ {} mil", "{}"),
  "fonte": "elaboração própria, com os Anexos III e V de 2027, o imposto de renda e o teto do INSS de 2026.", "esq": 58,
  "linhas": [("Um sócio", "l", [(10, 834), (15, 1155), (20, 1112), (30, 566), (40, 390), (50, 220), (60, 50), (80, -590)], [(30, 566, (0, 24, "middle"))]),
   ("Dois sócios", "r", [(10, 950), (15, 1346), (20, 1532), (30, 1904), (40, 1739), (50, 973), (60, 486), (80, -166)], [(30, 1904, (6, -12, "start"))])]}],
 refs=["BRASIL. **Lei Complementar nº 123, de 14 de dezembro de 2006**. Institui o Estatuto Nacional da Microempresa e da Empresa de Pequeno Porte. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm>. Acesso em: 1º jan. 2027.", "BRASIL. **Lei Complementar nº 214, de 16 de janeiro de 2025**. Institui o IBS, a CBS e o Imposto Seletivo. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm>. Acesso em: 1º jan. 2027.", "COMITÊ GESTOR DO SIMPLES NACIONAL. **Resolução CGSN nº 190, de 2026**. Altera a Resolução CGSN nº 140, de 2018. Disponível em: <https://www.normaslegais.com.br/legislacao/Resolucao-cgsn-190-2026.htm>. Acesso em: 1º jan. 2027.", "ESTADOS UNIDOS. Internal Revenue Service. **S corporation compensation and medical insurance issues**. Washington, DC, 2026. Disponível em: <https://www.irs.gov/businesses/small-businesses-self-employed/s-corporation-compensation-and-medical-insurance-issues>. Acesso em: 1º jan. 2027.", "HARJU, J.; MATIKKA, T. Business owners and income-shifting: evidence from Finland. **Small Business Economics**, v. 46, n. 1, p. 115-136, 2016. Resumo disponível em: <https://econpapers.repec.org/RePEc:kap:sbusec:v:46:y:2016:i:1:p:115-136>. Acesso em: 1º jan. 2027.", "RECEITA FEDERAL DO BRASIL. **Solução de Consulta Cosit nº 207, de 22 de outubro de 2026**. Simples Nacional. Fator r. Folha de salários. Disponível em: <https://www.normaslegais.com.br/legislacao/solucao-de-consulta-cosit-207-2026.htm>. Acesso em: 1º jan. 2027."], pitch="", msg="", chamada="",
 faq=[("Como calculo o Fator R da minha empresa?", "Some tudo o que foi pago a pessoas físicas pelo trabalho nos doze meses da janela: salários, férias, 13º, pró-labore e autônomos informados ao INSS. Acrescente o FGTS e a contribuição patronal recolhidos. Divida pela receita bruta do mesmo período. Uma empresa com R$ 150 mil de folha e R$ 500 mil de receita tem Fator R de 30% e usa o Anexo III. Com R$ 130 mil, teria 26% e usaria o V. Nas apurações de março de 2027 em diante, a janela para um mês antes, de modo que o pagamento feito em fevereiro só conta a partir de abril. O extrato do PGDAS-D mostra o percentual usado em cada mês."),
      ("Posso colocar um familiar na folha para chegar aos 28%?", "Pode contratar quem trabalha de fato, com função, horário, salário compatível e registro. A folha de quem não presta serviço é despesa fictícia, e a correção traz o Anexo V de volta para todos os meses, com multa. Se o familiar já ajuda na empresa sem registro, regularizar tem dois efeitos: conta para o Fator R e evita uma discussão trabalhista no futuro. Antes de contratar, compare o custo total do empregado com a economia projetada. Com receita de R$ 30 mil por mês, a diferença entre as tabelas é de R$ 2.445, e um salário de R$ 3 mil sozinho não chega aos 28%."),
      ("Distribuir menos lucro e mais pró-labore muda o imposto sobre dividendos?", "Muda o ponto de partida. Os 10% na fonte incidem quando a mesma empresa paga à mesma pessoa mais de R$ 50 mil de lucro no mês. Ao transformar parte do lucro em pró-labore, a retirada pode ficar abaixo desse valor. Para quem usa o Fator R em receita pequena, o efeito é nulo, porque a distribuição já fica longe do limite. Em receita de R$ 100 mil por mês, a conta do Fator R piora, e a do dividendo pode melhorar. Há discussão judicial sobre a cobrança para empresas do Simples. Calcule as duas coisas juntas, com o valor retirado por pessoa e por mês."),
      ("A empresa caiu no Anexo V em um mês. Ela fica presa nele?", "Não. A verificação é mensal, e a empresa volta ao Anexo III no primeiro mês em que a soma de doze meses alcançar 28%. O que costuma causar a queda é um pico de receita ou a saída de um empregado. Confira a previsão para os três meses seguintes e veja quanto falta em reais. Se a diferença for pequena, antecipar férias já vencidas ou pagar o pró-labore acumulado, desde que devido, pode resolver. Se a receita mudou de patamar, o ajuste pontual só adia o problema, e é melhor recalcular se o Anexo III ainda compensa."),
      ("O pró-labore precisa ser pago no banco ou basta a contabilidade?", "Precisa ser pago. A Receita definiu que a remuneração conta no mês em que a pessoa recebe, com base nos dados transmitidos pelo eSocial. Transferência da conta da empresa para a do sócio, recibo com o desconto do INSS e guia recolhida formam o conjunto mais simples de explicar. Evite usar a mesma transferência para lucro e pró-labore sem identificar os valores, porque isso abre espaço para a fiscalização reclassificar. Se a empresa ficou meses sem pagar, registre a dívida com o sócio e conte o valor só quando o dinheiro sair. Lançar tudo em dezembro, sem caixa, não produz efeito.")],
 fontes=[], leia=["pro-labore-o-que-e-como-calcular", "reforma-tributaria-simples-nacional-o-que-muda", "lucro-presumido-ou-lucro-real-2027"],
 casos=[("Trabalho sozinho e estou no Anexo V", "Calculamos o pró-labore que leva a 28%, o custo no seu CPF e em quantos meses a mudança se paga com a sua receita.", "Olá! Li o artigo sobre o Fator R. Trabalho sozinho e pago pelo Anexo V."),
  ("Estou perto dos 28% e oscilo", "Montamos o controle mensal da folha e da receita, com aviso antes de o percentual cair e a medida que custa menos em cada mês.", "Olá! Li o artigo sobre o Fator R. Minha empresa oscila entre os Anexos III e V."),
  ("Vou contratar e quero saber o efeito", "Comparamos empregado, prestador e aumento de pró-labore, somando o custo de cada um à mudança de tabela da receita inteira.", "Olá! Li o artigo sobre o Fator R. Vou contratar e quero comparar as opções.")],
 venda=dict(h="R$ 566 por mês foi o ganho real, depois do INSS e do imposto de renda", abre="A consultora ouviu que o imposto cairia pela metade e quase elevou a retirada sem olhar o próprio CPF. O ganho existia, mas era menor e demorava um ano. Quando a guia, a folha e a declaração do sócio são calculadas juntas, a decisão fica clara, inclusive quando a resposta é ficar como está. É isso que fazemos:",
  faz=["calculamos o Fator R dos últimos doze meses e dos próximos seis;", "comparamos a economia no DAS com o INSS e o imposto de renda de cada sócio;", "indicamos o pró-labore, a data do ajuste e o mês em que ele se paga."],
  manda="Envie primeiro o extrato do último DAS e o resumo da folha de doze meses. Depois do contato, marcamos a primeira reunião com a conta pronta para discutir.", prazo=None,
  msg="Olá! Li o artigo sobre o Fator R. Quero saber se compensa aumentar o meu pró-labore."))
TEMA = "simples-nacional-e-regimes"
OUTROS_TEMAS = ["socios-e-sucessao"]
SUBTEMA = "simples-e-mei"
AREA = "consultoria-tributaria"
ANCORA = "Fator R do Simples Nacional"
CONVITE = ("Quer saber se o Fator R compensa para você? Envie a receita e a folha de doze meses, e fazemos a conta.", None)
CAPA = ("consult", lambda c: f'{c._pessoa(300, 330, 1.5)}{c.arrow(470, 320, 640, 320)}{c.coin(840, 320, 122, "28%", fs=84)}')
