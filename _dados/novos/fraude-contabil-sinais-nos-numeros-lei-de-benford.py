# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='fraude-contabil-sinais-nos-numeros-lei-de-benford',
    data='2027-03-02',
    chip=('consult', 'Controles'),
    crumb='Fraude nos números',
    title='Fraude contábil: como identificar os sinais nos números',
    h1='Fraude contábil: que sinais aparecem nos números, e o que a lei de Benford detecta de verdade?',
    desc='Testamos a lei de Benford em 177 mil pagamentos reais. Doze notas falsas em três mil passaram sem alarme. Veja o que o teste mostra e os cinco que vêm antes.',
    alt='Gráfico de barras decrescentes com uma barra fora do padrão sob uma lupa',
    llms='fraude contábil nos números: lei de Benford aplicada a 177.763 pagamentos reais (conjunto corporate.payment, 2010), desvio médio absoluto de 0,0146, simulação com 12, 60, 150 e 300 notas falsas em 3.000, alarme falso de 47%, teste da faixa abaixo da alçada (de 5,4 para 17,4), pagamentos duplicados (2.312 grupos, US$ 6,6 milhões), ACFE 2026, Nigrini (1999), Cerqueti e Lupi (2022), roteiro de cinco testes em planilha.',
    curta='a lei de Benford mostra onde muitos números fogem do padrão natural. Ela não aponta uma nota falsa. No nosso teste com pagamentos reais, doze notas falsas entre três mil não mudaram o resultado, e quase metade das amostras limpas deu alarme. Para empresa média, comece por testes simples: pagamento repetido, valor logo abaixo do limite de aprovação, fornecedor novo sem contrato, lançamento manual no fim do mês e lucro sem caixa.',
    corpo='''
## O experimento
Pegamos 177.763 pagamentos reais de uma divisão de companhia de serviços públicos dos Estados Unidos, feitos em 2010 e publicados para pesquisa (Cinelli, 2018). São US$ 490 milhões. Depois montamos empresas médias fictícias: sorteamos três mil pagamentos dessa base, o volume de um ano de uma empresa com uns doze por dia útil, e escondemos entre eles notas falsas de valor pouco abaixo de cinco mil.

A pergunta era simples. O teste mais famoso contra fraude em números, a lei de Benford, encontraria as notas que nós mesmos plantamos? Repetimos o sorteio quatrocentas vezes.

Com doze notas falsas, o teste não as encontrou. O que fazer no lugar dele custa uma tarde de planilha.

## O que diz a lei de Benford
Em muitas listas de valores, o primeiro algarismo não se distribui por igual. O 1 abre perto de 30% dos números, o 2 abre 18%, e assim por diante até o 9, com menos de 5%. Isso ocorre porque os valores crescem por proporção: uma conta que sobe 10% ao ano passa muito mais tempo entre 1.000 e 2.000 do que entre 8.000 e 9.000.

Quem inventa números tende a espalhá-los ou a repetir os que lhe convêm. No Arizona, em 1993, um gerente público desviou cerca de US$ 2 milhões em 23 cheques, e mais de 90% dos valores começavam por 7, 8 ou 9 (Nigrini, 1999). Os valores se amontoavam pouco antes da casa seguinte.

O teste compara a sua lista com a esperada. A diferença média entre as duas se chama **desvio médio absoluto**. Acima de 0,015, a convenção diz que a lista não segue a lei (Cerqueti; Lupi, 2022).

Há listas em que ele não serve: números sequenciais, preços tabelados, valores com piso ou teto, mensalidades iguais (Nigrini, 1999). Uma escola com trezentos boletos de R$ 1.200 falhará no teste sem fraude nenhuma.

## O que apareceu nos dados
A base inteira ficou com desvio de 0,0146, no limite da conformidade. Olhando os dois primeiros algarismos, o 50 surgiu em 4,1% dos pagamentos, quando se esperava 0,9%. A causa foi fácil de achar: 6.022 pagamentos de exatamente US$ 50. Pode ser uma taxa fixa. O teste apontou uma concentração, e a explicação veio de abrir os documentos.

Agora o experimento. O gráfico mostra em quantos sorteios o teste deu alarme.

GRAF|Gráfico 1 – Doze notas falsas em três mil não mudam o teste de Benford|% dos 400 sorteios com alarme (desvio acima de 0,015)|elaboração própria, com dados de Cinelli (2018). Notas falsas de valor entre 4.700 e 4.990.
: Nenhuma nota falsa = 47 | 47
: 12 notas falsas = 39 | 39 | *
: 60 notas falsas = 21 | 21
: 150 notas falsas = 67 | 67
: 300 notas falsas = 100 | 100

O resultado tem duas leituras ruins. Sem nenhuma fraude, o teste soou em 47% dos sorteios, porque três mil números são poucos para um limite criado com bases grandes. Com doze ou sessenta notas falsas, soou ainda menos vezes, porque as notas começadas por 4 preencheram um algarismo que nessa base aparecia pouco. Ele só acertou sempre com trezentas notas, uma em cada onze pagamentos.

Cerqueti e Lupi (2022) chegaram à mesma crítica por outro caminho: o limite fixo rejeita demais em listas pequenas. Com cem pagamentos do nosso conjunto, 97% dos sorteios limpos dão alarme.

## O teste que encontrou as doze
Trocamos a pergunta. Em vez de olhar todos os números, contamos só os pagamentos entre 4.700 e 4.999, a faixa logo abaixo de um limite de aprovação de cinco mil. Na base limpa, caem ali 5,4 de cada três mil. Com as doze notas falsas, são 17,4, o triplo.

O segundo teste funcionou porque partiu de uma hipótese: quem frauda conhece o limite e fica abaixo dele. O levantamento mundial dos examinadores de fraude aponta o que procurar em seguida. Em 90% dos 2.402 casos houve desvio de bens, com perda mediana de US$ 100 mil. A fraude nas demonstrações, que maquia o balanço, aparece em 6% dos casos e custa US$ 1 milhão (Association of Certified Fraud Examiners, 2026, p. 12 e 22). São problemas distintos, e os sinais também são.

TAB|Oito sinais, o que eles sugerem e como procurar em planilha|elaboração própria, com base em Association of Certified Fraud Examiners (2026) e Nigrini (1999).
| Sinal | O que pode ser | Como procurar |
| Mesmo fornecedor, mesma nota, mesmo valor | Pagamento duplicado | Contar repetições dos três campos |
| Muitos valores logo abaixo da alçada | Compra fatiada, nota falsa | Filtrar de 90% a 100% do limite |
| Fornecedor novo, sem contrato, com valor redondo | Empresa de fachada | Cruzar data de cadastro e primeiro pagamento |
| Conta bancária de fornecedor igual à de empregado | Desvio | Cruzar as duas listas |
| Lançamento manual no último dia do mês | Ajuste de resultado | Filtrar por usuário, data e origem |
| Receita alta em dezembro e devolução em janeiro | Venda antecipada | Comparar os dois meses |
| Lucro cresce e o caixa da operação cai | Receita sem recebimento | Comparar três anos |
| Estoque sobe mais do que a venda | Custo escondido | Dias de estoque por trimestre |

Os quatro primeiros tratam de dinheiro que sai. Os quatro últimos, de balanço que mente. O sócio fora da gestão deve começar por estes, e o dono que aprova pagamentos, por aqueles.

AD

## O duplicado é o mais barato de achar
Na mesma base americana, procuramos pagamentos com fornecedor, nota e valor idênticos. Surgiram 2.312 grupos, com US$ 6,6 milhões a mais do que se cada um tivesse sido pago uma vez. Equivale a 1,4% do total. Uma parte é legítima, como parcelas com o mesmo número de nota, e a base não traz a explicação.

Ainda que só um décimo seja erro, são US$ 660 mil em um ano. Para uma empresa que paga R$ 10 milhões a fornecedores, a mesma proporção daria perto de R$ 13,5 mil. O teste leva minutos, acha tanto fraude quanto descuido, e o valor é fácil de pedir de volta quando a prova está na tela.

Acompanhar os dados de forma contínua está associado a perdas menores: US$ 70 mil contra US$ 150 mil, com descoberta em 9 meses em vez de 16 (Association of Certified Fraud Examiners, 2026, p. 39-41). Empresas que monitoram também têm outros controles, e por isso a diferença não mede só o efeito do teste.

## Onde a estatística para
Nenhum sinal é prova. Um valor repetido pode ser aluguel. Um lançamento no último dia pode ser o fechamento normal. O número diz onde olhar, e o documento diz o que houve. Acusar um empregado com base em planilha expõe a empresa a uma indenização.

Nosso experimento também tem limites. A base é americana, antiga e de uma empresa grande. Uma distribuidora brasileira com preços tabelados terá outra forma de distribuição. Quem quiser usar Benford deve comparar a empresa com ela mesma, mês a mês, e não com a curva teórica. Aí a mudança brusca informa mais do que o limite.

Em listas grandes, a conta muda a favor do teste. Com dezenas de milhares de lançamentos, os alarmes falsos diminuem, e ele ajuda um auditor a escolher a amostra. Para uma empresa de trezentos pagamentos por mês, serve pouco.

## Uma tarde, cinco filtros
Peça ao financeiro a lista de pagamentos dos últimos doze meses, com fornecedor, número da nota, data, valor e quem aprovou. Rode nesta ordem: repetidos; faixa abaixo da alçada; fornecedores criados no ano; lançamentos manuais do último dia de cada mês; conta bancária em comum com empregado.

Separe os vinte maiores achados e peça o documento de cada um a alguém que não participou do pagamento. Se a explicação vier, arquive. Se não vier, preserve os registros antes de qualquer conversa e defina com apoio jurídico o passo seguinte. Caso a dúvida recaia sobre o escritório, veja [quando o contador responde](/artigos/contador-responde-por-fraude-do-cliente/). Quando o problema estiver no balanço, e não nos pagamentos, o caminho é contratar [o tipo certo de auditoria](/artigos/auditoria-obrigatoria-quem-precisa-e-quando-contratar/). E antes de comprar uma empresa, inclua os cinco filtros na verificação, ao lado das [dívidas trabalhistas](/artigos/comprar-empresa-dividas-trabalhistas-de-quem-sao/).
''',
    refs=["ASSOCIATION OF CERTIFIED FRAUD EXAMINERS. **Occupational Fraud 2026**: a report to the nations. Austin: ACFE, 2026. Disponível em: <https://www.acfe.com/en-us/-/media/files/acfe/pdfs/rttn/2026/2026-report-to-the-nations.pdf>. Acesso em: 1 jan. 2027.", "CERQUETI, Roy; LUPI, Claudio. **Severe testing of Benford's law**. arXiv, 2022. (arXiv:2202.05237). Disponível em: <https://arxiv.org/abs/2202.05237>. Acesso em: 1 jan. 2027.", "CINELLI, Carlos. **Benford.analysis**: conjunto de dados corporate.payment. GitHub, [2018]. Disponível em: <https://github.com/carloscinelli/benford.analysis>. Acesso em: 1 jan. 2027.", "NIGRINI, Mark J. I've got your number. **Journal of Accountancy**, maio 1999. Disponível em: <https://www.journalofaccountancy.com/issues/1999/may/nigrini.html>. Acesso em: 1 jan. 2027."],
    pitch='Rodamos os testes na lista de pagamentos da empresa, separamos erro de suspeita e orientamos a apuração sem expor ninguém antes da hora.',
    msg='Olá! Li o artigo sobre sinais de fraude nos números e quero testar os pagamentos da minha empresa.',
    chamada='Você envia a lista de pagamentos de doze meses, e recebe os achados por ordem de valor e o documento a pedir em cada um.',
    faq=[
        ('O que é a lei de Benford?', 'É a observação de que, em muitas listas de números reais, o primeiro algarismo segue uma frequência previsível: o 1 aparece em cerca de 30% dos valores e o 9 em menos de 5%. Vale para pagamentos, vendas, populações e outros dados que variam por várias ordens de grandeza. Auditores a usam para escolher onde olhar, porque números inventados costumam fugir dessa forma. Ela não serve para listas com preço fixo, numeração sequencial ou valores com limite mínimo e máximo. E nunca prova fraude sozinha: indica uma concentração que precisa de explicação em documento.'),
        ('Como identificar fraude contábil no balanço?', 'Compare o lucro com o caixa da operação em três anos seguidos. Se o lucro cresce e o caixa encolhe, procure a causa em três contas: clientes a receber, estoque e despesas lançadas como ativo. Depois veja a receita dos últimos dias de dezembro e as devoluções de janeiro. Peça a lista de lançamentos manuais, com autor e motivo. Por fim, confira se saldos bancários e dívidas batem com extratos enviados pelo próprio banco. Essas verificações não substituem auditoria, mas mostram em poucas horas se ela é necessária e em que conta deve começar.'),
        ('Posso demitir por justa causa quem aparece no teste?', 'Com base só no teste, não. A planilha mostra uma anomalia, e a justa causa exige prova de ato grave daquela pessoa. Primeiro reúna documento, registro de acesso e a versão de quem aprovou e de quem recebeu. Preserve os arquivos originais e limite quem sabe da apuração. Se a prova for suficiente, aja logo, porque a demora pode ser lida como perdão. Se não for, corrija o controle e acompanhe. Uma acusação pública que depois não se confirma pode gerar indenização por dano moral, em valor maior do que a perda investigada.'),
        ('Quantos lançamentos são necessários para usar Benford?', 'Não existe um número oficial, e o nosso teste mostra por quê. Com cem pagamentos reais e nenhuma fraude, 97% dos sorteios passaram do limite usual. Com mil, 56%. Com dez mil, 37%. O limite fixo foi pensado para bases grandes. Abaixo de alguns milhares de valores, prefira filtros diretos, como repetição e faixa abaixo da alçada. Se quiser usar a lei mesmo assim, compare a empresa com o próprio histórico: o perfil deste trimestre contra o dos quatro anteriores. Uma mudança sem explicação comercial merece leitura dos documentos.'),
        ('Quem deve fazer essa verificação na empresa pequena?', 'Alguém que não paga nem aprova. Em empresa com três pessoas no escritório, pode ser o próprio dono, uma vez por trimestre, com a lista exportada direto do banco. O extrato bancário é melhor fonte do que o relatório do sistema, porque quem frauda não consegue alterá-lo. Duas horas bastam para os filtros de repetição e de valor. Se o dono confia em uma única pessoa para pagar, conferir e lançar, esse é o primeiro problema a resolver: separar as três tarefas reduz o risco mais do que qualquer teste feito depois.'),
    ],
    fontes=[],
    leia=['contador-responde-por-fraude-do-cliente', 'auditoria-obrigatoria-quem-precisa-e-quando-contratar', 'comprar-empresa-dividas-trabalhistas-de-quem-sao'],
    casos=[
        ('Desconfio de alguém e não tenho prova', 'Rodamos os filtros sem avisar a equipe, listamos os documentos a pedir e definimos como apurar o caso sem acusação antecipada.', 'Olá! Li o artigo sobre sinais de fraude. Desconfio de desvios e quero apurar com discrição.'),
        ('Sou sócio fora da gestão e o lucro não vira dinheiro', 'Comparamos lucro, caixa, contas a receber e estoque dos últimos três anos e mostramos em qual conta a diferença nasceu.', 'Olá! Li o artigo sobre sinais de fraude. Sou sócio e o lucro não aparece no caixa. Quero entender.'),
        ('Nunca conferi os pagamentos do último ano', 'Procuramos pagamentos repetidos e valores abaixo do limite de aprovação, e ajudamos a recuperar o que foi pago duas vezes.', 'Olá! Li o artigo sobre sinais de fraude. Quero conferir os pagamentos dos últimos doze meses.'),
    ],
    venda={'h': 'Doze notas falsas em 3 mil passaram pelo teste famoso', 'abre': 'A maioria das perdas começa pequena e continua porque ninguém olha a lista inteira. O que encontra o problema é a pergunta certa, feita por quem não participa do pagamento. Nós fazemos essa leitura e tratamos o resultado com reserva:', 'faz': ['aplicamos cinco filtros à lista de pagamentos e ao razão dos últimos doze meses;', 'entregamos os vinte maiores achados, com o documento que esclarece cada um;', 'orientamos a apuração, a recuperação do valor e a mudança de controle.'], 'manda': 'Envie a lista de pagamentos exportada do sistema ou do banco. Nomes de empregados podem ser ocultados no primeiro envio.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre sinais de fraude e quero aplicar os cinco filtros na minha empresa.'},
)
TEMA = 'contabilidade-e-resultados'
OUTROS_TEMAS = []
SUBTEMA = 'contador-e-auditoria'
AREA = 'contabilidade-consultiva-e-financas'
ANCORA = 'Fraude contábil: sinais nos números'
CONVITE = ('Quantos pagamentos a sua empresa fez no último ano? Envie a lista, e procuramos repetidos e valores abaixo do limite.', None)
CAPA = ("consult", lambda c: f'{c._barras(140, 500, [300, 180, 125, 260, 80, 65], {3})}{c.arrow(660, 330, 780, 330)}{c.doc(820, 170, 230, 320, 6)}{c.coin(1090, 430, 70, "!", fs=80)}')
