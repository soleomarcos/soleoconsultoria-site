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
        "tabela": "CBS e IBS de um bar em um mês de 2027",
        # saldo do mês conforme o custo da compra de índice "compra"; a venda fica igual
        "grafico": {
            "titulo": "Imposto do bar conforme o custo da bebida, com venda constante",
            "x": "Custo mensal das bebidas alcoólicas (R$)", "compra": 0, "de": 16000, "ate": 56000, "passo": 8000,
            "pontos": [20000, 32000, 44000], "ref": ("Restaurante", 4585),
        },
        "refs": [
            "BENZARTI, Youssef; CARLONI, Dorian. Who really benefits from consumption tax cuts? Evidence from a large VAT reform in France. **American Economic Journal: Economic Policy**, v. 11, n. 1, p. 38-63, 2019. Versão de trabalho disponível em: <https://www.nber.org/papers/w23848>. Acesso em: 25 dez. 2026.",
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
}
