# -*- coding: utf-8 -*-
"""Nome de cada setor como as pessoas digitam no Google ("reforma tributária para ...").

Usado no <title> e na descrição das páginas de setor (round6.py). O nome formal continua no título visível da página.
Padrão conferido no Ubersuggest em 25/12/2026: as buscas têm a forma "reforma tributária para" + público.
"""

BUSCA = {k.strip(): v.strip() for k, v in (l.split("|") for l in """
restaurantes|restaurantes
bares|bares
lanchonetes|lanchonetes e cafés
fornecimento-de-refeicoes|refeições coletivas
hoteis|hotéis
pousadas|pousadas
agencias-de-viagem|agências de viagem
operadores-turisticos|operadores de turismo
parques-e-atracoes|parques de diversão
padarias|padarias
acougues|açougues
supermercados|supermercados
mercearias-e-minimercados|minimercados
hortifruti|hortifrutis
atacado-de-alimentos|distribuidores de alimentos
distribuidoras-de-bebidas|distribuidoras de bebidas
industria-de-bebidas|indústria de bebidas
industria-de-alimentos|indústria de alimentos
laticinios|laticínios
frigorificos|frigoríficos
clinicas-medicas|médicos e clínicas médicas
hospitais|hospitais
laboratorios-e-diagnostico|laboratórios
odontologia|dentistas e clínicas odontológicas
fisioterapia|fisioterapeutas
psicologia|psicólogos
nutricao-e-fonoaudiologia|nutricionistas e fonoaudiólogos
clinicas-de-estetica|clínicas de estética
farmacias|farmácias
distribuidoras-de-medicamentos|distribuidoras de medicamentos
artigos-medicos-e-ortopedicos|lojas de artigos médicos
planos-de-saude|planos de saúde
veterinarias|veterinários
academias|academias
escolas-particulares|escolas particulares
educacao-infantil|creches
ensino-superior|faculdades
cursos-de-idiomas|escolas de idiomas
cursos-livres-e-treinamentos|cursos livres e online
autoescolas|autoescolas
escritorios-de-advocacia|advogados e escritórios
escritorios-de-contabilidade|escritórios contábeis
arquitetura|arquitetos
engenharia|escritórios de engenharia
consultoria-empresarial|consultorias
representantes-comerciais|representante comercial
corretoras-de-seguros|corretores de seguros
despachantes|despachantes
limpeza-e-conservacao|empresas de limpeza
vigilancia-e-seguranca|segurança privada
terceirizacao-de-mao-de-obra|empresas de terceirização
call-center|call center
marketing-e-publicidade|agências de publicidade
coworking-e-escritorios|coworking
holdings|holdings
saloes-de-beleza|salões de beleza e barbearias
lavanderias|lavanderias
pet-shops|pet shops
oficinas-mecanicas|oficinas mecânicas
estacionamentos|estacionamentos
servicos-funerarios|funerárias
fotografia-e-eventos-sociais|buffets e fotógrafos
software-e-saas|empresas de software e SaaS
consultoria-em-ti|empresas de TI
provedores-de-internet|provedores de internet
produtoras-audiovisuais|produtoras de vídeo
eventos-e-feiras|empresas de eventos
editoras-e-graficas|gráficas e editoras
imobiliarias-e-corretores|imobiliárias e corretores
administradoras-de-imoveis-e-condominios|administradoras de condomínios
incorporadoras|incorporadoras
construtoras|construção civil e construtoras
obras-de-infraestrutura|obras de infraestrutura
instalacoes-e-reformas|empresas de reformas
locacao-de-imoveis-proprios|aluguel de imóveis próprios
compra-e-venda-de-imoveis-e-loteadoras|loteadoras
material-de-construcao|lojas de material de construção
lojas-de-roupas|lojas de roupas
lojas-de-calcados|lojas de calçados
eletroeletronicos|lojas de eletrônicos
moveis-e-decoracao|lojas de móveis
autopecas|autopeças
concessionarias-de-veiculos|concessionárias
postos-de-combustiveis|postos de gasolina
cosmeticos-e-perfumaria|lojas de cosméticos
papelarias-e-livrarias|papelarias e livrarias
joalherias-e-oticas|óticas e joalherias
atacado-em-geral|atacadistas e distribuidores
comercio-de-insumos-agropecuarios|insumos agropecuários
comercio-exterior|importação e trading
e-commerce|e-commerce e marketplaces
confeccoes|confecções
metalurgia|metalúrgicas
industria-de-moveis|indústria de móveis
industria-quimica-e-cosmeticos|indústria química
industria-de-plasticos|indústria de embalagens
maquinas-e-equipamentos|indústria de máquinas
industria-automotiva|indústria automotiva
mineracao|mineração
industria-de-cimento-e-ceramica|cerâmica e cimento
industria-farmaceutica|indústria farmacêutica
transporte-de-cargas|transportadoras
transporte-de-passageiros|empresas de ônibus
fretamento-e-transporte-escolar|fretamento e transporte escolar
logistica-e-armazenagem|empresas de logística
locadoras-de-veiculos|locadoras de veículos
motofrete-e-entregas|motofrete e entregas
produtores-rurais-pj|produtor rural com CNPJ
cooperativas-agro|cooperativas e cerealistas
aquicultura-e-pesca|pesca e aquicultura
factoring-e-securitizadoras|factorings
correspondentes-e-fintechs|correspondentes e fintechs
cartorios|cartórios
clubes-e-associacoes-esportivas|clubes e associações
energia-solar|energia solar
comercio-de-veiculos-usados|revendas de carros usados
industria-textil|indústria têxtil
industria-de-calcados|indústria de calçados
industria-de-papel|indústria de papel
panificacao-industrial-e-massas|indústria de pães e massas
seguradoras|seguradoras
telecomunicacoes|empresas de telecom
energia-eletrica-e-gas|geração de energia
saneamento-e-residuos|saneamento e resíduos
servicos-de-engenharia-ambiental-e-laudos|empresas de laudos técnicos
traducao-e-servicos-administrativos|tradução e serviços de apoio
""".strip().splitlines())}

# título visível da página quando o nome formal não traz a palavra mais buscada
H1 = {
    "corretoras-de-seguros": "corretoras e corretores de seguros",
    "e-commerce": "e-commerce, lojas virtuais e marketplaces",
}

# TESTE DE TÍTULOS (25/12/2026 a 12/2/2027): 50 setores com o fato da página no <title>; os outros 50 mantêm o padrão.
# Grupos pareados por exibições no Google. Não alterar título, h1 nem descrição dos 100 setores até a leitura final.
TITULO_TESTE = {k.strip(): v.strip() for k, v in (l.split("|") for l in """
cartorios|Cartórios na Reforma Tributária: quem paga CBS e IBS?
autopecas|Autopeças na Reforma Tributária: o fim do monofásico
material-de-construcao|Loja de construção na Reforma Tributária: crédito do estoque
representantes-comerciais|Representante comercial na Reforma Tributária: sem redução
concessionarias-de-veiculos|Concessionária na Reforma Tributária: e o usado na troca?
limpeza-e-conservacao|Empresa de limpeza na Reforma Tributária: folha gera crédito?
hoteis|Hotéis na Reforma Tributária: diária com redução de 40%
industria-de-calcados|Calçados na Reforma Tributária: ateliê no Simples dá crédito?
vigilancia-e-seguranca|Segurança privada na Reforma Tributária: existe redução?
frigorificos|Frigoríficos na Reforma Tributária: qual carne paga imposto?
mineracao|Mineração na Reforma Tributária: Seletivo de até 0,25%
e-commerce|E-commerce na Reforma Tributária: o marketplace responde?
editoras-e-graficas|Gráficas e editoras na Reforma Tributária: livro segue imune
software-e-saas|SaaS na Reforma Tributária: nuvem do exterior paga imposto
cursos-de-idiomas|Escola de idiomas na Reforma Tributária: há redução?
escolas-particulares|Escola particular na Reforma Tributária: o que tem redução
industria-quimica-e-cosmeticos|Indústria química na Reforma Tributária: quem tem redução?
farmacias|Farmácias na Reforma Tributária: remédios com alíquota zero
autoescolas|Autoescolas na Reforma Tributária: sem redução, com crédito
engenharia|Engenharia na Reforma Tributária: quem perde a redução de 30%
telecomunicacoes|Telecom na Reforma Tributária: a conta cai em 2027?
cursos-livres-e-treinamentos|Curso online na Reforma Tributária: infoproduto tem redução?
cooperativas-agro|Cooperativa agro na Reforma Tributária: quando vale optar
correspondentes-e-fintechs|Fintechs na Reforma Tributária: quem segue o regime próprio
agencias-de-viagem|Agência de viagem na Reforma Tributária: imposto só na margem
educacao-infantil|Creches na Reforma Tributária: o que fica fora da redução
consultoria-em-ti|Empresa de TI na Reforma Tributária: há redução de 30%?
consultoria-empresarial|Consultoria na Reforma Tributária: quem tem redução de 30%
transporte-de-cargas|Transportadora na Reforma Tributária: crédito do autônomo
confeccoes|Confecção na Reforma Tributária: facção no Simples dá crédito?
ensino-superior|Faculdades na Reforma Tributária: pós e MBA têm redução?
corretoras-de-seguros|Corretor de seguros na Reforma Tributária: qual é a alíquota
imobiliarias-e-corretores|Imobiliária na Reforma Tributária: comissão tem redução de 50%
call-center|Call center na Reforma Tributária: o que gera crédito
seguradoras|Seguradoras na Reforma Tributária: que sinistro é deduzido
traducao-e-servicos-administrativos|Tradução na Reforma Tributária: cliente do exterior paga?
clubes-e-associacoes-esportivas|Clubes na Reforma Tributária: redução só para filiados
locacao-de-imoveis-proprios|Aluguel de imóvel próprio na Reforma Tributária: quanto paga
holdings|Holding na Reforma Tributária: aluguel com redução de 70%
obras-de-infraestrutura|Obra pública na Reforma Tributária: como pedir reequilíbrio
energia-eletrica-e-gas|Geração de energia na Reforma Tributária: quem recolhe
lavanderias|Lavanderias na Reforma Tributária: energia e gás dão crédito?
oficinas-mecanicas|Oficina mecânica na Reforma Tributária: e a peça do cliente?
escritorios-de-contabilidade|Escritório contábil na Reforma Tributária: BPO tira a redução?
restaurantes|Restaurantes na Reforma Tributária: prato com 40% de redução
administradoras-de-imoveis-e-condominios|Administradora de condomínio na Reforma Tributária: só a taxa?
bares|Bares na Reforma Tributária: drinque paga a alíquota padrão
escritorios-de-advocacia|Advogados na Reforma Tributária: quem tem redução de 30%
distribuidoras-de-medicamentos|Distribuidora de remédios na Reforma Tributária: 2 alíquotas
coworking-e-escritorios|Coworking na Reforma Tributária: locação ou serviço?
""".strip().splitlines())}
