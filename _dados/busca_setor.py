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
