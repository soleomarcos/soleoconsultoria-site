# -*- coding: utf-8 -*-
ARTIGO = dict(slug="regua-de-cobranca-bpo-financeiro-modelo", data="2027-01-18", chip=("consult", "Escritórios contábeis"), crumb="Régua de cobrança no BPO",
 title="Régua de cobrança no BPO: quem cobra e em que dia",
 h1="A régua de cobrança que o escritório combina com o cliente antes de cobrar em nome dele",
 desc="Modelo comentado, com sete datas, o texto de cada mensagem e a linha que separa o trabalho do escritório da decisão do cliente. Com teste em 4.787 dívidas.",
 alt="Três calendários em sequência ao lado de uma moeda",
 llms="régua de cobrança para escritório contábil que faz BPO financeiro: D-3, D0, D+2, D+7, D+15, D+30 e D+45, mensagem e responsável em cada data; limites do CDC, arts. 42, 42-A e 43; LGPD, art. 39; estudo australiano: 81% pagaram até o dia 52 com carta e 53% sem carta.",
 curta="o escritório envia lembretes e avisos nas datas combinadas, e o cliente decide desconto, parcelamento, negativação e ação judicial. Uma régua que funciona tem sete datas, de três dias antes do vencimento até 45 dias depois. O primeiro aviso deve sair cedo: ele antecipa o pagamento, embora o número final de pagantes mude pouco.",
 corpo="""
## Quem assina a mensagem de cobrança?
Um escritório assumiu o financeiro de uma distribuidora e, na segunda semana, mandou aviso de atraso para o maior comprador dela. O comprador tinha prazo combinado por telefone com o dono. A distribuidora quase perdeu o pedido do mês. O texto da mensagem estava correto; faltava a regra que dizia quem não podia receber mensagem.

**BPO financeiro** é a terceirização das rotinas de contas a pagar e a receber. **Régua de cobrança** é a lista de datas e mensagens entre o vencimento e a medida judicial. Uma sem a outra deixa o escritório improvisando com o cliente alheio. O modelo abaixo serve para anexar ao contrato e preencher em uma reunião de meia hora.

## O modelo, linha por linha

TAB|Régua de sete datas para anexar ao contrato|elaboração própria, com base em Brasil (1990, 2018) e em Gillitzer e Sinning (2018). D é o dia do vencimento.
| Data | Mensagem | Quem envia | Quem decide |
| D−3 | Lembrete com valor, data e forma de pagar | Escritório | Já autorizado |
| D | Nenhuma. Conferir se o pagamento entrou | Escritório | Já autorizado |
| D+2 | "Não localizamos o pagamento. Pode ter havido desencontro?" | Escritório | Já autorizado |
| D+7 | Aviso de atraso com multa e juros do contrato | Escritório | Já autorizado |
| D+15 | Ligação para entender o motivo e registrar a resposta | Cliente ou escritório | Cliente aprova prazo e desconto |
| D+30 | Notificação formal, com data limite | Escritório prepara | Cliente autoriza, caso a caso |
| D+45 | Protesto, negativação ou ação | Advogado | Cliente autoriza por escrito |

Comentário sobre D+2: o tom é de dúvida, porque dois dias de atraso costumam ser boleto não recebido, feriado ou baixa que não caiu. Comentário sobre D+15: é a única data com conversa obrigatória. Quem deixou de pagar por esquecimento já pagou; quem sobrou tem um motivo, e é o motivo que define o passo seguinte.

## Quatro textos para copiar e adaptar

TAB|Mensagens da régua, com a razão de cada escolha|elaboração própria. Nomes, valores e datas são exemplos.
| Data | Texto | Por que assim |
| D−3 | "Olá, Paula. Aqui é o financeiro da Distribuidora Vale. A nota 1.204, de R$ 2.380, vence na sexta, 22. A chave Pix é o CNPJ da empresa." | Traz o que a pessoa precisa para pagar sem perguntar |
| D+2 | "Paula, não localizamos a nota 1.204, que venceu dia 22. Se já pagou, me envia o comprovante?" | Abre saída honrosa e corrige falha de baixa |
| D+7 | "A nota 1.204 está em atraso há sete dias. Com multa e juros do contrato, são R$ 2.433,15 até hoje. Consegue pagar até quarta?" | Dá valor atualizado e uma data |
| D+30 | "Segue notificação formal. Sem resposta até o dia 28, o caso irá para o advogado da empresa." | Informa o próximo passo e o cumpre |

Todas trazem o nome da empresa credora. Nenhuma promete consequência que o cliente ainda não autorizou.

## Cedo, sim, porque antecipa o caixa
Quanto rende cobrar antes? Um teste com 4.787 empresas australianas em atraso com o fisco sorteou quem receberia carta 12, 19 ou 27 dias depois do vencimento e quem não receberia nenhuma (Gillitzer; Sinning, 2018).

GRAF|Gráfico 1 – A carta muda quem paga; o dia da carta muda pouco|Dívidas pagas até o 52º dia, em %|elaboração própria, com base em Gillitzer e Sinning (2018, tabela 4)
: Sem carta = 53 | 53%
: Carta na 1ª semana = 81 | 81% | *
: Carta na 2ª semana = 80 | 80%
: Carta na 3ª semana = 80 | 80%

Duas leituras. O aviso acrescentou 28 pontos. E a data do aviso quase não alterou o total, mas quem recebeu cedo pagou mais cedo. Para o cliente do escritório, isso significa menos dias descobertos no caixa. O credor do estudo era o governo, o que limita a comparação com uma loja; o mecanismo do lembrete, porém, é o mesmo.

Tome uma carteira de R$ 200 mil a receber por mês com 15% de atraso, ou R$ 30 mil. Se a proporção do estudo se repetisse, o aviso traria R$ 24,3 mil em vez de R$ 15,9 mil. São R$ 8,4 mil por mês que não exigem advogado.

AD

## Os limites que valem para quem cobra em nome de outro
Se o devedor é consumidor, a cobrança não pode expor ao ridículo, constranger ou ameaçar. Cobrança indevida que foi paga volta em dobro (Brasil, 1990, art. 42). Todo documento de cobrança precisa trazer nome, endereço e CPF ou CNPJ do fornecedor (art. 42-A). Significa que a mensagem do escritório tem de identificar a distribuidora, e não só o BPO.

A negativação exige comunicação escrita prévia ao consumidor, e o registro não passa de cinco anos (art. 43). Por isso ela não cabe em disparo automático.

Nos dados pessoais, o escritório é **operador**, quem trata a informação por ordem de outro, e deve seguir as instruções do cliente (Brasil, 2018, art. 39). A lista de devedores não pode ser usada para oferecer serviço do escritório nem ficar em telefone particular de funcionário. Defina um número só para cobrança, com histórico guardado.

## Três regras que evitam o caso da distribuidora
**Lista de exceção.** O cliente informa por escrito quem não recebe mensagem automática e até quando. Sem data final, a exceção vira esquecimento.

**Teto de negociação.** Até quanto o escritório pode conceder sem perguntar? Um limite prático: dispensar multa em atraso de até sete dias, uma vez por semestre. Acima disso, só o cliente. O desconto dado sem autorização é problema de quem deu.

**Dia do repasse.** Toda sexta-feira o cliente recebe a lista de quem passou de 15 dias, com o motivo anotado. É essa lista que transforma cobrança em informação sobre a carteira.

E há um ponto que costuma faltar: o contrato do cliente com o comprador dele prevê multa e juros? Sem essa cláusula, a mensagem de D+7 cobra o que ninguém combinou. Nesse caso, só cabem os [encargos da lei](/artigos/multa-contratual-quanto-pode-cobrar/).

## A cláusula que transforma a tabela em contrato
Uma régua sem cláusula é só um costume. Este texto cabe no anexo do BPO e pode ser adaptado: "A CONTRATADA enviará os avisos do Anexo 1 em nome da CONTRATANTE, nos dias e com os textos ali previstos. Descontos, parcelamentos, protesto, negativação e ação judicial dependem de autorização escrita da CONTRATANTE. Os pagamentos serão feitos diretamente na conta da CONTRATANTE."

A última frase protege o escritório. Dinheiro de terceiro que passa pela conta do BPO vira pergunta sobre receita, sobre responsabilidade e sobre conta parada. A segunda evita a discussão sobre quem deu o desconto. E a primeira prende a mensagem ao anexo, o que impede que um atendente novo escreva o que achar melhor.

Revise o anexo a cada seis meses, com três números na mão: quantos títulos venceram, quantos foram pagos até D+7 e quantos chegaram a D+30. Se o último número cresce, a régua não resolve, porque o problema está na concessão de crédito. Quem vende a prazo sem limite por comprador cobrará para sempre.

## Onde o escritório deve parar
A partir de D+30 o texto muda de natureza. A [notificação extrajudicial](/artigos/cliente-nao-pagou-como-cobrar-notificacao-extrajudicial/) fixa prazo, prepara prova e pode ser lida por um juiz. O acordo parcelado, por sua vez, tem consequências contábeis e fiscais tratadas em [como lançar a dívida renegociada](/artigos/acordo-de-divida-do-cliente-como-lancar/). Vale saber também [quanto demora a ação](/artigos/tempo-para-cobrar-contrato-na-justica-por-estado/) no Estado do cliente antes de prometer resultado.

Imprima o modelo, preencha com um cliente nesta semana e meça por dois meses quantos títulos chegam a D+15. A Soléo Consultoria Empresarial redige o anexo de cobrança, as mensagens e a notificação, e assume os casos a partir de D+30. É um dos mais de 200 serviços [para contadores](/para-contadores/).
""",
 refs=["BRASIL. **Lei nº 8.078, de 11 de setembro de 1990**. Código de Defesa do Consumidor. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei nº 13.709, de 14 de agosto de 2018**. Lei Geral de Proteção de Dados Pessoais. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>. Acesso em: 31 dez. 2026.", "GILLITZER, C.; SINNING, M. **Nudging businesses to pay their taxes**: does timing matter? Bonn: Institute of Labor Economics, 2018. (IZA Discussion Paper, 11599). Disponível em: <https://docs.iza.org/dp11599.pdf>. Acesso em: 31 dez. 2026."],
 casos=[
  ("O escritório cobra e não tem regra escrita", "Montamos a régua com você, definimos exceções e teto de negociação e incluímos o anexo no contrato de BPO, com as mensagens prontas para uso.", "Olá! Meu escritório faz cobrança para clientes e quero formalizar a régua no contrato."),
  ("O devedor ameaçou processar por cobrança abusiva", "Lemos as mensagens enviadas, medimos o risco e respondemos em nome da empresa credora. A sequência seguinte de avisos já sai corrigida.", "Olá! Um devedor reclamou da cobrança feita pelo escritório e quero apoio na resposta."),
  ("Há muitos títulos com mais de 45 dias", "Separamos por valor, prova e prazo de prescrição. Você recebe uma lista em ordem, com o caminho de cada título: acordo, protesto, ação ou baixa.", "Olá! Tenho clientes com títulos vencidos há mais de 45 dias e quero definir o que fazer."),
 ],
 venda=dict(h="O aviso levou o pagamento de 53% para 81% no estudo",
  abre="A diferença veio de uma carta simples, enviada na data certa. Na carteira do seu cliente, o ganho depende da régua combinada e de alguém que assuma os casos difíceis sem desgastar a relação. Fazemos essa parte com o escritório:",
  faz=["anexo de cobrança ao contrato de BPO, com datas, exceções e limites;", "mensagens de cada data, revistas pelo Código do Consumidor;", "notificação, acordo ou ação a partir do 30º dia."],
  manda="Você envia o modelo de contrato do BPO e a lista de títulos vencidos, por idade.",
  prazo=None, msg="Olá! Li o artigo sobre régua de cobrança no BPO e quero montar o modelo do meu escritório."),
 pitch="Montamos a régua, o anexo do contrato e as mensagens, e assumimos os casos a partir do 30º dia.",
 msg="Olá! Li o artigo sobre régua de cobrança no BPO e quero montar o modelo do meu escritório.",
 chamada="Informe quantos clientes têm BPO e quantos títulos vencidos há hoje.",
 faq=[
  ("O escritório contábil pode cobrar dívida de terceiros?", "Pode fazer a cobrança administrativa, com lembretes, avisos e contato, desde que o contrato autorize e as mensagens identifiquem a empresa credora. O que não cabe ao escritório é a ação judicial e a orientação jurídica sobre ela, reservadas a advogados. Escreva no contrato que a cobrança é feita por conta e em nome do cliente, que ele define as condições e que o dinheiro entra direto na conta dele. Receber na conta do escritório cria risco de confusão patrimonial e de tributação."),
  ("WhatsApp serve para cobrar?", "Serve, em horário comercial e em conversa individual. Nunca em grupo, em comentário de rede social ou para parente e colega de trabalho do devedor. Mande de número identificado, com nome da empresa, valor, vencimento e canal para contestar. Evite áudio, porque fica difícil controlar o tom. Se a pessoa pedir para não ser contatada ali, passe para e-mail ou carta e registre o pedido. Mensagens repetidas no mesmo dia enfraquecem a prova e alimentam a alegação de constrangimento."),
  ("Quantas mensagens por semana são aceitáveis?", "A lei não fixa número. Na régua proposta, são quatro contatos escritos e uma ligação em 30 dias, ritmo que dificilmente será visto como excesso. O que costuma pesar contra o credor é a repetição diária, o contato em horário de descanso e o tom de ameaça. Se o devedor já respondeu com data de pagamento, suspenda os avisos automáticos até essa data. Continuar mandando mostra que ninguém lê as respostas e irrita um cliente que pretende pagar."),
  ("Como o escritório cobra por esse serviço sem conflito?", "Remunere a rotina com valor fixo por faixa de títulos e trate a recuperação de casos antigos à parte. Percentual sobre qualquer valor recebido cria incentivo para cobrar quem pagaria sozinho e para apressar acordo ruim. Se houver parcela por resultado, limite aos títulos com mais de 45 dias e deixe o cálculo visível no relatório. O honorário de advogado é combinado diretamente com o cliente final e não se divide com o escritório de contabilidade."),
 ],
 fontes=[], leia=["cliente-nao-pagou-como-cobrar-notificacao-extrajudicial", "acordo-de-divida-do-cliente-como-lancar", "tempo-para-cobrar-contrato-na-justica-por-estado"])
TEMA = "processos-e-cobranca"
OUTROS_TEMAS = ["contabilidade-e-resultados"]
SUBTEMA = "cobrar-na-justica"
AREA = "gestao-administrativa-e-processos"
ANCORA = "Régua de cobrança para BPO: sete datas e quem decide em cada uma"
CONVITE = ("Seu escritório cobra em nome de clientes? Envie a régua atual, mesmo informal, e apontamos o que falta escrever.", None)
CAPA = ("consult", lambda c: f'{c._cal(170, 185, "DIA", "2")}{c._cal(480, 185, "DIA", "7")}{c._cal(790, 185, "DIA", "30")}')
