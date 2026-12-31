# -*- coding: utf-8 -*-
ARTIGO = dict(slug="boleto-falso-pago-quem-fica-com-o-prejuizo", data="2027-01-29", chip=("credito", "Pagamentos"), crumb="Boleto falso pago",
 title="Boleto falso pago: quem fica com o prejuízo da empresa",
 h1="Boleto falso pago pela empresa: o prejuízo é do fornecedor, do banco ou de quem pagou?",
 desc="Uma empresa pagou R$ 45.840,05 em boleto falso e perdeu a ação contra três réus. Veja o que os julgados olham e o que fazer nas primeiras horas.",
 alt="Boleto com marca de alerta entre uma empresa e uma pilha de moedas",
 llms="boleto falso pago por empresa: comparação de julgados do STJ (REsp 2.077.278 e REsp 2.176.783), TJSC, TJSP e TJAM e do Sexto Circuito dos Estados Unidos; arts. 308 e 309 do Código Civil; o prejuízo tende a ficar com quem controlava o ponto em que a fraude entrou.",
 curta="depende de onde a fraude entrou. Se os dados do contrato vazaram do banco ou se o e-mail do fornecedor foi adulterado, eles podem responder. Se a empresa pagou um documento com beneficiário estranho, sem conferir, tende a perder. Em regra, quem pagou à pessoa errada continua devendo ao fornecedor. As primeiras horas valem mais do que a ação, porque o dinheiro ainda pode estar na conta do golpista.",
 corpo="""
## O dinheiro saiu e não chegou
Uma empresa do Amazonas recebeu por e-mail um boleto de R$ 45.840,05, em nome de uma fornecedora, e pagou. A fornecedora nunca viu o dinheiro. O remetente usava um endereço do Gmail, e o beneficiário que aparecia no documento era uma pessoa física.

A compradora processou a fornecedora e duas instituições financeiras. Perdeu contra as três (Direitocê, 2026). Em outros processos muito parecidos, o banco pagou. Em outros, o vendedor. O que decide para onde vai o prejuízo?

A resposta interessa ao financeiro que paga dezenas de boletos por semana e também a quem os emite. Nos Estados Unidos, golpes por e-mail contra empresas somaram mais de US$ 3 bilhões em 2025, conforme o relatório anual do FBI (Matishak, 2026).

## Pagar à pessoa errada quita a dívida?
O Código Civil parte de uma regra simples: o pagamento só vale se for feito ao credor ou a quem o representa (Brasil, 2002, art. 308). O golpista não é nenhum dos dois. Por isso, em princípio, a dívida continua de pé.

A exceção é o **credor putativo**, isto é, alguém que parecia ser o credor. Quem paga a ele de boa-fé fica liberado (Brasil, 2002, art. 309). A palavra decisiva é “parecia”. Um documento com o nome, o CNPJ e o banco de sempre pode enganar qualquer um. Um boleto em nome de desconhecido dificilmente se encaixa.

Outra discussão corre em paralelo e trata do banco. Pelo Código de Defesa do Consumidor, o prestador de serviço responde pelo defeito mesmo sem culpa, e só se livra se provar que o problema foi causado apenas pela vítima ou por terceiro (Brasil, 1990, art. 14, § 3º). Os tribunais separam então a fraude que nasce dentro da atividade do banco, chamada **fortuito interno**, daquela que acontece fora do alcance dele, o **fortuito externo**. Na primeira, o banco paga. Na segunda, não.

## Seis decisões lado a lado
Lemos casos com o mesmo tipo de golpe e resultados diferentes. Em vez de perguntar quem ganhou, procuramos onde a fraude entrou.

TAB|Por onde a fraude entrou e quem ficou com o prejuízo|elaboração própria, com Brasil (2023), Direitocê (2026), Estados Unidos (2018), Martins (2026), Santa Catarina (2021) e Santos (2025).
| Caso | Por onde entrou | Quem arcou |
| Financiamento, STJ, 2023 | Dados do contrato saíram do banco | Banco |
| Empresa agropecuária, TJSC, 2021 | Código de barras alterado | Banco |
| Instituição de ensino, TJSP | E-mail do credor adulterado no caminho | Credor |
| Financiamento, STJ, 2025 | Site falso achado em buscador | Quem pagou |
| Compra entre empresas, TJAM, 2026 | Gmail e beneficiário pessoa física | Quem pagou |
| Concessionárias, Estados Unidos, 2018 | E-mail invadido do vendedor | A decidir, pela culpa de cada um |

Dois casos do Superior Tribunal de Justiça mostram bem a linha. Em 2023, o golpista conhecia os detalhes do financiamento, informação que só o banco tinha, e o banco respondeu. O tribunal ressalvou que dados cadastrais básicos, obtidos em qualquer lugar, não bastariam (Brasil, 2023). Em 2025, a cliente procurou o banco em um buscador, entrou em um site falso, passou os dados e pagou R$ 26 mil. Não houve prova de vazamento nem uso dos canais oficiais, e os dois bancos foram isentados, por maioria (Santos, 2025).

Para empresa que paga, há um precedente favorável em Santa Catarina. O boleto chegou por e-mail com o código adulterado, os documentos indicavam que a compradora não tinha como perceber, e o tribunal condenou o banco a pagar R$ 10.579,80 (Santa Catarina, 2021). A diferença para o caso do Amazonas está no que o documento mostrava. Um enganava quem conferisse. O outro trazia o aviso impresso.

O fornecedor também pode responder. Em um caso de São Paulo, a perícia concluiu que o e-mail foi interceptado no caminho e só os dados bancários do arquivo mudaram. O domínio do credor não tinha as três autenticações que permitem reconhecer mensagem falsa, conhecidas pelas siglas SPF, DKIM e DMARC. O tribunal considerou a fraude parte do risco de quem escolheu esse canal e tratou o pagamento como válido (Martins, 2026). O artigo que relata o caso não informa o número do processo.

AD

## O critério que une os casos
O prejuízo tende a ficar com quem controlava o ponto em que a fraude entrou e tinha como percebê-la. Essa formulação é nossa, tirada da comparação, e nenhum julgado a enuncia assim no Brasil. Nos Estados Unidos ela aparece de forma expressa. Uma concessionária comprou 20 veículos e pagou US$ 736.225,40 a golpistas que invadiram o e-mail do vendedor. O tribunal mandou apurar a culpa de cada parte e dividir a perda conforme quem estava em melhor posição de evitá-la (Estados Unidos, 2018). Lá, a divisão proporcional é uma saída comum. Aqui, a maioria das decisões entrega o prejuízo inteiro a um lado, o que aumenta o risco para quem está mal documentado.

A premissa que mais altera o resultado é a relação de consumo. Pessoa física conta com ela. Empresa pode não contar, e então precisa provar a falha do banco ou do fornecedor. Em Santa Catarina o tribunal aplicou a lei do consumidor à empresa. Outro juiz pode decidir o contrário, e o Superior Tribunal de Justiça continua a examinar esses golpes caso a caso, em decisões que ora responsabilizam os bancos, ora não (Brasil, 2026).

## Quanto é preciso vender para repor
O valor do boleto diz pouco sobre o tamanho da perda. O dinheiro sai do lucro, e o lucro é uma fração da venda.

GRAF|Gráfico 1 – Venda necessária para repor um boleto falso de R$ 45.840,05|Em milhares de reais, conforme a margem de lucro da empresa|elaboração própria: valor do boleto dividido pela margem.
: Margem de 5% = 916.8 | 916,8 | *
: Margem de 8% = 573.0 | 573,0
: Margem de 12% = 382.0 | 382,0
: Margem de 20% = 229.2 | 229,2

O Gráfico 1 indica que, com margem de 5%, a empresa precisa vender quase R$ 917 mil só para voltar ao ponto em que estava. A conferência do beneficiário leva menos de um minuto. A comparação justifica a regra de dois olhares: quem cadastra o pagamento não é quem libera, e a segunda pessoa lê o nome e o CNPJ que o aplicativo do banco mostra antes da senha.

## O que fazer nas primeiras horas
A ordem importa, porque o golpista transfere o dinheiro depressa.

1. Avise o seu banco pelo canal de fraude e peça o bloqueio na instituição que recebeu. Anote hora e protocolo. No caso de 2025, a instituição que recebeu só foi avisada depois da liquidação, e isso pesou contra a cliente.
2. Se o pagamento foi por Pix, inclusive pelo código QR do boleto, peça a devolução especial, que pode ser aberta em até 80 dias (Agência Brasil, 2026). O mecanismo não cobre o boleto pago pelo código de barras.
3. Registre a ocorrência policial e guarde o e-mail original, com o cabeçalho completo. O arquivo encaminhado perde a prova de origem.
4. Comunique o fornecedor por escrito e pergunte se houve outros casos. Uma resposta positiva mostra em qual lado está a falha.
5. Não pague de novo antes de definir quem responde. Proponha ao fornecedor um acordo provisório que mantenha as entregas.

Depois disso, a decisão de processar segue a tabela. Dados sigilosos na mão do golpista apontam para o banco. E-mail legítimo adulterado aponta para o fornecedor. Beneficiário estranho aponta para dentro da empresa, e o dinheiro rende mais em controle do que em ação.

Quem emite boletos tem o mesmo interesse. Autentique o domínio de e-mail, informe no contrato os dados fixos de recebimento e combine que mudança de conta só vale com confirmação por telefone já conhecido. Se a cobrança chegar mesmo assim, use o caminho de [cliente que não pagou](/artigos/cliente-nao-pagou-como-cobrar-notificacao-extrajudicial/). Se houve vazamento de dados, há deveres próprios, explicados em [o que fazer no vazamento](/artigos/vazamento-de-dados-o-que-fazer-lgpd/). E o valor em discussão, se atrasar, gera [juros e correção](/artigos/juros-de-mora-multa-e-correcao-boleto-atrasado/).
""",
 refs=["AGÊNCIA BRASIL. **Nova regra do Pix amplia prazo para contestar golpe**. Brasília, DF, set. 2026. Disponível em: <https://agenciabrasil.ebc.com.br/economia/noticia/2026-09/nova-regra-do-pix-amplia-prazo-para-contestar-golpe>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei nº 8.078, de 11 de setembro de 1990**. Dispõe sobre a proteção do consumidor. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei nº 10.406, de 10 de janeiro de 2002**. Institui o Código Civil. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm>. Acesso em: 31 dez. 2026.", "BRASIL. Superior Tribunal de Justiça. Terceira Turma. **REsp nº 2.077.278/SP**. Vazamento de dados e golpe do boleto. Out. 2023. Notícia do julgamento. Disponível em: <https://www.lex.com.br/banco-responde-por-vazamento-de-dados-que-resultou-em-aplicacao-do-golpe-do-boleto-contra-cliente/>. Acesso em: 31 dez. 2026.", "BRASIL. Superior Tribunal de Justiça. **Golpes virtuais, danos reais: o STJ diante das fraudes envolvendo instituições financeiras**. 11 out. 2026. Disponível em: <https://www.stj.jus.br/sites/portalp/Paginas/Comunicacao/Noticias/2026/11102026-Golpes-virtuais--danos-reais-o-STJ-diante-das-fraudes-envolvendo-instituicoes-financeiras.aspx>. Acesso em: 31 dez. 2026.", "DIREITOCÊ. **Compradora pagou documento enviado por e-mail sem conferir que o beneficiário era uma pessoa física** (TJAM, 2ª Turma Recursal, nº 0260343-26.2025.8.04.1000). 30 out. 2026. Disponível em: <https://direitoce.com.br/segundo-escritorio-que-divulgou-o-caso-compradora-pagou-documento-enviado-por-e-mail-sem-conferir-que-o-beneficiario-era-uma-pessoa-fisica/>. Acesso em: 31 dez. 2026.", "ESTADOS UNIDOS. Court of Appeals for the Sixth Circuit. **Beau Townsend Ford Lincoln, Inc. v. Don Hinds Ford, Inc.**, nº 17-4177. 27 nov. 2018. Disponível em: <https://law.justia.com/cases/federal/appellate-courts/ca6/17-4177/17-4177-2018-11-27.html>. Acesso em: 31 dez. 2026.", "MARTINS, W. R. C. Fraude por e-mail em boleto: fortuito interno e dever de segurança. **Migalhas de Peso**, 27 jul. 2026. Disponível em: <https://www.migalhas.com.br/depeso/460690/fraude-por-e-mail-em-boleto-fortuito-interno-e-dever-de-seguranca>. Acesso em: 31 dez. 2026.", "MATISHAK, M. Relatório do FBI sobre crimes na internet em 2025. **The Record**, 6 abr. 2026. Disponível em: <https://therecord.media/cyber-fraud-surges-to-17-billion-fbi-ic3>. Acesso em: 31 dez. 2026.", "SANTA CATARINA. Tribunal de Justiça. **Banco é condenado a indenizar empresa vítima de fraude ao pagar dívida por boleto** (Apelação nº 0307628-05.2016.8.24.0020). 26 jul. 2021. Disponível em: <https://www.tjsc.jus.br/web/imprensa/-/banco-e-condenado-a-indenizar-empresa-vitima-de-fraude-ao-pagar-divida-por-boleto>. Acesso em: 31 dez. 2026.", "SANTOS, T. A. Golpes com boletos e sites falsos: STJ afasta responsabilidade dos bancos (REsp nº 2.176.783/DF). **Okai**, 22 jul. 2025. Disponível em: <https://okai.com.br/artigo/golpes-com-boletos-e-sites-falsos-stj-afasta-responsabilidade-dos-bancos>. Acesso em: 31 dez. 2026."],
 casos=[
  ("A empresa acabou de pagar um boleto falso", "Orientamos o pedido de bloqueio e devolução, preservamos o e-mail original e notificamos banco e fornecedor no mesmo dia, com os documentos certos.", "Olá! Minha empresa pagou um boleto falso e preciso saber o que fazer agora."),
  ("O fornecedor cobra de novo a conta já paga", "Analisamos por onde a fraude entrou, respondemos à cobrança e negociamos a continuidade das entregas enquanto a responsabilidade é definida.", "Olá! Paguei um boleto falso e o fornecedor está cobrando de novo. Preciso de orientação."),
  ("Clientes receberam boletos falsos em nome da empresa", "Avaliamos se houve falha no seu canal, redigimos o aviso aos clientes e ajustamos contrato, e-mail e rotina de cobrança.", "Olá! Clientes receberam boletos falsos em nome da minha empresa e quero agir rápido."),
 ],
 venda=dict(h="Três réus, e a empresa ficou com os R$ 45.840,05",
  abre="No caso do Amazonas, o beneficiário impresso no boleto decidiu o processo. Antes de escolher contra quem agir, é preciso saber por onde a fraude entrou e que prova existe disso. Nós ajudamos a empresa a:",
  faz=["reunir a prova e apontar quem controlava o canal da fraude;", "cobrar a devolução do banco ou responder à cobrança do fornecedor;", "criar a regra de conferência e a cláusula de mudança de conta."],
  manda="Você envia o boleto, o e-mail original e o comprovante do pagamento.",
  prazo=None, msg="Olá! Li o artigo sobre boleto falso e quero avaliar quem responde pelo prejuízo."),
 pitch="Identificamos por onde a fraude entrou, quem pode responder e o que pedir ao banco.",
 msg="Olá! Li o artigo sobre boleto falso e quero avaliar quem responde pelo prejuízo.",
 chamada="Informe a data do pagamento, o valor, como o boleto chegou e o nome do beneficiário.",
 faq=[
  ("O banco que recebeu o dinheiro responde?", "Pode responder se abriu a conta do golpista sem conferir a identidade ou se ignorou movimento claramente estranho. Só o fato de a conta ter sido usada no golpe não basta. Em uma decisão de 2025, o Superior Tribunal de Justiça isentou a instituição que recebeu porque ela só foi avisada depois que o dinheiro já tinha saído (Santos, 2025). Isso mostra por que o aviso imediato pesa. Peça ao seu banco que registre a comunicação à outra instituição, com data e hora, e guarde esse registro para o processo."),
  ("O seguro da empresa cobre boleto falso?", "Depende da apólice. O seguro patrimonial comum costuma cobrir roubo e incêndio e deixar de fora a transferência feita pela própria empresa, ainda que enganada. Existem coberturas específicas para fraude eletrônica e crime digital, com limite, franquia e exigência de controles, como dupla aprovação. Leia as exclusões e procure as palavras “engenharia social” e “transferência voluntária”. Avise a seguradora logo que descobrir, porque o atraso no aviso pode ser usado para negar o pagamento. Se não houver cobertura, peça cotação e compare com o custo do controle interno."),
  ("O funcionário que pagou pode ser descontado?", "O desconto só é possível em situações restritas. A lei trabalhista admite quando há intenção de causar o dano, ou quando houve descuido e o contrato de trabalho já autorizava o desconto. Um engano diante de documento bem falsificado raramente entra em qualquer das duas. Se a empresa não tinha regra de conferência escrita, a cobrança do empregado fica ainda mais frágil. O melhor uso do episódio é criar a regra, treinar a equipe e registrar o treinamento. Assim, um descumprimento futuro terá consequência clara."),
  ("Como confirmar um boleto antes de pagar?", "Confira na tela do banco, e não no papel, o nome e o CNPJ do beneficiário final. Compare com o cadastro do fornecedor feito antes, em contato confiável. Desconfie de mudança de conta, de urgência e de desconto por pagamento no mesmo dia. Em valor alto, ligue para um número que a empresa já tinha, nunca para o que veio na mensagem. Prefira baixar o boleto no portal do fornecedor ou usar o débito autorizado, em que as cobranças registradas no CNPJ aparecem direto no aplicativo do banco."),
 ],
 fontes=[], leia=["vazamento-de-dados-o-que-fazer-lgpd", "juros-de-mora-multa-e-correcao-boleto-atrasado", "cliente-nao-pagou-como-cobrar-notificacao-extrajudicial"])
TEMA = "caixa-credito-e-dividas"
OUTROS_TEMAS = ["clientes-e-responsabilidade"]
SUBTEMA = "banco-e-credito"
AREA = "responsabilidade-civil"
ANCORA = "Boleto falso pago: quem responde"
CONVITE = ("A empresa pagou um boleto falso? Envie o boleto e o e-mail original, e dizemos quem pode responder.", None)
CAPA = ("credito", lambda c: f'{c.store(180, 210, 1.2)}{c.arrow(470, 330, 570, 330)}{c.doc(600, 140, 260, 360, 7)}{c.coin(860, 430, 84, "!", fs=110)}<g filter="url(#sh)">{c._pilha(1050, 480, 4, c.GOLD)}</g>')
