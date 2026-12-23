"""Capa de /artigos/ em formato de jornal (portal.py). Ordem = ordem na página.

Cada artigo cai na seção pela etiqueta do cartão. Para mandar um texto a uma seção específica
(Pessoas, Colunas, Negócios em Dados), acrescente o slug em FIXOS. Seção sem texto não aparece.
Os artigos listados em /negocios-em-dados/ caem em "dados" sozinhos (FIXOS vale antes).
A manchete é o primeiro cartão da lista de /artigos/.
"""
SECOES = [  # id, título, etiquetas
    ("reforma", "Reforma Tributária", {"Reforma Tributária", "Tributário", "Pix", "Setor", "Preço e margem", "Cursos", "Consultoria"}),
    ("contratos", "Contratos, sócios e clientes", {"Contratos", "Societário", "Cobrança", "Responsabilidade", "Holding", "Marcas", "LGPD"}),
    ("gestao", "Gestão, crédito e equipe", {"Gestão", "Finanças", "Reestruturação", "Crédito", "Trabalhista", "Licitações", "Sucessão"}),
    ("imoveis", "Imóveis e campo", {"Imobiliário", "Rural", "Agronegócio"}),
    ("dados", "Negócios em Dados", set()),
    ("colunas", "Colunas", set()),
    ("pessoas", "Pessoas e empresas", set()),
]
PADRAO = "gestao"
FIXOS = {
    "reforma-tributaria-aluguel-venda-imoveis": "imoveis",
    "origem-da-sociedade-limitada-ltda-no-brasil": "pessoas",
    "primeira-marca-registrada-bass-valor-da-marca": "pessoas",
}
