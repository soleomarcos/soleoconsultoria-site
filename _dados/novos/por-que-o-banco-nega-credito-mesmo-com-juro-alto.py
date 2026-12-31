# -*- coding: utf-8 -*-
ARTIGO = dict(slug="por-que-o-banco-nega-credito-mesmo-com-juro-alto", data="2026-12-31", chip=("credito", "Bancos"), crumb="Crédito negado",
 title="Por que o banco nega crédito mesmo com juros altos",
 h1="A empresa aceita pagar mais, e o banco ainda diz não: por que o crédito é negado",
 desc="Aumentar o juro pode dar menos retorno ao banco, e por isso ele prefere negar. Veja a conta com 100 pedidos e o que muda a resposta: garantia e números.",
 alt="Prédio de banco ao lado de barras que sobem até um ponto e depois caem",
 llms="racionamento de crédito: Stiglitz e Weiss (1981), seleção adversa e risco moral, simulação com 100 pedidos (retorno do banco cai de 15,8% para negativo ao passar de 24% de juros), efeito da garantia e da informação sobre o juro mínimo (21,7%, 17,4% e 16%), contraponto de Karlan e Zinman, reforma brasileira de 2004, direito a explicação nos Estados Unidos, Lei 12.414, art. 5º, e relatório do SCR.",
 curta="porque, a partir de certo ponto, juro maior reduz o ganho do banco. Taxas altas afastam quem pretende pagar e mantêm quem aceita qualquer preço. Sem conseguir separar os dois grupos, o banco para em uma taxa e recusa o resto. A saída da empresa está em oferecer o que distingue um bom pagador: números confiáveis, garantia fácil de executar e um histórico que o banco consiga ler.",
 corpo="""
## O pedido recusado por quem cobra caro
Uma transportadora pede R$ 100 mil para capital de giro. O banco nega. O dono oferece pagar mais: aceita 40% ao ano. O banco nega de novo.

Parece contra a lógica do comércio. Se há procura e o comprador aceita um preço maior, a venda deveria acontecer. Com crédito, muitas vezes ela não acontece, e a explicação deu origem a um dos textos mais citados da economia, publicado por Joseph Stiglitz e Andrew Weiss em 1981. Entendê-lo tem uso imediato: mostra por que oferecer mais juro é um argumento fraco e quais argumentos funcionam.

## O banco vende uma promessa
Quem vende um caminhão recebe e entrega. Quem empresta entrega hoje e recebe a promessa de devolução. O preço combinado só vira ganho se a promessa for cumprida.

A dificuldade é que o banco sabe menos do que você sobre o seu negócio. Os economistas chamam isso de **informação assimétrica**: um lado conhece melhor o risco do que o outro. Dela saem dois efeitos (Stiglitz; Weiss, 1987).

O primeiro é a **seleção adversa**. Quando o juro sobe, desistem primeiro as empresas prudentes, cujo negócio não gera o suficiente para pagar tanto. Permanecem as que apostam alto ou já não têm nada a perder. O grupo piora sem que o banco perceba.

O segundo é o **risco moral**. A mesma empresa, com parcela maior, pode trocar um plano seguro por outro mais arriscado, porque só um ganho grande cobre a dívida.

**Racionamento de crédito** é o resultado: há empresas iguais às atendidas, dispostas a pagar o mesmo ou mais, que ficam sem empréstimo. Segundo os autores, grupos inteiros podem ficar sem acesso (Stiglitz; Weiss, 1987).

## Cem pedidos na mesa do gerente
Vamos ver isso em números. O exemplo é inventado para mostrar o mecanismo.

O banco recebe 100 pedidos. São 75 empresas prudentes, das quais 97% pagam, e 25 arriscadas, das quais 70% pagam. As prudentes desistem se o juro passar de 24% ao ano. As arriscadas aceitam até 45%. De quem não paga, o banco recupera 40% do valor. Sem emprestar, ele pode aplicar o dinheiro pela taxa básica, a Selic, de 13,75% ao ano (Banco Central do Brasil, 2026).

TAB|O que o banco ganha a cada taxa, sem saber quem é quem|elaboração própria, com premissas do exemplo e Selic de Banco Central do Brasil (2026).
| Juro ao ano | Quem ainda pede | Pagam em dia | Retorno do banco ao ano |
| 18% | As 100 | 90,25% | 10,4% |
| 22% | As 100 | 90,25% | 14,0% |
| 24% | As 100 | 90,25% | 15,8% |
| 30% | Só as 25 arriscadas | 70% | 3,0% |
| 45% | Só as 25 arriscadas | 70% | 13,5% |

O melhor resultado aparece em 24%. A 30%, o banco cobra mais e ganha muito menos, porque as boas pagadoras foram embora. Mesmo a 45%, o retorno de 13,5% fica abaixo da Selic. Por isso o gerente não aceita a oferta de 40% da transportadora: a disposição de pagar muito é, para ele, um sinal ruim.

{grafico}

O Gráfico 1 acrescenta a garantia. Com um bem que permita recuperar 80%, a linha inteira sobe. A queda depois dos 24% continua, mas o banco volta a ganhar mais do que a Selic já a partir de 17,4%, quando antes precisava de 21,7%. A garantia, portanto, amplia a faixa em que emprestar compensa. Ela não elimina o motivo da recusa.

## Quanto vale provar que você é bom pagador
Agora suponha que a transportadora consiga mostrar que pertence às 75. O banco passa a contar com 97% de pagamento, contra 90,25% do grupo misturado. O juro mínimo que empata com a Selic cai para 16,0%, sem garantia nenhuma.

No nosso exemplo, a informação reduziu mais a taxa do que a garantia: de 21,7% para 16,0%, contra 17,4%. A ordem pode se inverter se as empresas do mercado forem mais parecidas entre si, porque aí há menos a distinguir. Ela também se inverte se a garantia for quase dinheiro, como um depósito.

Dados reais apontam na mesma direção. Entre empresas de capital fechado dos Estados Unidos, as que tinham demonstrações auditadas pagavam cerca de 0,64 ponto percentual a menos de juros (Minnis, 2010). O trabalho mostra associação: parte da diferença pode vir de a empresa auditada já ser mais organizada.

AD

## O que os testes confirmaram e o que não
A teoria foi a campo. Na África do Sul, uma financeira enviou 58 mil ofertas de empréstimo com juros sorteados. Karlan e Zinman (2009) estimaram que entre 13% e 21% da inadimplência vinha do risco moral. A evidência de que juro alto atrai clientes piores foi mais fraca. Eram pessoas físicas, em empréstimos pequenos. Fica a ressalva: o efeito existe, e o tamanho dele varia de um mercado para outro. A nossa tabela exagera a separação entre os grupos para deixá-la visível.

No Brasil, uma reforma de 2004 facilitou a retomada de veículos financiados. Os empréstimos ficaram maiores, com prazo mais longo e juro menor, e chegaram a clientes mais arriscados, com mais inadimplência depois (Assunção; Benmelech; Silva, 2012). O caso sustenta uma conclusão prática: o que conta na garantia é a facilidade de executá-la. Um caminhão com alienação fiduciária, em que o bem fica em nome do credor até a quitação, vale mais para o banco do que um terreno em disputa. O artigo sobre [Justiça lenta e custo do crédito](/artigos/lei-de-falencias-justica-lenta-custo-do-credito/) trata do mesmo efeito entre cidades.

## O direito de saber o motivo
Nos Estados Unidos, o credor que nega crédito a uma empresa com receita de até US$ 1 milhão deve avisar em 30 dias e dar os motivos específicos, ou informar que eles podem ser pedidos. Dizer que o cliente não alcançou a pontuação não basta (Estados Unidos, 2026).

O Brasil não tem regra igual para empresas. Há, porém, um caminho indireto. Quem está no cadastro positivo, pessoa ou empresa, pode acessar sem custo a própria pontuação, conhecer os principais critérios da análise e pedir revisão de decisão tomada só por sistema automático (Brasil, 2011, art. 5º). A resposta sobre critérios e pontuação deve sair em dez dias.

Existe ainda o relatório do **SCR**, o sistema em que o Banco Central reúne as dívidas de cada cliente com bancos e financeiras. A empresa consulta sem custo, com certificado digital ligado à conta gov.br (Brasil, 2026). Todos os bancos olham esse relatório antes de decidir. Poucos clientes olham.

## O próximo pedido, preparado de outro jeito
O gerente não precisa de uma taxa maior. Precisa de motivo para colocar a sua empresa no grupo certo. Na prática, isso muda a pasta que acompanha o pedido:

1. Baixe o relatório do SCR e corrija o que estiver errado ou explique o que estiver atrasado.
2. Leve balanço e fluxo de caixa que fechem com os extratos e com as declarações fiscais.
3. Diga para que serve o dinheiro e mostre de onde sai cada parcela.
4. Ofereça garantia fácil de vender, com documento em ordem.
5. Se a resposta for não, peça os motivos por escrito e volte quando um deles tiver mudado.

Também existe a hipótese de o banco ter razão. Se as contas mostram que a parcela não cabe, o não evitou um problema maior, e a conversa certa é outra: [renegociar o que já existe](/artigos/renegociar-divida-com-banco-como-ler-a-proposta/), vender um ativo ou trazer um sócio.
""",
 graficos=[{
  "titulo": "O retorno do banco sobe com o juro, até os bons pagadores desistirem", "sub": "Retorno esperado do banco ao ano, com e sem garantia fácil de vender",
  "x": "Juro cobrado ao ano (%)", "eixo_x": [15, 20, 25, 30, 35, 40, 45], "eixo_y": [-5, 0, 5, 10, 15, 20, 25, 30],
  "rot": ("Juro de {}%", "Retorno de {}%"), "fonte": "elaboração própria, com as premissas da Tabela 1; a garantia eleva de 40% para 80% o valor recuperado.",
  "linhas": [
   ("Recupera 80% com garantia", "l", [(16, 12.5), (24, 19.7), (24.2, 10.9), (45, 25.5)], [(24, 19.7, (-6, -8, "end")), (45, 25.5, (-4, -10, "end"))]),
   ("Recupera 40%", "r", [(16, 8.6), (24, 15.8), (24.2, -1.1), (45, 13.5)], [(24, 15.8, (10, 2, "start")), (45, 13.5, (-4, 18, "end"))]),
  ]}],
 refs=[
  "ASSUNÇÃO, J. J.; BENMELECH, E.; SILVA, F. S. S. **Repossession and the democratization of credit**. Cambridge, MA: NBER, 2012. (Working Paper, 17858). Resumo disponível em: <https://www.nber.org/papers/w17858>. Acesso em: 31 dez. 2026.",
  "BANCO CENTRAL DO BRASIL. **Taxa Selic: meta definida pelo Copom (série 432)**. Dado de dez. 2026. Disponível em: <https://api.bcb.gov.br/dados/serie/bcdata.sgs.432/dados/ultimos/12?formato=json>. Acesso em: 31 dez. 2026.",
  "BRASIL. **Lei nº 12.414, de 9 de junho de 2011**. Disciplina os bancos de dados de adimplemento (cadastro positivo). Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2011/lei/l12414.htm>. Acesso em: 31 dez. 2026.",
  "BRASIL. **Obter relatório do Sistema de Informações de Crédito (SCR)**. Portal gov.br, 2026. Disponível em: <https://www.gov.br/pt-br/servicos/obter-relatorio-do-sistema-de-informacoes-de-credito-scr>. Acesso em: 31 dez. 2026.",
  "ESTADOS UNIDOS. **Code of Federal Regulations, title 12, § 1002.9**. Notifications (Regulation B). 2026. Disponível em: <https://www.law.cornell.edu/cfr/text/12/1002.9>. Acesso em: 31 dez. 2026.",
  "KARLAN, D.; ZINMAN, J. Observing unobservables: identifying information asymmetries with a consumer credit field experiment. **Econometrica**, v. 77, n. 6, p. 1993-2008, 2009. Resumo disponível em: <https://isps.yale.edu/research/publications/isps10-005>. Acesso em: 31 dez. 2026.",
  "MINNIS, M. **The value of financial statement verification in debt financing: evidence from private U.S. firms**. 2010. Tese (Doutorado) – University of Michigan. Disponível em: <https://deepblue.lib.umich.edu/bitstream/2027.42/77814/1/minnis_1.pdf>. Acesso em: 31 dez. 2026.",
  "STIGLITZ, J. E.; WEISS, A. Credit rationing in markets with imperfect information. **The American Economic Review**, v. 71, n. 3, p. 393-410, 1981. Disponível em: <https://www.econ.puc-rio.br/mgarcia/Macro%20II%20-%20Mestrado/StiglitzWeiss1981.pdf>. Acesso em: 31 dez. 2026.",
  "STIGLITZ, J. E.; WEISS, A. **Macro-economic equilibrium and credit rationing**. Cambridge, MA: NBER, 1987. (Working Paper, 2164). Disponível em: <https://www.nber.org/papers/w2164.pdf>. Acesso em: 31 dez. 2026.",
 ],
 casos=[
  ("O banco negou e não disse o motivo", "Lemos o relatório do SCR e a pontuação da empresa, localizamos o que pesou contra e indicamos o que corrigir antes de um novo pedido.", "Olá! O banco negou crédito para a minha empresa e quero descobrir o motivo."),
  ("Vou pedir crédito nos próximos meses", "Montamos a pasta do pedido: balanço que fecha com o extrato, uso do dinheiro, origem de cada parcela e garantia com documento em ordem.", "Olá! Vou pedir crédito para a empresa e quero preparar a documentação."),
  ("Só consigo crédito com taxa muito alta", "Comparamos o custo efetivo com o ganho que o dinheiro traz e dizemos se compensa. Se não compensar, estudamos prazo, venda de ativo ou renegociação.", "Olá! Só me oferecem crédito caro e quero saber se vale a pena."),
 ],
 venda=dict(h="Antes de pedir R$ 100 mil, leia o relatório que o banco já leu",
  abre="O banco decide com o que consegue ler. Quando balanço, extrato e declaração contam histórias diferentes, a empresa cai no grupo de risco sem ninguém avisar. Preparamos o pedido olhando a sua empresa como o banco olha, antes de ele olhar.",
  faz=["Leitura do relatório do SCR e da pontuação, com a lista do que corrigir.", "Conferência entre balanço, extratos e declarações fiscais.", "Texto do pedido, com uso do dinheiro, origem das parcelas e garantia."],
  manda="Você envia o último balanço, seis meses de extrato e o relatório do SCR.",
  prazo="O gestor do cadastro tem dez dias para informar pontuação e critérios (Lei 12.414, art. 5º, § 3º).",
  msg="Olá! Quero preparar um pedido de crédito para a minha empresa."),
 pitch="Lemos a sua empresa com os olhos do banco e preparamos o pedido de crédito com números que fecham.",
 msg="Olá! Quero preparar um pedido de crédito para a minha empresa.",
 chamada="Informe quanto precisa, para que serve o dinheiro e se já recebeu alguma recusa.",
 faq=[
  ("O banco é obrigado a explicar por que negou o crédito?", "Não há no Brasil uma lei que obrigue o banco a detalhar a recusa a uma empresa, como existe nos Estados Unidos. O que a lei brasileira oferece é o acesso aos dados. Quem está no cadastro positivo pode ver a própria pontuação, conhecer os principais elementos da análise e pedir revisão da decisão automática (Brasil, 2011, art. 5º). Peça o motivo por mensagem ao gerente, consulte o SCR e a pontuação nos birôs. Com os três, quase sempre é possível descobrir o que pesou, mesmo que o banco responda em termos gerais."),
  ("Empresa nova consegue crédito em banco?", "Consegue, com mais dificuldade, porque ainda não há histórico que a separe das empresas de risco. O caminho costuma começar por valores pequenos e por operações em que a garantia está no próprio negócio, como a antecipação de recebíveis de cartão ou o financiamento da máquina comprada. Cada operação paga em dia vira informação no SCR. Mantenha a conta da empresa separada da conta do sócio desde o primeiro mês: extratos misturados são o motivo mais comum para o banco não conseguir calcular quanto a empresa ganha."),
  ("Pedir em vários bancos ao mesmo tempo atrapalha?", "Comparar propostas é recomendável. O cuidado é com a sequência de pedidos formais em poucos dias, porque as consultas ficam registradas nos birôs e podem sugerir aperto de caixa. Prepare a pasta primeiro, escolha três ou quatro instituições de perfis diferentes, incluindo uma cooperativa de crédito, e apresente os pedidos na mesma semana. Assim as consultas aparecem como uma cotação. Antes de autorizar a consulta, pergunte se a empresa se enquadra na linha oferecida."),
  ("Oferecer garantia sempre reduz o juro?", "Costuma ajudar quando o bem é fácil de avaliar, retomar e vender. No exemplo desta página, passar de 40% para 80% de recuperação baixou o juro mínimo de 21,7% para 17,4% ao ano. Um imóvel com pendência no registro ou uma máquina feita sob medida pesam menos, porque o banco teria trabalho para transformá-los em dinheiro. Antes de oferecer, peça a proposta sem a garantia e compare. Se a diferença for pequena, talvez não compense prender um bem que servirá para outro empréstimo."),
 ],
 fontes=[], leia=["lei-de-falencias-justica-lenta-custo-do-credito", "custo-do-credito-por-cidade-numero-de-bancos", "financiamento-ou-capital-de-giro-custo-total"])
TEMA = "caixa-credito-e-dividas"
AREA = "reestruturacao-e-credito"
ANCORA = "Por que o banco nega crédito mesmo com juro alto"
CONVITE = ("Recebeu um não do banco? Diga o valor pedido e a garantia oferecida, e indicamos o que rever.", None)
def _banco(x, y, s=1.0):
    col = "".join(f'<rect x="{26 + i * 52}" y="92" width="24" height="120"/>' for i in range(4))
    return f'<g transform="translate({x} {y}) scale({s})" filter="url(#sh)" fill="url(#cream)"><path d="M0 76 L118 0 L236 76 Z"/>{col}<rect x="8" y="218" width="220" height="16"/><rect x="-6" y="238" width="248" height="20"/></g>'


CAPA = ("credito", lambda c: f'{_banco(170, 190, 1.35)}{c._barras(600, 510, [130, 210, 300, 90, 140], (2,), 66, 20)}')
