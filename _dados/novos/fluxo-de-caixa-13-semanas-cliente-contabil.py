# -*- coding: utf-8 -*-
ARTIGO = dict(slug="fluxo-de-caixa-13-semanas-cliente-contabil", data="2027-01-11", chip=("consult", "Escritórios contábeis"), crumb="Fluxo de 13 semanas para o cliente",
 title="Fluxo de caixa de 13 semanas: como montar para o cliente",
 h1="Fluxo de caixa de 13 semanas: um trimestre inteiro na tela antes de o dinheiro faltar",
 desc="Um atraso de 10% nos recebimentos derruba o caixa do exemplo para R$ 10,6 mil negativos na semana 9. Veja como montar e revisar o fluxo.",
 alt="Gráfico de barras com treze semanas e uma delas em destaque abaixo da linha",
 llms="fluxo de caixa de 13 semanas feito pelo escritório contábil: método direto, cinco grupos de saída, revisão semanal com previsto e realizado; exemplo com saldo inicial de R$ 60 mil, entradas de R$ 1,37 milhão, mínimo de R$ 10 mil na semana 9 e de R$ 10,6 mil negativos com 10% de atraso; JPMorgan Chase Institute (mediana de 27 dias de reserva em 597 mil pequenas empresas).",
 curta="o fluxo de 13 semanas lista, semana a semana, o que entra e o que sai da conta durante um trimestre. O escritório contábil já tem quase todos os dados: folha, tributos, contas a pagar e parcelas. Falta ao modelo a data real em que cada cliente paga. O valor está na revisão semanal, quando o previsto é comparado com o que aconteceu.",
 corpo="""
## A semana 9 já está decidida
Abra a planilha de um cliente que vende R$ 100 mil por semana. O trimestre fecha positivo, e o saldo médio é confortável. Agora procure a semana em que vencem folha, aluguel e o fornecedor maior ao mesmo tempo. Ela existe, tem data, e o empresário só vai conhecê-la quando chegar.

É essa semana que o fluxo de 13 semanas revela. O balancete mostra o que já passou, e o orçamento anual mostra a média. Entre os dois, sobra o intervalo em que a empresa de fato quebra. Este texto mostra a montagem com os dados que já estão no escritório, um exemplo completo e o jeito de transformar a revisão em serviço mensal.

## Por que 13 semanas, e por que pelo método direto
Treze semanas formam um trimestre. O período é curto o bastante para prever com base em contas já emitidas e longo o bastante para pegar três folhas, três vencimentos de tributos e uma virada de estoque. A associação americana de profissionais de finanças trata o modelo como dinâmico, com revisão semanal a partir dos valores reais (Lapidus, 2026).

**Método direto** quer dizer listar entradas e saídas de dinheiro. O **indireto** parte do lucro e faz ajustes, e serve para explicar o passado. Para saber se há dinheiro na quinta-feira, só o direto funciona. **Saldo mínimo** é o menor valor que a conta atinge no período, e é o número que o cliente precisa ouvir primeiro.

## O que já está na sua mesa
Os dados que o escritório produz cobrem a maior parte das saídas. A folha tem dia certo. Os tributos têm calendário. As parcelas de banco estão no contrato. O que falta vem do cliente: contas a pagar de fornecedor e a posição de recebimentos.

TAB|De onde vem cada linha do fluxo|elaboração própria, com base em Masotta (2016).
| Linha | Fonte no escritório | Cuidado |
| Recebimentos | Notas a prazo e extrato dos últimos 90 dias | Usar o dia em que o cliente paga, e não o vencimento |
| Folha e encargos | Fechamento da folha | Incluir férias, rescisões e décimo terceiro |
| Tributos | Agenda fiscal e guias | Separar parcelamento de imposto corrente |
| Fornecedores | Contas a pagar | Marcar quem aceita mudar a data |
| Banco | Contratos | Parcela cheia, com juros e tarifas |
| Retirada dos sócios | Extrato | Entrar com o valor real, mesmo que ele mude todo mês |

A primeira linha é a que mais erra. Um boleto que vence no dia 10 e costuma ser pago no dia 17 deve entrar na semana do dia 17.

## Um trimestre de R$ 1,37 milhão que quase não fecha
O cliente começa com R$ 60 mil. Nas 13 semanas, entram R$ 1.370 mil e saem R$ 1.371 mil: fornecedores, R$ 641 mil; folha, R$ 332 mil; tributos, R$ 162 mil; despesas fixas, R$ 143 mil; banco, R$ 93 mil. No papel, empate. O saldo final é de R$ 59 mil.

O caminho até lá é menos tranquilo. Na semana 9, coincidem R$ 62 mil de folha, R$ 48 mil de fornecedores e R$ 14 mil fixos. O saldo cai a **R$ 10 mil**, menos de um dia de despesa.

Falta testar o que sempre acontece. Se 10% dos recebimentos atrasarem duas semanas, o saldo fica negativo em R$ 600 na semana 7 e em **R$ 10,6 mil** na semana 9. A empresa que empatava passa a usar o cheque especial.

GRAF|Gráfico 1 – Dez por cento de atraso pedem um terço a mais de reserva|Saldo inicial, em R$ mil, para a pior semana terminar com R$ 10 mil|cálculo próprio, com o exemplo do texto
: Todos pagam na data prevista = 60 | R$ 60 mil
: 10% dos recebimentos atrasam duas semanas = 80.6 | R$ 80,6 mil | *
: Com atraso e R$ 20 mil de um fornecedor adiados = 60.6 | R$ 60,6 mil

AD

O gráfico traduz o risco em reserva: para absorver o atraso, a empresa precisaria começar com R$ 80,6 mil. A terceira barra mostra a outra saída. Um telefonema na semana 1, pedindo que R$ 20 mil de um fornecedor passem da semana 5 para a 10, deixa a pior semana com R$ 9,4 mil, mesmo com o atraso. Na semana 9, o mesmo pedido soaria como calote. O valor do fluxo está na antecedência: oito semanas antes, o fornecedor troca uma data por um compromisso; na véspera, ele já está escolhendo se entrega o próximo pedido.

A conclusão depende do saldo inicial. Com R$ 80 mil em vez de R$ 60 mil, o atraso de 10% seria absorvido sem telefonema. Com R$ 40 mil, nem o adiamento bastaria. Por isso, a primeira entrega do serviço é descobrir qual reserva aquele cliente precisa ter.

## Quanto caixa uma pequena empresa costuma ter
Nos Estados Unidos, um estudo com 597 mil pequenas empresas mediu por quantos dias o dinheiro em conta pagaria as saídas se nada entrasse. A mediana foi de 27 dias. Um quarto delas tinha menos de 13. Restaurantes ficaram em 16 dias, e o varejo, em 19 (Farrell; Wheat, 2016).

O dado é de 2015 e de um único banco americano, então serve de ordem de grandeza. No nosso exemplo, a empresa gasta R$ 105 mil por semana, ou R$ 15 mil por dia. Os R$ 60 mil iniciais equivalem a quatro dias. Peça esse número para cada cliente e compare com o setor: poucos sabem o próprio.

## O que o fluxo não resolve
Há quem veja no modelo um exercício de quem já está em crise. A crítica procede em parte. Planilha não cria margem, e uma empresa que perde dinheiro todo mês vai ver, com clareza, a data em que ele acaba. O fluxo também envelhece rápido. Sem a revisão semanal, em um mês ele vira ficção.

O remédio é olhar a diferença entre o previsto e o realizado e classificá-la. Um consultor americano sugere duas caixas: diferença de **tempo**, quando o valor entra em outra semana, e diferença **permanente**, quando não entra mais (Masotta, 2016). A primeira se corrige na linha. A segunda pede decisão sobre preço, custo ou cobrança. Se a maior parte for permanente, o problema está no negócio, e o caso segue para um [plano de recuperação dos primeiros 100 dias](/artigos/turnaround-primeiros-100-dias-empresa-em-crise/).

## Da planilha ao serviço mensal
O fluxo de 13 semanas aponta a pior semana com tempo para agir. Ele funciona com recebimento pela data real, revisão a cada semana e um saldo mínimo combinado com o cliente.

Comece com um cliente só, de preferência um que já pediu para adiar guia. Use a nossa [planilha de 13 semanas](/materiais/planilha-fluxo-de-caixa-13-semanas/), preencha com o extrato de 90 dias e marque uma conversa de vinte minutos por semana. Quando a pior semana aparecer, leve duas opções prontas, como mudar uma data ou [comparar empréstimo e parcelamento](/artigos/pagar-imposto-com-emprestimo-ou-parcelar/). Ao fim do trimestre, há histórico para propor o serviço à carteira. A Soléo Consultoria Empresarial ajuda a desenhar essa oferta na área [para contadores](/para-contadores/servicos/).
""",
 refs=["FARRELL, D.; WHEAT, C. **Cash is king**: flows, balances, and buffer days. JPMorgan Chase Institute, set. 2016. Disponível em: <https://www.jpmorganchase.com/institute/all-topics/business-growth-and-entrepreneurship/report-cash-flows-balances-and-buffer-days>. Acesso em: 31 dez. 2026.", "LAPIDUS, B. Building the cash muscle: how private equity is elevating the 13-week forecast. **Association for Financial Professionals**, 10 set. 2026. Disponível em: <https://www.financialprofessionals.org/training-resources/resources/articles/Details/building-the-cash-muscle-how-private-equity-is-elevating-the-13-week-forecast>. Acesso em: 31 dez. 2026.", "MASOTTA, A. Projecting cash flow when there is none. **Stout**, 1 set. 2016. Disponível em: <https://www.stout.com/en/insights/article/projecting-cash-flow-when-there-none>. Acesso em: 31 dez. 2026."],
 casos=[
  ("O cliente vive no limite do cheque especial", "Montamos o primeiro fluxo com os dados do seu escritório, achamos a pior semana e levamos ao cliente as saídas que ainda dão tempo de negociar.", "Olá! Quero montar um fluxo de caixa de 13 semanas para um cliente em aperto."),
  ("Quero vender isso como serviço mensal", "Desenhamos a entrega, o roteiro da reunião semanal e o limite de responsabilidade, para o escritório oferecer o acompanhamento a toda a carteira.", "Olá! Quero oferecer fluxo de caixa de 13 semanas como serviço do meu escritório."),
  ("O banco pediu uma projeção de caixa", "Transformamos o fluxo em projeção com premissas escritas e teste de atraso, no formato que o analista de crédito consegue conferir.", "Olá! O banco pediu projeção de caixa do meu cliente e preciso preparar o material."),
 ],
 venda=dict(h="R$ 10,6 mil negativos na semana 9, vistos na semana 1",
  abre="No exemplo, dois meses de antecedência resolvem o problema com um telefonema. O seu cliente também tem uma pior semana, e o escritório já guarda quase todos os dados para encontrá-la. Entramos com o método, o teste de atraso e a negociação com quem precisa esperar:",
  faz=["primeiro fluxo montado com extrato, folha, guias e contratos, em planilha do escritório;", "teste de atraso e definição do saldo mínimo de cada cliente;", "negociação de datas e parcelas com fornecedor, banco ou fisco."],
  manda="Você envia o extrato de 90 dias, a folha, a agenda de tributos e as contas a pagar.",
  prazo=None, msg="Olá! Li o artigo sobre fluxo de caixa de 13 semanas e quero montar um para um cliente."),
 pitch="Montamos o primeiro fluxo com os dados do escritório e mostramos a pior semana do cliente.",
 msg="Olá! Li o artigo sobre fluxo de caixa de 13 semanas e quero montar um para um cliente.",
 chamada="Informe o ramo do cliente, o saldo de hoje e a conta que mais aperta no mês.",
 faq=[
  ("Quanto tempo leva para montar o primeiro?", "Depende da qualidade do contas a pagar. Com extrato, folha e agenda fiscal organizados, uma empresa pequena costuma ficar pronta em algumas horas. O que demora é descobrir a data real de pagamento de cada cliente, e para isso basta olhar os dez maiores no extrato dos últimos 90 dias. A revisão semanal é bem mais rápida, porque só troca o previsto pelo realizado e acrescenta uma semana no fim. Anote o tempo gasto nos primeiros meses para definir o preço."),
  ("Serve para quem vende só à vista?", "Serve, com outra atenção. Quem vende à vista ou por Pix não tem o atraso do cliente, mas tem queda de movimento em certas semanas e taxa da maquininha descontada do depósito. O fluxo mostra se a folha cai em uma semana fraca e quanto de estoque dá para comprar sem apertar a conta. Use a média de vendas por dia da semana, e não a média do mês, porque feriado e chuva mudam o resultado."),
  ("O escritório responde se a previsão falhar?", "Previsão não é promessa, desde que isso esteja escrito. O contrato deve dizer que os dados de recebimento vêm do cliente, que o fluxo é estimativa e que as decisões são dele. Registre as premissas em cada versão e guarde a troca de mensagens da reunião semanal. O risco aparece quando o escritório recebe um aviso, como a perda de um contrato grande, e não atualiza a planilha. A rotina de revisão protege os dois lados."),
  ("Qual é a diferença para o orçamento anual?", "O orçamento trabalha com meta, por mês e pelo regime de competência: a venda conta quando é feita. O fluxo de 13 semanas trabalha com dinheiro, por semana, e a venda só conta quando é paga. Os dois se completam. O orçamento diz se a empresa dará lucro no ano, e o fluxo diz se ela chega até lá. Quando houver conflito entre eles, a decisão da semana segue o fluxo, e a revisão de preço e custo segue o orçamento."),
 ],
 fontes=[], leia=["turnaround-primeiros-100-dias-empresa-em-crise", "pagar-imposto-com-emprestimo-ou-parcelar", "divida-com-fornecedor-como-negociar-sem-perder-abastecimento"])
TEMA = "caixa-credito-e-dividas"
OUTROS_TEMAS = ["contabilidade-e-resultados"]
SUBTEMA = "caixa-e-negociacao"
AREA = "reestruturacao-e-credito"
ANCORA = "Fluxo de 13 semanas para o cliente do escritório"
CONVITE = ("Tem cliente no limite do caixa? Envie o extrato e a folha, e mostramos a pior semana do trimestre.", None)
CAPA = ("credito", lambda c: f'{c._barras(170, 490, [150, 170, 160, 220, 130, 150, 110, 160, 60, 140, 160, 250, 235], (8,), 52, 14)}{c.coin(1060, 200, 78, "13", fs=78)}')
