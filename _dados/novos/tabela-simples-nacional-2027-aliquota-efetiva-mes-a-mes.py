# -*- coding: utf-8 -*-
# contas: mapa_mil/B036/contas.py, bloco 8. Receita de 2026: 11 x 55 mil + 75 mil = 680 mil; 2027: 80 mil por mês, Anexo III
ARTIGO = dict(slug="tabela-simples-nacional-2027-aliquota-efetiva-mes-a-mes", data="2027-02-03", chip=("credito", "Tributário"), crumb="Tabela do Simples 2027",
 title="Tabela do Simples Nacional 2027: alíquota efetiva mês a mês",
 h1="Como usar a tabela do Simples Nacional e calcular a alíquota de cada mês?",
 desc="Tabela dos Anexos I, II, III e V, a fórmula com exemplo de janeiro a maio de 2027 e o motivo de março repetir a base de fevereiro.",
 alt="Tabela de faixas ao lado de uma curva que sobe",
 llms="Tabela do Simples Nacional 2027 com alíquota nominal e parcela a deduzir dos Anexos I, II, III e V; fórmula da alíquota efetiva; exemplo mensal de janeiro a maio de 2027; receita acumulada deslocada em um mês a partir de março, com a mesma base de fevereiro; custo marginal de uma venda extra igual à alíquota nominal da faixa.",
 curta="some a receita dos doze meses anteriores, multiplique pela alíquota da faixa, subtraia a parcela a deduzir e divida pela mesma receita. O resultado é o percentual que se aplica à venda do mês. A partir de março de 2027, a soma passa a parar um mês antes, e por isso fevereiro e março usam a mesma base.",
 corpo="""
## A clínica que passou de faixa e esperava um susto
Uma clínica de fisioterapia faturou R$ 680 mil em 2026 e começou 2027 com R$ 80 mil por mês. A tabela diz 13,5% até R$ 720 mil e 16% acima disso. A sócia viu a linha seguinte e pensou em segurar notas para não mudar de faixa.

O percentual que sai na guia é menor do que os dois. Como se chega a ele, o que muda em março e quanto custa, de fato, vender um pouco mais? A resposta serve para conferir o DAS, formar preço e saber quando vale recusar um serviço.

## Três números que a tabela mistura
A receita acumulada, chamada RBT12, é a soma do faturamento de doze meses. Ela escolhe a linha da tabela.

A alíquota nominal é o percentual impresso naquela linha. Sozinha, assusta e não é cobrada. A alíquota efetiva é a que se aplica à venda do mês, depois de usar a parcela a deduzir, um valor fixo que corrige a passagem de uma faixa para outra.

O anexo depende da atividade: I para comércio, II para indústria, III para boa parte dos serviços e V para serviços técnicos com folha pequena. Clínicas como a do exemplo usam o III quando a folha, com pró-labore, alcança 28% da receita, e o V quando não alcança. O Anexo IV, de advocacia, limpeza e obras, tem cálculo próprio, com o INSS fora da guia.

## A tabela que vale e a data em que ela muda
TAB|Alíquota nominal e parcela a deduzir por faixa de receita em doze meses|Lei Complementar 123/2006, Anexos I, II, III e V.
| Receita em 12 meses | I, comércio | II, indústria | III, serviços | V, serviços |
| Até R$ 180 mil | 4,00% | 4,50% | 6,00% | 15,50% |
| Até R$ 360 mil | 7,30% − 5.940 | 7,80% − 5.940 | 11,20% − 9.360 | 18,00% − 4.500 |
| Até R$ 720 mil | 9,50% − 13.860 | 10,00% − 13.860 | 13,50% − 17.640 | 19,50% − 9.900 |
| Até R$ 1,8 milhão | 10,70% − 22.500 | 11,20% − 22.500 | 16,00% − 35.640 | 20,50% − 17.100 |
| Até R$ 3,6 milhões | 14,30% − 87.300 | 14,70% − 85.500 | 21,00% − 125.640 | 23,00% − 62.100 |
| Até R$ 4,8 milhões | 19,00% − 378.000 | 30,00% − 720.000 | 33,00% − 648.000 | 30,50% − 540.000 |

A Tabela 1 vale para janeiro e fevereiro (Receita Federal do Brasil, 2026). Em 1º de março, os percentuais das cinco primeiras faixas e todas as parcelas a deduzir continuam iguais, e a última faixa perde 0,1 ponto. O que muda é a divisão interna, porque CBS e IBS entram no lugar de PIS e Cofins (Brasil, 2025, art. 517). A indústria, com poucas exceções, passa a usar o Anexo I.

A outra mudança está na soma. Até fevereiro, a RBT12 junta os doze meses anteriores ao da venda. De março em diante, junta os doze meses que terminam um mês antes disso (Brasil, 2006, art. 18, § 1º). O intervalo dá tempo de fechar a receita antes de o percentual aparecer na nota, já que o cliente empresa precisa conhecer o crédito.

## De janeiro a maio, com a fórmula aberta
Em janeiro, a clínica tem RBT12 de R$ 680 mil. A conta é 680.000 × 13,5% = 91.800. Subtraindo 17.640, restam 74.160, que divididos por 680.000 dão 10,91%.

TAB|Alíquota efetiva da clínica, com R$ 80 mil de receita por mês|elaboração própria, com o Anexo III.
| Mês da venda | Meses somados | RBT12 | Alíquota efetiva | DAS |
| Janeiro | jan. a dez. de 2026 | R$ 680 mil | 10,91% | R$ 8.725 |
| Fevereiro | fev. de 2026 a jan. de 2027 | R$ 705 mil | 11,00% | R$ 8.798 |
| Março | fev. de 2026 a jan. de 2027 | R$ 705 mil | 11,00% | R$ 8.798 |
| Abril | mar. de 2026 a fev. de 2027 | R$ 730 mil | 11,12% | R$ 8.894 |
| Maio | abr. de 2026 a mar. de 2027 | R$ 755 mil | 11,28% | R$ 9.024 |

Fevereiro e março repetem a base na Tabela 2, efeito da troca de regra. Em abril a clínica entra na faixa de 16%, e a guia aumenta R$ 96. A parcela a deduzir maior absorve quase toda a diferença entre as duas linhas.

{grafico}

AD

## Quanto custa vender mais R$ 10 mil
O Gráfico 1 mostra que a curva sobe sem degraus. Subir devagar também tem preço, e ele não está na guia do mês.

Tome uma empresa do Anexo III com R$ 100 mil por mês, R$ 1,2 milhão no ano e alíquota efetiva de 13,03%. Um contrato extra de R$ 10 mil paga R$ 1.303 agora. Ele também entra na RBT12 e aumenta um pouco a alíquota de cada uma das doze guias seguintes, o que soma perto de R$ 295. O custo total chega a R$ 1.600, ou 16% do contrato, igual à alíquota nominal da faixa.

Para formar o preço de um serviço adicional, portanto, o percentual da linha da tabela é a referência mais segura. Usar 13% faz a margem parecer maior do que será.

Três situações mudam essa leitura. Se a receita do ano está caindo, a base antiga mantém a alíquota alta por meses, e o DAS pesa justamente na baixa. Se a folha cai abaixo de 28% da receita, a clínica troca o Anexo III pelo V, e a alíquota de janeiro passaria de 10,91% para 18,04%. E acima de R$ 3,6 milhões, ICMS, ISS e IBS saem da guia, com cálculo à parte.

Segurar nota nunca compensa pela tabela. A passagem de faixa não gera salto, e a nota emitida fora da data cria um problema que não existia. A empresa nova usa outra base, explicada em [limite do primeiro ano](/artigos/limite-do-simples-nacional-primeiro-ano-empresa-nova/).

## Outra tabela, e o erro que se repete em qualquer país
A África do Sul tem um imposto simplificado sobre a receita da microempresa. No ano fiscal que termina em fevereiro de 2027, os primeiros 600 mil rands não pagam, e as faixas seguintes cobram 1%, 2% e 3% só sobre o que excede cada limite (África do Sul, 2026). O desenho torna o custo da venda extra visível na própria tabela. As alíquotas não se comparam com as nossas, porque lá o regime não embute o imposto sobre consumo nem o equivalente ao INSS da empresa.

Confundir a média com o custo da próxima venda é comum. Um experimento sobre o imposto de renda americano estimou que 43% das pessoas aplicam a alíquota média como se valesse para a renda adicional (Rees-Jones; Taubinsky, 2020). Lemos o resumo. O estudo trata de pessoas, e não de empresas, mas descreve a mesma conta que faz um orçamento parecer melhor do que é.

## Uma planilha de cinco colunas
Na clínica, mudar de faixa custou R$ 96. O contrato extra custa a alíquota nominal, e não a efetiva.

Monte uma planilha com mês, receita, RBT12, alíquota efetiva e DAS, e compare com a guia antes do dia 20. A partir de março, confirme se o sistema usou a base deslocada. Diferença maior do que centavos indica anexo errado, receita sem separação ou mês esquecido. Perto de R$ 2,1 milhões por ano, a alíquota efetiva do Anexo III chega a 15%. A partir daí, compare os regimes no artigo sobre [sair do Simples](/artigos/sair-do-simples-nacional-2027-prazo/), e reveja a [formação de preço](/artigos/como-precificar-com-cbs-e-ibs/).
""",
 graficos=[{"titulo": "Alíquota efetiva conforme a receita em doze meses", "sub": "Em %, para os Anexos I e III", "x": "Receita em doze meses, em R$ mil", "eixo_x": [0, 720, 1440, 2160, 2880, 3600], "eixo_y": [0, 5, 10, 15, 20], "rot": ("R$ {} mil", "{}%"),
  "fonte": "elaboração própria, com as tabelas da LC 123/2006.", "esq": 50,
  "linhas": [("Anexo I, comércio", "r", [(90, 4), (180, 4), (270, 5.1), (360, 5.65), (540, 6.93), (720, 7.58), (1200, 8.83), (1800, 9.45), (2400, 10.66), (3000, 11.39), (3600, 11.88)], [(1200, 8.83, (4, 24, "start"))]),
   ("Anexo III, serviços", "l", [(90, 6), (180, 6), (270, 7.73), (360, 8.6), (540, 10.23), (720, 11.05), (1200, 13.03), (1800, 14.02), (2400, 15.77), (3000, 16.81), (3600, 17.51)], [(1200, 13.03, (-6, -12, "end"))])]}],
 refs=["ÁFRICA DO SUL. South African Revenue Service. **Turnover tax**: 2027 tax year. Pretória, 2026. Disponível em: <https://www.sars.gov.za/tax-rates/turnover-tax/>. Acesso em: 31 dez. 2026.","BRASIL. **Lei Complementar nº 123, de 14 de dezembro de 2006**. Institui o Estatuto Nacional da Microempresa e da Empresa de Pequeno Porte. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm>. Acesso em: 31 dez. 2026.","BRASIL. **Lei Complementar nº 214, de 16 de janeiro de 2025**. Institui o IBS, a CBS e o Imposto Seletivo. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm>. Acesso em: 31 dez. 2026.","RECEITA FEDERAL DO BRASIL. **Simples Nacional**: mudanças na tributação decorrentes da Reforma Tributária ficam para março de 2027. Brasília, DF, 30 dez. 2026. Disponível em: <https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/dezembro/simples-nacional-mudancas-na-tributacao-decorrentes-da-reforma-tributaria-ficam-para-marco-de-2027>. Acesso em: 31 dez. 2026.","REES-JONES, A.; TAUBINSKY, D. Measuring “schmeduling”. **The Review of Economic Studies**, v. 87, n. 5, p. 2399-2438, 2020. Resumo disponível em: <https://econpapers.repec.org/RePEc:oup:restud:v:87:y:2020:i:5:p:2399-2438.>. Acesso em: 31 dez. 2026."], pitch="", msg="", chamada="",
 faq=[("Qual anexo se aplica à minha empresa?", "O anexo depende do que foi vendido, e uma empresa pode usar mais de um no mesmo mês. Revenda de mercadoria vai para o Anexo I. Produção própria fica no II até fevereiro de 2027 e passa em regra ao I em março. Manutenção, transporte municipal, escola, agência de viagens e contabilidade usam o III. Advocacia, limpeza, vigilância e construção usam o IV. Consultoria, engenharia, publicidade, tecnologia e várias áreas da saúde alternam entre o III e o V, conforme a folha. Consulte o CNAE como indício e confirme pela atividade real descrita na nota. Se a empresa tem dois tipos de receita, cada um recebe a alíquota do seu anexo, calculada com a mesma RBT12."),
      ("Os 28% da folha são calculados sobre quais meses?", "Sobre doze meses de folha, com salários, pró-labore, contribuição patronal e FGTS, divididos pela receita do mesmo período. Se o resultado é igual ou maior que 28%, usa-se o Anexo III. Abaixo, o V. A verificação é mensal, e a empresa pode alternar de tabela durante o ano. Na clínica do exemplo, 28% de R$ 680 mil equivalem a R$ 190.400 de folha em doze meses. Quem está perto do limite deve acompanhar o percentual com antecedência, porque aumentar o pró-labore só em dezembro muda pouco uma soma de doze meses. O aumento também gera INSS e imposto de renda para o sócio, custo que precisa entrar na comparação."),
      ("Por que março repete a base de fevereiro?", "Porque a regra da soma mudou de um mês para o outro. Em fevereiro, somam-se os doze meses anteriores a fevereiro. Em março, passa a valer a soma dos doze meses anteriores ao mês que antecede a venda, isto é, anteriores a fevereiro também. As duas contas chegam ao mesmo intervalo, de fevereiro de 2026 a janeiro de 2027. Para quem cresce, a mudança adia por um mês cada aumento de alíquota. Para quem encolhe, adia a redução. Verifique se o programa de gestão foi atualizado, principalmente quando ele calcula preço ou crédito do cliente na nota. A guia oficial fará o cálculo certo, e o sistema da empresa pode não fazer."),
      ("A venda feita em dezembro e recebida em janeiro entra em qual mês?", "Entra em dezembro. Desde 1º de janeiro de 2027, o Simples apura a receita pela data da venda, sem a opção de tributar pelo recebimento. Para quem usava o caixa em 2026, o que ficou por receber em 31 de dezembro foi somado à apuração daquele mês. O efeito aparece duas vezes: na guia de dezembro, mais alta, e na RBT12 de 2027, que inclui o valor por doze meses. Confira se nenhuma venda foi contada em dobro, uma vez na emissão e outra no recebimento. Empresas com prazo longo precisam de reserva, porque o imposto passa a vencer antes de o cliente pagar."),
      ("O valor da guia veio diferente da minha conta. O que verificar?", "Comece pela RBT12, que aparece no extrato da apuração. Um mês retificado, ou a receita de uma filial, altera a base. Depois, veja se há mais de um anexo no mês e se alguma receita foi marcada com retenção de ISS, substituição tributária ou exportação, situações que reduzem o percentual. Confira também a folha informada, porque ela decide entre o III e o V. Se tudo coincide e ainda há diferença, olhe a data do pagamento: guia vencida inclui multa e juros. Guarde o extrato de cada mês com a planilha. Quando aparece um erro antigo, ele permite descobrir em que mês começou e quanto retificar.")],
 fontes=[], leia=["reforma-tributaria-simples-nacional-o-que-muda", "sair-do-simples-nacional-2027-prazo", "como-precificar-com-cbs-e-ibs"],
 casos=[("Quero conferir o meu DAS", "Refazemos seis meses de apuração com a sua receita e a sua folha, comparamos com as guias pagas e apontamos a origem de cada diferença.", "Olá! Li o artigo sobre a tabela do Simples. Quero conferir o meu DAS."),
  ("Estou crescendo e vou mudar de faixa", "Projetamos doze meses de alíquota, calculamos o custo de cada venda adicional e ajustamos o preço antes de assinar contratos novos.", "Olá! Li o artigo sobre a tabela do Simples. Estou perto de mudar de faixa."),
  ("Não sei se uso o Anexo III ou o V", "Medimos a relação entre folha e receita, comparamos as duas tabelas e calculamos se ajustar o pró-labore compensa depois do INSS e do imposto do sócio.", "Olá! Li o artigo sobre a tabela do Simples. Tenho dúvida entre o Anexo III e o V.")],
 venda=dict(h="R$ 96 foi o custo de mudar de faixa na clínica do exemplo", abre="A sócia pensava em segurar notas por causa de uma diferença menor do que uma consulta. O que pesava era outra coisa, o preço dos contratos novos, calculado com a alíquota média. Quando receita, folha e preço são vistos juntos, a tabela passa a orientar a venda. É essa leitura que fazemos:",
  faz=["projetamos a alíquota dos próximos doze meses com a regra que começa em março;", "calculamos o custo de cada venda adicional e revisamos a tabela de preços;", "conferimos anexo, folha e receitas separadas nas últimas guias."],
  manda="Envie primeiro o extrato da última apuração e a folha de doze meses. Depois do contato, marcamos a primeira reunião com a projeção de alíquota.", prazo="A nova forma de somar a receita começa nas vendas de 1º de março de 2027.",
  msg="Olá! Li o artigo sobre a tabela do Simples Nacional. Quero conferir a alíquota da minha empresa."))
TEMA = "simples-nacional-e-regimes"
OUTROS_TEMAS = ["preco-e-margem"]
SUBTEMA = "simples-e-mei"
AREA = "consultoria-tributaria"
ANCORA = "tabela do Simples Nacional 2027"
CONVITE = ("Quer saber a alíquota dos próximos meses? Envie a última apuração, e fazemos a projeção.", None)
CAPA = ("preco", lambda c: f'{c._barras(170, 490, [90, 130, 170, 215, 265, 320], {5}, 62, 18)}{c.coin(880, 320, 120, "%", fs=120)}')
