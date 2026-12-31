# -*- coding: utf-8 -*-
ARTIGO = dict(slug="extrato-e-contrato-bancario-cobranca-a-mais", data="2027-01-11", chip=("consult", "Escritórios contábeis"), crumb="Cobrança a mais no banco",
 title="Extrato e contrato bancário: como achar cobrança a mais",
 h1="Extrato e contrato do banco: o teste de quatro linhas que acha cobrança a mais",
 desc="Taxa contratada de 23% ao ano, taxa paga de 30%. Veja como o contador refaz a parcela, confere tarifas e pede a devolução ao banco.",
 alt="Extrato bancário com uma linha destacada e uma moeda com sinal de porcentagem",
 llms="conferência de contrato e extrato bancário pelo contador: recálculo da parcela pela Tabela Price, custo efetivo, tarifas (Resolução CMN 3.919/2010, art. 1º), Súmula 530 do STJ; exemplo com empréstimo de R$ 100 mil em 24 vezes a 1,75% ao mês, parcela de R$ 5.138,57 e cobrada de R$ 5.421,19, diferença de R$ 6.782,91.",
 curta="refaça a parcela com o valor que caiu na conta, a taxa e o prazo do contrato. Se a parcela cobrada for maior, há algo embutido: seguro, tarifa ou imposto financiado. Depois, compare cada tarifa do extrato com o contrato. O que não tem previsão nem autorização pode ser pedido de volta. Com um arquivo de extrato, o escritório faz esse teste em poucos minutos.",
 corpo="""
## R$ 282,62 por mês que ninguém pediu
O empréstimo foi de R$ 100 mil, em 24 parcelas, a 1,75% ao mês. O cliente assinou no celular, recebeu o dinheiro e passou a pagar R$ 5.421,19. No escritório, a parcela é lançada todo mês contra o passivo, e a diferença vai para juros.

Um estagiário curioso pôs os números na calculadora financeira. Deu R$ 5.138,57. Faltavam explicar **R$ 282,62** por mês, ou R$ 6.782,91 no contrato todo. A cobrança pode ter nome, ou pode estar errada. Este texto mostra como chegar à resposta e o que fazer com ela.

## Quatro palavras que aparecem no contrato
**Taxa nominal** é o juro anunciado. **Custo efetivo total**, ou CET, é a taxa que inclui tarifas, seguros e IOF. **Capitalização** é cobrar juro sobre juro, prática que a lei admite em contratos bancários quando está prevista. **Encargo de mora** é o que se cobra pelo atraso.

A diferença entre a taxa nominal e o CET não é, por si, irregular. O problema surge quando ela não aparece no contrato, quando o cliente não autorizou o item ou quando a conta do banco não obedece ao que está escrito.

## O teste da parcela
A conferência usa três dados: valor, taxa e prazo. Na planilha, a função de pagamento (PGTO) devolve a parcela. Se ela bate com o boleto, o contrato está limpo nesse ponto. Se não bate, refaça ao contrário: com a parcela cobrada e o valor recebido, a função de taxa (TAXA) mostra o juro que o cliente de fato paga.

No exemplo, o valor recebido foi R$ 100 mil, e a parcela, R$ 5.421,19. A taxa real é de 2,22% ao mês, ou 30,2% ao ano, contra 23,1% do contrato. Lendo o anexo, aparecem dois itens somados à dívida: seguro de R$ 4 mil e tarifa de R$ 1.500. O cliente pagava juros sobre R$ 105.500.

TAB|O mesmo contrato, com e sem os itens embutidos|cálculo próprio, pela Tabela Price, com dados de exemplo.
| Medida | Como foi anunciado | Como foi cobrado | Diferença |
| Valor financiado | R$ 100.000 | R$ 105.500 | R$ 5.500 |
| Parcela mensal | R$ 5.138,57 | R$ 5.421,19 | R$ 282,62 |
| Total em 24 meses | R$ 123.325,56 | R$ 130.108,47 | R$ 6.782,91 |
| Taxa anual paga | 23,1% | 30,2% | 7,1 pontos |

O seguro pode ser legítimo, se foi oferecido como opção e aceito. A tarifa também, se estiver prevista. Agora há duas perguntas concretas para o banco, em vez de uma desconfiança.

GRAF|Gráfico 1 – Itens embutidos levam a taxa de 23% para 30% ao ano|Taxa efetiva anual sobre o valor recebido|cálculo próprio, com o exemplo do texto; média de Banco Central do Brasil (2026)
: Taxa do contrato = 23.1 | 23,1%
: Média do capital de giro acima de um ano, novembro = 23.26 | 23,3%
: Taxa que o cliente paga = 30.2 | 30,2% | *

AD

A barra do meio é a média de mercado divulgada pelo Banco Central. O contrato parecia igual à média e, na prática, estava sete pontos acima. A conclusão muda se o valor recebido já tiver descontado o seguro e o cliente tiver escolhido a cobertura. Nesse caso, ele comprou dois produtos, e a comparação de taxa deve excluir o seguro.

## O teste do extrato
Baixe doze meses de extrato em planilha e filtre as linhas pequenas. Quatro grupos concentram os achados:

- tarifa de serviço que a empresa não usa ou que repete o pacote;
- cobrança de excesso de limite em dia com saldo positivo;
- encargo de atraso calculado sobre parcela já paga;
- seguro ou título de capitalização sem contrato assinado.

A regra das tarifas é simples: a cobrança precisa estar no contrato, ou o serviço precisa ter sido autorizado ou pedido (Banco Central do Brasil, 2010, art. 1º). O texto sobre [tarifas bancárias da empresa](/artigos/tarifas-bancarias-da-empresa-o-que-pode-ser-cobrado/) detalha o que pode e o que não pode.

Some por grupo e multiplique pelos meses. Uma tarifa de R$ 89 em duplicidade parece irrelevante, mas soma R$ 1.068 por ano, e o erro costuma vir de longe.

## Erro de sistema existe, e o banco nem sempre avisa
Na Austrália, a Justiça multou o maior banco do país em 7 milhões de dólares australianos porque um erro de sistema cobrou cerca de 34% ao ano em contas empresariais com taxa contratada de 16%. Foram 12.119 cobranças, entre 2014 e 2018, que atingiram mais de 1.500 clientes (Austrália, 2021). O valor cobrado a mais passou de 2 milhões, e a devolução chegou a 3,74 milhões. O caso só veio a público por uma investigação nacional.

Não encontramos levantamento brasileiro equivalente para empresas. O exemplo estrangeiro prova que a falha pode ser do programa, sem má-fé de ninguém, e que se repete todo mês até alguém conferir.

Há também um motivo para o cliente não perceber. Um estudo clássico mediu o erro: diante só da parcela e do prazo, a maioria imagina um juro menor do que o real (Stango; Zinman, 2009). A pesquisa é com famílias americanas, mas o erro é de cálculo, e o empresário apressado comete o mesmo.

## O que pedir, e o que não prometer
Com a planilha pronta, o caminho tem três degraus: pedido por escrito ao gerente, com valor e fundamento; ouvidoria do banco; e, se for o caso, ação judicial. Peça sempre a cópia do contrato e dos anexos. Se o banco não provar a taxa contratada, o Superior Tribunal de Justiça manda aplicar a média de mercado, salvo se a cobrada for melhor para o cliente (Brasil, 2015).

Cuidado com a promessa de reduzir qualquer dívida. A taxa alta, sozinha, não torna o contrato ilegal, e muitas ações genéricas perdem. A força está no erro demonstrado: item sem contrato, conta que não bate, encargo em duplicidade. Diga isso ao cliente antes de cobrar pelo serviço.

E avalie o valor. Para R$ 300 de diferença, a mensagem ao gerente resolve. Para um contrato de R$ 500 mil com a mesma distorção do exemplo, seriam quase R$ 34 mil, e o parecer se paga.

## Uma hora por contrato
A parcela que não bate com valor, taxa e prazo tem algo dentro. A tarifa sem contrato pode voltar. O resto é negociação.

Escolha os três clientes com maior despesa financeira e refaça uma parcela de cada. Se houver diferença, peça o contrato antes de afirmar que há erro. Depois da conferência, a renegociação começa de um saldo correto, e aí vale preparar o [balancete que o banco vai ler](/artigos/banco-pediu-balancete-para-renegociar/) e [ler a proposta](/artigos/renegociar-divida-com-banco-como-ler-a-proposta/) com atenção. A Soléo Consultoria Empresarial recebe a planilha do escritório e cuida do pedido, na área [para contadores](/para-contadores/).
""",
 refs=["AUSTRÁLIA. Australian Securities and Investments Commission. **CBA to pay $7 million court penalty for overcharged interest** (21-065MR). 7 abr. 2021. Disponível em: <https://asic.gov.au/about-asic/news-centre/find-a-media-release/2021-releases/21-065mr-cba-to-pay-7-million-court-penalty-for-overcharged-interest-royal-commission-case-study/>. Acesso em: 31 dez. 2026.", "BANCO CENTRAL DO BRASIL. **Resolução CMN nº 3.919, de 25 de novembro de 2010**. Cobrança de tarifas pela prestação de serviços. Disponível em: <https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o&numero=3919>. Acesso em: 31 dez. 2026.", "BANCO CENTRAL DO BRASIL. **Sistema Gerenciador de Séries Temporais**: séries 432, 4390, 20719, 20722, 20723 e 20726. Brasília, DF, 2026. Disponível em: <https://www3.bcb.gov.br/sgspub/>. Acesso em: 31 dez. 2026.", "BRASIL. Superior Tribunal de Justiça. **Súmula nº 530**. Taxa de juros em contrato bancário não comprovado. Disponível em: <https://juris.damasio.com.br/sumulas/stj/530>. Acesso em: 31 dez. 2026.", "STANGO, V.; ZINMAN, J. Exponential growth bias and household finance. **The Journal of Finance**, v. 64, n. 6, p. 2807-2849, 2009. Resumo. Disponível em: <https://econpapers.repec.org/RePEc:bla:jfinan:v:64:y:2009:i:6:p:2807-2849>. Acesso em: 31 dez. 2026."],
 casos=[
  ("A parcela não bate com a taxa do contrato", "Conferimos o cálculo, identificamos o item embutido e dizemos se ele é devido, opcional ou sem previsão, com o valor de cada um.", "Olá! A parcela do empréstimo de um cliente não bate com a taxa e quero conferir."),
  ("O extrato tem siglas que ninguém reconhece", "Classificamos doze meses de lançamentos, separamos os que não têm contrato e redigimos o pedido de devolução ao banco, com valores.", "Olá! Quero conferir as tarifas no extrato bancário de um cliente do escritório."),
  ("O cliente quer entrar na Justiça contra o banco", "Avaliamos a chance antes, com base no erro demonstrado e no valor em jogo, e dizemos quando a negociação rende mais.", "Olá! Meu cliente quer processar o banco e preciso avaliar se compensa."),
 ],
 venda=dict(h="R$ 6.782,91 em um contrato de R$ 100 mil",
  abre="A diferença do exemplo cabia em uma calculadora, e o cliente pagou por meses sem saber. O seu escritório já lança essas parcelas. Falta conferir uma vez e saber o que fazer com o achado. Nós cuidamos da parte que depende do contrato:",
  faz=["planilha de conferência de parcela, taxa efetiva e tarifas, para usar em toda a carteira;", "leitura do contrato e resposta sobre cada item: devido, opcional ou sem previsão;", "pedido ao banco, ouvidoria e ação, quando o valor justificar."],
  manda="Você envia o contrato com anexos, o boleto da parcela e doze meses de extrato.",
  prazo=None, msg="Olá! Li o artigo sobre cobrança a mais no banco e quero conferir o contrato de um cliente."),
 pitch="Conferimos parcela, taxa e tarifas e dizemos o que o cliente pode pedir de volta.",
 msg="Olá! Li o artigo sobre cobrança a mais no banco e quero conferir o contrato de um cliente.",
 chamada="Informe o valor recebido, a parcela, o prazo e a taxa que está no contrato.",
 faq=[
  ("Até quando dá para pedir a devolução?", "Para cobrança indevida em contrato, o Superior Tribunal de Justiça costuma aplicar o prazo geral de dez anos do Código Civil, contado de cada pagamento. O banco, porém, pode dificultar o acesso a documentos antigos. Baixe os extratos todos os anos e guarde com o contrato. Para erro recente, a reclamação ao gerente tende a ser mais rápida. Quanto mais antigo o caso, maior o peso da prova que o próprio escritório conservou."),
  ("O IOF financiado conta como cobrança a mais?", "Não. O imposto é devido e, quando o banco o soma à dívida, a parcela sobe porque o cliente está financiando também o IOF. O contrato deve mostrar o valor. Na conferência, inclua o imposto no valor financiado antes de refazer a parcela. Se a conta passar a bater, a diferença está explicada. Se ainda sobrar algo, procure seguro e tarifa. Para comparar propostas, use sempre o custo efetivo total, que já reúne tudo."),
  ("Seguro no empréstimo da empresa é venda casada?", "Pode ser, se o banco condicionou o crédito à contratação ou impediu a escolha de outra seguradora. A prova costuma estar na proposta, em mensagens do gerente ou na ausência de um termo separado. Se o cliente marcou a opção e recebeu a apólice, a contratação tende a ser válida. Vale perguntar se ainda há cobertura a cumprir, porque o cancelamento pode devolver parte do valor, mesmo quando a venda foi regular."),
  ("O contador pode fazer o laudo para a ação?", "Pode elaborar o cálculo que acompanha o pedido e atuar como assistente técnico do cliente. O perito do juiz é outra pessoa, sem ligação com as partes. O laudo deve mostrar fórmula, dados de entrada e fonte da taxa, para que outro profissional chegue ao mesmo número. Evite conclusões jurídicas, como dizer que a taxa é abusiva. Cobre esse trabalho à parte, porque ele foge da rotina contábil e traz responsabilidade própria."),
 ],
 fontes=[], leia=["tarifas-bancarias-da-empresa-o-que-pode-ser-cobrado", "renegociar-divida-com-banco-como-ler-a-proposta", "banco-pediu-balancete-para-renegociar"])
TEMA = "caixa-credito-e-dividas"
OUTROS_TEMAS = ["contabilidade-e-resultados"]
SUBTEMA = "banco-e-credito"
AREA = "reestruturacao-e-credito"
ANCORA = "Cobrança a mais no banco: o teste da parcela"
CONVITE = ("A parcela do cliente não bate com a taxa? Envie o contrato e o boleto, e refazemos a conta.", None)
CAPA = ("credito", lambda c: f'{c.doc(200, 130, 300, 390, 11)}{c.coin(660, 320, 110, "23%", fill="url(#cream)", fs=78)}{c.arrow(780, 320, 860, 320)}{c.coin(980, 320, 110, "30%", fs=78)}')
