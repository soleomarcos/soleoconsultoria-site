# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='depreciacao-de-maquinas-quanto-custa-por-mes',
    data='2027-02-19',
    chip=('preco', 'Custos'),
    crumb='Depreciação de máquinas',
    title='Depreciação de máquinas: quanto a sua custa por mês',
    h1='Depreciação de máquinas: quanto a máquina custa por mês, que taxa usar e como isso afeta o imposto?',
    desc='A mesma máquina de R$ 240 mil custa R$ 2.000 por mês para o fisco, R$ 2.500 para o preço e R$ 5.328 com o juro. Veja a taxa por tipo de bem e a conta.',
    alt='Engrenagem de máquina, calendário mensal e pilhas de moedas que diminuem',
    llms='depreciação de máquinas: taxa fiscal de 10% ao ano para a maioria das máquinas (IN RFB 1.700, Anexo III), cota por uso com valor residual, custo por hora, acelerada por turnos 1,5 e 2,0 (RIR, art. 323), bem usado (art. 322), limite e ajuste no Lalur (arts. 317, 320 e 321), fim do incentivo da Lei 14.871 para bens adquiridos após 31/12/2025, comparação com os 100% dos Estados Unidos, Zwick e Mahon (2017).',
    curta='use duas taxas. Para o imposto, a da Receita Federal: 10% ao ano na maioria das máquinas, e ela só reduz tributo no Lucro Real. Para o preço, a do uso: o valor da compra menos o de revenda, dividido pelos meses em que a máquina vai trabalhar. Numa máquina de R$ 240 mil, isso dá R$ 2.000 no primeiro critério e R$ 2.500 no segundo, antes do juro.',
    corpo='''
## Três respostas para a mesma máquina
Uma metalúrgica comprou um centro de usinagem por R$ 240 mil, já sem o crédito dos tributos. Pretende usá-lo por seis anos e revendê-lo por R$ 60 mil. Três pessoas calcularam o custo mensal. O contador disse R$ 2.000. O gerente de produção, R$ 2.500. O dono, que acabou de ver a tabela nova do fabricante, falou em R$ 3.194.

Os três acertaram, porque responderam a perguntas diferentes.

**Depreciação** é a parte do valor do bem que se consome em cada período. O que muda entre as respostas é o valor de partida, o prazo e o motivo da conta.

TAB|Quanto custa por mês a máquina de R$ 240 mil|elaboração própria; taxa fiscal do Anexo III da Instrução Normativa 1.700 (Brasil, 2017).
| Pergunta | Conta | Por mês |
| Quanto o imposto aceita | 10% ao ano sobre R$ 240 mil | R$ 2.000 |
| Quanto o uso consome | (240 mil - 60 mil) / 72 meses | R$ 2.500 |
| Quanto guardar para comprar outra | (290 mil - 60 mil) / 72 meses | R$ 3.194 |
| Quanto pôr no preço | uso de R$ 2.500 mais juro de R$ 2.828 | R$ 5.328 |

## A taxa que a Receita aceita
A cota fiscal parte do custo de compra e do prazo de vida útil que a Receita publica para cada tipo de bem. Os mais comuns em empresa pequena e média são estes (Brasil, 2017):

- máquinas para metal, madeira, plástico, costura e embalagem, e empilhadeiras: 10 anos, 10% ao ano;
- móveis e instalações: 10 anos, 10%;
- computadores e automóveis: 5 anos, 20%;
- caminhões e máquinas de terraplenagem: 4 anos, 25%;
- edificações: 25 anos, 4%. Terreno não se deprecia.

A contagem começa quando o bem é instalado ou posto em serviço, e a soma das cotas não passa do custo (Brasil, 2018, art. 317). Bem de até R$ 1.200, ou com vida útil de até um ano, pode ir direto para despesa (art. 313).

Duas situações mudam a taxa. **Máquina usada** segue o maior de dois prazos: metade da vida útil da nova ou o que resta dela desde a primeira instalação (art. 322). Um torno com quatro anos de uso tem seis pela frente, e seis é mais do que cinco. A taxa sobe para 16,67% ao ano. **Mais de um turno** acelera a cota: multiplica-se por 1,5 com dois turnos de oito horas e por 2 com três (art. 323).

## Quanto de imposto ela economiza
Só no Lucro Real a depreciação diminui o lucro tributável. Com alíquota somada de 34%, que inclui o adicional do imposto de renda, a cota anual de R$ 24 mil reduz IRPJ e CSLL em R$ 8.160. Em dois turnos, a cota vai a R$ 36 mil, e a redução, a R$ 12.240. Em três, R$ 16.320. Empresa com lucro de até R$ 20 mil por mês não paga o adicional, e o percentual cai para 24%.

O total economizado em toda a vida da máquina é sempre o mesmo. O turno extra antecipa o benefício, sem aumentá-lo.

No Lucro Presumido e no Simples, o imposto é calculado sobre a receita. A cota entra na contabilidade e não muda a guia. Ela reaparece no Presumido quando a máquina é vendida: o ganho tributado é o preço menos o valor que restou nos livros. Comparar os regimes antes de uma compra grande está em [Presumido ou Real](/artigos/lucro-presumido-ou-lucro-real-2027/).

E se a contabilidade usa R$ 2.500, e o fisco aceita R$ 2.000? A empresa registra os R$ 30 mil anuais no resultado e soma R$ 6 mil de volta na apuração do Lucro Real. Na situação contrária, quando a cota contábil é menor do que a fiscal, a diferença pode ser excluída (art. 321). Taxa maior do que a oficial também é aceita, com prova de que o bem dura menos (art. 320, § 1º).

## O que entra no preço da peça
O custo por hora é o que interessa a quem faz orçamento. Com 130 horas produtivas por mês, os R$ 2.500 dão R$ 19 por hora.

Falta o dinheiro empatado. Em média, a máquina prende R$ 150 mil ao longo dos seis anos, ponto médio entre a compra e a revenda. Ao juro de 25,12% ao ano, taxa média do capital de giro em novembro de 2026 (Banco Central do Brasil, 2026), são R$ 2.828 por mês. Um financiamento de máquinas costuma custar menos, e nesse caso use a taxa do contrato.

GRAF|Gráfico 1 – A hora parada pesa mais do que a taxa escolhida|Custo da máquina por hora trabalhada, em R$|elaboração própria, com os valores do exemplo.
: Só depreciação fiscal, 130 horas = 19 | 15
: Depreciação pelo uso, 130 horas = 23 | 19
: Uso mais juro, 130 horas = 50 | 41 | *
: Uso mais juro, 65 horas = 100 | 82

A diferença entre usar a taxa fiscal e a do uso é de R$ 4 por hora. A diferença entre ocupar a máquina 130 ou 65 horas é de R$ 41. Quem discute se a taxa é de 10% ou 12% e não mede as horas paradas está olhando para a parcela menor.

AD

## O incentivo que acabou no Brasil e ficou permanente nos Estados Unidos
A Lei 14.871 permitiu deduzir metade do valor de máquinas novas no ano da instalação e a outra metade no seguinte, para setores definidos em decreto. O benefício alcança bens adquiridos até 31 de dezembro de 2025 (Brasil, 2024). Quem comprou depois segue a tabela comum. Anúncio de fornecedor que ainda prometa essa dedução para compra de 2027 deve ser conferido com o contador.

Nos Estados Unidos, a dedução de 100% no primeiro ano ficou permanente para bens adquiridos depois de 19 de janeiro de 2025 (Estados Unidos, 2026). Um estudo com mais de 120 mil empresas americanas mediu o efeito de regras parecidas: o investimento nos bens beneficiados cresceu 10,4% entre 2001 e 2004 e 16,9% entre 2008 e 2010, e as empresas pequenas reagiram 95% mais do que as grandes (Zwick; Mahon, 2017). O resultado não se transfere direto. Lá, a dedução alcança boa parte das pequenas empresas. Aqui, quem está no Simples ou no Presumido não deduz nada, e para essas o incentivo que existe é o crédito de CBS e IBS na compra (Brasil, 2025, art. 108), quando a empresa apura os tributos pelo regime regular.

## Quando os R$ 2.500 estão errados
O valor depende de duas previsões: seis anos e R$ 60 mil. Se a máquina durar dez anos e não valer nada no fim, o custo cai para R$ 2.000. Se um modelo novo a tornar lenta em quatro anos, com revenda de R$ 40 mil, sobe para R$ 4.167. Equipamento eletrônico envelhece pela tecnologia. Prensa e torno envelhecem pelo uso, e para eles faz mais sentido ratear por hora ou por peça.

A cota também não paga a máquina seguinte sozinha. Ela é um registro, e o dinheiro só existe se alguém o separar.

## Antes do próximo orçamento
Pegue a nota de compra de cada máquina e procure um anúncio de revenda do mesmo modelo com a idade que a sua terá no fim do uso. Com os dois valores, calcule a cota. Divida pelas horas que ela trabalhou de fato nos últimos três meses.

Depois peça ao contador a ficha do imobilizado e confira três pontos: a data de início, os turnos e as máquinas que já saíram e continuam na lista. Se a empresa está no Lucro Real e trabalha em dois turnos sem usar o multiplicador, há dedução a aproveitar. Leve o custo por hora para a [tabela de preços](/artigos/como-precificar-com-cbs-e-ibs/), e decida a próxima compra com a taxa de [custo de capital](/artigos/custo-de-capital-empresa-fechada-que-taxa-usar/).
''',
    refs=["BANCO CENTRAL DO BRASIL. **Sistema Gerenciador de Séries Temporais**: Selic (série 432) e juros de capital de giro até 365 dias (série 20722), nov. 2026. Brasília, DF, 2026. Disponível em: <https://api.bcb.gov.br/dados/serie/bcdata.sgs.20722/dados/ultimos/12?formato=json>. Acesso em: 1 jan. 2027.", "BRASIL. **Decreto nº 9.580, de 22 de novembro de 2018**. Regulamenta o imposto sobre a renda. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/decreto/D9580.htm>. Acesso em: 1 jan. 2027.", "BRASIL. Receita Federal. **Instrução Normativa RFB nº 1.700, de 14 de março de 2017**. Anexo III: taxas anuais de depreciação. Brasília, DF, 2017. Disponível em: <https://www.normaslegais.com.br/legislacao/anexoIII-in-rfb-1700-2017.htm>. Acesso em: 1 jan. 2027.", "BRASIL. **Lei Complementar nº 214, de 16 de janeiro de 2025**. Institui o IBS, a CBS e o Imposto Seletivo. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm>. Acesso em: 1 jan. 2027.", "BRASIL. **Lei nº 14.871, de 28 de maio de 2024**. Autoriza a concessão de quotas diferenciadas de depreciação acelerada. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2024/lei/L14871.htm>. Acesso em: 1 jan. 2027.", "ESTADOS UNIDOS. Internal Revenue Service. **Treasury, IRS issue guidance on the additional first year depreciation deduction amended as part of the One, Big, Beautiful Bill**. Washington, DC, 14 jan. 2026. Disponível em: <https://www.irs.gov/newsroom/treasury-irs-issue-guidance-on-the-additional-first-year-depreciation-deduction-amended-as-part-of-the-one-big-beautiful-bill>. Acesso em: 1 jan. 2027.", "ZWICK, Eric; MAHON, James. Tax policy and heterogeneous investment behavior. **American Economic Review**, v. 107, n. 1, p. 217-248, 2017. Disponível em: <https://www.nber.org/papers/w21876>. Acesso em: 1 jan. 2027."],
    pitch='Calculamos o custo por hora de cada máquina, revisamos as taxas do imobilizado e mostramos o efeito no imposto e no preço.',
    msg='Olá! Li o artigo sobre depreciação de máquinas e quero calcular o custo por hora das minhas.',
    chamada='Você envia a lista de máquinas com data e valor de compra, e recebe a cota fiscal, a do uso e o custo por hora.',
    faq=[
        ('Qual é a taxa de depreciação de máquinas e equipamentos?', 'Para a maioria das máquinas industriais, a Receita Federal usa vida útil de dez anos, ou 10% ao ano, o que dá 0,83% ao mês sobre o custo. Há exceções: máquinas de terraplenagem e caminhões têm quatro anos e 25%, e computadores têm cinco anos e 20%. A lista é organizada pelo código NCM, que aparece na nota de compra. Procure o código da sua máquina em vez de usar o grupo genérico. A taxa fiscal serve para o imposto. Para formar preço e fazer o balanço, estime o tempo de uso na sua empresa e o valor de revenda.'),
        ('Empresa do Simples precisa registrar depreciação?', 'O registro não muda o valor do DAS, que é calculado sobre a receita, mas continua útil e faz parte da contabilidade regular. Sem ele, o lucro do balanço aparece maior do que é, e a empresa pode distribuir dinheiro que precisará para trocar a máquina. O valor nos livros também conta na venda do bem, quando se apura o ganho. E o banco, ao analisar crédito, compara o imobilizado com a idade dos equipamentos. Se a empresa mudar para o Lucro Real, a depreciação dos anos anteriores já estará consumida, mesmo sem ter reduzido imposto na época.'),
        ('Quando a máquina já está totalmente depreciada, ela custa zero?', 'Nos livros, sim. No preço, não. A máquina quitada e depreciada continua ocupando espaço, gastando manutenção e, um dia, precisará ser substituída. Quem tira essa parcela do orçamento passa a cobrar menos e chega à troca sem dinheiro. Use então o valor de revenda atual no lugar do custo de compra. Se ela vale R$ 50 mil hoje e valerá R$ 20 mil em três anos, consome R$ 833 por mês. Para o imposto, a dedução acabou, porque o total das cotas não pode passar do custo. Reformas que aumentem a vida útil podem abrir nova cota.'),
        ('Posso depreciar máquina comprada de segunda mão?', 'Pode, e em prazo menor. A regra manda comparar a metade da vida útil da máquina nova com o tempo que falta desde a primeira instalação, e usar o maior dos dois. Para máquina de dez anos comprada com oito de uso, restam dois, e metade da vida útil é cinco: valem cinco anos, ou 20% ao ano. O difícil é provar a data da primeira instalação. Peça a nota original, o manual com número de série ou uma declaração do vendedor, e guarde junto com a sua nota. O custo inclui frete, seguro e montagem.'),
        ('O leasing ou aluguel da máquina entra como depreciação?', 'No aluguel comum, não: a empresa paga pelo uso e registra a despesa do mês. No arrendamento com opção de compra, a resposta depende do contrato e da norma contábil que a empresa segue, e o tratamento no imposto é diferente do que aparece no balanço. Para decidir entre comprar e alugar, compare o aluguel com a soma de depreciação pelo uso, juro, manutenção e seguro, pelas mesmas horas. No exemplo do texto, comprar custa R$ 5.328 por mês antes de manutenção. Um aluguel abaixo disso, com manutenção incluída, merece ser estudado, sobretudo se a máquina ficaria parada parte do mês.'),
    ],
    fontes=[],
    leia=['lucro-presumido-ou-lucro-real-2027', 'como-precificar-com-cbs-e-ibs', 'custo-de-capital-empresa-fechada-que-taxa-usar'],
    casos=[
        ('Meu orçamento não inclui a máquina', 'Calculamos o custo por hora de cada equipamento, com uso, juro e horas paradas, e refazemos a tabela de preços.', 'Olá! Li o artigo sobre depreciação. Meu preço não inclui o custo da máquina e quero corrigir.'),
        ('Trabalho em dois turnos no Lucro Real', 'Revisamos o imobilizado, aplicamos o multiplicador permitido e medimos a diferença no imposto dos períodos que ainda podem ser corrigidos.', 'Olá! Li o artigo sobre depreciação. Trabalho em mais de um turno no Lucro Real e quero revisar as cotas.'),
        ('Vou trocar ou vender uma máquina', 'Conferimos o valor que resta nos livros, o ganho tributado na venda e o crédito na compra da nova, antes de você assinar.', 'Olá! Li o artigo sobre depreciação. Vou vender uma máquina e quero saber o imposto e a melhor data.'),
    ],
    venda={'h': 'O fisco aceita R$ 15 por hora, e a máquina custa R$ 41', 'abre': 'Quem forma preço com a taxa do fisco cobra menos do que a máquina consome. A diferença só aparece no dia da troca, quando falta dinheiro. Nós levantamos o custo verdadeiro e o levamos ao orçamento:', 'faz': ['calculamos a cota pelo uso e o custo por hora de cada máquina;', 'revisamos taxas, turnos e baixas na ficha do imobilizado;', 'comparamos comprar, alugar ou manter, com o efeito no imposto.'], 'manda': 'Envie a lista de máquinas, com data e valor de compra e as horas trabalhadas no último trimestre. Respondemos com o custo por hora.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre depreciação de máquinas e quero o custo por hora dos meus equipamentos.'},
)
TEMA = 'contabilidade-e-resultados'
OUTROS_TEMAS = []
SUBTEMA = 'custos-e-estoque'
AREA = 'contabilidade-consultiva-e-financas'
ANCORA = 'Quanto a máquina custa por mês'
CONVITE = ('Quanto custa a hora da sua máquina? Envie a nota de compra e as horas do último trimestre, e calculamos.', None)
CAPA = ("preco", lambda c: f'{c._cal(170, 170, "ANOS", "6")}{c.arrow(480, 330, 640, 330)}{c._pilha(760, 510, 9, c.GOLD)}{c._pilha(920, 510, 6, c.GOLD)}{c._pilha(1080, 510, 2, c.CREAM)}')
