"""Texto completo da página de setor, revisado com a skill revisao-academica-soleo. Só entra texto aprovado pelo Marcos.

Setor com texto aqui troca a abertura, as regras e o comentário da conta por estas partes; os demais seguem com setores.py.
A ordem é fixa: resumo; contexto e pergunta; conceitos; fundamento; demonstração; discussão; conclusão; referências.
Esses nomes são o roteiro interno e NÃO aparecem na página: o subtítulo e a abertura falam do negócio do leitor,
com linguagem de marketing e sem alarme (Marcos, 25/12/2026).
Parágrafo: uma string. [texto](link), **negrito**. {tabela} = conta de setores.py; {grafico} = gráfico do campo "grafico".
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
}
