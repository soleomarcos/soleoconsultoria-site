"""Texto completo da página de setor, revisado com a skill revisao-academica-soleo. Só entra texto aprovado pelo Marcos.

Setor com texto aqui troca a abertura, as regras e o comentário da conta por estas partes; os demais seguem com setores.py.
A ordem é fixa: resumo; contexto e pergunta; conceitos; fundamento; demonstração; discussão; conclusão; referências.
Esses nomes são o roteiro interno e NÃO aparecem na página: o subtítulo e a abertura falam do negócio do leitor,
com linguagem de marketing e sem alarme (Marcos, 25/12/2026).
Parágrafo: uma string. [texto](link), **negrito**. {tabela} = conta de setores.py; {grafico} = gráfico do campo "grafico".
tabela também pode ser um dict (titulo, cab, linhas, total, fonte), quando a conta de setores.py não basta. grafico com "linhas" desenha retas prontas,
cada uma com nome, classe (l = cheia, r = tracejada), pontos da reta e pontos rotulados.
"""

TEXTO = {
    "bares": {
        "rev": "2026-12-28",
        "resumo": "Em 2027, o bar que está fora do Simples paga 10,5% de CBS e IBS no chope e 6,3% na porção feita na casa. No nosso exemplo, quem vende R$ 100.000 por mês recolhe R$ 4.557, porque desconta o imposto que veio nas compras. Entre os fatores testados, o que mais altera esse valor é a distância entre o custo e o preço da bebida alcoólica. A conta supõe compra com nota e imposto somado ao preço, e você pode refazê-la com os seus números.",
        "partes": [
            ("Quanto o seu bar vai pagar em 2027", [
                "Você provavelmente forma o preço do chope a partir do custo do barril, do aluguel e da equipe. Em 2027 entra nessa conta um imposto que aparece separado na nota e que segue regras diferentes para a bebida alcoólica e para a comida. O preço calculado pelo método antigo pode, por isso, deixar uma margem menor do que a esperada.",
                "Quanto o seu bar vai recolher por mês, e o que mais altera esse valor? A resposta interessa a quem está fora do Simples ou estuda sair dele, porque é nesse regime que o imposto passa a depender das compras, e não só do faturamento.",
            ]),
            ("CBS, IBS, débito e crédito em linguagem simples", [
                "A CBS é a contribuição federal que substitui o PIS e a Cofins. O IBS é o imposto de estados e municípios que substitui, aos poucos, o ICMS e o ISS. Os dois incidem sobre a venda de bens e serviços e têm praticamente as mesmas regras, razão pela qual são calculados juntos aqui.",
                "Débito é o imposto sobre o que o bar vende. Crédito é o imposto que veio nas compras e pode ser descontado. O bar recolhe a diferença: se vende com R$ 100 de débito e comprou com R$ 40 de crédito, paga R$ 60. Na prática, cada empresa paga sobre o valor que acrescentou ao produto.",
                "Regime regular é a forma de apuração em que essa conta de débito e crédito é feita todo mês. No Simples, ao contrário, a empresa paga uma guia única, o DAS, calculada sobre a receita. A conta desta página é a do regime regular, com as alíquotas de 2027: 10,4% de CBS e 0,1% de IBS, que somam 10,5%.",
            ]),
            ("Por que o chope paga mais que a porção", [
                "A comida servida em bares e a bebida sem álcool preparada na casa pagam uma alíquota 40% menor (Brasil, 2025, arts. 273, § 1º, e 275). Em vez de 10,5%, a porção de fritas paga 6,3%. A redução não alcança a bebida alcoólica, mesmo quando o drinque é preparado no balcão, nem o produto comprado pronto para revenda (Brasil, 2025, art. 273, § 2º). O chope, portanto, paga 10,5%.",
                "A lei não declara o motivo dessa exclusão. Nossa interpretação é que ela acompanha o Imposto Seletivo, tributo cobrado uma única vez, no início da cadeia, sobre produtos como as bebidas alcoólicas, e que não gera crédito (Brasil, 2025, arts. 410 e 412). As duas regras se somam no caixa do bar, que compra a bebida com o Seletivo já incluído no custo e a revende sem o desconto que vale para a cozinha.",
                "O crédito compensa parte desse efeito. O bar desconta a CBS e o IBS das compras, desde que tenha nota fiscal eletrônica regular e que o imposto da etapa anterior tenha sido pago (Brasil, 2025, art. 47). A nota do fornecedor passa, assim, a influenciar o custo do produto.",
            ]),
            ("A conta do mês, passo a passo", [
                "O exemplo é de um bar que vende R$ 100.000 por mês. Os valores da Tabela 1 estão sem imposto, isto é, supõem que ele seja somado ao preço pago pelo cliente. A primeira etapa é aplicar a cada venda a sua alíquota, porque bebida e comida seguem regras distintas. A segunda é fazer o mesmo com as compras, para saber quanto pode ser descontado.",
                "{tabela}",
                "O débito de R$ 9.240 menos o crédito de R$ 4.683 resulta em R$ 4.557. A bebida alcoólica explica a maior parte: o bar acrescenta R$ 38.000 ao custo dela, e 10,5% desse valor são R$ 3.990. A cozinha gera R$ 1.554, e a energia e o aluguel descontam R$ 987.",
                "A comparação com um restaurante mostra por que a alíquota, sozinha, engana. O [restaurante do nosso exemplo](https://www.soleoconsultoria.com.br/reforma-tributaria-por-setor/restaurantes/) recolhe R$ 4.585 a cada R$ 100.000 vendidos, quase o mesmo que o bar. O débito dele é menor, de R$ 7.350, porque vende mais comida. O crédito também é menor, de R$ 2.765, porque gasta menos com mercadoria tributada. As duas diferenças se anulam.",
            ]),
            ("E se o custo da bebida ou o preço mudar?", [
                "O resultado muda quando muda o custo da bebida, como mostra o Gráfico 1. Se o bar vender os mesmos R$ 70.000 gastando R$ 20.000, e não R$ 32.000, o crédito diminui e o recolhimento sobe para R$ 5.817. Abaixo de um custo aproximado de R$ 31.700, o bar recolhe mais do que o restaurante; acima dele, recolhe menos.",
                "{grafico}",
                "O preço é a segunda premissa. Se o cliente continuar pagando R$ 100.000 com o imposto incluído, o recolhimento cai para R$ 3.747, mas a receita do bar cai para R$ 91.570. O imposto menor, nesse caso, acompanha uma margem menor.",
                "A regra brasileira tem paralelo no exterior. Em janeiro de 2026, Portugal cobrava 13% sobre a comida de restaurante e 23% sobre a bebida alcoólica; na França, eram 10% e 20%. A Itália aparece na mesma tabela com 10% para as duas (Hotrec, 2026). São impostos sobre o valor acrescentado, como a CBS e o IBS, embora com alíquotas e transição próprias. A experiência francesa ajuda na decisão de preço: quando o imposto dos restaurantes caiu de 19,6% para 5,5%, em 2009, os donos ficaram com 41% do benefício, e os preços recuaram pouco (Benzarti; Carloni, 2019). O estudo trata de uma redução, em outro país, e por isso indica apenas que o repasse ao preço não é automático.",
                "Há exceções. O aluguel só gera crédito se o locador for contribuinte, e o fornecedor do Simples transfere crédito limitado ao que pagou nesse regime (Brasil, 2025, art. 47, § 9º). As alíquotas do Imposto Seletivo dependem de lei ordinária (Brasil, 2025, art. 422) e podem alterar o custo da bebida.",
            ]),
            ("O que decidir antes de 1º de março", [
                "No exemplo, o bar recolhe R$ 4.557 por mês, e, entre os fatores testados, o que mais altera esse valor é a diferença entre o custo e o preço da bebida alcoólica. A alíquota define o débito, e o crédito das compras determina quanto dele será recolhido.",
                "A decisão a tomar é de preço: repassar o imposto, absorvê-lo ou dividir o efeito. Ela pede, para cada bebida, o custo na última nota, o preço atual e o imposto destacado pelo fornecedor. Convém reunir esses dados antes de 1º de março de 2027, data prevista para o início da cobrança da CBS.",
            ]),
        ],
        "alem_h": "Dois assuntos que também pesam no caixa do bar",
        "tabela": "CBS e IBS de um bar em um mês de 2027",
        # saldo do mês conforme o custo da compra de índice "compra"; a venda fica igual
        "grafico": {
            "titulo": "Imposto do bar conforme o custo da bebida, com venda constante",
            "x": "Custo mensal das bebidas alcoólicas (R$)", "compra": 0, "de": 16000, "ate": 56000, "passo": 8000,
            "pontos": [20000, 32000, 44000], "ref": ("Restaurante", 4585),
        },
        "refs": [
            "BENZARTI, Youssef; CARLONI, Dorian. Who really benefits from consumption tax cuts? Evidence from a large VAT reform in France. **American Economic Journal: Economic Policy**, v. 11, n. 1, p. 38-63, 2019. Versão de trabalho disponível em: <https://www.nber.org/papers/w23848>. Acesso em: 25 dez. 2026.",
            "BRASIL. **Lei nº 8.078, de 11 de setembro de 1990**. Texto atualizado. Brasília, DF: Câmara dos Deputados. Disponível em: <https://www2.camara.leg.br/legin/fed/lei/1990/lei-8078-11-setembro-1990-365086-normaatualizada-pl.html>. Acesso em: 28 dez. 2026.",
            "BRASIL. **Lei nº 10.406, de 10 de janeiro de 2002**. Texto atualizado. Brasília, DF: Câmara dos Deputados. Disponível em: <https://www2.camara.leg.br/legin/fed/lei/2002/lei-10406-10-janeiro-2002-432893-normaatualizada-pl.html>. Acesso em: 28 dez. 2026.",
            "BRASIL. **Lei Complementar nº 214, de 16 de janeiro de 2025**. Texto atualizado. Brasília, DF: Câmara dos Deputados. Disponível em: <https://www2.camara.leg.br/legin/fed/leicom/2025/leicomplementar-214-16-janeiro-2025-796905-normaatualizada-pl.html>. Acesso em: 25 dez. 2026.",
            "HOTREC. **VAT rates in the hospitality sector**. [Tabela de alíquotas em 1º jan. 2026]. Disponível em: <https://www.wko.at/tourismus-freizeitwirtschaft/gastronomie/hotrec-table-rates.pdf>. Acesso em: 25 dez. 2026.",
        ],
    },
    "comercio-de-veiculos-usados": {
        "resumo": "Em 2027, a revenda que está fora do Simples paga CBS e IBS sobre um valor próximo da margem, desde que comprove quanto pagou pelo carro. No nosso exemplo, um carro comprado de pessoa física por R$ 68.000 e vendido por R$ 80.000, preço final, deixa R$ 147 de imposto a recolher. Sem o documento da compra, o mesmo carro deixa R$ 7.287. O preço de venda também altera o resultado, e você pode refazer a conta com os números do seu estoque.",
        "partes": [
            ("Quanto sua loja vai pagar por carro vendido", [
                "Na mesa de compra, você calcula se o carro vale a pena pela diferença entre o que paga ao dono e o que o mercado aceita pagar. Hoje, fora do Simples, o PIS e a Cofins seguem esse raciocínio, porque incidem só sobre a diferença entre a venda e a compra (Brasil, 1998, art. 5º; Receita Federal, 2021, pergunta 23). Em 2027 a CBS ocupa o lugar dos dois e passa a ser calculada sobre o preço de venda, com um desconto que depende de prova.",
                "Quanto a sua loja vai recolher em cada carro, e o que faz esse valor subir ou descer? A resposta interessa à revenda que está fora do Simples ou pretende recolher a CBS e o IBS fora da guia única, porque só nesse caso existe o desconto. Ela ajuda a decidir por quanto comprar e que documento pedir.",
            ]),
            ("CBS, IBS e crédito, na linguagem da loja", [
                "A CBS é a contribuição federal que substitui o PIS e a Cofins. O IBS é o imposto de estados e municípios que substitui, aos poucos, o ICMS e o ISS. Os dois incidem sobre a venda e seguem praticamente as mesmas regras, por isso são calculados juntos aqui: 10,4% de CBS e 0,1% de IBS, ou 10,5% em 2027.",
                "Débito é o imposto calculado sobre a venda. Crédito é o valor que a loja desconta do débito, em geral o imposto que veio destacado na nota de quem vendeu para ela. O recolhimento é a diferença entre os dois, de modo que cada empresa paga sobre o que acrescentou ao preço.",
                "O antigo dono do carro não destaca imposto, porque é pessoa física. Para que a loja tenha o que descontar, existe o crédito presumido, um desconto calculado como se o imposto tivesse sido cobrado na compra. É ele que aproxima a conta da sua margem, isto é, da diferença entre compra e venda.",
            ]),
            ("Por que a loja não paga sobre o carro inteiro", [
                "A loja no regime regular, que apura débito e crédito todo mês, tem crédito presumido quando compra, para revender, um bem usado de pessoa física que não é contribuinte ou de MEI. O crédito é a alíquota aplicada ao valor da compra registrado em documento aceito pela administração tributária, e só abate o imposto da revenda daquele mesmo carro (Brasil, 2025, art. 171, §§ 1º e 2º).",
                "A lei não declara o motivo da regra. Koch (2025) a explica pela não cumulatividade, princípio que evita cobrar imposto sobre imposto. O histórico do carro ajuda a entender: ele foi tributado quando novo, e parte desse imposto continua no preço que você paga ao antigo dono.",
                "O crédito depende de outra regra, a do documento fiscal. A própria loja emite a nota da compra, com a identificação e a declaração do vendedor, o valor pago, a data e o valor do crédito, e o Renavam precisa constar nas notas de compra e de venda (Brasil, 2026, art. 258). O imposto da venda começa a ser definido, portanto, no dia em que o carro entra na loja.",
            ]),
            ("A conta de um carro, passo a passo", [
                "No exemplo, sua loja comprou o carro de uma pessoa física por R$ 68.000 e gastou R$ 3.000 em oficina, vistoria e anúncio, mais R$ 315 de imposto destacado nessas notas. Como o cliente de usados compara o preço final, a primeira coluna da Tabela 1 supõe que os R$ 80.000 já incluam CBS e IBS. A segunda supõe que o imposto seja somado ao preço. O ICMS fica fora porque, até 2032, não entra na base dos dois tributos (Brasil, 2025, art. 12, § 2º).",
                "{tabela}",
                "O primeiro passo separa o imposto do preço, porque a CBS e o IBS não incidem sobre si mesmos: R$ 80.000 divididos por 1,105 dão R$ 72.398, e o débito é de R$ 7.602. O segundo desconta o crédito do carro, 10,5% de R$ 68.000, permitido porque o vendedor é pessoa física e o valor está documentado. O terceiro desconta o imposto das despesas, porque a loja usou esses serviços para vender o carro.",
                "O crédito do carro cobre 94% do débito e explica quase todo o resultado. Hoje, no lucro presumido, a mesma venda paga R$ 438 de PIS e Cofins, que são 3,65% da diferença de R$ 12.000. Na segunda coluna o imposto é maior, e a loja ainda assim ganha mais, porque é o cliente quem paga os R$ 8.400 acrescentados ao preço.",
            ]),
            ("E se o preço, o documento ou o vendedor mudar?", [
                "O preço de venda é a primeira variável, como mostra o Gráfico 1. Até R$ 75.140, que são os R$ 68.000 da compra acrescidos de 10,5%, o crédito cobre todo o débito, e o excedente não serve para outro carro. Acima disso, cada R$ 1.000 a mais no preço geram cerca de R$ 95 de imposto. A conta passa a de hoje perto de R$ 79.600 ou, com o crédito das despesas, perto de R$ 85.000.",
                "{grafico}",
                "O documento é a segunda variável. Sem ele, o crédito de R$ 7.140 deixa de existir, o débito continua igual, e a sobra da loja cai de R$ 8.538 para R$ 1.398.",
                "A África do Sul dá crédito parecido em bens usados, e Botes (2022), que estuda imóveis, relata compras com valor inflado para aumentá-lo, risco que a prova exigida aqui reduz. A União Europeia decidiu de outro modo e tributa só a margem do revendedor (União Europeia, 2006, arts. 313 a 315). Com a alíquota brasileira e antes das despesas, o método europeu daria R$ 1.140 no carro de R$ 80.000, contra R$ 462 aqui. As alíquotas de lá são outras, e a comparação mede só o método.",
                "O vendedor é a terceira. Se for empresa, vale o imposto destacado na nota, com regra própria para carro de frota comprado até 2026 (Brasil, 2025, arts. 406 e 407). A oficina do Simples transfere só o crédito do que paga na guia única (Brasil, 2025, art. 47, § 9º).",
                "Resta um ponto em aberto. A cobrança começa em 1º de março de 2027 por acordo homologado no STF, que ainda passa pelo plenário (Advocacia-Geral da União, 2026). Para carro comprado a partir de janeiro, o crédito da CBS usa a alíquota da data da compra (Brasil, 2025, art. 171, § 1º), e não localizamos orientação sobre janeiro e fevereiro. Convém controlá-las à parte.",
            ]),
            ("O que decidir antes de 1º de março", [
                "No exemplo, a loja recolhe R$ 147 com a compra documentada e R$ 7.287 sem ela. O imposto acompanha a margem enquanto houver prova do preço pago e começa a existir quando o preço final passa do valor da compra multiplicado por 1,105.",
                "A decisão é de compra e de preço. Para cada carro do estoque, reúna a nota de entrada, o comprovante de pagamento, a declaração do antigo dono e o Renavam. Depois calcule o preço final com o imposto dentro e veja se a sobra paga comissão, garantia e despesas da loja. Convém terminar a revisão antes de 1º de março de 2027, data prevista para o início da cobrança.",
            ]),
        ],
        "tabela": {
            "titulo": "CBS e IBS na revenda de um carro usado em 2027 (em R$)",
            "cab": ["Etapa", "Preço final de 80.000", "80.000 mais imposto"],
            "linhas": [
                ["O cliente paga", "80.000", "88.400"],
                ["Preço sem o imposto (base)", "72.398", "80.000"],
                ["Débito: 10,5% da base", "7.602", "8.400"],
                ["Crédito do carro: 10,5% de 68.000", "7.140", "7.140"],
                ["Crédito das despesas: 10,5% de 3.000", "315", "315"],
                ["Imposto a recolher", "147", "945"],
            ],
            "total": ["Sobra para a loja", "8.538", "16.140"],
            "fonte": "elaboração própria, com valores hipotéticos e alíquotas de Brasil (2025). A sobra é o que o cliente paga menos o carro, as despesas com imposto e o valor recolhido; dela ainda saem comissão, ICMS, imposto de renda e CSLL.",
        },
        # duas retas por preço final p: 2027 = máx(0; p × 10,5/110,5 − 7.140) e hoje = 3,65% × (p − 68.000)
        "grafico": {
            "titulo": "Imposto de um carro comprado por R$ 68.000, conforme o preço final",
            "sub": "Em R$, antes do crédito das despesas",
            "x": "Preço final pago pelo cliente (R$)", "eixo_x": [72000, 76000, 80000, 84000, 88000], "eixo_y": [0, 500, 1000, 1500],
            "linhas": [
                ("CBS e IBS em 2027", "l", [(72000, 0), (75140, 0), (88000, 1222)], [(75140, 0), (80000, 462), (84000, 842), (88000, 1222)]),
                ("PIS e Cofins hoje", "r", [(72000, 146), (88000, 730)], [(88000, 730)]),
            ],
        },
        "refs": [
            "ADVOCACIA-GERAL DA UNIÃO. **Ministro Toffoli homologa acordo e adia início da reforma tributária**. Brasília, DF, 21 dez. 2026. Disponível em: <https://www.gov.br/agu/pt-br/comunicacao/noticias/ministro-toffoli-homologa-acordo-e-adia-inicio-da-reforma-tributaria-1>. Acesso em: 25 dez. 2026.",
            "BOTES, M. Aantekening: Denkbeeldige insetbelasting op tweedehandse vaste eiendom: Te goed om waar te wees, of nie goed genoeg nie? **LitNet Akademies**, v. 19, n. 2, p. 492-509, 2022. Disponível em: <https://www.litnet.co.za/wp-content/uploads/2022/09/LitNet_Akademies_j19n2e7_Botes.pdf>. Acesso em: 25 dez. 2026.",
            "BRASIL. **Decreto nº 12.955, de 29 de abril de 2026**. Brasília, DF: Câmara dos Deputados. Disponível em: <https://www2.camara.leg.br/legin/fed/decret/2026/decreto-12955-29-abril-2026-799019-publicacaooriginal-179077-pe.html>. Acesso em: 25 dez. 2026.",
            "BRASIL. **Lei nº 8.078, de 11 de setembro de 1990**. Texto atualizado. Brasília, DF: Câmara dos Deputados. Disponível em: <https://www2.camara.leg.br/legin/fed/lei/1990/lei-8078-11-setembro-1990-365086-normaatualizada-pl.html>. Acesso em: 25 dez. 2026.",
            "BRASIL. **Lei nº 9.716, de 26 de novembro de 1998**. Texto atualizado. Brasília, DF: Câmara dos Deputados. Disponível em: <https://www2.camara.leg.br/legin/fed/lei/1998/lei-9716-26-novembro-1998-372325-normaatualizada-pl.html>. Acesso em: 25 dez. 2026.",
            "BRASIL. **Lei nº 10.406, de 10 de janeiro de 2002**. Texto atualizado. Brasília, DF: Câmara dos Deputados. Disponível em: <https://www2.camara.leg.br/legin/fed/lei/2002/lei-10406-10-janeiro-2002-432893-normaatualizada-pl.html>. Acesso em: 25 dez. 2026.",
            "BRASIL. **Lei nº 13.111, de 25 de março de 2015**. Brasília, DF: Câmara dos Deputados. Disponível em: <https://www2.camara.leg.br/legin/fed/lei/2015/lei-13111-25-marco-2015-780399-publicacaooriginal-146525-pl.html>. Acesso em: 25 dez. 2026.",
            "BRASIL. **Lei Complementar nº 214, de 16 de janeiro de 2025**. Texto atualizado. Brasília, DF: Câmara dos Deputados. Disponível em: <https://www2.camara.leg.br/legin/fed/leicom/2025/leicomplementar-214-16-janeiro-2025-796905-normaatualizada-pl.html>. Acesso em: 25 dez. 2026.",
            "KOCH, Deonísio. **Tratamento para o setor de revenda de veículos usados na reforma tributária**. São Paulo: Colégio Notarial do Brasil, 3 fev. 2025. Disponível em: <https://cnbsp.org.br/2025/02/03/artigo-tratamento-para-o-setor-de-revenda-de-veiculos-usados-na-reforma-tributaria-por-deonisio-koch/>. Acesso em: 25 dez. 2026.",
            "RECEITA FEDERAL. **Perguntas e respostas pessoa jurídica 2021**: capítulo XXII, contribuição para o PIS/Pasep e Cofins incidentes sobre a receita ou o faturamento. Brasília, DF, 2021. Disponível em: <https://www.gov.br/receitafederal/pt-br/assuntos/orientacao-tributaria/declaracoes-e-demonstrativos/ecf/perguntas-e-respostas-pessoa-juridica-2021-arquivos/capitulo-xxii-contribuicao-para-o-pis-pasep-e-cofins-incidentes-sobre-a-receita-ou-o-faturamento-2021.pdf>. Acesso em: 25 dez. 2026.",
            "UNIÃO EUROPEIA. **Diretiva 2006/112/CE do Conselho, de 28 de novembro de 2006**. Título XII, capítulo 4, arts. 311 a 343. Texto em inglês disponível em: <https://www.legislation.gov.uk/eudr/2006/112/title/XII/chapter/4>. Acesso em: 25 dez. 2026.",
        ],
    },
    "produtores-rurais-pj": {
        "rev": "2026-12-28",
        "resumo": "Em 2027, o produtor rural com receita abaixo de R$ 3,6 milhões por ano fica fora da CBS e do IBS, mas pode optar por entrar. No nosso exemplo, com R$ 250.000 de soja por mês, as duas escolhas quase empatam: ficar fora rende R$ 238 a mais. O resultado depende de quanto você gasta além de adubo, semente e defensivo e de como o comprador trata o imposto na formação do preço.",
        "partes": [
            ("Entrar ou ficar de fora: o que muda na sua receita", [
                "Você fecha a venda da safra olhando a cotação, o frete e o prazo de pagamento. A partir de 2027, a mesma carga pode valer mais ou menos para o comprador conforme a sua situação no imposto, porque dela depende o valor que ele consegue descontar. A sua condição tributária passa, assim, a fazer parte da conversa sobre preço.",
                "Vale a pena optar por pagar CBS e IBS quando a lei permite ficar de fora? A pergunta interessa ao produtor, pessoa física ou empresa fora do Simples, que recebe menos de R$ 3,6 milhões por ano. Acima desse valor não há escolha.",
            ]),
            ("CBS, IBS e crédito, na linguagem da fazenda", [
                "A CBS é a contribuição federal que substitui o PIS e a Cofins. O IBS é o imposto de estados e municípios que substitui, aos poucos, o ICMS e o ISS. Os dois incidem sobre a venda e somam 10,5% em 2027: 10,4% de CBS e 0,1% de IBS.",
                "Contribuinte é quem cobra esse imposto na venda e o entrega ao governo. Débito é o imposto da venda. Crédito é o imposto que veio nas compras e pode ser descontado do débito. Quem não é contribuinte não cobra nada na venda e, em troca, não desconta o que pagou nas compras, que vira custo da lavoura.",
                "Para que esse custo não se perca, existe o crédito presumido. É um desconto dado a quem compra do produtor não contribuinte, calculado por um percentual que o governo fixa a cada ano. O crédito pertence ao comprador, e por isso só chega à fazenda se aparecer no preço.",
            ]),
            ("O que a lei dá a quem fica fora e a quem entra", [
                "O produtor com receita anual inferior a R$ 3,6 milhões não é contribuinte, e o limite é corrigido pelo IPCA (Brasil, 2025, arts. 164 e 167). Ele pode optar a qualquer tempo. A opção vale a partir do mês seguinte ao pedido, não pode ser desfeita no mesmo ano e continua nos anos seguintes até a renúncia (Brasil, 2025, arts. 165 e 166).",
                "Quem entra vende produto in natura, isto é, sem industrialização, com alíquota 60% menor, de 4,2% (Brasil, 2025, art. 137). A redução da venda não diminui o crédito das compras (Brasil, 2025, art. 47, § 10). Energia, peças, frete e serviços podem, portanto, gerar crédito de 10,5% contra um débito de 4,2%.",
                "Adubo, semente e defensivo seguem outra regra, que interfere na escolha. No fornecimento entre contribuintes, o imposto desses insumos é diferido, ou seja, fica para uma etapa posterior (Brasil, 2025, art. 138, § 2º). Como nada é cobrado na compra, também não há crédito (Brasil, 2025, art. 49; Calcini, 2025). O adiamento alcança ainda quem não é contribuinte, desde que declare que a produção irá para comprador com direito ao crédito presumido (Brasil, 2026, art. 214, § 3º). O maior gasto da lavoura fica, assim, quase neutro na decisão.",
            ]),
            ("A conta de um mês de soja, passo a passo", [
                "O exemplo é de uma fazenda que vende R$ 250.000 de soja por mês, ou R$ 3 milhões por ano. Ela gasta R$ 90.000 com insumos de imposto adiado e R$ 60.000 com energia, peças, frete e serviços, mais R$ 6.300 de imposto destacado nessas notas. A Tabela 1 supõe um comprador contribuinte, para quem o custo final da carga é o mesmo nos dois casos: R$ 250.000 depois do desconto.",
                "{tabela}",
                "Na primeira coluna, o comprador desconta o crédito presumido da soja, de 2,615% em 2027 (Valente, 2026). O percentual incide sobre o valor já sem o crédito, o que permite pagar R$ 256.538, descontar R$ 6.538 e ficar com o custo de R$ 250.000. Na segunda, ele paga R$ 260.500 e desconta os R$ 10.500 destacados na nota. O produtor abate desse débito os R$ 6.300 das compras e recolhe R$ 4.200.",
                "A diferença de R$ 238 vem de uma comparação simples. Quem opta recupera o imposto das próprias compras, de R$ 6.300. Quem não opta perde esse valor e recebe no preço o crédito presumido, de R$ 6.538. O percentual oficial é uma média do setor, e a fazenda ganha com a opção quando gasta com itens tributados mais do que essa média supõe.",
            ]),
            ("E se o comprador, a compra ou a cultura mudar?", [
                "O gasto com itens tributados é a primeira variável, como mostra o Gráfico 1. As linhas se cruzam perto de R$ 62.300 por mês. Com gasto de R$ 80.000, a opção recupera R$ 8.400 e passa a render R$ 1.863 a mais; com R$ 40.000, ficar fora rende R$ 2.338 a mais.",
                "{grafico}",
                "O preço é a segunda variável, e pode inverter a conclusão. Faria (2026) observa que o produtor de commodity costuma aceitar o preço do mercado. Se o comprador pagar R$ 250.000 nos dois casos, com o imposto incluído, quem optou deve R$ 10.077 de débito e recolhe R$ 3.777. Ficar fora rende, então, esses R$ 3.777 a mais.",
                "A cultura também importa. O percentual é de 2,342% para o leite cru e de 4,118% para o milho (Valente, 2026). Para a mesma venda, o empate ocorre com gastos perto de R$ 55.800 no leite e de R$ 98.000 no milho, que exige mais compras tributadas para a opção compensar.",
                "Costa (2026) entende que a opção tende a favorecer quem investe em insumos e máquinas. Pela nossa leitura, depende do item: o insumo com imposto adiado não gera crédito, e as máquinas agrícolas listadas no regulamento têm alíquota zero para o produtor não contribuinte (Brasil, 2025, art. 110). A exportação direta favorece a opção, porque a venda não paga imposto e os créditos são mantidos (Brasil, 2025, art. 79).",
                "A Irlanda oferece escolha parecida. O agricultor sem registro no imposto sobre valor agregado recebe do comprador um acréscimo de 4,5% em 2026, contra 5,1% em 2025 (O'Sullivan, 2026), e o governo anunciou 4,8% para 2027 (O'Donnell, 2026). Lá o acréscimo é pago ao agricultor; aqui o crédito fica com o comprador. Nos dois países o percentual muda, e a conta precisa ser refeita todo ano.",
                "O fornecedor do Simples transfere crédito limitado ao que pagou nesse regime (Brasil, 2025, art. 47, § 9º), e o do diesel é o valor registrado na nota, e não 10,5% do preço (Brasil, 2025, art. 47, § 5º). O início da cobrança em 1º de março de 2027 ainda depende do plenário do STF (Advocacia-Geral da União, 2026).",
            ]),
            ("O que decidir antes de 1º de março", [
                "No exemplo, optar e não optar quase empatam quando o comprador preserva o valor do crédito no preço. A opção compensa quando os gastos tributados passam do ponto de empate da cultura ou na exportação direta. Se o comprador paga o mesmo preço total nos dois casos, ficar fora rende mais.",
                "Antes de decidir, peça ao comprador, por escrito, o preço para cada situação e some, nas notas de doze meses, o imposto das compras fora da lista de insumos. Para a opção valer em março, o pedido precisa ser feito até fevereiro. Como ela vale pelo ano todo, convém calcular a safra inteira.",
            ]),
        ],
        "alem_h": "Dois cuidados que protegem a safra e a fazenda",
        "tabela": {
            "titulo": "Um mês de venda de soja em 2027, sem e com a opção (em R$)",
            "cab": ["Etapa", "Sem optar", "Optando"],
            "linhas": [
                ["O comprador paga", "256.538", "260.500"],
                ["O comprador desconta", "6.538", "10.500"],
                ["Custo final do comprador", "250.000", "250.000"],
                ["Débito: 4,2% de 250.000", "0", "10.500"],
                ["Crédito: 10,5% de 60.000", "0", "6.300"],
                ["Imposto a recolher", "0", "4.200"],
            ],
            "total": ["Sobra para a fazenda", "100.238", "100.000"],
            "fonte": "elaboração própria, com valores hipotéticos, alíquotas de Brasil (2025) e percentual de Valente (2026). A sobra é o que o comprador paga menos os insumos (90.000), as demais compras com imposto (66.300) e o valor recolhido; dela ainda saem mão de obra, arrendamento, Funrural e imposto de renda.",
        },
        # opção: 10,5% × gasto tributado; fora: 250.000 × 2,615% = 6.538; empate em 62.262
        "grafico": {
            "titulo": "Quanto cada escolha devolve à fazenda, conforme o gasto tributado",
            "sub": "Em R$ por mês, com venda de R$ 250.000 em soja",
            "x": "Gasto com energia, peças, frete e serviços (R$)", "eixo_x": [20000, 40000, 60000, 80000, 100000], "eixo_y": [0, 3000, 6000, 9000, 12000],
            "alt": ("gasto", "valor"),
            "linhas": [
                ("Optando: imposto das compras recuperado", "l", [(20000, 2100), (100000, 10500)], [(40000, 4200), (60000, 6300), (80000, 8400)]),
                ("Sem optar: crédito presumido no preço", "r", [(20000, 6538), (100000, 6538)], [(100000, 6538)]),
            ],
        },
        "refs": [
            "ADVOCACIA-GERAL DA UNIÃO. **Ministro Toffoli homologa acordo e adia início da reforma tributária**. Brasília, DF, 21 dez. 2026. Disponível em: <https://www.gov.br/agu/pt-br/comunicacao/noticias/ministro-toffoli-homologa-acordo-e-adia-inicio-da-reforma-tributaria-1>. Acesso em: 25 dez. 2026.",
            "BRASIL. **Decreto nº 12.955, de 29 de abril de 2026**. Brasília, DF: Câmara dos Deputados. Disponível em: <https://www2.camara.leg.br/legin/fed/decret/2026/decreto-12955-29-abril-2026-799019-publicacaooriginal-179077-pe.html>. Acesso em: 28 dez. 2026.",
            "BRASIL. **Lei nº 8.870, de 15 de abril de 1994** [1994a]. Texto compilado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l8870.htm>. Acesso em: 28 dez. 2026.",
            "BRASIL. **Lei nº 8.929, de 22 de agosto de 1994** [1994b]. Texto atualizado. Brasília, DF: Câmara dos Deputados. Disponível em: <https://www2.camara.leg.br/legin/fed/lei/1994/lei-8929-22-agosto-1994-349613-normaatualizada-pl.html>. Acesso em: 28 dez. 2026.",
            "BRASIL. **Lei nº 10.406, de 10 de janeiro de 2002**. Texto atualizado. Brasília, DF: Câmara dos Deputados. Disponível em: <https://www2.camara.leg.br/legin/fed/lei/2002/lei-10406-10-janeiro-2002-432893-normaatualizada-pl.html>. Acesso em: 28 dez. 2026.",
            "BRASIL. **Lei Complementar nº 214, de 16 de janeiro de 2025**. Texto atualizado. Brasília, DF: Câmara dos Deputados. Disponível em: <https://www2.camara.leg.br/legin/fed/leicom/2025/leicomplementar-214-16-janeiro-2025-796905-normaatualizada-pl.html>. Acesso em: 28 dez. 2026.",
            "CALCINI, Fábio Pallaretti. Reforma tributária e o diferimento para CBS/IBS no agronegócio (parte 1). **Consultor Jurídico**, São Paulo, 18 jul. 2025. Disponível em: <https://www.conjur.com.br/2025-jul-18/reforma-tributaria-e-o-diferimento-para-cbs-ibs-no-agronegocio-parte-1/>. Acesso em: 28 dez. 2026.",
            "COSTA, Bruna Etiane. Produtor rural: vale a pena ser contribuinte? **Notícias Agrícolas**, 16 jun. 2026. Disponível em: <https://www.noticiasagricolas.com.br/noticia/422863>. Acesso em: 28 dez. 2026.",
            "FARIA, Luciano. **O creditamento na compra do produtor rural**: os dois caminhos e a necessidade de planejamento com a reforma tributária. São Paulo: Colégio Notarial do Brasil, 14 ago. 2026. Disponível em: <https://cnbsp.org.br/2026/08/14/artigo-o-creditamento-na-compra-do-produtor-rural-os-dois-caminhos-e-a-necessidade-de-planejamento-com-a-reforma-tributaria-por-luciano-faria/>. Acesso em: 28 dez. 2026.",
            "O'DONNELL, Charles. Budget 2027: farmer VAT flat rate to increase to 4.8%. **Agriland**, 6 out. 2026. Disponível em: <https://www.agriland.ie/farming-news/budget-2027-farmer-vat-flat-rate-to-increase-to-4-8/>. Acesso em: 28 dez. 2026.",
            "O'SULLIVAN, Kathleen. How is the VAT flat rate for farmers calculated? **Agriland**, 16 jul. 2026. Disponível em: <https://www.agriland.ie/farming-news/how-is-the-vat-flat-rate-for-farmers-calculated>. Acesso em: 28 dez. 2026.",
            "VALENTE, Fernanda. Crédito presumido de CBS e IBS para produtor rural tem percentuais definidos. **Consultor Jurídico**, São Paulo, 18 dez. 2026. Disponível em: <https://conjur.com.br/2026-dez-18/portaria-define-percentuais-de-credito-presumido-para-cbs-e-ibs-para-produtor-rural/>. Acesso em: 28 dez. 2026.",
        ],
    },
    "cartorios": {
        "rev": "2026-12-28",
        "resumo": "Em 2027, a CBS e o IBS somam 10,5% sobre os serviços do cartório. No nosso exemplo, com R$ 210.000 cobrados dos usuários por mês, o titular recolhe R$ 20.160 e mantém a sua sobra se puder acrescentar o imposto à tabela. Se não puder, a sobra cai R$ 19.955. O resultado depende, portanto, de duas definições: a autorização para cobrar o imposto à parte e o tratamento dos valores repassados ao Estado e aos fundos.",
        "partes": [
            ("O que muda no caixa da serventia", [
                "Você não escolhe o preço do ato. A tabela vem da lei estadual, e uma parte do que o usuário paga nem fica no cartório, porque segue para o tribunal e para fundos. Em 2027 entra nessa conta um imposto calculado sobre o serviço, e a tabela não foi feita pensando nele.",
                "Quem vai pagar esse imposto, o usuário ou o titular, e sobre qual valor? A resposta interessa a tabeliães, registradores e interinos. Fora do cartório, a empresa que sofre aumento de imposto pode rever o preço; na serventia, essa decisão depende do poder público.",
            ]),
            ("CBS, IBS e emolumentos, sem complicação", [
                "Emolumento é o valor que remunera o ato do cartório, fixado em tabela estadual. Repasse é a parcela cobrada junto com ele e destinada ao Estado, ao Judiciário ou a fundos. O recibo costuma mostrar os dois, mas o usuário paga um total só.",
                "A CBS é a contribuição federal que substitui o PIS e a Cofins. O IBS é o imposto de estados e municípios que substitui, aos poucos, o ICMS e o ISS. Em 2027 somam 10,5%: 10,4% de CBS e 0,1% de IBS. Para o titular, que trabalha como pessoa física e hoje não paga PIS nem Cofins sobre os emolumentos (Freitas, 2025), a CBS é um custo novo, e não uma troca.",
                "Débito é o imposto sobre o serviço prestado. Crédito é o imposto que veio nas compras e pode ser descontado. O titular recolhe a diferença. Salário não gera crédito, e por isso uma serventia com muita equipe e poucas compras desconta pouco.",
            ]),
            ("De onde vem a dúvida sobre o repasse", [
                "O imposto é calculado sobre o valor integral cobrado, incluídas taxas e outras importâncias recebidas como parte da operação (Brasil, 2025, art. 12, § 1º, V e VI). A CBS e o IBS ficam fora da própria base, assim como o ISS até 2032 (Brasil, 2025, art. 12, § 2º, I e V). A lei não traz exclusão específica para os repasses dos cartórios.",
                "A Anoreg/BR entende que os repasses deveriam ficar fora, porque não são receita do titular. Enquanto não houver regra nesse sentido, porém, recomenda calcular sobre o total cobrado e transferir o custo ao usuário (Anoreg/BR, 2026c). A recomendação é provisória e não obriga, mas indica o cálculo mais prudente.",
                "A transferência encontra outra regra. A lei dos emolumentos proíbe cobrar quantia não prevista na tabela (Brasil, 2000, art. 3º, III) e, ao mesmo tempo, exige que o valor corresponda ao custo efetivo e à remuneração adequada do serviço (Brasil, 2000, art. 1º). Na nossa leitura, a segunda norma sustenta o pedido de acréscimo, e a primeira recomenda que ele venha por ato do Estado ou da corregedoria. Foi o que ocorreu com o ISS no Rio de Janeiro, onde lei de 2015 e provimento de 2016 permitiram somá-lo aos emolumentos (Filippo, 2026).",
            ]),
            ("A conta de um mês, em três situações", [
                "O exemplo é de um cartório que recebe R$ 210.000 por mês: R$ 150.000 de emolumentos do titular e R$ 60.000 de repasses. Ele gasta R$ 15.000 com sistemas e serviços e R$ 10.000 de aluguel, mais R$ 1.890 de imposto destacado nessas notas. A Tabela 1 altera a base do imposto e quem o suporta.",
                "{tabela}",
                "Na primeira situação, só os emolumentos são tributados. Na segunda, o repasse também entra, e o recolhimento sobe R$ 6.300, que são 10,5% de R$ 60.000. A sobra é igual nas duas, porque o usuário paga o acréscimo. A inclusão do repasse encarece o ato, mas não reduz, sozinha, a renda do titular.",
                "Na terceira, o usuário paga só a tabela, e o imposto precisa caber nos R$ 210.000. A base é esse valor dividido por 1,105, ou R$ 190.045, e o débito é de R$ 19.955. O repasse continua devido por inteiro, de modo que toda a diferença sai do titular: a sobra cai 16%, de R$ 125.000 para R$ 105.045, antes da folha.",
            ]),
            ("E se o Estado autorizar só uma parte?", [
                "O Gráfico 1 mostra as situações intermediárias. Cada R$ 1.000 que o cartório puder cobrar além da tabela reduz a perda em cerca de R$ 905, já que o próprio acréscimo é tributado. A perda só desaparece com R$ 22.050 de acréscimo, se o repasse for tributado, ou com R$ 15.750, se for excluído da base.",
                "{grafico}",
                "As compras são a segunda variável. No exemplo, o crédito cobre menos de 10% do débito. Santos e Formigoni ([2025]) chegam a resultado semelhante em simulações com a alíquota estimada para o fim da transição: a carga tende a subir, com variação conforme a equipe e a tecnologia. Freitas (2026) receia que o crédito fique restrito ao gasto indispensável, como no imposto de renda. Lemos a lei de forma mais ampla, porque ela exclui o uso pessoal e as hipóteses que enumera, sem exigir essa prova (Brasil, 2025, art. 47).",
                "Dois países resolveram a questão na própria conta. Na Alemanha, os honorários do notário são fixados em lei e o imposto sobre valor agregado é somado a eles (Bundesnotarkammer, [2026]). Na França, a taxa de 20% incide sobre os emolumentos, e os tributos arrecadados para o Estado aparecem em separado (Service-Public, 2026). São sistemas com alíquotas e carreiras diferentes, mas mostram que preço tabelado e imposto à parte são compatíveis.",
                "O ISS continua até 2032, e há dúvida sobre a inclusão da CBS na sua base; a Anoreg/BR (2026c) recomenda consulta formal ao município. O início da cobrança em 1º de março de 2027 ainda depende do plenário do STF (Advocacia-Geral da União, 2026).",
            ]),
            ("O que decidir antes de 1º de março", [
                "No exemplo, o imposto recai sobre o usuário quando o acréscimo é autorizado e sobre o titular quando não é. O tratamento do repasse define quanto será recolhido; a autorização define quem paga.",
                "Três providências cabem agora: verificar se a lei ou a corregedoria do seu Estado já disciplinou o acréscimo, separar no sistema emolumentos, repasses e imposto, e reunir as notas de compra dos últimos doze meses para estimar o crédito. Se não houver ato estadual, convém pedir orientação por escrito à corregedoria antes da primeira cobrança, porque a resposta documentada orienta a tabela e a prestação de contas.",
            ]),
        ],
        "alem_h": "Dois cuidados de gestão que protegem o titular",
        "hoje": "ISS, conforme a lei do município",
        "tabela": {
            "titulo": "CBS e IBS de um cartório em um mês de 2027 (em R$)",
            "cab": ["Etapa", "Repasse fora da base", "Repasse na base", "Sem acréscimo à tabela"],
            "linhas": [
                ["O usuário paga", "225.750", "232.050", "210.000"],
                ["Base do imposto", "150.000", "210.000", "190.045"],
                ["Débito: 10,5% da base", "15.750", "22.050", "19.955"],
                ["Crédito das compras", "1.890", "1.890", "1.890"],
                ["Imposto a recolher", "13.860", "20.160", "18.065"],
            ],
            "total": ["Sobra do titular", "125.000", "125.000", "105.045"],
            "fonte": "elaboração própria, com valores hipotéticos e alíquotas de Brasil (2025). O crédito soma 10,5% de 15.000 e 3,15% de 10.000 (aluguel, se o locador for contribuinte). A sobra é o que o usuário paga menos os repasses (60.000), as compras com imposto (26.890) e o valor recolhido; dela ainda saem folha, ISS e imposto de renda.",
        },
        # acréscimo e: perda = (B + e) × 10,5/110,5 − e, com B = 210.000 (repasse na base) ou 150.000 (fora)
        "grafico": {
            "titulo": "Perda mensal do titular, conforme o acréscimo autorizado",
            "sub": "Em R$ por mês",
            "x": "Valor cobrado do usuário além da tabela (R$)", "eixo_x": [0, 6000, 12000, 18000, 24000], "eixo_y": [0, 5000, 10000, 15000, 20000],
            "alt": ("acréscimo", "perda"),
            "linhas": [
                ("Repasse na base do imposto", "l", [(0, 19955), (22050, 0)], [(a, b, (9, -9, "start")) for a, b in ((6000, 14525), (12000, 9095), (18000, 3665))]),
                ("Repasse fora da base", "r", [(0, 14253), (15750, 0)], [(6000, 8824)]),
            ],
        },
        "refs": [
            "ADVOCACIA-GERAL DA UNIÃO. **Ministro Toffoli homologa acordo e adia início da reforma tributária**. Brasília, DF, 21 dez. 2026. Disponível em: <https://www.gov.br/agu/pt-br/comunicacao/noticias/ministro-toffoli-homologa-acordo-e-adia-inicio-da-reforma-tributaria-1>. Acesso em: 25 dez. 2026.",
            "ASSOCIAÇÃO DOS NOTÁRIOS E REGISTRADORES DO BRASIL (ANOREG/BR). **Recomendação nº 2/2026**: orientações práticas sobre a implementação do IBS e da CBS na atividade notarial e registral. Brasília, DF, 7 out. 2026a. Disponível em: <https://www.anoreg.org.br/site/wp-content/uploads/2026/10/Recomendacao_ANOREG_BR_002_2026_.pdf>. Acesso em: 28 dez. 2026.",
            "ASSOCIAÇÃO DOS NOTÁRIOS E REGISTRADORES DO BRASIL (ANOREG/BR). **Recomendação nº 3/2026**: novo CNPJ para titulares e interinos de cartórios. Brasília, DF, 1 dez. 2026b. Disponível em: <https://cnbmg.org.br/wp-content/uploads/2026/12/Recomendacao_ANOREG_BR_003_2026_.pdf>. Acesso em: 28 dez. 2026.",
            "ASSOCIAÇÃO DOS NOTÁRIOS E REGISTRADORES DO BRASIL (ANOREG/BR). **Recomendação nº 4/2026**: reforma tributária do consumo, IBS e CBS na atividade notarial e registral. Brasília, DF, 14 dez. 2026c. Disponível em: <https://www.irib.org.br/wp-content/uploads/2026/12/Recomendacao_004_2026_ANOREG_Brasil.pdf>. Acesso em: 28 dez. 2026.",
            "BRASIL. **Lei nº 8.935, de 18 de novembro de 1994**. Texto atualizado. Brasília, DF: Câmara dos Deputados. Disponível em: <https://www2.camara.leg.br/legin/fed/lei/1994/lei-8935-18-novembro-1994-349616-normaatualizada-pl.html>. Acesso em: 28 dez. 2026.",
            "BRASIL. **Lei nº 10.169, de 29 de dezembro de 2000**. Texto atualizado. Brasília, DF: Câmara dos Deputados. Disponível em: <https://www2.camara.leg.br/legin/fed/lei/2000/lei-10169-29-dezembro-2000-357020-normaatualizada-pl.html>. Acesso em: 28 dez. 2026.",
            "BRASIL. **Lei Complementar nº 214, de 16 de janeiro de 2025**. Texto atualizado. Brasília, DF: Câmara dos Deputados. Disponível em: <https://www2.camara.leg.br/legin/fed/leicom/2025/leicomplementar-214-16-janeiro-2025-796905-normaatualizada-pl.html>. Acesso em: 28 dez. 2026.",
            "BUNDESNOTARKAMMER. **Which are the fees for conducting a notarial online procedure?** Berlim, [2026]. Disponível em: <https://online.notar.de/en/help-faq/general-information/fees>. Acesso em: 28 dez. 2026.",
            "FILIPPO, Luciano Gomes. **Como a reforma tributária ameaça a concorrência e a precificação nos cartórios**. São Paulo: Colégio Notarial do Brasil, 9 abr. 2026. Disponível em: <https://cnbsp.org.br/2026/04/09/13-artigo-como-a-reforma-tributaria-ameaca-a-concorrencia-e-a-precificacao-nos-cartorios-por-luciano-gomes-filippo/>. Acesso em: 28 dez. 2026.",
            "FREITAS, Rosa Maria. RT 55-A: mais uma vez, sobre serviços extrajudiciais (cartórios). **Migalhas**, 19 dez. 2025. Disponível em: <https://www.migalhas.com.br/depeso/443583/rt-55-a-mais-uma-vez-sobre-servicos-extrajudiciais-cartorios>. Acesso em: 28 dez. 2026.",
            "FREITAS, Rosa Maria. RT 55-A: não cumulatividade nas serventias extrajudiciais. **Migalhas**, 30 jan. 2026. Disponível em: <https://www.migalhas.com.br/depeso/444583/rt-55--a--nao-cumulatividade-nas-serventias-extrajudiciais>. Acesso em: 28 dez. 2026.",
            "SANTOS, Wagner Argibe Pio dos; FORMIGONI, Henrique. **Contabilidade tributária dos serviços extrajudiciais**: impactos financeiros e desafios da reforma tributária. São Paulo: Universidade Presbiteriana Mackenzie, [2025]. Disponível em: <https://static.even3.com/anais/1318326.pdf>. Acesso em: 28 dez. 2026.",
            "SERVICE-PUBLIC. **Notary fees: what is it?** Paris, 5 ago. 2026. Disponível em: <https://www.service-public.gouv.fr/particuliers/vosdroits/F17701?lang=en>. Acesso em: 28 dez. 2026.",
        ],
    },
    "locadoras-de-veiculos": {
        "rev": "2026-12-28",
        "resumo": "Em 2027, a locação de veículos paga 10,5% de CBS e IBS, com desconto do imposto que veio nas compras. No nosso exemplo, com R$ 250.000 de locações por mês, a locadora recolhe R$ 19.635 no mês sem compra de carro e R$ 10.185 quando compra um de R$ 90.000. Na venda do usado, o imposto depende da data em que ele entrou na frota: um carro vendido por R$ 60.000 pode deixar R$ 60 ou R$ 5.701 de imposto.",
        "partes": [
            ("Sua locadora ganha em dois momentos", [
                "O carro rende enquanto está alugado e rende de novo quando sai da frota. Na Localiza, a venda de usados trouxe R$ 7,8 bilhões dos R$ 17,4 bilhões de receita de 2022, ou 45% (Aguiar; Santos; Costa, 2024). Hoje o PIS e a Cofins incidem sobre a locação, mas não sobre a venda do carro do imobilizado (Brasil, 2003, art. 1º, § 3º, II). Em 2027 os dois momentos passam a contar.",
                "Quanto a locadora vai recolher por mês, e quando compensa comprar ou vender cada carro? A resposta interessa à empresa que está fora do Simples ou pretende recolher a CBS e o IBS fora da guia única, porque só nesse caso existe desconto pelas compras.",
            ]),
            ("CBS, IBS e crédito, na linguagem da frota", [
                "A CBS é a contribuição federal que substitui o PIS e a Cofins. O IBS é o imposto de estados e municípios que substitui, aos poucos, o ICMS e o ISS. Em 2027 somam 10,5%: 10,4% de CBS e 0,1% de IBS.",
                "Débito é o imposto sobre o que a locadora cobra. Crédito é o imposto que veio destacado nas notas de compra e pode ser descontado. Ela recolhe a diferença. Como o carro é a maior compra do negócio, o calendário de renovação da frota passa a influenciar o imposto de cada mês.",
                "Imobilizado é o conjunto de bens que a empresa usa para trabalhar, como os carros alugados. Valor líquido de aquisição é o preço da nota de compra menos os tributos que geraram crédito na época. Esse valor define quanto da venda do carro antigo ficará sem CBS.",
            ]),
            ("Por que a data da compra muda o imposto da venda", [
                "O carro comprado a partir de 2027 segue a regra geral. O crédito é integral e imediato (Brasil, 2025, art. 108), desde que haja nota eletrônica e o imposto tenha sido pago pelo fornecedor (Brasil, 2025, arts. 47 e 48). Na saída, a venda é tributada por inteiro. A lei tributa a venda porque já devolveu o imposto da compra.",
                "O carro comprado até 31 de dezembro de 2026 não teve esse crédito, e tributar a sua venda por inteiro cobraria imposto sobre imposto. Por isso a CBS é zero até o valor líquido de aquisição, com três condições: nota idônea, mais de doze meses no imobilizado e compra tributada por PIS e Cofins com alíquota maior que zero (Brasil, 2025, art. 406, §§ 1º e 2º). Só o que passar desse valor é tributado.",
                "A terceira condição pede atenção. A montadora vende o carro novo com PIS e Cofins, mas a concessionária o revende com alíquota zero, porque o tributo já foi cobrado na fábrica (Brasil, 2002b, arts. 1º e 3º, § 2º, II). Pela leitura literal, a compra direta da montadora cumpre a condição, e a compra na concessionária pode não cumprir. Não localizamos orientação da Receita sobre esse caso.",
            ]),
            ("A conta de um mês, com e sem carro novo", [
                "No exemplo, a locadora cobra R$ 250.000 por mês, sem o imposto. Ela gasta R$ 60.000 com manutenção, peças e rastreamento e R$ 10.000 com o aluguel do pátio. O carro novo custa R$ 90.000, também sem imposto. O usado, comprado da montadora em 2025, sai por R$ 60.000, preço final.",
                "{tabela}",
                "O débito da locação é 10,5% de R$ 250.000. O crédito das despesas soma 10,5% de R$ 60.000 e 3,15% de R$ 10.000, porque o aluguel de imóvel tem alíquota reduzida em 70%. O carro novo acrescenta R$ 9.450 de crédito e quase corta o recolhimento pela metade. O usado não paga CBS, porque foi vendido por menos do que custou; restam R$ 60 de IBS, cuja regra equivalente só começa em 2029 (Brasil, 2025, art. 406, § 4º).",
                "O crédito adianta caixa, mas parte dele volta quando o carro é vendido. Com R$ 187.000 em carros no mês, o débito seria zerado. Acima disso, sobra crédito para os meses seguintes ou para pedido de devolução, com análise em 30, 60 ou 180 dias, conforme o caso (Brasil, 2025, art. 39, § 3º).",
            ]),
            ("Comprar em 2026 ou em 2027?", [
                "O Gráfico 1 compara a venda de dois carros que custaram R$ 80.000 sem crédito a descontar. O de 2026 quase não paga até esse valor. O de 2027 paga desde o primeiro real: R$ 5.701 em uma venda de R$ 60.000.",
                "{grafico}",
                "O carro de 2027, porém, teve R$ 8.400 de crédito na compra. Se os dois custassem os mesmos R$ 80.000 sem CBS e IBS, o de 2026 deixaria R$ 5.641 a mais depois da venda. A vantagem se inverte se o preço de 2027, sem esses tributos, cair mais de 7%, o que pode ocorrer porque o preço de 2026 embute PIS e Cofins. O Imposto Seletivo atua no sentido contrário, porque encarece o carro novo e não gera crédito (Brasil, 2026).",
                "O prazo de doze meses muda a conta duas vezes. Antes dele, o carro de 2026 perde a alíquota zero de CBS, e a venda também paga ICMS, conforme decidiu o STF (Brasil, 2020). Para a locadora do lucro real há mais um efeito: o crédito de PIS e Cofins sobre a depreciação dos carros antigos continua em 2027, mas termina na data da venda (Brasil, 2025, art. 380).",
                "O Reino Unido adota a regra geral desde antes: a locadora recupera o imposto do carro e tributa o preço cheio da revenda. A empresa que aluga, porém, em geral só recupera metade (Reino Unido, 2024, itens 3.1, 4.2 e 7.1). Aqui o cliente empresa desconta tudo, se usar o carro na atividade (Brasil, 2025, art. 57), o que favorece a locação de frota.",
            ]),
            ("O que decidir antes de 1º de março", [
                "No exemplo, o imposto do mês vai de R$ 10.185 a R$ 19.635, conforme a compra de carros, e o da venda depende da data de entrada e dos doze meses. Comprar e vender passam a ser decisões do mesmo plano.",
                "Monte uma planilha da frota com data e valor da nota, vendedor, tributos destacados e o dia em que cada carro completa doze meses. Depois compare o preço de 2027, já com o Seletivo, com o valor que ele teria hoje. Convém concluir antes de 1º de março de 2027, início previsto da cobrança, que ainda passa pelo plenário do STF (Advocacia-Geral da União, 2026).",
            ]),
        ],
        "alem_h": "Dois cuidados que protegem a sua frota",
        "hoje": "PIS e Cofins; a locação não paga ISS",
        "tabela": {
            "titulo": "CBS e IBS de uma locadora em um mês de 2027 (em R$)",
            "cab": ["Etapa", "Sem compra de carro", "Compra de um carro", "Compra e venda de usado"],
            "linhas": [
                ["Débito da locação", "26.250", "26.250", "26.250"],
                ["Débito da venda do usado", "0", "0", "60"],
                ["Crédito de despesas e pátio", "6.615", "6.615", "6.615"],
                ["Crédito do carro novo", "0", "9.450", "9.450"],
                ["Imposto a recolher", "19.635", "10.185", "10.245"],
            ],
            "total": ["Parte da locação", "7,9%", "4,1%", "4,1%"],
            "fonte": "elaboração própria, com valores hipotéticos e alíquotas de Brasil (2025). O crédito do pátio supõe locador contribuinte. O seguro ficou fora porque segue regime próprio, com outra alíquota.",
        },
        "grafico": {
            "titulo": "Imposto na venda de um carro que custou R$ 80.000, conforme o preço",
            "sub": "Em R$, com as alíquotas de 2027",
            "x": "Preço final de venda do usado (R$)",
            "eixo_x": [40000, 60000, 80000, 100000],
            "eixo_y": [0, 2500, 5000, 7500, 10000],
            "alt": ("preço", "imposto"),
            "linhas": [
                ("Comprado a partir de 2027", "l", [(40000, 3801), (100000, 9502)], [(60000, 5701), (80000, 7602)]),
                ("Comprado até 2026, com mais de 12 meses", "r", [(40000, 40), (80080, 80), (100000, 1973)], [(60000, 60, (0, -9, "middle")), (100000, 1973, (0, -10, "end"))]),
            ],
        },
        "refs": [
            "ADVOCACIA-GERAL DA UNIÃO. **Ministro Toffoli homologa acordo e adia início da reforma tributária**. Brasília, DF, 21 dez. 2026. Disponível em: <https://www.gov.br/agu/pt-br/comunicacao/noticias/ministro-toffoli-homologa-acordo-e-adia-inicio-da-reforma-tributaria-1>. Acesso em: 25 dez. 2026.",
            "AGUIAR, Roberto Fonseca de; SANTOS, Odilanei Morais dos; COSTA, Thiago de Abreu. Reflexões sobre a aplicação da \"true and fair view\": um estudo em locadoras de veículos. **Revista de Contabilidade do Mestrado em Ciências Contábeis da UERJ**, Rio de Janeiro, v. 29, n. 2, p. 106-122, maio/ago. 2024. Disponível em: <https://www.e-publicacoes.uerj.br/rcmccuerj/article/download/87202/52870/334044>. Acesso em: 28 dez. 2026.",
            "BRASIL. **Lei nº 9.503, de 23 de setembro de 1997**. Texto atualizado. Brasília, DF: Câmara dos Deputados. Disponível em: <https://www2.camara.leg.br/legin/fed/lei/1997/lei-9503-23-setembro-1997-372348-normaatualizada-pl.html>. Acesso em: 28 dez. 2026.",
            "BRASIL. **Lei nº 10.406, de 10 de janeiro de 2002** (Código Civil). Texto atualizado. Brasília, DF: Câmara dos Deputados, 2002a. Disponível em: <https://www2.camara.leg.br/legin/fed/lei/2002/lei-10406-10-janeiro-2002-432893-normaatualizada-pl.html>. Acesso em: 28 dez. 2026.",
            "BRASIL. **Lei nº 10.485, de 3 de julho de 2002**. Texto atualizado. Brasília, DF: Câmara dos Deputados, 2002b. Disponível em: <https://www2.camara.leg.br/legin/fed/lei/2002/lei-10485-3-julho-2002-464514-normaatualizada-pl.html>. Acesso em: 28 dez. 2026.",
            "BRASIL. **Lei nº 10.833, de 29 de dezembro de 2003**. Texto atualizado. Brasília, DF: Câmara dos Deputados. Disponível em: <https://www2.camara.leg.br/legin/fed/lei/2003/lei-10833-29-dezembro-2003-497045-normaatualizada-pl.html>. Acesso em: 28 dez. 2026.",
            "BRASIL. **Lei Complementar nº 214, de 16 de janeiro de 2025**. Texto atualizado. Brasília, DF: Câmara dos Deputados. Disponível em: <https://www2.camara.leg.br/legin/fed/leicom/2025/leicomplementar-214-16-janeiro-2025-796905-normaatualizada-pl.html>. Acesso em: 28 dez. 2026.",
            "BRASIL. **Lei nº 15.588, de 15 de dezembro de 2026**. Brasília, DF: Senado Federal. Disponível em: <https://legis.senado.leg.br/norma/44661902/publicacao/44668630>. Acesso em: 28 dez. 2026.",
            "BRASIL. Receita Federal. **Solução de Consulta Cosit nº 7, de 27 de janeiro de 2015**. Disponível em: <https://www.normaslegais.com.br/legislacao/solucao-de-consulta-cosit-7-2015.htm>. Acesso em: 28 dez. 2026.",
            "BRASIL. Supremo Tribunal Federal. **Súmula nº 492**. Brasília, DF, 1969. Disponível em: <https://juris.damasio.com.br/sumulas/stf/492>. Acesso em: 28 dez. 2026.",
            "BRASIL. Supremo Tribunal Federal. **Recurso Extraordinário nº 1.025.986 (Tema 1.012)**. Brasília, DF, 2020. Disponível em: <https://www.ibet.com.br/tema-1012-da-repercussao-geral-incidencia-legitima-de-icms-sobre-a-venda-de-automoveis-por-empresas-locadoras-de-veiculos-antes-de-um-ano-de-sua-aquisicao-das-montadoras/>. Acesso em: 28 dez. 2026.",
            "REINO UNIDO. HM Revenue & Customs. **VAT on motoring expenses (Notice 700/64)**. Londres, 19 dez. 2024. Disponível em: <https://www.gov.uk/guidance/vat-on-motoring-expenses-notice-70064>. Acesso em: 28 dez. 2026.",
        ],
    },
    "autopecas": {
        "rev": "2026-12-28",
        "resumo": "Em março de 2027, a loja de autopeças passa a cobrar CBS e IBS em cada venda e a descontar o imposto das compras. No nosso exemplo, com R$ 180.000 de vendas por mês, ela recolhe R$ 5.030. O estoque contado em 31 de dezembro de 2026 pode reduzir esse valor para até R$ 2.139 durante doze meses, conforme a origem das peças e o regime da empresa.",
        "partes": [
            ("Sua prateleira já pagou imposto", [
                "Boa parte do dinheiro de uma autopeça está na prateleira, em itens que esperam meses pelo carro certo. Muitas dessas peças já pagaram PIS e Cofins na fábrica, que recolheu por toda a cadeia, e por isso a loja as vende com alíquota zero (Brasil, 2002, art. 3º, II e § 2º). Em março de 2027 esse sistema termina, e o imposto passa a ser cobrado também no balcão.",
                "Quanto a loja vai recolher, o que acontece com o imposto embutido no estoque e qual deve ser o novo preço? A resposta interessa à empresa do lucro presumido ou do lucro real e à do Simples que pretende recolher a CBS e o IBS fora da guia única.",
            ]),
            ("CBS, IBS e crédito, do balcão ao estoque", [
                "A CBS é a contribuição federal que substitui o PIS e a Cofins. O IBS é o imposto de estados e municípios que substitui, aos poucos, o ICMS e o ISS. Em 2027 somam 10,5%: 10,4% de CBS e 0,1% de IBS.",
                "Débito é o imposto sobre a venda. Crédito é o imposto que veio destacado nas notas de compra e pode ser descontado. A loja recolhe a diferença, e por isso o valor acompanha a margem, e não o faturamento inteiro.",
                "A peça antiga não traz CBS destacada na nota. Para ela existe o crédito presumido, um desconto calculado por percentual fixo sobre o valor do estoque. É ele que evita que a mesma peça pague PIS e Cofins na fábrica e CBS no balcão.",
            ]),
            ("O que o estoque de 31 de dezembro vale em imposto", [
                "O percentual é de 9,25% sobre o custo das peças nacionais (Brasil, 2025, art. 381, § 3º). Elas precisam ser novas, ter nota de compra e constar do inventário de 31 de dezembro de 2026, item por item (Brasil, 2026a, arts. 606 a 610). O crédito é apropriado até junho de 2027, dividido em doze parcelas mensais e usado só contra a CBS (Brasil, 2025, art. 381, § 4º).",
                "A dúvida está na origem. A lei inclui as peças tributadas na fábrica, mas exclui as compradas com alíquota zero (Brasil, 2025, art. 381, II e § 1º, II), e é com alíquota zero que o distribuidor vende. Scliar e Fontanive (2026) concluem que o varejista fica sem o crédito nesse caso. Toma (2026) defende o contrário, porque a alíquota zero faz parte do próprio sistema que a regra quis compensar. A segunda leitura atende melhor à finalidade, mas a primeira tem apoio no texto. Não localizamos orientação da Receita.",
                "No Simples, o direito existe para quem recolhe a CBS pelo regime regular (Brasil, 2026b). Quem fizer essa escolha em março só entra nele em julho, depois do prazo de apropriação, e pode ficar sem o crédito.",
            ]),
            ("A conta de um mês, com três estoques", [
                "No exemplo, a loja vende R$ 180.000 por mês, sem o imposto. Compra R$ 125.000 em peças, gasta R$ 5.000 com frete e sistemas e paga R$ 7.000 de aluguel. O estoque é de R$ 375.000, ou três meses de compras. A Tabela 1 muda a parte dele que gera crédito.",
                "{tabela}",
                "O débito é 10,5% de R$ 180.000. O crédito soma 10,5% de R$ 130.000 e 3,15% do aluguel, que tem alíquota reduzida em 70%. Sem o estoque, a loja recolhe R$ 5.030. Se todo ele for aceito, 9,25% de R$ 375.000 resultam em R$ 34.688, ou R$ 2.891 por mês, e o recolhimento cai 57%. Se só a metade tiver vindo direto da fábrica, a redução é de R$ 1.445.",
                "O limite é a própria CBS do mês, de R$ 4.982. Um estoque aceito acima de R$ 646 mil produziria parcela maior do que ela, sem direito a devolução em dinheiro.",
            ]),
            ("O preço novo começa na tabela do fornecedor", [
                "Considere uma peça que a loja compra da fábrica por R$ 100 e vende por R$ 144, sem contar o ICMS. Nos R$ 100 há R$ 13,10 de PIS e Cofins, à alíquota de 13,1% (Brasil, 2002, art. 3º, II). O Gráfico 1 mostra o preço que mantém os mesmos R$ 44 de margem, conforme a parte desse valor que o fornecedor retirar.",
                "{grafico}",
                "Se ele retirar tudo, o preço quase não muda: R$ 144,64. Se não retirar nada, sobe para R$ 159,12. Somar 10,5% ao preço antigo só se justifica no segundo caso. No primeiro, encareceria a peça em R$ 14,48 sem motivo no custo. O risco é real: uma autopeça de Belo Horizonte que aplicava 100% sobre o custo obtinha 83,76%, porque tributos e comissões ficavam fora da conta (Souza; Toledo; Almeida, 2011).",
                "A Índia enfrentou a mesma transição em 2017. O comerciante com nota recebeu o crédito do imposto anterior; sem ela, teve 40% ou 60% do imposto novo, com a condição de repassar o benefício ao preço (Índia, 2017). No Brasil não há crédito sem nota nem regra equivalente de repasse, o que dá mais valor ao documento e à negociação.",
                "O ICMS segue até 2032, com diferenças entre Estados. Em São Paulo, as autopeças saíram da substituição tributária, a cobrança antecipada na compra, em outubro de 2026 (São Paulo, 2026).",
            ]),
            ("O que decidir até 31 de dezembro e até março", [
                "No exemplo, a loja recolhe entre R$ 2.139 e R$ 5.030 por mês, conforme o estoque aceito, e o preço certo depende da nova tabela do fornecedor.",
                "Conte o estoque em 31 de dezembro, separando compra da fábrica, compra de distribuidor e importação, com as notas de cada item. O adiamento da CBS para 1º de março manteve o PIS e a Cofins até fevereiro, mas o comunicado oficial não tratou do inventário (Receita Federal; Comitê Gestor do IBS, 2026). Por cautela, repita a contagem em 28 de fevereiro e peça antes disso a tabela de preços sem os tributos que saem.",
            ]),
        ],
        "alem_h": "Dois cuidados com a peça que você vende",
        "hoje": "ICMS; PIS e Cofins já pagos na fábrica, na maior parte das peças",
        "tabela": {
            "titulo": "CBS e IBS de uma loja de autopeças em um mês de 2027 (em R$)",
            "cab": ["Etapa", "Sem crédito do estoque", "Metade do estoque aceita", "Todo o estoque aceito"],
            "linhas": [
                ["Débito das vendas", "18.900", "18.900", "18.900"],
                ["Crédito de peças, frete e sistemas", "13.650", "13.650", "13.650"],
                ["Crédito do aluguel", "221", "221", "221"],
                ["Crédito do estoque (1/12)", "0", "1.445", "2.891"],
                ["Imposto a recolher", "5.030", "3.584", "2.139"],
            ],
            "total": ["Parte das vendas", "2,8%", "2,0%", "1,2%"],
            "fonte": "elaboração própria, com valores hipotéticos, arredondados, e alíquotas de Brasil (2025). O crédito do aluguel supõe locador contribuinte.",
        },
        "grafico": {
            "titulo": "Preço de balcão que mantém a margem de R$ 44, conforme a redução do fornecedor",
            "sub": "Em R$, com CBS e IBS de 10,5%",
            "fonte": "elaboração própria, com valores hipotéticos e sem ICMS.",
            "x": "Quanto o fornecedor retira dos R$ 100 (R$)",
            "eixo_x": [0, 5, 10, 13],
            "eixo_y": [140, 145, 150, 155, 160],
            "alt": ("redução", "preço"),
            "linhas": [
                ("Preço que mantém a margem", "l", [(0, 159.12), (13.1, 144.64)], [(0, 159.12, (8, -6, "start")), (5, 153.6, (8, -6, "start")), (10, 148.07, (8, -8, "start"))]),
                ("Preço de hoje", "r", [(0, 144), (13.1, 144)], [(5, 144, (0, 14, "middle"))]),
            ],
        },
        "refs": [
            "BRASIL. **Lei nº 8.078, de 11 de setembro de 1990** (Código de Defesa do Consumidor). Texto atualizado. Brasília, DF: Câmara dos Deputados. Disponível em: <https://www2.camara.leg.br/legin/fed/lei/1990/lei-8078-11-setembro-1990-365086-normaatualizada-pl.html>. Acesso em: 28 dez. 2026.",
            "BRASIL. **Lei nº 9.279, de 14 de maio de 1996**. Texto atualizado. Brasília, DF: Câmara dos Deputados. Disponível em: <https://www2.camara.leg.br/legin/fed/lei/1996/lei-9279-14-maio-1996-374644-normaatualizada-pl.html>. Acesso em: 28 dez. 2026.",
            "BRASIL. **Lei nº 10.485, de 3 de julho de 2002**. Texto atualizado. Brasília, DF: Câmara dos Deputados. Disponível em: <https://www2.camara.leg.br/legin/fed/lei/2002/lei-10485-3-julho-2002-464514-normaatualizada-pl.html>. Acesso em: 28 dez. 2026.",
            "BRASIL. **Lei nº 12.977, de 20 de maio de 2014**. Brasília, DF: Câmara dos Deputados. Disponível em: <https://www2.camara.leg.br/legin/fed/lei/2014/lei-12977-20-maio-2014-778772-publicacaooriginal-144170-pl.html>. Acesso em: 28 dez. 2026.",
            "BRASIL. **Lei Complementar nº 214, de 16 de janeiro de 2025**. Texto atualizado. Brasília, DF: Câmara dos Deputados. Disponível em: <https://www2.camara.leg.br/legin/fed/leicom/2025/leicomplementar-214-16-janeiro-2025-796905-normaatualizada-pl.html>. Acesso em: 28 dez. 2026.",
            "BRASIL. **Decreto nº 12.955, de 29 de abril de 2026**. Brasília, DF: Câmara dos Deputados, 2026a. Disponível em: <https://www2.camara.leg.br/legin/fed/decret/2026/decreto-12955-29-abril-2026-799019-publicacaooriginal-179077-pe.html>. Acesso em: 28 dez. 2026.",
            "BRASIL. Receita Federal. **Ato Declaratório Interpretativo RFB nº 10, de 15 de dezembro de 2026**. Brasília, DF, 2026b. Disponível em: <https://fenacon.org.br/wp-content/uploads/2026/12/INPDFViewer-2.pdf>. Acesso em: 28 dez. 2026.",
            "ÍNDIA. Central Board of Excise and Customs. **Transition provisions under GST**. Nova Délhi, jun. 2017. Disponível em: <https://cbic-gst.gov.in/hindi/pdf/e-version-gst-fliers/eflier-transition-provisions14062017.pdf>. Acesso em: 28 dez. 2026.",
            "RECEITA FEDERAL; COMITÊ GESTOR DO IBS. **Comunicado conjunto sobre adiamento da reforma tributária**. Brasília, DF, 23 dez. 2026. Disponível em: <https://www.gov.br/fazenda/pt-br/canais_atendimento/imprensa/notas-conjuntas/comite-gestor-do-IBS-e-receita-federal-emitem-comunicado-conjunto-sobre-adiamento-da-reforma-tributaria>. Acesso em: 28 dez. 2026.",
            "SÃO PAULO (Estado). **Portaria SRE nº 34, de 29 de junho de 2026**. São Paulo, 2026. Disponível em: <https://www.legisweb.com.br/legislacao/?id=497430>. Acesso em: 28 dez. 2026.",
            "SCLIAR, Arthur; FONTANIVE, Rodrigo Japur. **Crédito da CBS de mercadorias adquiridas no regime de PIS/Cofins**. Portal Contábil SC, 5 nov. 2026. Disponível em: <https://portalcontabilsc.com.br/artigos/credito-da-cbs-de-mercadorias-adquiridas-no-regime-de-pis-cofins/>. Acesso em: 28 dez. 2026.",
            "SOUZA, Antônio Artur de; TOLEDO, Renata Rubia Torres Costa; ALMEIDA, Fernando Toledo. Proposta de ferramenta de análise de custos para o suporte à formação de preços em empresas varejistas de pequeno porte. In: CONGRESSO BRASILEIRO DE CUSTOS, 18., 2011, Rio de Janeiro. **Anais** [...]. Disponível em: <https://anaiscbc.emnuvens.com.br/anais/article/viewFile/480/480>. Acesso em: 28 dez. 2026.",
            "TOMA, Edward Shindy. Crédito de CBS sobre estoques monofásicos: o canal de compra importa? **Consultor Jurídico**, 1 dez. 2026. Disponível em: <https://conjur.com.br/2026-dez-01/credito-de-cbs-sobre-estoques-monofasicos-o-canal-de-compra-importa/>. Acesso em: 28 dez. 2026.",
        ],
    },
}
