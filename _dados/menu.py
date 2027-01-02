"""Menus com fotos (faixa do topo no computador, menu lateral e barra do celular). Usado por portal.py.

Grupo: (nome, foto, frase da foto, página do grupo, [(foto, texto, endereço), ...]).
Item cuja página ou seção não existe não aparece. As fotos ficam em img/menu/ (640 px e "-m", 184 px) e saem
de _ferramentas/fotos_menu.py. Só foto real e ligada ao assunto; origem de cada uma em FOTOS.
"""
A, R, T, M = "/areas-de-atuacao/", "/reforma-tributaria-por-setor/", "/artigos/", "/temas/"
SETORES = [
    ("rural", "Produtor rural", "produtores-rurais-pj"), ("obra", "Construtora", "construtoras"),
    ("predios", "Imobiliária", "imobiliarias-e-corretores"), ("cozinha", "Restaurante", "restaurantes"),
    ("mercado", "Supermercado", "supermercados"), ("carros", "Revenda de veículos", "comercio-de-veiculos-usados"),
    ("caminhao", "Transportadora", "transporte-de-cargas"), ("industria", "Indústria", "metalurgia"),
]
GRUPOS = [
    ("Hoje", "feira", "Notícias, números e prazos do dia", "/boletim/", [
        ("manchete", "Boletim diário", "/boletim/"),
        ("congresso", "Tribunais e leis", "/decisoes-e-economia/"), ("dinheiro", "Painel de índices", "/indices-economicos/"),
        ("notas", "Calendário empresarial 2027", "/calendario-empresarial-2027/"),
        ("porto", "Bolsa e leilões públicos", "/oportunidades/"), ("obra", "Licitações abertas", "/licitacoes-abertas/")]),
    ("Meu setor", "lojista", "Os 100 setores, com conta de exemplo", R,
        [(f, n, f"{R}{s}/") for f, n, s in SETORES] + [("oficina", "Todos os 100 setores", R)]),
    ("Resolver um problema", "contrato", "84 respostas com passo a passo", "/problemas-da-empresa/", [
        ("contrato", "Contratos", A + "contratos-empresariais/"), ("notas", "Impostos", A + "consultoria-tributaria/"),
        ("socios", "Sócios e governança", A + "societario-e-governanca/"), ("industria", "Equipe e NR-1", A + "trabalhista-preventivo/"),
        ("reais", "Dívidas e crédito", A + "reestruturacao-e-credito/"), ("obra", "Imóveis e construção", A + "negocios-imobiliarios/"),
        ("rural", "Campo e agronegócio", A + "direito-rural-e-agronegocio/"), ("dados", "Dados e LGPD", A + "lgpd-e-compliance/"),
        ("congresso", "Todas as áreas", A)]),
    ("Reforma Tributária", "congresso", "O que já foi decidido e o que falta", T + "adiamento-reforma-tributaria-cbs-ibs-marco-2027/", [
        ("manchete", "2027 mês a mês", T + "reforma-tributaria-2027-o-que-muda/"), ("notas", "Simples: decidir até março", T + "reforma-tributaria-simples-nacional-o-que-muda/"),
        ("reais", "Como formar o preço", T + "como-precificar-com-cbs-e-ibs/"), ("dinheiro", "Simulador de CBS e IBS", "/simulador-cbs-ibs/"),
        ("contrato", "Glossário", "/glossario-reforma-tributaria/"), ("oficina", "Efeito em cada setor", R)]),
    ("Ferramentas", "notas", "Calculadoras, modelos e planilhas", "/materiais/", [
        ("lojista", "Diagnóstico empresarial", "/diagnostico-empresarial/"), ("industria", "Custo de um funcionário", "/calculadora-custo-funcionario/"),
        ("dinheiro", "Simulador de CBS e IBS", "/simulador-cbs-ibs/"), ("contrato", "Materiais para baixar", "/materiais/"),
        ("notas", "Calendário empresarial 2027", "/calendario-empresarial-2027/"), ("socios", "Monte seu pacote", "/monte-seu-pacote/")]),
    ("Artigos", "boi", "Cada assunto na sua página", T, [  # um item por página; nada de âncora no meio de /artigos/
        ("manchete", "Todos os artigos", T), ("congresso", "Reforma Tributária", M + "reforma-tributaria-2027/"), ("notas", "Simples e regimes", M + "simples-nacional-e-regimes/"),
        ("dinheiro", "Preço e margem", M + "preco-e-margem/"), ("contrato", "Contratos", M + "contratos/"), ("socios", "Sócios e sucessão", M + "socios-e-sucessao/"),
        ("industria", "Equipe", M + "equipe-e-trabalho/"), ("reais", "Caixa e dívidas", M + "caixa-credito-e-dividas/"), ("predios", "Imóveis", M + "imoveis/"),
        ("boi", "Negócios em Dados", "/negocios-em-dados/"), ("feira", "Pessoas", M + "grandes-empresarios/"), ("dados", "Todos os assuntos", M)]),
    ("A consultoria", "socios", "Como trabalhamos com a sua empresa", "/servicos/", [
        ("contrato", "Serviços", "/servicos/"), ("congresso", "Áreas de atuação", A), ("notas", "Pré-atendimento", "/pre-atendimento/"),
        ("predios", "Aulas", "/aulas/"), ("lojista", "Parceiros", "/parceiros/"), ("reais", "Para contadores", "/para-contadores/"), ("manchete", "Exemplo de parecer", "/exemplo-de-parecer/"),
        ("feira", "Sobre", "/sobre/"), ("dados", "Mapa do site", "/mapa-do-site/")]),
]
# foto: número no Pexels (licença de uso comercial, sem exigência de crédito) e altura do corte, de 0 a 1
FOTOS = {
    "manchete": (8296970, 0.5),
    "rural": (31226915, 0.5),
    "obra": (40134726, 0.5),
    "predios": (24350605, 0.35),
    "cozinha": (26733059, 0.4),
    "mercado": (38079866, 0.5),
    "carros": (35627388, 0.5),
    "caminhao": (17761703, 0.75),
    "industria": (28806603, 0.45),
    "congresso": (41088842, 0.5),
    "dinheiro": (6310123, 0.5),
    "porto": (36652836, 0.5),
    "contrato": (955393, 0.5),
    "socios": (7433874, 0.35),
    "notas": (7680736, 0.5),
    "reais": (30754336, 0.6),
    "boi": (8460407, 0.5),
    "lojista": (36753978, 0.4),
    "feira": (16817337, 0.4),
    "oficina": (8986047, 0.5),
    "gestante": (7055831, 0.4),
    "dados": (1181316, 0.4),
}
