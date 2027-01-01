# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='contrato-de-manutencao-prazo-peca-e-parada',
    data='2027-02-23',
    chip=('contratos', 'Contratos'),
    crumb='Manutenção',
    title='Contrato de manutenção: prazo, peça e desconto por parada',
    h1='Contrato de manutenção: como medir a demora, prever a peça e cobrar a parada',
    desc='O técnico chegou em 3 horas, e a máquina ficou 42 horas parada. Veja o que medir no contrato de manutenção, quanto descontar e quando sair dele.',
    alt='Ferramenta, relógio e contrato de manutenção com prazos',
    llms='contrato de manutenção no Brasil: tempo de chegada, tempo de conserto, disponibilidade, peça de reserva, desconto por parada e prejuízo excedente; exemplo de lavanderia com 42 horas paradas, R$ 16.800 de margem perdida e crédito de R$ 1.500; Código Civil, arts. 389, 402, 416, 475, 476, 599 e 603; Guajardo et al. (2012); Data Act da União Europeia; decisão do TJGO sobre elevadores.',
    curta='meça o tempo até a máquina voltar a funcionar, e não o tempo até o técnico chegar. A partir daí, três regras resolvem a maior parte das brigas: peças críticas guardadas antes da quebra, desconto automático na mensalidade quando a parada passa do limite e uma frase que permita cobrar o prejuízo que o desconto não cobrir. Falha repetida deve dar saída sem multa.',
    corpo='''
## O técnico veio no prazo, e a máquina não voltou
Uma lavanderia industrial paga R$ 3 mil por mês pela manutenção da calandra, a máquina que seca e passa os lençóis de seis hotéis. O contrato promete “atendimento em até quatro horas”. Numa quinta-feira, a calandra para. O técnico chega em três horas, descobre um rolamento gasto e avisa que a peça vem de outro estado.

A máquina volta depois de 42 horas de trabalho perdidas, mais de quatro dias úteis. A empresa de manutenção diz que cumpriu o contrato. Pelo texto, cumpriu. Como medir e cobrar a demora?

A questão é de quem depende de um equipamento que não tem substituto no galpão: elevador, câmara fria, compressor, servidor, caldeira, ar-condicionado de clínica.

## Quatro relógios que se confundem
**Tempo de chegada** vai do chamado até o técnico na porta. **Tempo de conserto** vai do chamado até a máquina voltar. **Intervalo entre falhas** é quanto ela trabalha, em média, de uma quebra à outra. **Disponibilidade** junta os dois últimos: é a parte das horas de trabalho em que a máquina funcionou.

**Manutenção preventiva** troca a peça antes da quebra. **Corretiva** conserta depois. O contrato que só promete chegada remunera a visita. O que promete disponibilidade remunera a máquina funcionando, e dá à empresa de manutenção um motivo para prevenir.

## Onde foram parar as 42 horas
A lavanderia trabalha 220 horas por mês. Cada hora de calandra parada tira R$ 400 de margem, porque os lençóis vão para um concorrente.

TAB|A mesma quebra com e sem a peça guardada, em horas de trabalho e em R$|elaboração própria. Mês de 220 horas de trabalho e margem de R$ 400 por hora.
| Etapa | Peça pedida depois da quebra | Peça guardada na lavanderia |
| Chegada do técnico | 3 | 3 |
| Diagnóstico | 1 | 1 |
| Espera da peça | 36 | 0 |
| Troca e teste | 2 | 2 |
| Total parado | 42 | 6 |
| Margem perdida | 16.800 | 2.400 |
| Disponibilidade no mês | 80,9% | 97,3% |

Chegada e troca somam cinco horas. A espera da peça come 86% da parada, e é a etapa que o contrato não menciona. O rolamento custa R$ 4.800. Guardá-lo, com dinheiro a 1,1% ao mês, sai por cerca de R$ 53 mensais. Uma única quebra evitada em vinte anos já pagaria essa reserva. A conta se inverte quando há uma segunda máquina que absorve o trabalho: sem margem perdida, a peça pode esperar no fornecedor.

AD

## O desconto que não cobre a perda
Quem descumpre responde pelo prejuízo e pelo que o outro deixou de ganhar (Brasil, 2002, arts. 389 e 402). O obstáculo é mostrar o descumprimento. Se o contrato só fala em chegada, a demora do conserto fica sem regra. Se fala em “pronto restabelecimento”, a discussão passa a ser o que é pronto.

O [contrato de prestação de serviços](/artigos/contrato-de-prestacao-de-servicos-modelo-e-clausulas/) mais completo traz um **crédito por parada**: cada hora acima do limite abate um valor da mensalidade. Suponha R$ 150 por hora depois da oitava, com teto de metade da mensalidade.

{grafico}

No Gráfico 1, o crédito chega ao teto de R$ 1.500 na 18ª hora e para de crescer. A perda segue até R$ 16.800. O desconto cobre 9%. Ele serve para pôr pressão no prestador e evitar discussão nas paradas pequenas. Nas grandes, é pouco.

E pode piorar a sua posição. O crédito funciona como multa combinada, e, se o contrato calar, não se cobra além dela (Brasil, 2002, art. 416). Uma frase evita o problema: “o crédito é devido sem prova de prejuízo e não impede a cobrança do que o exceder”. O prestador vai pedir um limite total, em geral algumas mensalidades. É negociação legítima: quem cobra R$ 3 mil por mês não pode segurar sozinho todo o faturamento do cliente.

## O contrato por resultado quebra menos
Guajardo et al. (2012) compararam dois modos de contratar a manutenção de motores de avião: pagar por hora de oficina e peça, ou pagar por hora de voo. No segundo, a confiabilidade foi de 25% a 40% maior. Quem recebe pela máquina funcionando cuida dela antes de quebrar.

A comparação tem limite. Companhia aérea acompanha cada motor com sensores e contratos de muitos anos. Na lavanderia, um horímetro e uma planilha bastam, mas o prestador precisa cobrar mais por assumir o risco. Faz sentido pagar por disponibilidade na máquina que para a empresa. No ar-condicionado do escritório, a visita mensal resolve.

## Quem tem a senha da máquina
Equipamentos novos registram temperatura, horas e falhas, e às vezes só o fabricante vê esses dados. Na União Europeia, desde 12 de setembro de 2025, quem usa um produto conectado pode mandar que as informações sejam compartilhadas com outra empresa, inclusive para conserto (Comissão Europeia, 2025). Não encontramos regra brasileira equivalente. Aqui, o acesso precisa estar no contrato: histórico, senhas e manual ficam com o dono da máquina e são entregues a quem ele indicar. Sem isso, trocar de prestador significa começar do zero.

## Quando a falha se repete
O dono da máquina pode encerrar o contrato por descumprimento e pedir indenização (Brasil, 2002, art. 475), e pode segurar o pagamento da parte que não foi cumprida (art. 476). Em Goiânia, uma sentença de maio de 2025 validou a saída de um condomínio do contrato de elevadores depois de diagnósticos errados e pedidos sem resposta. A multa de R$ 52.156,71 foi afastada (Migalhas, 2025). É decisão de primeira instância, e o que a sustentou foram os chamados registrados.

Sem registro, sair por insatisfação é outra história. No contrato por prazo certo, quem dispensa o prestador sem motivo paga o que já venceu e metade do que faltaria até o fim (art. 603). Entre empresas, discute-se o alcance dessa regra, e por isso a multa de saída deve estar escrita, decrescente com o tempo, dentro do que se pode [cobrar como multa](/artigos/multa-contratual-quanto-pode-cobrar/).

## O que pedir na próxima renovação
Abra os chamados do último ano e anote, para cada um, a hora do aviso e a hora em que a máquina voltou. Some. Se a parada passou de 3% das horas de trabalho, leve o número à reunião de renovação.

Peça, nesta ordem: lista de peças críticas guardadas, limite de horas até voltar a funcionar, crédito automático com a frase sobre o excedente, dados e senhas com o dono, e saída sem multa após três paradas acima do limite em seis meses. Se o prestador aceitar só os dois primeiros, a lavanderia do exemplo já teria perdido R$ 14.400 a menos. Para a máquina alugada, a divisão é outra, explicada em [locação de equipamento](/artigos/locacao-de-equipamento-quem-paga-conserto-e-parada/).
''',
    graficos=[
        {'titulo': 'O desconto para na 18ª hora, e a perda continua', 'sub': 'Valores acumulados na parada, em R$', 'x': 'Horas de trabalho paradas', 'esq': 52, 'eixo_x': [0, 8, 18, 30, 42], 'eixo_y': [0, 5000, 10000, 15000, 20000], 'rot': ('{} horas paradas', 'R$ {}'), 'fonte': 'elaboração própria. Margem de R$ 400 por hora; crédito de R$ 150 por hora após a 8ª, limitado a R$ 1.500.', 'linhas': [('Margem perdida', 'l', [(0, 0), (42, 16800)], [(18, 7200, (-8, -10, 'end')), (42, 16800, (-10, -4, 'end'))]), ('Crédito na mensalidade', 'r', [(0, 0), (8, 0), (18, 1500), (42, 1500)], [(18, 1500, (0, -8, 'middle')), (42, 1500, (0, -8, 'end'))])]},
    ],
    refs=["BRASIL. **Lei nº 10.406, de 10 de janeiro de 2002**. Institui o Código Civil. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm>. Acesso em: 1 jan. 2027.","COMISSÃO EUROPEIA. **Data Act explained**. Bruxelas, 2025. Disponível em: <https://digital-strategy.ec.europa.eu/en/factpages/data-act-explained>. Acesso em: 1 jan. 2027.","GUAJARDO, J. A. et al. Impact of performance-based contracting on product reliability: an empirical analysis. **Management Science**, v. 58, n. 5, p. 961-979, 2012. Resumo disponível em: <https://econpapers.repec.org/RePEc:inm:ormnsc:v:58:y:2012:i:5:p:961-979>. Acesso em: 1 jan. 2027.","MIGALHAS. **Juíza valida rescisão de contrato por falha em elevador e afasta multa** (TJGO, processo nº 6051328-42.2024.8.09.0051). 2025. Disponível em: <https://www.migalhas.com.br/quentes/430513/juiza-valida-rescisao-de-contrato-por-falha-em-elevador-e-afasta-multa>. Acesso em: 1 jan. 2027."],
    pitch='No exemplo, guardar uma peça de R$ 4.800 evita R$ 14.400 de perda em uma só quebra. Nós medimos as paradas do último ano e reescrevemos o contrato com prazo de conserto, peça e crédito.',
    msg='Olá! Li o artigo sobre contrato de manutenção e quero revisar o contrato da minha máquina principal.',
    chamada='Você envia o contrato e os chamados do último ano, e recebe o tempo real de parada, o custo e as cláusulas para a renovação.',
    faq=[
        ('Qual é a diferença entre prazo de atendimento e prazo de solução?', 'O prazo de atendimento, ou de chegada, termina quando o técnico aparece. O de solução termina quando a máquina volta a funcionar. Muitos contratos prometem só o primeiro, e por isso o prestador cumpre o texto mesmo com a operação parada. Peça os dois. Para o de solução, aceite faixas: seis horas de trabalho quando a peça está guardada, dois dias quando precisa vir do fabricante. Defina quando o relógio começa, que deve ser no registro do chamado, e por qual canal. Sem hora de início provada, nenhum prazo pode ser cobrado (Brasil, 2002, art. 397).'),
        ('Posso descontar da mensalidade os dias em que a máquina ficou parada?', 'Com cláusula de crédito, sim, na forma combinada. Sem ela, você pode recusar o pagamento da parte do serviço que não foi prestada (Brasil, 2002, art. 476), mas o desconto feito sem acordo costuma terminar em cobrança ou protesto. Prefira enviar o cálculo, com chamado, hora de parada e hora de volta, e pedir o abatimento na próxima fatura. Se o prestador negar, pague o que é certo e registre a divergência por escrito. Junte esses documentos desde o primeiro chamado, porque a discussão sobre o prejuízo maior depende da mesma prova.'),
        ('Quem paga a peça: a empresa de manutenção ou o dono da máquina?', 'O que o contrato disser. Há três modelos comuns: só mão de obra, com peça por fora; peça incluída, com lista de exclusões; e pagamento por disponibilidade, em que tudo corre por conta do prestador. O primeiro é mais barato por mês e deixa a demora da compra com você. Seja qual for, escreva quem compra, quem aprova o orçamento e em quantas horas. Muita parada longa acontece porque o orçamento ficou três dias na mesa de alguém. Autorize antes um valor máximo que o técnico pode gastar sem consulta.'),
        ('Posso cancelar o contrato se o serviço for ruim?', 'Pode, por descumprimento, com pedido de indenização (Brasil, 2002, art. 475). Para não depender de um processo demorado, o contrato deve dizer quantas falhas autorizam a saída. Antes de encerrar, notifique, aponte os chamados com data e dê prazo para corrigir. Foi esse histórico que convenceu a juíza no caso do condomínio de Goiânia. Se o contrato for sem prazo, qualquer das partes pode sair com aviso prévio, que na lei chega a oito dias quando o pagamento é mensal (art. 599). Entre empresas, é comum combinar 30 ou 60 dias.'),
        ('Vale a pena manter peça de reserva na empresa?', 'Compare dois valores. De um lado, o custo de guardar: preço da peça vezes o custo mensal do dinheiro, mais o risco de ela envelhecer. De outro, a margem que se perde enquanto a peça não chega, vezes a chance de a quebra acontecer. No exemplo, são R$ 53 por mês contra R$ 14.400 por quebra. A reserva vale para peça de desgaste, de entrega lenta, em máquina sem substituta. Não vale para item que a loja da cidade entrega no mesmo dia. Peça ao prestador a lista das cinco peças que mais param a máquina e o prazo de cada uma.'),
    ],
    fontes=[],
    leia=['locacao-de-equipamento-quem-paga-conserto-e-parada','contrato-de-prestacao-de-servicos-modelo-e-clausulas','multa-contratual-quanto-pode-cobrar'],
    casos=[
        ('A minha máquina está parada agora', 'Registramos o chamado do jeito certo, notificamos com prazo para a peça e para a volta, e começamos a reunir a prova da margem perdida por hora.', 'Olá! Li o artigo sobre contrato de manutenção. A minha máquina está parada e o conserto demora.'),
        ('O prestador falha sempre e quero sair', 'Montamos o histórico dos chamados, conferimos multa e aviso prévio, e preparamos a notificação e a passagem de dados para a nova empresa.', 'Olá! Li o artigo sobre contrato de manutenção. O prestador falha e quero encerrar o contrato.'),
        ('Presto manutenção e o cliente exige prazo', 'Separamos o que depende de você e o que depende de peça e de aprovação, e escrevemos prazos, crédito e limite de responsabilidade que a sua equipe consiga cumprir.', 'Olá! Li o artigo sobre contrato de manutenção. Sou prestador e quero um contrato com prazos possíveis.'),
    ],
    venda={'h': 'Peça de R$ 4.800 na prateleira evitaria R$ 14.400 de perda', 'abre': 'A lavanderia do exemplo pagava em dia por um contrato que media a chegada do técnico. Faltava medir a volta da máquina e guardar um rolamento. Fazemos essa troca com os seus chamados:', 'faz': ['calculamos as horas paradas do último ano e quanto cada uma custou;', 'definimos peças críticas, limite de conserto e crédito que o prestador possa aceitar;', 'escrevemos o aditivo, com saída por falha repetida e entrega de dados e senhas.'], 'manda': 'Você envia o contrato e a lista de chamados, mesmo incompleta. Devolvemos o custo das paradas e o aditivo para a renovação.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre contrato de manutenção e quero o custo das paradas e o aditivo.'},
)
TEMA = 'contratos'
OUTROS_TEMAS = []
SUBTEMA = 'clausulas'
AREA = 'contratos-empresariais'
ANCORA = 'O técnico chegou no prazo e a máquina seguiu parada: o que cobrar'
CONVITE = ('Quanto custou cada parada do último ano? Medimos e reescrevemos o contrato.', None)
CAPA = ("contratos", lambda c: f'<g filter="url(#sh)"><circle cx="340" cy="325" r="165" fill="url(#cream)"/><circle cx="340" cy="325" r="138" fill="none" stroke="{c.INK}" stroke-width="8"/><path d="M340 325 V225 M340 325 L415 370" stroke="{c.INK}" stroke-width="16" stroke-linecap="round"/><circle cx="340" cy="325" r="14" fill="{c.GOLD}"/><path d="M340 200 v18 M340 432 v18 M215 325 h18 M447 325 h18" stroke="{c.GOLD}" stroke-width="10" stroke-linecap="round"/></g>{c.coin(560, 460, 80, "42h", fs=54)}{c.doc(700, 150, 230, 340, 7)}<g filter="url(#sh)" fill="none"><circle cx="1040" cy="320" r="72" stroke="{c.GOLD}" stroke-width="30"/><circle cx="1040" cy="320" r="30" stroke="{c.CREAM}" stroke-width="12"/></g>')
