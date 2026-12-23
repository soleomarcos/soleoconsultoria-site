# -*- coding: utf-8 -*-
"""Textos dos índices econômicos do site. Os números ficam em dados/indices.json (coleta automática)."""
BCB, IBGE = "Banco Central", "IBGE"
ANP = ("ANP", "https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos")
CONAB = ("Conab", "https://www.gov.br/conab/pt-br/atuacao/informacoes-agropecuarias/precos-agropecuarios")
COTA = (BCB, "https://www.bcb.gov.br/estabilidadefinanceira/historicocotacoes")

# chave: nome, nome curto, prefixo, sufixo, casas, frequência (d, s, m, t = trimestre móvel), fonte, o que afeta na empresa
INFO = {
    "selic": ("Taxa Selic", "Selic", "", "% ao ano", 2, "d", (BCB, "https://www.bcb.gov.br/controleinflacao/taxaselic"),
              "É a referência do custo do crédito. Também corrige tributo federal pago em atraso e os valores que a empresa tem a restituir."),
    "cdi": ("CDI", "CDI", "", "% ao ano", 2, "d", (BCB, "https://www.bcb.gov.br/estatisticas/txjuros"),
            "Serve de base para capital de giro, desconto de recebíveis e aplicações. O contrato costuma trazer “CDI mais uma taxa”: some as duas para saber o custo."),
    "giro": ("Juros do capital de giro, até 365 dias", "Capital de giro", "", "% ao ano", 2, "m", (BCB, "https://dadosabertos.bcb.gov.br/dataset/20722-taxa-media-de-juros-das-operacoes-de-credito-com-recursos-livres---pessoas-juridicas---capita"),
             "Taxa média que os bancos cobram das empresas. Compare com a proposta do seu banco antes de assinar ou renovar."),
    "ipca": ("IPCA, acumulado em 12 meses", "IPCA 12 meses", "", "%", 2, "m", (IBGE, "https://www.ibge.gov.br/explica/inflacao.php"),
             "É a inflação oficial. Aparece em contratos de prestação de serviço, de aluguel e de longo prazo."),
    "inpc": ("INPC, acumulado em 12 meses", "INPC 12 meses", "", "%", 2, "m", (IBGE, "https://www.ibge.gov.br/estatisticas/economicas/precos-e-custos/9258-indice-nacional-de-precos-ao-consumidor.html"),
             "Mede a inflação das famílias de menor renda. É a base mais comum nas negociações de reajuste salarial."),
    "igpm": ("IGP-M, acumulado em 12 meses", "IGP-M 12 meses", "", "%", 2, "m", ("FGV IBRE", "https://portalibre.fgv.br/"),
             "Ainda reajusta boa parte dos aluguéis comerciais. Quando se afasta do IPCA, vale renegociar o índice do contrato."),
    "incc": ("INCC, acumulado em 12 meses", "INCC 12 meses", "", "%", 2, "m", ("FGV IBRE", "https://portalibre.fgv.br/"),
             "Corrige as parcelas do imóvel na planta durante a obra e os contratos de empreitada."),
    "dolar": ("Dólar comercial, venda (PTAX)", "Dólar", "R$ ", "", 4, "d", COTA,
              "É a cotação oficial usada em contratos e na contabilidade. Afeta insumo importado, frete e o preço de quem exporta."),
    "euro": ("Euro, venda (PTAX)", "Euro", "R$ ", "", 4, "d", COTA,
             "Afeta máquinas, peças e serviços contratados na Europa."),
    "petroleo": ("Petróleo Brent, barril", "Petróleo", "US$ ", "", 2, "d", ("EIA, agência de energia dos EUA", "https://www.eia.gov/dnav/pet/hist/RBRTED.htm"),
                 "É a referência internacional do combustível. A alta chega depois ao diesel, ao frete e à embalagem."),
    "gasolina": ("Gasolina comum, litro", "Gasolina", "R$ ", "", 2, "s", ANP, "Preço médio nos postos do Brasil. Entra no custo da equipe externa e das entregas."),
    "etanol": ("Etanol, litro", "Etanol", "R$ ", "", 2, "s", ANP, "Preço médio nos postos do Brasil. Compare com a gasolina antes de abastecer a frota flex."),
    "diesel": ("Diesel S10, litro", "Diesel", "R$ ", "", 2, "s", ANP, "Preço médio nos postos do Brasil. É o principal custo do frete rodoviário."),
    "gas": ("Gás de cozinha, botijão de 13 kg", "Gás 13 kg", "R$ ", "", 2, "s", ANP, "Preço médio nas revendas do Brasil. Afeta restaurante, padaria e lavanderia."),
    "soja": ("Soja, saca de 60 kg no Paraná", "Soja (PR)", "R$ ", "", 2, "s", CONAB, "Preço recebido pelo produtor. Orienta a venda da safra, a troca por insumos e o arrendamento pago em sacas."),
    "boi": ("Boi gordo, arroba em São Paulo", "Boi gordo (SP)", "R$ ", "", 2, "s", CONAB, "Preço recebido pelo produtor. Define a margem do pecuarista e o custo da carne para o comércio."),
    "milho": ("Milho, saca de 60 kg no Paraná", "Milho (PR)", "R$ ", "", 2, "s", CONAB, "Preço recebido pelo produtor. Pesa na ração de aves, suínos e gado confinado."),
    "imoveis": ("Preço de imóveis residenciais, variação em 12 meses", "Imóveis 12 meses", "", "%", 2, "m", ("Banco Central, IVG-R", "https://dadosabertos.bcb.gov.br/dataset/21340-indice-de-valores-de-garantia-de-imoveis-residenciais-financiados-ivg-r"),
                "Mede o valor dos imóveis financiados nas regiões metropolitanas. Ajuda a avaliar compra, venda e garantia."),
    "inadimplencia": ("Empréstimos de empresas com atraso acima de 90 dias", "Atraso no crédito", "", "%", 2, "m", (BCB, "https://dadosabertos.bcb.gov.br/dataset/21086-inadimplencia-da-carteira-de-credito-com-recursos-livres---pessoas-juridicas---total"),
                      "Parte do crédito livre a empresas que está em atraso. Quando sobe, o banco empresta menos e cobra mais."),
    "desemprego": ("Taxa de desemprego", "Desemprego", "", "%", 1, "t", (IBGE, "https://www.ibge.gov.br/explica/desemprego.php"),
                   "Taxa baixa indica disputa por mão de obra, com salário e rotatividade maiores."),
}
GRUPOS = [
    ("juros", "Juros e inflação", "Custo do crédito e correção de contratos.", ["selic", "cdi", "giro", "ipca", "igpm", "inpc", "incc"]),
    ("cambio", "Câmbio e petróleo", "Para quem importa, exporta ou depende de frete.", ["dolar", "euro", "petroleo"]),
    ("campo", "Boi, soja e milho", "Preço recebido pelo produtor, por semana.", ["boi", "soja", "milho"]),
    ("combustiveis", "Combustíveis", "Preço médio de revenda no Brasil, por semana.", ["gasolina", "etanol", "diesel", "gas"]),
    ("imoveis-e-emprego", "Imóveis e emprego", "Preço de imóveis e mercado de trabalho.", ["imoveis", "desemprego"]),
]
FAIXA = ["dolar", "euro", "selic", "ipca", "boi", "soja", "gasolina", "petroleo"]
HOME = ["dolar", "selic", "ipca", "igpm", "boi", "soja", "gasolina", "imoveis"]
LATERAL = ["dolar", "selic", "giro", "ipca", "igpm", "gasolina"]

IDIOMA = {
    "pt": dict(faixa="Índices econômicos", todos="Ver todos os índices", de="em", fonte="Fonte", vivo="Bolsa, câmbio e commodities ao vivo", tv="br", nomes={}, ate="semana até", nov="Mês", abas=("Bolsa", "Câmbio", "Commodities")),
    "pt-pt": dict(faixa="Índices económicos do Brasil", todos="Ver todos os índices", de="em", fonte="Fonte", vivo="Bolsa, câmbio e matérias-primas ao vivo", tv="br", nomes={"igpm": "IGP-M 12 meses"}, ate="semana até", abas=("Bolsa", "Câmbio", "Matérias-primas")),
    "en": dict(faixa="Brazilian economic indicators", todos="See all indicators (in Portuguese)", de="", fonte="Source", vivo="Live stocks, currencies and commodities", tv="en", ate="week to", abas=("Stocks", "Currencies", "Commodities"),
               nomes={"dolar": "US dollar", "euro": "Euro", "selic": "Selic policy rate", "ipca": "IPCA inflation, 12 mo.", "igpm": "IGP-M index, 12 mo.", "boi": "Live cattle, 15 kg (SP)", "soja": "Soybeans, 60 kg (PR)", "gasolina": "Gasoline, litre", "petroleo": "Brent crude", "imoveis": "Home prices, 12 mo."}),
    "es": dict(faixa="Indicadores económicos de Brasil", todos="Ver todos los indicadores (en portugués)", de="", fonte="Fuente", vivo="Bolsa, divisas y materias primas en vivo", tv="es", ate="semana al", abas=("Bolsa", "Divisas", "Materias primas"),
               nomes={"dolar": "Dólar", "euro": "Euro", "selic": "Tasa Selic", "ipca": "Inflación IPCA, 12 meses", "igpm": "Índice IGP-M, 12 meses", "boi": "Novillo, arroba (SP)", "soja": "Soja, 60 kg (PR)", "gasolina": "Gasolina, litro", "petroleo": "Petróleo Brent", "imoveis": "Vivienda, 12 meses"}),
}
SUF = {"en": {"% ao ano": "% p.a."}, "es": {"% ao ano": "% anual"}}

# Leilões oficiais: nome, endereço, o que vende, quem publica
PORTAIS = [
    ("Receita Federal", "https://www.gov.br/pt-br/servicos/acompanhar-e-participar-de-leiloes-eletronicos-da-receita-federal", "Mercadorias apreendidas ou abandonadas, veículos e eletrônicos. A proposta é enviada pela conta gov.br, nível prata ou ouro."),
    ("Caixa", "https://www.caixa.gov.br/imoveiscaixa", "Imóveis retomados de financiamento, em leilão ou venda direta, com busca por estado e cidade."),
    ("PGFN, portal Comprei", "https://comprei.pgfn.gov.br/", "Bens de devedores da União, como imóveis, máquinas e veículos, oferecidos para pagar a dívida."),
    ("PNCP", "https://pncp.gov.br/app/editais", "Portal que reúne os editais de União, estados e municípios. É a fonte da lista desta página."),
]
CUIDADOS = [
    ("Leia o edital inteiro", "Ele define quem pode participar, o prazo de pagamento, a retirada e o que acontece com quem desiste. É o edital que vale, e não o anúncio."),
    ("Veja o bem antes do lance", "Quase sempre a venda é no estado em que o bem está, sem garantia. Marque a visita dentro do prazo do edital."),
    ("Some o que vem depois do lance", "Comissão do leiloeiro, imposto, frete, reparo, documentação e regularização. O lance máximo sai dessa conta."),
    ("No imóvel, confira matrícula, ocupação e dívidas", "Peça a matrícula atualizada, veja se há alguém morando no local e descubra quem paga condomínio e IPTU atrasados."),
    ("Confirme se a empresa pode comprar e revender", "Alguns lotes são só para pessoa jurídica. Para revender, a atividade precisa constar do CNPJ e a venda precisa sair com nota."),
]
