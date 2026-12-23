# -*- coding: utf-8 -*-
"""Agenda econômica e termômetro das empresas (textos e números que não vêm de coleta automática).

As divulgações do IBGE entram sozinhas pela API de calendário (coleta_indices.py). O que passou some da página.
MANUTENÇÃO: datas da FGV, uma vez por mês; SERASA, quando sair o indicador do mês; Copom e Fed, uma vez por ano.
"""
# título da API do IBGE: nome no site, o que muda na empresa
IBGE_AGENDA = {
    "Índice Nacional de Preços ao Consumidor Amplo": ("IPCA e INPC", "Reajuste de contratos, aluguéis e salários."),
    "Índice Nacional de Preços ao Consumidor Amplo 15": ("IPCA-15, a prévia da inflação", "Indica o rumo da inflação do mês."),
    "Pesquisa Nacional por Amostra de Domicílios Contínua Mensal": ("Taxa de desemprego", "Disputa por mão de obra e consumo."),
    "Sistema de Contas Nacionais Trimestrais": ("PIB do trimestre", "Ritmo da economia e do crédito."),
    "Pesquisa Mensal de Comércio": ("Vendas do comércio", "Procura no varejo e no atacado."),
    "Pesquisa Mensal de Serviços": ("Volume de serviços", "Procura por serviços e transporte."),
    "Pesquisa Industrial Mensal: Produção Física - Brasil": ("Produção industrial", "Pedidos e estoque na indústria."),
    "Levantamento Sistemático da Produção Agrícola": ("Estimativa da safra", "Preço de grãos, frete e armazenagem."),
}
IBGE_URL = "https://www.ibge.gov.br/calendario/conjunturais.html"
_COPOM = "https://www.bcb.gov.br/controleinflacao/calendarioreunioescopom"
_FED = "https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm"
_FGV = "https://portalibre.fgv.br/"
# data, hora (vazia quando não divulgada), nome, efeito, fonte, endereço
FIXOS = (
    [(d, "18h30", "Decisão do Copom sobre a Selic", "Juros de empréstimo, capital de giro e aplicações.", "Banco Central", _COPOM)
     for d in ("2027-01-27", "2027-03-17", "2027-04-28", "2027-06-16", "2027-08-04", "2027-09-22", "2027-10-27", "2027-12-08")]
    + [(d, "8h", "Ata do Copom", "Pistas sobre a próxima decisão de juros.", "Banco Central", _COPOM)
       for d in ("2027-02-02", "2027-03-23", "2027-05-04", "2027-06-22", "2027-08-10", "2027-09-28", "2027-11-03", "2027-12-14")]
    + [(d, "", "Decisão de juros nos Estados Unidos", "Mexe com o dólar e com o custo de importar.", "Federal Reserve", _FED)
       for d in ("2027-01-27", "2027-03-17", "2027-04-28", "2027-06-09", "2027-07-28", "2027-09-15", "2027-11-17")]
    + [("2026-12-29", "", "IGP-M de dezembro", "Reajuste de aluguéis e contratos com aniversário em janeiro.", "FGV IBRE", _FGV),
       ("2027-01-08", "", "IGP-DI de dezembro", "Preços no atacado e na construção.", "FGV IBRE", _FGV),
       ("2027-01-15", "", "IGP-10 de janeiro", "Primeira leitura dos preços do mês.", "FGV IBRE", _FGV)]
)

SERASA = {
    "mes": "outubro de 2026",
    "url": "https://www.serasaexperian.com.br/conteudos/indicadores-economicos/",
    "numeros": [
        ("9,47 milhões", "empresas com dívida negativada", "9,5% a mais que um ano antes"),
        ("R$ 254,2 bilhões", "em dívidas negativadas", "eram R$ 204,8 bilhões um ano antes"),
        ("R$ 26,8 mil", "de dívida média por empresa", "eram R$ 23,6 mil um ano antes"),
        ("9,02 milhões", "são micro e pequenas empresas", "9,7% a mais que um ano antes"),
    ],
    "setores": [("Serviços", 56.2), ("Comércio", 31.7), ("Indústria", 7.9)],
    "rj": "De janeiro a julho de 2026, 1.366 CNPJs pediram recuperação judicial, em 533 processos.",
}
