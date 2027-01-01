# -*- coding: utf-8 -*-
# contas: contas.py, bloco 8. Ceará, A4 verde, R$ 20,82/kW (RH 3.574/2026, até 21/04/2027), sem tributos
ARTIGO = dict(slug="demanda-contratada-ultrapassagem-conta-de-luz-empresa", data="2027-02-16", chip=("consult", "Energia"), crumb="Demanda contratada e ultrapassagem",
 title="Demanda contratada: quanto custa pedir de menos ou de mais",
 h1="Conta de luz da empresa: quanto se paga por contratar demanda de menos ou de mais",
 desc="Com 200 kW contratados, medir 150 ou 240 custa os mesmos R$ 27,76 por kW. Veja a regra dos 5%, a cobrança em dobro e a conta dos quatro meses de pico.",
 alt="Medidor com ponteiro acima do limite e barras de consumo por mês",
 llms="Demanda contratada e ultrapassagem na conta de luz de empresas do Grupo A: demanda medida em 15 minutos, tolerância de 5%, cobrança adicional do dobro da tarifa, redução com aviso de 90 ou 180 dias uma vez a cada 12 meses, tarifa do Ceará de R$ 20,82 por kW, ponto de equilíbrio de quatro meses de pico por ano, comparação com a capacidade contratada no Reino Unido.",
 curta="pedir de mais custa a tarifa cheia sobre o que não foi usado. Pedir de menos custa, sobre o excedente, a tarifa normal mais o dobro dela, quando a medição passa de 105% do contratado. A sobra pesa em todos os meses, e a falta, só naqueles em que acontece. Essa diferença define o número certo.",
 corpo="""
## Duas multas que ninguém chama de multa
Uma fábrica de sorvetes paga por 200 kW de demanda o ano inteiro. No inverno, usa 160 e paga pelos 40 que não usou. No verão, liga mais um túnel de congelamento, chega a 230 e a conta traz uma linha nova, ultrapassagem. O gerente pediu então para contratar 230 e acabar com o susto. Ficou mais caro.

Quanto se paga por pedir de menos, e quanto por pedir de mais? A pergunta é de quem recebe energia em média ou alta tensão: indústrias, supermercados, hotéis, hospitais, armazéns. Lojas em baixa tensão não têm essa linha na conta.

## Energia é o volume, demanda é a pressa
Consumo é a quantidade de energia do mês, em kWh. Demanda é a potência exigida de uma vez, em kW. Uma caixa-d'água ajuda a separar: o consumo é quanta água passou, e a demanda é a largura do cano que a distribuidora precisa manter pronta para você.

A demanda contratada é a largura que a empresa reservou. A demanda medida é a maior potência média registrada em qualquer intervalo de 15 minutos do mês (CPFL Piratininga, 2025). Um quarto de hora com tudo ligado ao mesmo tempo, na segunda-feira às sete, define a conta dos trinta dias.

Ultrapassagem é passar do contratado além de uma tolerância. Entre o contrato e a medição, a distribuidora cobra a maior das duas.

## Os 5% e a cobrança em dobro
Até 5% acima do contratado, paga-se a tarifa comum sobre o que foi medido. Passando disso, a diferença inteira em relação ao contrato recebe uma cobrança adicional igual ao dobro da tarifa de demanda (Dino, 2026). Somada à tarifa normal, a parte excedente sai por três vezes o preço (Ramos, 2024).

A tolerância não funciona como desconto. Quem contratou 200 e mediu 210 não paga adicional. Quem mediu 211 paga sobre os 11 inteiros. Há um degrau no quinto por cento, e ele explica muita fatura incompreensível.

TAB|O mês da fábrica com 200 kW contratados, a R$ 20,82 por kW|elaboração própria, com a tarifa verde de média tensão da Resolução Homologatória Aneel nº 3.574/2026 (Ceará), sem impostos.
| Mediu | Paga pela demanda | Ultrapassagem | Total | Por kW usado |
| 150 kW | R$ 4.164,00 | Não há | R$ 4.164,00 | R$ 27,76 |
| 205 kW | R$ 4.268,10 | Não há | R$ 4.268,10 | R$ 20,82 |
| 240 kW | R$ 4.996,80 | R$ 1.665,60 | R$ 6.662,40 | R$ 27,76 |

Na Tabela 1, usar 150 kW ou 240 kW dá o mesmo custo por kW: R$ 27,76, um terço acima da tarifa (Aneel, 2026). Sobrar 50 e faltar 40 doem igual. A diferença está na vista da fatura, porque a sobra não ganha linha própria e quase nunca é notada.

O motivo da regra é físico. A distribuidora dimensiona transformador e cabo pelo que as empresas declaram. Quem reserva demais ocupa um espaço que outro usaria. Quem reserva de menos empurra a rede além do previsto.

## A regra dos quatro meses
A fábrica mede 160 kW na maior parte do ano e 230 nos meses quentes. Três contratos são possíveis: 160, aceitando ultrapassar; 220, que com a tolerância de 5% já cobre 230; ou 230.

GRAF|Gráfico 1 – Custo anual da demanda conforme o contrato, em R$ mil|160 kW fora do pico e 230 kW no pico; tarifa de R$ 20,82 por kW|elaboração própria, com a Resolução Homologatória Aneel nº 3.574/2026.
: 3 meses de pico, contrato de 160 = 53.1 | 53,1 | *
: 3 meses de pico, contrato de 220 = 55.6 | 55,6
: 5 meses de pico, contrato de 160 = 61.8 | 61,8
: 5 meses de pico, contrato de 220 = 56.0 | 56,0 | *

Com três meses de pico, contratar 160 e pagar a ultrapassagem custa R$ 53.091 por ano, menos do que contratar 220. Com cinco, a ordem se inverte, e o contrato baixo fica R$ 5.830 mais caro. O Gráfico 1 mostra a virada.

De onde ela vem? Cada kW a mais no contrato custa uma tarifa em todos os meses de baixa. E poupa duas tarifas, o adicional, em cada mês de pico. Com quatro meses de pico e oito de baixa, são oito contra oito. Empate. Abaixo de quatro meses, o contrato baixo tende a ganhar. De quatro em diante, compensa subir, ainda mais porque a tolerância dá os últimos 5% sem custo. A conta não depende da tarifa, e por isso serve em qualquer estado.

O contrato de 230 perde nas duas situações: pagar por uma folga que a regra já oferece é o erro do gerente.

AD

## O que essa conta deixa de fora
Um número barato pode ser um pedido errado. Ultrapassar de propósito, todos os verões, carrega uma rede que não foi preparada, e quem amplia carga precisa pedir antes à distribuidora. Se um equipamento dela ou de um vizinho queimar, a fatura paga não protege a empresa. A conta dos quatro meses ajuda a escolher o contrato. Ela não autoriza a aumentar a carga sem avisar.

A segunda ressalva é o prazo. A redução exige aviso de 90 dias em média tensão e de 180 nas tensões maiores, e só pode ser feita uma vez a cada doze meses (Dino, 2026). Reduzir em maio e querer voltar em setembro não depende só da empresa. Projetos de eficiência energética têm tratamento próprio, com revisão do contrato.

Para quem está começando, existe um período de testes de três ciclos, com tolerância maior. No início do fornecimento, a ultrapassagem só é cobrada acima de 35% do contratado (Ramos, 2024). É a hora certa de descobrir a demanda real.

E a premissa principal pode mudar: a própria curva. Se o pico de 230 acontece porque três compressores partem juntos às sete da manhã, um temporizador de partida reduz a demanda sem mexer no contrato. Nesse caso, a melhor resposta à ultrapassagem fica na parede da casa de máquinas, e custa menos do que qualquer uma das três opções.

## No Reino Unido, o dia todo paga pelo pior momento
Empresas britânicas também reservam capacidade, medida a cada meia hora. Passar do limite uma única vez cobra o excesso em todos os dias do período de faturamento. Em uma distribuidora do centro do país, 30 kVA a mais durante meia hora custam cerca de £ 99 no mês, e o preço do excesso é igual ao da capacidade normal, sem o desconto que alguns clientes têm (Catalyst Commercial Services, 2026). O Brasil cobra o triplo sobre o excedente e dá 5% de folga. Lá, não há folga, e a punição é menor. Nos dois países, um único intervalo ruim define o mês.

## O pedido que cabe em uma folha
Contratar de mais custa a tarifa sobre o que sobra, todos os meses. Contratar de menos custa o triplo sobre o que falta, nos meses em que falta. O contrato certo sai da contagem dos meses de pico.

Separe doze faturas e anote, mês a mês, a demanda medida. Conte quantos meses passam do nível baixo. Com até três, teste o contrato baixo; com quatro ou mais, divida o pico por 1,05 e arredonde para cima. Escolha a data do pedido pensando nos 90 dias e na trava de doze meses. Se a empresa pretende [migrar para o mercado livre](/artigos/migrar-para-o-mercado-livre-de-energia-consumo-minimo-e-prazo/), acerte a demanda antes, porque ela continua na conta. Se vai instalar [carregador de carro elétrico](/artigos/carregador-de-carro-eletrico-cobrar-recarga-loja-condominio/), some a potência dele ao pico. E coloque o ajuste na lista de [custos fixos a cortar](/artigos/cortar-custos-fixos-aluguel-energia-folha-por-onde-comecar/), entre os primeiros, já que não exige demissão nem obra.
""",
 graficos=[],
 refs=["ANEEL. Agência Nacional de Energia Elétrica. **Resolução Homologatória nº 3.574, de 22 de abril de 2026**. Reajuste tarifário da Enel Distribuição Ceará. Brasília, DF, 2026. Disponível em: <https://www.enel.com.br/content/dam/enel-br/Tarifas/2026/04-abril/Resolu%C3%A7%C3%A3o%20Homologat%C3%B3ria%203574%20(002)%20-%20Reajuste%20Tarif%C3%A1rio%20CE.pdf>. Acesso em: 1 jan. 2027.","CATALYST COMMERCIAL SERVICES. **DCP161 explained**: the penalty for exceeding your agreed capacity. Birmingham, 2026. Disponível em: <https://www.catalyst-commercial.co.uk/dcp161-explained/>. Acesso em: 1 jan. 2027.","CPFL PIRATININGA. **Contrato de uso do sistema de distribuição nº 131672**. São Paulo: Polícia Federal, 2025. Disponível em: <https://www.gov.br/pf/pt-br/assuntos/licitacoes/2025/sao-paulo/contratos/contrato-7-1.pdf>. Acesso em: 1 jan. 2027.","DINO. Empresas de média tensão pagam por energia que não usam. **Estado de Minas**, Belo Horizonte, 22 dez. 2026. Disponível em: <https://www.em.com.br/mundo-corporativo/2026/12/7558399-empresas-de-media-tensao-pagam-por-energia-que-nao-usam.html>. Acesso em: 1 jan. 2027.","RAMOS, W. de O. Ajuste em contratos de mini e microgeração distribuída de energia. **Consultor Jurídico**, São Paulo, 29 jul. 2024. Disponível em: <https://www.conjur.com.br/2024-jul-29/ajuste-em-contratos-de-mini-e-microgeracao-distribuida-de-energia/>. Acesso em: 1 jan. 2027."], pitch="", msg="", chamada="",
 faq=[("Como descubro a demanda contratada da minha empresa?", "Ela aparece na fatura de quem é do Grupo A, em kW, ao lado da demanda medida. Algumas distribuidoras separam ponta e fora de ponta, na modalidade azul; na verde, há um valor só. O contrato de uso do sistema também traz o número e a data da última alteração, que importa por causa da trava de doze meses. Se a fatura só mostra kWh, a empresa está em baixa tensão e não paga demanda. Peça à distribuidora o histórico de doze meses em planilha, com a hora de cada pico. Essa hora diz qual máquina causou a medição, o que a fatura não informa."),
      ("A ultrapassagem de um mês pode ser perdoada?", "Em regra, não, porque a cobrança decorre da medição e não depende de culpa. Existem exceções. No período de testes, a tolerância é maior. Se a demanda subiu por falha da rede ou erro do medidor, cabe contestação com o registro do dia. Quando a cobrança é indevida, a devolução vem em dobro, com correção e juros (Dino, 2026). Confira se a distribuidora usou a tarifa certa, a modalidade certa e o contrato vigente naquela data, sobretudo nos meses em que houve aumento ou redução. Erros de transição entre um contrato e outro são os que mais rendem devolução."),
      ("Posso aumentar a demanda só no verão?", "O contrato comum não prevê subir e descer conforme a estação. O aumento pode ser pedido, com resposta da distribuidora em prazo próprio, mas a redução seguinte esbarra no aviso de 90 dias e no limite de uma a cada doze meses (Dino, 2026). Há regras especiais para atividades sazonais reconhecidas, como parte da produção rural, que dependem de enquadramento. Para as outras, a saída é a conta dos quatro meses: se o verão dura até três ciclos, costuma sair mais barato ultrapassar; a partir de quatro, compensa contratar perto do pico, descontando a tolerância de 5%. Comunique sempre a carga nova."),
      ("Energia reativa tem relação com a demanda?", "São cobranças diferentes que aparecem juntas. A energia reativa é a que motores e transformadores usam para funcionar sem realizar trabalho útil. A norma tolera um fator de potência de até 0,92, verificado hora a hora, e cobra o que passa disso (Dino, 2026). Motores folgados, lâmpadas antigas e inversores solares mal ajustados pioram o índice. A correção usa bancos de capacitores e costuma se pagar rápido. Ao melhorar o fator de potência, a demanda medida também pode cair, conforme a instalação. Por isso vale analisar as duas linhas na mesma visita técnica, antes de alterar o contrato."),
      ("Com placas solares, preciso da mesma demanda?", "Depende da hora do seu pico. As placas reduzem a energia comprada durante o dia, mas a demanda é medida em intervalos de 15 minutos. Uma nuvem ao meio-dia ou uma partida de motor às sete da noite mantém o pico intacto. Muitas empresas instalam o sistema, veem o consumo cair e descobrem que a linha da demanda ficou igual. Além disso, a potência injetada na rede também pode exigir contrato. Meça por três meses com o sistema funcionando antes de pedir a redução, porque um corte mal calculado só pode ser refeito depois de um novo aumento, e este depende da distribuidora.")],
 fontes=[], leia=["migrar-para-o-mercado-livre-de-energia-consumo-minimo-e-prazo", "carregador-de-carro-eletrico-cobrar-recarga-loja-condominio", "cortar-custos-fixos-aluguel-energia-folha-por-onde-comecar"],
 casos=[("Minha conta veio com ultrapassagem", "Conferimos a medição e a tarifa, mostramos quanto custou o excedente e dizemos se é caso de contestar, ajustar ou repetir.", "Olá! Li o artigo sobre demanda contratada. Minha conta veio com ultrapassagem."),
  ("Acho que contrato mais do que uso", "Analisamos doze faturas, calculamos a demanda que custa menos no ano inteiro e preparamos o pedido à distribuidora com a data certa.", "Olá! Li o artigo sobre demanda contratada. Acho que pago por demanda que não uso."),
  ("Vou ampliar a produção ou fechar um turno", "Simulamos a curva nova, definimos a demanda que atende a ela e organizamos os avisos à distribuidora e ao fornecedor de energia.", "Olá! Li o artigo sobre demanda contratada. Vou mudar a produção e quero ajustar o contrato.")],
 venda=dict(h="R$ 5.830 por ano: o preço de contar errado os meses de pico", abre="Essa é a diferença entre dois contratos da mesma fábrica, com a mesma produção. A linha da demanda passa despercebida porque a sobra não vem marcada. Nós abrimos doze faturas, achamos o número e pedimos a mudança na data que não trava a empresa:",
  faz=["levantamos a demanda medida mês a mês e a hora de cada pico;", "calculamos o custo anual de cada contrato possível, com a tolerância de 5%;", "preparamos o pedido à distribuidora e contestamos cobranças indevidas."],
  manda="Mande as doze últimas faturas em PDF. Se tiver só a mais recente, comece por ela: a demanda contratada e a medida já aparecem ali.", prazo="90 dias de aviso para reduzir a demanda em média tensão; 180 dias nas tensões maiores.",
  msg="Olá! Li o artigo sobre demanda contratada. Quero conferir o contrato da minha empresa."))
TEMA = "setores-regulados"
OUTROS_TEMAS = ["contabilidade-e-resultados"]
SUBTEMA = "ambiente-e-energia"
AREA = "gestao-administrativa-e-processos"
ANCORA = "demanda contratada"
CONVITE = ("Quantos meses a sua demanda passou do contrato no último ano? Envie as faturas, e dizemos qual número custa menos.", None)
CAPA = ("consult", lambda c: f'{c._barras(200, 490, [170, 170, 260, 340, 260, 170], (3,), 62, 20)}<path d="M180 250 H690" stroke="{c.CREAM}" stroke-width="7" stroke-dasharray="20 14" stroke-linecap="round"/><g filter="url(#sh)"><circle cx="880" cy="320" r="130" fill="url(#cream)"/><path d="M798 362 a86 86 0 1 1 164 0" fill="none" stroke="{c.INK}" stroke-width="14" stroke-linecap="round"/><path d="M880 352 L950 296" stroke="{c.GOLD}" stroke-width="15" stroke-linecap="round"/><circle cx="880" cy="352" r="15" fill="{c.INK}"/></g>{c.coin(1070, 190, 62, "kW", fs=48)}')
