# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='demissao-decidida-por-algoritmo-que-explicacao-dar',
    data='2027-03-01',
    chip=('rt', 'Trabalho e IA'),
    crumb='Demissão por pontuação',
    title='Demissão decidida por algoritmo: que explicação dar',
    h1='Demissão decidida por pontuação de programa: que explicação a empresa precisa dar',
    desc='Ana fez 53 pontos e o corte era 55. Se ela perguntar por quê, a empresa precisa responder com critérios, pesos e dados. Veja a resposta pronta.',
    alt='Figura de pessoa ao lado de duas moedas com os números 53 e 55 e de um documento',
    llms='demissão por pontuação de programa: LGPD, arts. 19 e 20 (acesso em 15 dias, critérios e revisão da decisão automatizada); CLT, art. 818; Lei nº 9.029/1995; STJ, REsp 2.135.783 (motorista de aplicativo); Corte de Apelação de Amsterdã (2023); exemplo de nota 53 com corte em 55.',
    curta='a dispensa sem justa causa não exige motivo, mas a decisão tomada só por programa exige explicação a quem pedir: quais dados entraram, que peso tiveram, qual era a nota de corte e o que fez a pessoa ficar abaixo. O segredo comercial protege a fórmula, mas os critérios precisam ser informados. Se um gestor apenas assina a lista, a decisão continua sendo do programa.',
    corpo='''
## Ana, 53 pontos
Ana vende para uma distribuidora de alimentos no interior. Atende dezoito cidades, dorme duas noites por semana fora de casa e entrega 90% da meta. Na segunda-feira, foi dispensada com outros cinco. O supervisor foi gentil e honesto: “Foi o sistema. O corte era 55, e você fez 53”.

Ana, o supervisor e a distribuidora são inventados. A frase é real em muitas empresas. Ela abre a pergunta que este texto responde: o que a empresa precisa explicar quando a nota de um programa decide quem sai? Interessa a quem já usa nota de produtividade e a quem está comprando uma.

## Nota, corte e decisão
**Pontuação** é o número que um programa calcula a partir de dados da pessoa. **Corte** é a linha que separa quem fica de quem sai. **Decisão automatizada** é a que nasce dos dois sem que alguém a avalie de verdade.

A lei de proteção de dados trata do terceiro termo. Quem foi atingido por decisão tomada “unicamente” por tratamento automatizado pode pedir revisão, e o texto inclui as que definem o perfil profissional. A empresa deve informar critérios e procedimentos sempre que pedirem (Brasil, 2018, art. 20, caput e § 1º).

Isso não cria um motivo obrigatório para dispensar. O empregado de empresa privada pode sair sem justa causa, com as verbas. São dois deveres separados: pagar a dispensa e explicar o cálculo que a decidiu.

## Por que Ana fez 53
TAB|Como a nota de Ana foi formada, comparada à de um colega da capital|elaboração própria, com números de exemplo
| Critério | Peso | Ana | Pontos de Ana | Colega | Pontos do colega |
| Visitas por dia, meta de 10 | 50 | 4 (40%) | 20 | 9 (90%) | 45 |
| Pedidos, em % da meta | 30 | 90% | 27 | 50% | 15 |
| Ligações, em % da meta | 20 | 30% | 6 | 90% | 18 |
| Nota | 100 | | 53 | | 78 |

O colega vende pouco mais da metade do que Ana vende e tem 25 pontos a mais. O programa fez a conta certa com a pergunta errada. Dez visitas por dia é meta de quem anda de quarteirão em quarteirão. Entre uma cidade e outra, Ana dirige.

Troque só isso. Com meta de cinco visitas para rota de estrada, quatro visitas viram 80%, e o primeiro critério passa de 20 para 40 pontos. A nota vai a 73.

GRAF|Gráfico 1 – A mesma vendedora, com uma meta trocada|Pontos, de 0 a 100; corte em 55|elaboração própria, com os números da Tabela 1
: Nota com meta de 10 visitas = 53 | 53
: Linha de corte = 55 | 55
: Nota com meta de 5 visitas = 73 | 73 | *

O Gráfico 1 mostra que a dispensa dependeu de uma escolha feita meses antes, por alguém que configurou o sistema. É essa escolha que precisa aparecer na explicação. “O sistema decidiu” esconde o nome de quem decidiu.

AD

## A resposta que a empresa deve conseguir escrever
TAB|O que Ana pode perguntar e o que a empresa entrega|elaboração própria, com base em Brasil (1943, art. 818; 2018, arts. 6º, 19 e 20)
| Pergunta | Resposta mínima | Prazo ou efeito |
| Que dados meus entraram? | Visitas, pedidos e ligações, com o período e a origem | 15 dias para a declaração completa (art. 19, II) |
| Que peso teve cada um? | 50, 30 e 20, com a meta usada | Dever sempre que pedirem (art. 20, § 1º) |
| O que me deixou abaixo? | A meta de visitas, igual para capital e estrada | Permite corrigir erro de dado |
| Alguém reviu? | Nome do cargo, data e o que foi olhado | Sem revisão real, a decisão é automática |
| Não quero explicar | Segredo cobre o código, e não o critério | A ANPD pode auditar (art. 20, § 2º) |

A segunda coluna cabe em uma página. Se a empresa não consegue preenchê-la porque o fornecedor não informa os pesos, o problema está no contrato do programa e aparece antes de qualquer processo. Veja [o que exigir do fornecedor que trata dados](/artigos/lgpd-fornecedor-contrato-quem-responde-vazamento/).

Há ainda a prova. Em regra, quem acusa prova. Mas o juiz pode inverter essa carga quando for muito mais fácil para a outra parte provar (Brasil, 1943, art. 818, § 1º). Só a empresa tem o histórico das notas.

## Um gestor no meio resolve?
Depende do que ele faz. Em 2023, a Corte de Apelação de Amsterdã examinou contas de motoristas desativadas por Uber e Ola. A Uber disse que pessoas revisavam os casos. O tribunal respondeu que essa participação não era muito mais do que “um ato puramente simbólico” e recusou o argumento do segredo comercial (Fountain Court, 2023).

O teste que tiramos dali é simples: o gestor já tirou alguém da lista? Se em dez cortes ele nunca mudou um nome, ele carimba. Para revisar de fato, precisa ver os dados, conhecer a rota de Ana e ter poder para dizer não.

No Brasil, o caso mais próximo também é de motorista. O STJ decidiu em 2024 que o aplicativo deve informar o motivo da exclusão e permitir defesa, e admitiu a suspensão imediata em situação grave (Dizer o Direito, 2024). Motorista de aplicativo não é, ali, empregado. A decisão ajuda a entender o dever de explicar, sem resolver o caso de quem tem carteira assinada.

Nos Estados Unidos, 26 ex-empregados acusam a Meta de ter usado programa para escolher quem sairia, com prejuízo maior para pessoas com deficiência ou afastadas por saúde. A empresa nega, e não havia decisão em agosto de 2026 (Rocha, 2026). Não encontramos julgamento brasileiro de mérito sobre corte de empregados por nota de IA.

## Quando a nota vira discriminação
Mude a história. Ana fez poucas visitas porque ficou quatro meses em licença-maternidade, e o programa contou esses meses como zero. Agora a nota mede a gravidez.

A Lei nº 9.029 proíbe romper o contrato por motivo de sexo, raça, idade, situação familiar e outros. A pessoa escolhe entre voltar, com os salários do período, e receber esses salários em dobro, além do dano moral (Brasil, 1995, arts. 1º e 4º). Com remuneração de R$ 4.200 e dez meses até a sentença, o dobro é R$ 84.000. Ninguém precisa ter tido a intenção: afastamento contado como preguiça já produz o resultado.

O cuidado é tirar do cálculo os dias de licença, férias e atestado e comparar as notas por grupo antes de usar a lista. Se as mulheres ou os maiores de 50 anos ficam abaixo em proporção muito maior, pare e procure a causa.

## O que ainda é incerto
O texto original da LGPD previa revisão por pessoa natural, e essa parte caiu. Discute-se se uma segunda passada do próprio programa basta. Apostar nisso em uma demissão é ruim, porque quem julga vai olhar o que aconteceu com a pessoa. O projeto do marco legal da IA trata decisões sobre emprego com mais rigor, mas continua na Câmara.

## A folha de uma página
Nota pode ajudar a decidir. Quando decide sozinha, a empresa precisa saber explicar o resultado para quem perguntar. Antes do próximo corte, escreva uma folha com dados usados, pesos, metas por tipo de função, nota de corte, nome de quem reviu e nomes retirados da lista. Guarde junto com o termo de rescisão e deixe pronta a resposta em 15 dias. Se o corte atinge um grupo, leia antes [quando o sindicato precisa ser chamado](/artigos/demissao-por-automacao-o-que-a-lei-exige/).
''',
    refs=["BRASIL. **Decreto-lei nº 5.452, de 1º de maio de 1943**. Consolidação das Leis do Trabalho. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452.htm>. Acesso em: 1 jan. 2027.","BRASIL. **Lei nº 9.029, de 13 de abril de 1995**. Práticas discriminatórias na relação de trabalho. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l9029.htm>. Acesso em: 1 jan. 2027.","BRASIL. **Lei nº 13.709, de 14 de agosto de 2018**. Lei Geral de Proteção de Dados Pessoais. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>. Acesso em: 1 jan. 2027.","DIZER O DIREITO. **Descredenciamento de motorista por empresa de transporte por aplicativo** (STJ, REsp nº 2.135.783/DF). Ago. 2024. Disponível em: <https://www.dizerodireito.com.br/2024/08/a-empresa-de-transporte-por-aplicativo.html>. Acesso em: 1 jan. 2027.","FOUNTAIN COURT. **Amsterdam court upholds appeal in algorithmic decision-making test case**: Drivers v Uber and Ola. Londres, abr. 2023. Disponível em: <https://www.fountaincourt.uk/2023/04/amsterdam-court-upholds-appeal-in-algorithmic-decision-making-test-case-drivers-v-uber-and-ola/>. Acesso em: 1 jan. 2027.","ROCHA, A. P. P. Quem responde quando o algoritmo demite? **Migalhas**, 5 ago. 2026. Disponível em: <https://www.migalhas.com.br/depeso/461124/quem-responde-quando-o-algoritmo-demite>. Acesso em: 1 jan. 2027."],
    pitch='Se a única explicação é “foi o sistema”, a empresa ainda não tem explicação.',
    msg='Olá! Li o artigo sobre demissão decidida por pontuação e quero revisar o meu critério.',
    chamada='Você manda os critérios e os pesos do programa, e devolvemos o que falta para explicar a nota a quem perguntar.',
    faq=[
        ('Preciso contar que usei programa para escolher quem sai?', 'Se a pessoa perguntar, sim. A lei garante ao titular saber que dados foram tratados, com que finalidade e por quais critérios, e a declaração completa deve sair em até 15 dias (Brasil, 2018, art. 19, II). Mesmo sem pergunta, o aviso de privacidade dos empregados deve dizer que há avaliação por programa e para que ela serve. Esconder costuma piorar: a informação aparece no processo, pelo fornecedor ou por um colega, e a empresa passa a explicar duas coisas, a nota e o silêncio.'),
        ('O fornecedor diz que a fórmula é secreta. E agora?', 'O segredo comercial é reconhecido pela própria lei, mas protege o código e o método, e não serve para negar os critérios. Peça ao fornecedor uma folha com os dados usados, a importância de cada um e as limitações conhecidas. Se ele se recusar, trate a nota como opinião de terceiro e não a use para dispensar. Na próxima renovação, ponha no contrato o dever de entregar essa explicação em prazo menor do que o seu, por exemplo cinco dias, para sobrar tempo de responder à pessoa.'),
        ('Posso usar a nota como um dos motivos, sem ser o único?', 'Pode, e é o uso mais seguro. A nota entra na mesa junto com a avaliação do gestor, o histórico de metas e as particularidades da função. Para isso valer, registre o que cada elemento pesou e mostre ao menos um caso em que a conclusão foi diferente da nota. Sem esse registro, fica difícil convencer alguém de que houve decisão humana. Também informe a equipe, antes do período avaliado, quais medidas serão usadas. Critério conhecido depois do resultado parece escolhido para justificar a saída.'),
        ('A pessoa dispensada pode voltar ao emprego?', 'Na dispensa comum, sem discriminação nem estabilidade, a regra é o pagamento das verbas, sem volta. Há retorno quando existe proteção especial, como a da gestante ou de quem sofreu acidente de trabalho, e na dispensa discriminatória, em que a pessoa pode escolher entre reintegração e pagamento em dobro do período afastado (Brasil, 1995, art. 4º). Falta de explicação sobre a nota, sozinha, não leva automaticamente à reintegração. Ela enfraquece a defesa da empresa se alguém alegar discriminação, porque só ela tem os dados.'),
    ],
    fontes=[],
    leia=['demissao-por-automacao-o-que-a-lei-exige','monitorar-produtividade-por-programa-o-que-a-ocde-achou','lgpd-fornecedor-contrato-quem-responde-vazamento'],
    casos=[
        ('Uso notas e vou fazer um corte', 'Testamos os critérios com a sua equipe, procuramos grupos prejudicados sem razão e deixamos pronta a folha que explica cada nota.', 'Olá! Li o artigo sobre demissão por pontuação. Uso notas e vou fazer um corte.'),
        ('Um ex-empregado pediu explicação', 'Organizamos dados, pesos e revisão feita, e escrevemos a resposta dentro dos 15 dias, sem entregar o que é segredo do fornecedor.', 'Olá! Li o artigo sobre demissão por pontuação. Recebi um pedido de explicação.'),
        ('Estou comprando um programa de avaliação', 'Lemos a proposta e incluímos no contrato os critérios, o prazo para explicar e a correção quando a nota sair errada.', 'Olá! Li o artigo sobre demissão por pontuação. Vou contratar um programa de avaliação.'),
    ],
    venda={'h': '53 pontos: você saberia explicar essa nota?', 'abre': 'No exemplo de Ana, uma meta de visitas mal regulada custou 20 pontos e um emprego. O erro estava na configuração, e ninguém olhou antes do corte. Fazemos essa conferência com os seus critérios, antes de a lista virar decisão:', 'faz': ['o teste da nota com funções diferentes, licenças e afastamentos;', 'a folha de explicação, com dados, pesos, corte e revisão;', 'o roteiro para o gestor rever a lista e registrar o que mudou.'], 'manda': 'Você manda os critérios, os pesos e as notas da equipe sem os nomes.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre demissão por pontuação e quero conferir os critérios do meu programa.'},
)
TEMA = 'equipe-e-trabalho'
OUTROS_TEMAS = ['marca-software-e-dados']
SUBTEMA = 'ia-e-tecnologia-no-trabalho'
AREA = 'trabalhista-preventivo'
ANCORA = 'Demissão por nota de programa: o que explicar'
CONVITE = ('A lista de saída veio de um programa? Mande os critérios, e devolvemos o que falta para explicar cada nota.', None)
CAPA = ("rt", lambda c: f'{c._pessoa(220,215,1.5)}{c.coin(520,330,110,"53",fs=92,fill="url(#cream)")}{c.coin(770,330,110,"55",fs=92)}{c.doc(930,150,230,330,7)}')
