# -*- coding: utf-8 -*-
# contas: mapa_mil/B081/contas.py, A6 e MFD. Parcela de renda informada por terceiros x omissão medida na Dinamarca (0,3% e 37%), média ponderada: 95% -> 2,14%; 50% -> 18,65%; 11% -> 32,96%
ARTIGO = dict(slug="cartas-do-fisco-dinamarca-suecia-experimentos", data="2027-02-26", chip=("consult", "Negócios em Dados"), crumb="Cartas do fisco",
 title="Cartas do fisco: o que a Dinamarca e a Suécia mediram",
 h1="Dinamarqueses pagam imposto por confiança ou porque o fisco já sabe?",
 desc="Na Dinamarca, a omissão foi de 0,3% na renda informada por terceiros e de 37% na declarada sozinho. Veja o que as cartas mudaram e a lição daqui.",
 alt="Carta oficial chegando pelo correio ao lado de moedas",
 llms="Kleven et al. (2011), 42,8 mil contribuintes na Dinamarca: omissão de 0,2% a 0,3% na renda informada por terceiros e de 37% na renda autodeclarada. Carta com ameaça certa de auditoria elevou em 1,65 ponto os ajustes para cima. Suécia, Andersson et al. (2022): ameaça de cobrança, 9 pontos a mais de pagamento em um mês; carta neutra, 7; norma social, de 1,8 a 4,2. Brasil: avisos da Receita partem de divergência já localizada.",
 curta="os dois, mas a informação pesa mais do que se imagina. Na Dinamarca, quase ninguém omite a renda que empregador e banco informam; na renda que só o dono conhece, 37% ficaram de fora. Cartas aumentam o pagamento, sobretudo quando dizem o que vai acontecer. O efeito passa depressa.",
 corpo="""
## A fama e a pergunta
A Dinamarca cobra impostos altos e quase não tem sonegação. A explicação que circula em palestras é cultural: lá, as pessoas confiam no governo. Se fosse só isso, o empresário brasileiro não teria nada a aprender, porque confiança não se cria por decisão de uma empresa.

O que os experimentos mostram é mais útil. O fisco dinamarquês sorteou contribuintes, auditou uns, escreveu a outros e comparou. A Suécia repetiu a ideia com devedores. Para quem dirige empresa no Brasil e recebe avisos eletrônicos da Receita, os resultados ajudam a entender por que a mensagem chega e o que fazer com ela.

## Três ideias para ler os resultados
Renda informada por terceiros é a que outra pessoa conta ao fisco: o salário que o empregador declara, os juros que o banco comunica. Renda autodeclarada é a que só o contribuinte conhece, como a venda sem nota.

Experimento por sorteio é a comparação entre grupos iguais, em que só um recebe a carta. Como o acaso fez a divisão, a diferença depois pode ser atribuída à carta.

Ponto percentual é a diferença simples entre duas porcentagens. Se 58% pagavam e passaram a pagar 67%, houve alta de nove pontos.

Essas ideias se ligam assim: quanto maior a parte da renda informada por terceiros, menos espaço há para omitir, e menos a carta precisa fazer.

## Na Dinamarca, a diferença estava na fonte da renda
Kleven et al. (2011) acompanharam cerca de 42,8 mil contribuintes, entre empregados e autônomos. A auditoria encontrou omissão de 0,2% a 0,3% na renda informada por terceiros e de 37% na autodeclarada. As pessoas, o país e a cultura eram os mesmos. Mudava quem mais sabia do valor.

Empregado não tem como esconder um salário que a empresa já declarou. Como 95% da renda líquida chegava ao fisco por terceiros, a omissão total era pequena. Entre autônomos, essa parcela era de 11%.

GRAF|Gráfico 1 – Omissão média esperada, em % da renda, conforme a parte informada por terceiros|Simulação simples com as taxas medidas na Dinamarca: 0,3% e 37%|elaboração própria, com base em Kleven et al. (2011).
: 95% informada por terceiros = 2.1 | 2,1
: 50% informada = 18.7 | 18,7
: 11% informada = 33 | 33,0 | *

O Gráfico 1 é um exercício nosso, e não um resultado do estudo. Multiplicamos cada taxa pela parcela da renda e somamos. Com 50%, a conta é metade de 0,3% mais metade de 37%, igual a 18,65%. Ele supõe que as taxas não mudam quando a parcela muda, o que é uma simplificação. Serve para mostrar o tamanho do efeito: a mesma população honesta parece muito mais ou menos honesta conforme a fonte da renda.

Uma loja que vende quase tudo com nota e cartão se parece com a primeira barra. Um prestador que recebe em dinheiro e só emite nota quando pedem se parece com a terceira. É razoável esperar que a fiscalização procure onde a informação falta.

A auditoria também deixou rastro. No ano seguinte, a renda declarada pelos auditados subiu o equivalente a 45% do ajuste encontrado, quase toda na parte autodeclarada.

AD

## O que cada carta conseguiu
Antes da declaração, parte dos dinamarqueses recebeu carta dizendo que seria auditada com certeza. Outra parte leu que metade do grupo seria auditada. Na Suécia, Andersson et al. (2022) escreveram a cerca de 100 mil pessoas com imposto atrasado.

TAB|Efeito das cartas nos dois países|elaboração própria, com base em Kleven et al. (2011) e Andersson et al. (2022).
| Carta | País | Efeito medido |
| Auditoria certa | Dinamarca | 1,65 ponto a mais de correções para cima, sobre base de 13,37% |
| Auditoria de metade do grupo | Dinamarca | Cerca de metade do efeito anterior |
| Aviso de cobrança forçada | Suécia | 9 pontos a mais de pagamentos no mês, de 58% para 67% |
| Lembrete neutro | Suécia | 7 pontos a mais |
| "A maioria paga em dia" | Suécia | Entre 1,8 e 4,2 pontos, conforme o valor devido |

Três leituras saem da Tabela 1. A ameaça funciona melhor do que o apelo moral. O simples lembrete chega perto da ameaça, sinal de que parte do atraso é esquecimento. E os efeitos suecos foram curtos: mais gente pagou antes, mas a distância entre os grupos encolheu com o tempo.

Nenhum dos dois estudos mediu confiança. O tema aparece em outro trabalho de Kleven (2014), lido por resumo, que atribui a arrecadação escandinava a três políticas: informação de terceiros, base ampla de imposto e gasto público que favorece o trabalho. A confiança pode existir ao lado delas, e talvez seja resultado de um sistema em que poucos conseguem escapar. Essa última frase é interpretação nossa.

## No Brasil, a carta já traz a resposta
A carta dinamarquesa dizia que o fisco iria procurar. A mensagem que a Receita manda às empresas diz que já encontrou: o valor informado em uma declaração não bate com o de outra. É outro tipo de incentivo, porque ignorar não mantém a dúvida.

A primeira rodada sobre IRPJ e CSLL, em 2025, permite uma conta. Foram 28.443 avisos, e 15.999 empresas acabaram autuadas (Receita Federal do Brasil, 2026), ou 56,2%. As demais, pouco menos da metade, ficaram fora do auto, provavelmente porque pagaram, explicaram ou corrigiram.

O número não é comparável ao da Suécia. Lá houve sorteio; aqui, a Receita escolheu quem tinha divergência. Sem um grupo que não recebeu aviso, ninguém sabe quantas empresas teriam corrigido sozinhas. O dado descreve, mas não prova o efeito da mensagem.

Se a premissa fosse outra, e o aviso chegasse a empresas sem divergência localizada, a experiência sueca sugere que muitas fariam pouco com ele. O valor da mensagem brasileira está no anexo com os números.

## O que levar para a empresa
Dinamarqueses pagam muito porque boa parte da renda já é conhecida, e as cartas completam esse trabalho. O Brasil caminha nessa direção, com nota eletrônica, dados de cartão e declarações cruzadas. Para a empresa, a consequência é tratar os próprios números como o fisco os vê, antes da carta.

Três práticas aproveitam os achados. Coloque lembretes de vencimento para quem paga, já que o lembrete neutro funcionou quase como ameaça. Abra a caixa postal eletrônica toda semana. E compare, a cada trimestre, a receita das notas com a das declarações, como mostramos na [malha da pessoa jurídica](/artigos/malha-fiscal-pessoa-juridica-o-que-a-receita-cruza/).

O mesmo raciocínio serve à cobrança de clientes. Uma mensagem com data, valor e próximo passo tende a render mais do que um apelo. Outro experimento, sobre [admitir o próprio erro](/artigos/assumir-o-erro-reduz-processos-estudo-michigan/), mostra que o tom também muda o resultado. E, para ver como empresas reagem ao desenho do imposto há três séculos, leia sobre o [imposto das janelas](/artigos/imposto-das-janelas-limites-tributarios-empresa/).
""",
 graficos=[], refs=["ANDERSSON, H.; ENGSTRÖM, P.; NORDBLOM, K.; WANANDER, S. **Nudges and threats**: soft vs hard incentives for tax compliance. Gotemburgo, 2022. Disponível em: <https://skatteverket.se/download/18.5b35a6251761e6914206f79/1611830991234/Nudges%20and%20Threats%20-%20Soft%20vs%20Hard%20Incentives%20for%20Tax%20Compliance.pdf>. Acesso em: 1º jan. 2027.", "KLEVEN, H. J.; KNUDSEN, M. B.; KREINER, C. T.; PEDERSEN, S.; SAEZ, E. Unwilling or unable to cheat? Evidence from a tax audit experiment in Denmark. **Econometrica**, v. 79, n. 3, p. 651-692, 2011. Versão de trabalho: NBER Working Paper, 15769. Disponível em: <https://www.nber.org/papers/w15769.pdf>. Acesso em: 1º jan. 2027.", "KLEVEN, H. J. How can Scandinavians tax so much? **Journal of Economic Perspectives**, v. 28, n. 4, p. 77-98, 2014. Resumo disponível em: <https://ideas.repec.org/a/aea/jecper/v28y2014i4p77-98.html>. Acesso em: 1º jan. 2027.", "RECEITA FEDERAL DO BRASIL. **Receita Federal inicia nova edição da ação de conformidade Insuficiência de Declaração e Recolhimento de IRPJ/CSLL**. Brasília, DF, 3 jun. 2026. Disponível em: <https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/junho/receita-federal-inicia-nova-edicao-da-acao-de-conformidade-201cinsuficiencia-de-declaracao-e-recolhimento-de-irpj-csll201d>. Acesso em: 1º jan. 2027."], pitch="", msg="", chamada="",
 faq=[("Posso usar o resultado sueco para cobrar meus clientes?", "Pode usar a ideia e testar na sua carteira. O experimento tratou de imposto atrasado, com um cobrador que tem poder de execução, e um fornecedor não tem o mesmo peso. Divida os clientes em atraso em dois grupos por sorteio. Envie a um deles um lembrete curto, com valor, vencimento e link de pagamento; ao outro, o mesmo texto com o próximo passo e a data dele. Compare quantos pagaram em quinze dias. Cinquenta clientes por grupo já dão uma indicação, embora pequena. Só anuncie a medida que a empresa realmente vai tomar, porque a ameaça vazia perde força na segunda vez."),
      ("O aviso da Receita é como a carta da Dinamarca?", "Parece, mas informa mais. A carta dinamarquesa avisava, antes da declaração, que haveria auditoria. O aviso brasileiro de malha chega depois, indica o tributo e o período e aponta a diferença entre dois números. Por isso a resposta também muda: em vez de decidir se declara mais, a empresa precisa descobrir qual dos números está errado. Pode ser a apuração, a declaração de débitos ou o próprio cruzamento da Receita. O primeiro passo é baixar o demonstrativo que acompanha a mensagem. O segundo é anotar o prazo, que consta do texto e varia conforme a operação."),
      ("Por que a norma social funcionou menos?", "O estudo mede o resultado, e a explicação é hipótese. Dizer que a maioria paga em dia pode não surpreender ninguém em um país onde isso já é sabido. Também pode não resolver o problema de quem esqueceu a data ou está sem dinheiro. Entre os suecos com dívida maior, o efeito dessa carta foi mais alto do que entre os que deviam pouco, o que sugere que o valor em jogo importa. Em outro país, com outra percepção sobre quem paga, o resultado poderia ser diferente. Por isso vale testar a mensagem antes de copiá-la em toda a comunicação da empresa."),
      ("Quanto da minha receita o fisco já conhece por terceiros?", "Faça a conta por canal. Vendas com nota eletrônica são conhecidas na emissão. Vendas em cartão e Pix aparecem nos dados que as instituições financeiras enviam em valores globais. Vendas para órgãos públicos e serviços com retenção são informadas por quem pagou. Sobra a venda em dinheiro sem nota, que só a empresa conhece. Some os três primeiros grupos e divida pelo faturamento. Em muitos negócios, o resultado passa de 90%. O exercício ajuda a ver que uma declaração menor do que esse total será notada, e que a origem da diferença precisa estar documentada."),
      ("Os estudos valem para empresas ou só para pessoas?", "Os dois experimentos trataram de pessoas. Na Dinamarca, a amostra tinha cerca de 17,8 mil autônomos, grupo mais parecido com o pequeno empresário, e foi nele que apareceu quase toda a omissão. Empresas com contabilidade, sócios e contador têm mais gente olhando os números, o que pode mudar o comportamento. A lição que se transporta com mais segurança é a da informação: renda que um terceiro comunica é declarada, quem quer que seja o contribuinte. O tamanho exato do efeito de uma carta sobre empresas brasileiras ainda não foi medido com sorteio, pelo que encontramos nesta pesquisa.")],
 fontes=[], leia=["malha-fiscal-pessoa-juridica-o-que-a-receita-cruza", "assumir-o-erro-reduz-processos-estudo-michigan", "imposto-das-janelas-limites-tributarios-empresa"],
 casos=[("Recebi uma mensagem da Receita", "Lemos o aviso, localizamos qual dos números está errado e dizemos se o caminho é pagar, corrigir a declaração ou explicar a diferença.", "Olá! Li o artigo sobre as cartas do fisco. Recebi uma mensagem da Receita."),
  ("Quero saber o que o fisco já vê", "Somamos notas, cartões, retenções e declarações do mesmo período e mostramos onde a empresa aparece com dois valores diferentes e por quê.", "Olá! Li o artigo sobre as cartas do fisco. Quero comparar meus números com os da Receita."),
  ("Meus clientes atrasam e a cobrança não rende", "Montamos mensagens com data, valor e próximo passo, testamos em dois grupos e medimos qual traz mais pagamento em quinze dias.", "Olá! Li o artigo sobre as cartas do fisco. Quero melhorar minha cobrança.")],
 venda=dict(h="De 28.443 avisos, 15.999 terminaram em auto", abre="A diferença entre os dois grupos começou por abrir a mensagem e entender os números. Uma comparação trimestral entre notas, banco e declarações reduz a chance de receber o aviso e encurta a resposta quando ele chega. Montamos essa rotina no tamanho da empresa e deixamos claro quem faz cada parte:",
  faz=["comparamos as fontes que o fisco usa com as que a empresa declarou;", "respondemos avisos com cálculo, documento e prazo anotado;", "criamos lembretes de vencimento e a leitura semanal da caixa postal."],
  manda="Diga o regime da empresa e se existe alguma mensagem aberta no e-CAC. O texto do aviso, sem senhas, já permite começar.", prazo=None,
  msg="Olá! Li o artigo sobre as cartas do fisco. Minha empresa está no regime "))
TEMA = "economia-e-comportamento"
OUTROS_TEMAS = ["credito-e-nota-fiscal"]
SUBTEMA = "como-a-empresa-decide"
AREA = "consultoria-tributaria"
ANCORA = "experimentos com cartas do fisco"
CONVITE = ("Chegou uma mensagem da Receita? Conte o que ela diz, e explicamos o que responder.", None)
CAPA = ("consult", lambda c: f'{c.doc(190, 140, 240, 340, 5)}{c.arrow(480, 320, 610, 320)}{c._pessoa(760, 300, 1.3)}{c.coin(1000, 400, 74, "67%", fs=44)}')
