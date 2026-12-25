# -*- coding: utf-8 -*-
"""Conteúdo do painel da página inicial em português (gerador: _ferramentas/painel.py).

Fotos: nomes de img/menu/ (lista e origem em _dados/menu.py). Perguntas e respostas saem de _dados/problemas.py
pelo id, então o texto da página inicial é sempre o mesmo da página da área.
"""
T = "/artigos/"
# setor (slug de menu.SETORES): três índices de dados/indices.json, id do problema, (rótulo, texto, artigo)
SETOR = {
    "produtores-rurais-pj": (("soja", "boi", "diesel"), "safra-frustrada", ("Modelo em Word", "Contrato de arrendamento rural: prazos e regras", T + "contrato-de-arrendamento-rural-modelo-e-regras/")),
    "construtoras": (("incc", "imoveis", "selic"), "obra-atrasou", ("Artigo", "Distrato de imóvel na planta: quanto devolver", T + "distrato-imovel-na-planta-quanto-devolver/")),
    "imobiliarias-e-corretores": (("igpm", "imoveis", "selic"), "inquilino-nao-paga", ("Artigo", "A reforma no aluguel, na venda e na construção", T + "reforma-tributaria-aluguel-venda-imoveis/")),
    "restaurantes": (("gas", "ipca", "giro"), "controle-de-ponto", ("Artigo", "Escala 5x2: como montar os turnos e quanto custa", T + "escala-5x2-o-que-muda-na-empresa/")),
    "supermercados": (("ipca", "diesel", "giro"), "fornecedor-falhou", ("Artigo", "Produto com defeito: quem responde, a loja ou o fabricante", T + "produto-com-defeito-quem-responde-loja-ou-fabricante/")),
    "comercio-de-veiculos-usados": (("selic", "gasolina", "giro"), "cliente-nao-paga", ("Artigo", "Impostos na revenda de usados: quanto se paga em cada regime", T + "impostos-revenda-de-veiculos-usados/")),
    "transporte-de-cargas": (("diesel", "petroleo", "dolar"), "contratar-pj", ("Artigo", "Contratos longos: as cláusulas para a reforma", T + "contratos-longo-prazo-reforma-tributaria-clausulas/")),
    "metalurgia": (("dolar", "giro", "petroleo"), "reajuste-por-causa-da-cbs", ("Artigo", "Crédito de CBS e IBS: como funciona", T + "credito-de-cbs-e-ibs-como-funciona/")),
}
# foto, assunto, id do problema
RESOLVER = [
    ("contrato", "Contratos", "cliente-nao-paga"), ("notas", "Impostos", "auto-de-infracao"), ("socios", "Sócios", "socio-quer-sair"),
    ("industria", "Equipe", "acao-trabalhista"), ("reais", "Dívidas e crédito", "conta-bloqueada"), ("obra", "Imóveis e construção", "comprador-desistiu"),
    ("rural", "Campo", "arrendamento-ou-parceria"), ("dados", "Dados e LGPD", "vazamento-de-dados"),
]
# uma por dia, na ordem: foto, assunto, pergunta, opções, posição da certa, id do problema (a explicação é a resposta curta dele)
PERGUNTAS = [
    ("notas", "Impostos", "A intimação eletrônica chegou e ninguém abriu. O prazo corre?", ("Corre", "Só depois que alguém abrir"), 0, "intimacao-eletronica"),
    ("contrato", "Contratos", "O contrato não fala em multa. Dá para cobrar multa no atraso?", ("Dá", "Não dá"), 1, "contrato-sem-multa"),
    ("predios", "Aluguel", "Fiador e caução no mesmo contrato de aluguel. Pode?", ("Pode", "Não pode"), 1, "garantia-do-aluguel"),
    ("reais", "Dívidas", "A empresa tem tributos em aberto. Dá para baixar o CNPJ?", ("Dá", "Só depois de quitar"), 0, "fechar-com-dividas"),
    ("lojista", "Equipe", "A partir de quantos empregados o controle de ponto é obrigatório?", ("Desde o primeiro", "Acima de 10", "Acima de 20"), 2, "controle-de-ponto"),
    ("socios", "Sócios", "Um sócio morreu e o contrato social não diz nada. Os herdeiros viram sócios?", ("Viram", "Não viram"), 1, "falecimento-de-socio"),
    ("dados", "Marca e software", "A empresa pagou pelo logotipo, sem contrato escrito. O desenho é dela?", ("É", "Não é"), 1, "dono-do-software"),
    ("feira", "Dados e LGPD", "Um cliente pediu para apagar os dados dele. As notas fiscais também saem?", ("Saem", "Ficam"), 1, "pedido-de-exclusao"),
    ("rural", "Campo", "A fazenda está arrendada e apareceu um comprador. O dono pode vender?", ("Pode", "Só no fim do contrato"), 0, "venda-de-terra-arrendada"),
    ("congresso", "Licitações", "O órgão público atrasou o pagamento. A empresa pode suspender o serviço?", ("Pode, depois de dois meses", "Não pode"), 0, "orgao-nao-paga"),
    ("manchete", "Impostos", "A empresa pagou imposto a mais. Até quando dá para pedir de volta?", ("Até 2 anos", "Até 5 anos", "Até 10 anos"), 1, "imposto-pago-a-mais"),
    ("obra", "Imóveis", "As partes fecharam a venda sem avisar o corretor que as aproximou. Ele recebe?", ("Recebe", "Não recebe"), 0, "corretagem-sem-pagamento"),
    ("mercado", "Gestão", "A empresa mudou de endereço. Qual é o prazo para registrar a alteração?", ("30 dias", "90 dias", "Até o fim do ano"), 0, "alterar-contrato-social"),
    ("industria", "Dados e LGPD", "Câmera no vestiário, com aviso na porta. Pode?", ("Pode", "Não pode"), 1, "cameras-na-empresa"),
    ("dinheiro", "Holding", "A holding protege os bens contra uma dívida que já existe?", ("Protege", "Não protege"), 1, "holding-e-dividas"),
]
FERRAMENTAS = [
    ("lojista", "Diagnóstico empresarial", "16 perguntas e as três prioridades da empresa", "/diagnostico-empresarial/"),
    ("industria", "Custo de um funcionário", "Salário, encargos e provisões na mesma conta", "/calculadora-custo-funcionario/"),
    ("dinheiro", "Simulador de CBS e IBS", "Quanto muda no seu preço", "/simulador-cbs-ibs/"),
    ("congresso", "Licitações abertas", "O que o governo está comprando agora", "/licitacoes-abertas/"),
]
# foto (caminho), texto, artigo
LER = [
    ("/img/estudos/imposto-das-janelas.webp", "O imposto das janelas e os limites tributários que decidem pela sua empresa", T + "imposto-das-janelas-limites-tributarios-empresa/"),
    ("/img/estudos/bass.webp", "A marca registrada em 1876 que continua válida, e o que ela ensina", T + "primeira-marca-registrada-bass-valor-da-marca/"),
    ("/img/menu/boi.webp", "Por que o Cerrado dobrou a produtividade e a Caatinga ficou parada", T + "produtividade-agropecuaria-brasil-por-bioma/"),
]
LER_CREDITO = "Prédio em Southampton: Whilesteps, CC BY-SA 3.0, recortada. Quadro de Édouard Manet: domínio público."
# foto de cada área de atuação na página inicial
AREAS = {
    "contratos-empresariais": "contrato", "consultoria-tributaria": "manchete", "societario-e-governanca": "socios", "responsabilidade-civil": "carros",
    "trabalhista-preventivo": "industria", "reestruturacao-e-credito": "reais", "contabilidade-consultiva-e-financas": "notas", "holding-e-sucessao": "dinheiro",
    "gestao-administrativa-e-processos": "lojista", "lgpd-e-compliance": "dados", "negocios-imobiliarios": "predios", "direito-rural-e-agronegocio": "rural",
    "licitacoes-e-contratos-publicos": "congresso", "marcas-e-propriedade-intelectual": "feira",
}
# foto da notícia: a primeira linha que casar com o título e ainda não tiver sido usada na página
NOTICIA = [
    (r"gestante|maternidade", "gestante"), (r"oficina|conserto|reparo|veículo|carro", "oficina"), (r"\bANPD\b|dados|biometria|WhatsApp|vazamento|golpe", "dados"),
    (r"supermercado|varejo|\bloja|consumidor|água mineral", "mercado"), (r"restaurante|refeição|alimenta", "cozinha"), (r"rural|safra|agro|soja|lavoura", "rural"),
    (r"\bboi\b|gado|carne|pecuári", "boi"), (r"imóve|imobili|aluguel|aluguéis|condomínio|locação", "predios"), (r"construt|\bobra", "obra"),
    (r"porto|export|import|câmbio|tarifa", "porto"), (r"frete|transport|caminh|diesel|combustíve", "caminhao"), (r"sócio|administrador|societ|acordo", "socios"),
    (r"nota fiscal|nota com|declaraç|obrigaç|CBS|IBS|Simples", "notas"), (r"dinheiro|banco|crédito|juros|Selic|Pix|dívida|salário mínimo|precatóri", "reais"),
    (r"empregad|trabalh|sindicato|\bTST\b|\bTRT|escala|dispensa|NR-1|pensão|aposentad", "industria"), (r"contrato|cláusula|fundação|indeniza|dano", "contrato"),
    (r"tribut|impost|lucro|ICMS|\bISS\b|PIS|IRPJ|base", "manchete"), (r"Senado|Câmara|STF|STJ|lei\b|decreto|custas|recorrer", "congresso"),
]
NOTICIA_RESTO = ("congresso", "contrato", "dinheiro", "notas", "reais", "lojista", "feira", "socios", "manchete")
