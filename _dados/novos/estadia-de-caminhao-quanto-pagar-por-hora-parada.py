# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='estadia-de-caminhao-quanto-pagar-por-hora-parada',
    data='2027-02-04',
    chip=('contratos', 'Transporte'),
    crumb='Estadia de caminhão',
    title='Caminhão parado na descarga: quanto se deve por hora',
    h1='Caminhão parado para carregar ou descarregar: quanto se deve por hora de espera',
    desc='Passou de cinco horas na doca, a lei cobra R$ 2,50 por tonelada e por hora. Veja a conta de uma carreta de 32 toneladas e a divergência nos tribunais.',
    alt='Relógio e calendário ao lado de moedas e de uma carga em espera',
    llms='estadia de caminhão no Brasil: prazo de cinco horas para carga e descarga (Lei 11.442/2007, art. 11, §§ 5º a 9º), R$ 2,50 por tonelada/hora (ANTT, 2026), conta de R$ 960 para carreta de 32 toneladas, divergência sobre contar desde a chegada, prova por mensagem (TJPR e TJMT, 2026) e estudo dos EUA sobre espera e acidentes.',
    curta='passadas cinco horas da chegada, são devidos R$ 2,50 por tonelada da capacidade do veículo e por hora ou fração, valor da ANTT desde abril de 2026. Uma carreta de 32 toneladas parada por onze horas e meia gera R$ 960, se a conta começa na chegada, como diz a lei. Parte dos tribunais desconta as cinco horas, e o valor cai para R$ 560. Quem não registra a hora da chegada costuma perder a discussão.',
    corpo='''
## Onze horas na fila do centro de distribuição
A carreta chega às 8h ao centro de distribuição de uma rede de supermercados. O agendamento era para as 9h. A doca está ocupada, falta pessoal e a conferência só termina às 19h30. O motorista perdeu o dia, a transportadora perdeu a próxima carga, e a rede acha que nada deve, porque ninguém combinou.

Combinar não era preciso. Desde 2007 a lei tem prazo e preço para essa espera. A **estadia** é o valor devido ao transportador quando a carga ou a descarga passa do prazo. Interessa a quem recebe mercadoria, a quem embarca e a quem leva, porque o valor nasce da demora, com ou sem cláusula.

## Cinco horas, contadas do portão
O prazo máximo para carga e descarga é de cinco horas a partir da chegada do veículo ao endereço. Depois dele, é devido um valor por **tonelada/hora ou fração** (Brasil, 2007, art. 11, § 5º). Quatro detalhes do artigo mudam o resultado:

TAB|O que a lei usa na conta|elaboração própria, com base na Lei nº 11.442 (Brasil, 2007, art. 11) e em ANTT (2026).
| Elemento | Regra | Erro comum |
| Peso | Capacidade total do veículo (§ 7º) | Usar o peso da carga do dia |
| Início | Hora da chegada (§§ 5º e 8º) | Usar a hora do agendamento ou da doca |
| Hora incompleta | Conta como hora inteira | Descartar os minutos |
| Valor | R$ 2,50, corrigido todo ano pelo INPC (§ 6º) | Usar o R$ 1,38 que ainda aparece na lei |

O valor original, de 2015, continua no texto. A Agência Nacional de Transportes Terrestres (ANTT) publica a correção: R$ 2,41 em abril de 2025 e R$ 2,50 em abril de 2026, com a inflação de 3,76% medida pelo INPC, o índice de preços do IBGE para famílias de renda mais baixa (ANTT, 2026). A próxima atualização é esperada para abril de 2027.

O dinheiro pertence ao transportador autônomo ou à empresa de transporte. O que o motorista empregado recebe pela espera é outro assunto, com outra conta, tratado no artigo sobre a [jornada do motorista](/artigos/motorista-tempo-de-espera-descanso-e-jornada-stf/).

## A conta da carreta de 32 toneladas
Chegada às 8h, liberação às 19h30: onze horas e meia, arredondadas para doze. Capacidade do veículo: 32 toneladas. Cada hora vale 32 × 2,50, ou R$ 80.

TAB|A espera de onze horas e meia, em R$|elaboração própria, com base em Brasil (2007, art. 11) e ANTT (2026).
| Passo | Desde a chegada | Só o que passou de cinco horas |
| Horas cobradas | 12 | 7 |
| Valor da hora | 80 | 80 |
| Estadia devida | 960 | 560 |

As duas colunas existem porque há duas leituras. A lei diz que, **incidindo o pagamento**, ele é calculado a partir da hora de chegada (art. 11, § 8º). É a primeira coluna: as cinco horas funcionam como tolerância e, vencida a tolerância, tudo entra na conta. Em maio de 2026, porém, a 6ª Câmara Cível do Tribunal de Justiça do Paraná mandou excluir as cinco horas do cálculo (Paraná, 2026). É a segunda coluna.

Pela leitura do § 8º, a primeira coluna acompanha melhor o texto. Quem cobra deve apresentar as duas contas, com a menor como pedido alternativo. Quem paga deve saber que o provisionamento seguro usa a maior.

GRAF|Gráfico 1 – Um minuto depois da quinta hora já custa seis horas|Estadia de um veículo de 32 toneladas contada desde a chegada, em R$|elaboração própria, com base em Brasil (2007) e ANTT (2026)
: 5 horas = 0 | R$ 0
: 5h01 = 480 | R$ 480 | *
: 8 horas = 640 | R$ 640
: 12 horas = 960 | R$ 960
: 24 horas = 1920 | R$ 1.920

O Gráfico 1 mostra o degrau. Às 13h a carreta do exemplo não custava nada. Às 13h01 custava R$ 480. Para a doca, a decisão que vale dinheiro acontece na quarta hora de cada veículo.

AD

## Quando a conta do mês aparece
Suponha uma doca que recebe oito carretas de 32 toneladas por dia, 22 dias no mês, com permanência média de sete horas. Se todas passam das cinco, são 1.232 horas a R$ 80, ou R$ 98.560 por mês, sem contar a multa que a fiscalização pode aplicar. Se metade das cargas for liberada em até cinco horas, a exposição cai para R$ 49.280.

Esse número é o teto do que os transportadores poderiam cobrar. Quem teme perder o cliente adia a cobrança, e ela pode chegar inteira quando a relação termina, porque o prazo para pedir vai além do mês da descarga. Compare o valor com o custo de um segundo turno de conferência ou de um agendamento respeitado.

A premissa mais sensível é a capacidade do veículo. Um caminhão de 14 toneladas, na mesma espera de onze horas e meia, gera R$ 420. A mesma doca pode ter um problema pequeno com entregas urbanas e um problema grande com carretas.

## Quem paga e com que prova
O embarcador e o destinatário são obrigados a informar o horário de chegada do caminhão no documento de transporte, sob pena de multa da ANTT de até 5% do valor da carga (Brasil, 2007, art. 11, § 9º). Dessa obrigação sai a regra de prova que os tribunais têm aplicado.

Em junho de 2026, uma turma recursal de Mato Grosso manteve a condenação solidária de R$ 12.777,86. Faltava no documento o registro da chegada, e os juízes atribuíram a falha às empresas, aceitando como prova o tíquete de pesagem do terminal e as mensagens de WhatsApp (Mato Grosso, 2026). No caso do Paraná, as mensagens também provaram a data, e o tribunal afastou o valor menor previsto no contrato, por tratar o da lei como mínimo (Paraná, 2026).

As duas decisões foram lidas em repositório de jurisprudência, que traz a ementa e parte do voto. Elas mostram uma tendência, sem obrigar outros juízes.

O dono da carga, quem contratou o frete e quem recebeu podem aparecer juntos no processo. Quem pagou por atraso alheio cobra depois do causador, e aí o contrato entre as empresas faz diferença.

## Um estudo ligou a espera aos acidentes
A auditoria do Departamento de Transportes dos Estados Unidos estimou que quinze minutos a mais no tempo médio de permanência aumentam em 6,2% a taxa esperada de acidentes. A espera também reduziria a renda anual dos motoristas entre US$ 1,1 bilhão e US$ 1,3 bilhão (Estados Unidos, 2018).

A explicação proposta é simples: quem perdeu a tarde na fila tenta recuperar na estrada. O próprio relatório avisa que não há dado confiável de todo o setor, porque a maioria registra só o que passa do prazo do contrato. Lá, prazo e preço da espera saem do contrato. O Brasil fixou prazo e preço em lei, e ainda assim o registro da chegada continua sendo o ponto fraco.

## O que muda se houver contrato
O contrato pode reduzir o prazo de cinco horas, prever agendamento e fixar valor maior. Reduzir o valor da lei é arriscado, como mostrou o caso do Paraná. Uma boa cláusula responde a cinco perguntas: qual relógio vale, quem assina a chegada, quando o veículo é recusado por chegar fora da janela, para quem vai a fatura e em quantos dias ela é paga.

Atraso causado pelo próprio transportador, como nota errada ou veículo sem condição, fica fora da estadia. Registre o motivo na hora, porque depois ele vira palavra contra palavra.

## A primeira medida é um carimbo
Para quem recebe: ponha no portão um registro com data, hora, placa e assinatura, e um alerta na quarta hora. Para quem transporta: fotografe a chegada, mande a mensagem ao responsável e anexe tudo à fatura da estadia no mesmo dia.

Depois de trinta dias de registro, você saberá quantas horas passam do prazo, de quais clientes e a que custo. O assunto conversa com o [excesso de peso](/artigos/excesso-de-peso-caminhao-multa-embarcador-ou-transportador/), outra despesa que nasce no pátio, e com a [cobrança antes do processo](/artigos/cliente-nao-pagou-como-cobrar-notificacao-extrajudicial/), se a fatura não for paga.
''',
    graficos=[],
    refs=["ANTT. Agência Nacional de Transportes Terrestres. **Nota Técnica nº 4.102, de 14 de abril de 2026**. Atualização do valor da estadia. Brasília, DF: ANTT, 2026. Disponível em: <https://www.gov.br/antt/pt-br/assuntos/cargas/carga-descarga/sei_41736493_nota_tecnica___antt_4102.pdf>. Acesso em: 31 dez. 2026.","BRASIL. **Lei nº 11.442, de 5 de janeiro de 2007**. Dispõe sobre o transporte rodoviário de cargas por conta de terceiros. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2007/lei/l11442.htm>. Acesso em: 31 dez. 2026.","ESTADOS UNIDOS. Department of Transportation. Office of Inspector General. **Estimates show commercial driver detention increases crash risks and costs, but current data limit further analysis**. Washington, DC, 2018. Disponível em: <https://trid.trb.org/View/1502785>. Acesso em: 31 dez. 2026.","MATO GROSSO. Tribunal de Justiça. Terceira Turma Recursal. **Recurso inominado em ação de cobrança de frete e estadia** (final 26.2024.8.11.0040). Relator: Valdeci Moraes Siqueira. Julgado em 16 jun. 2026. Disponível em: <https://www.legjur.com/jurisprudencia/eme/908.2495.7726.5333>. Acesso em: 31 dez. 2026.","PARANÁ. Tribunal de Justiça. 6ª Câmara Cível. **Apelação cível em ação de cobrança de estadia** (final 53.2023.8.16.0021). Relator: Renato Lopes de Paiva. Julgada em 18 maio 2026. Disponível em: <https://www.legjur.com/jurisprudencia/eme/853.5916.7614.9068>. Acesso em: 31 dez. 2026."],
    pitch='Oito carretas por dia, sete horas cada uma: R$ 98.560 por mês de exposição em uma única doca. Nós medimos a espera com os seus registros, calculamos o que é devido ou cobrável e escrevemos a cláusula de carga e descarga.',
    msg='Olá! Li o artigo sobre estadia de caminhão e quero calcular as horas paradas da minha empresa.',
    chamada='Você envia os horários de chegada e saída dos últimos três meses e o contrato de frete, e recebe a conta por viagem e a cláusula ajustada.',
    faq=[
        ('Quanto é a hora parada de um caminhão em 2027?', 'O valor vigente, segundo a ANTT, é de R$ 2,50 por tonelada e por hora, fixado em abril de 2026 (ANTT, 2026). Multiplique pela capacidade total do veículo, e não pelo peso transportado naquele dia: 14 toneladas dão R$ 35 por hora, 32 toneladas dão R$ 80 e 37 toneladas dão R$ 92,50. O valor só é devido se a permanência passar de cinco horas. A correção é anual, pelo INPC, e a próxima deve sair em abril de 2027. Antes de faturar, confira a tabela da agência na data da viagem, porque vale o valor daquele dia.'),
        ('A espera para carregar também conta?', 'Conta. O prazo de cinco horas vale para carga e para descarga, e a lei fala em hora de chegada na procedência ou no destino (Brasil, 2007, art. 11, §§ 5º e 8º). As duas esperas são medidas em separado, cada uma com o seu prazo. Quatro horas para carregar e quatro para descarregar somam oito, mas nenhuma passou do limite, e nada é devido. Já seis horas na fábrica geram estadia contra quem carregou, mesmo que a descarga, no dia seguinte, leve meia hora.'),
        ('Cheguei antes do horário agendado. Desde quando se conta?', 'A lei usa a chegada ao endereço, sem mencionar agendamento. A empresa que marcou janela costuma defender que a espera antes dela correu por conta do motorista, e o argumento tem força quando a janela foi combinada por escrito e o caminhão chegou muito antes. No caso do Paraná, a data remarcada pela empresa contou contra ela (Paraná, 2026). A saída prática é escrever no contrato: chegada até uma hora antes da janela conta da chegada; antes disso, conta da janela. Com a regra escrita, sobra pouco para discutir.'),
        ('O contrato pode dizer que não há estadia?', 'É uma cláusula frágil. O tribunal do Paraná afastou valor contratual menor do que o legal, tratando o da lei como mínimo devido (Paraná, 2026). Uma renúncia completa tem risco ainda maior, sobretudo com transportador autônomo. O contrato funciona melhor quando organiza a operação: janela, registro, tolerância para problemas do próprio veículo e prazo de pagamento da fatura. Outra saída é um valor fixo por período, desde que não fique abaixo da conta legal para a capacidade daquele caminhão.'),
        ('Quanto tempo o transportador tem para cobrar?', 'A lei do transporte prevê um ano para a reparação de danos ligados ao contrato, contado do conhecimento do dano (Brasil, 2007, art. 18). Se esse prazo curto alcança também a estadia é ponto discutido, porque parte dos julgados trata o valor como dívida do contrato, com prazo maior. Quem cobra deve trabalhar com o prazo de um ano, para não depender dessa discussão. Quem recebe caminhões deve guardar os registros de portaria por prazo mais longo, já que eles são a sua defesa.'),
    ],
    fontes=[],
    leia=['motorista-tempo-de-espera-descanso-e-jornada-stf','excesso-de-peso-caminhao-multa-embarcador-ou-transportador','cliente-nao-pagou-como-cobrar-notificacao-extrajudicial'],
    casos=[
        ('Meus caminhões passam o dia na fila do cliente', 'Calculamos a estadia por viagem nas duas formas de contagem, organizamos as provas e preparamos a cobrança de um jeito que preserve o cliente que vale manter.', 'Olá! Li o artigo sobre estadia. Meus caminhões ficam parados no cliente e quero cobrar as horas.'),
        ('Recebi fatura de estadia da transportadora', 'Conferimos chegada, capacidade do veículo, valor da época e motivo do atraso, e respondemos com a parte devida e a parte contestada.', 'Olá! Li o artigo sobre estadia. Recebi uma fatura de horas paradas e quero conferir.'),
        ('Quero acabar com a demora na minha doca', 'Medimos a permanência por fornecedor, comparamos a exposição com o custo de mais equipe e escrevemos a regra de agendamento e registro.', 'Olá! Li o artigo sobre estadia. Quero medir a demora da minha doca e ajustar os contratos.'),
    ],
    venda={'h': 'Um minuto além da quinta hora: R$ 480 por carreta', 'abre': 'No exemplo, a demora de uma tarde vale R$ 960, e uma doca comum pode acumular R$ 98.560 no mês. O valor existe na lei, com ou sem contrato. A discussão começa no registro da chegada, e é por ele que começamos:', 'faz': ['calculamos a estadia por viagem, com o valor da ANTT de cada data;', 'montamos o registro de portaria e a cláusula de carga e descarga;', 'cobramos o que é devido à sua transportadora ou respondemos à cobrança recebida.'], 'manda': 'Você envia horários, placas e o contrato. Devolvemos a conta por viagem e o texto da cláusula.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre estadia de caminhão e quero a conta das minhas horas paradas.'},
)
TEMA = 'setores-regulados'
OUTROS_TEMAS = ['contratos']
SUBTEMA = 'transporte'
AREA = 'contratos-empresariais'
ANCORA = 'Caminhão parado: um minuto depois da quinta hora já custa seis horas'
CONVITE = ('Caminhão parado na doca? Calculamos quanto se deve por viagem, com os seus horários.', None)
CAPA = ("rt", lambda c: f'{c._cal(180, 170, "5 h", "R$")}{c.arrow(540, 320, 700, 320)}{c.coin(830, 320, 90, "R$")}{c.coin(1010, 380, 70, "R$")}{c.coin(1130, 430, 50, "R$")}')
