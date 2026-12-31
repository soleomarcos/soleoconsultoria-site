# -*- coding: utf-8 -*-
"""Árvore de conteúdos do site: editoria > tema > subassunto > artigo (31/12/2026).

Pensada para os 1.318 temas da pauta. A página só nasce quando há texto para ela:
- tema de TEMAS_NOVOS: com MIN_TEMA artigos (Pessoas: com 1). Antes disso o artigo aparece no tema de RESERVA.
- subassunto: com MIN_SUB artigos, em /temas/<tema>/<subassunto>/. Antes disso o artigo aparece só no tema.
O artigo cai no subassunto sozinho, pela primeira expressão que casa com o endereço e o título (sem acento).
Quando a expressão errar, corrigir em SUB_FIXO. Conferir a cobertura: python3 _dados/arvore.py <arquivo com um "tema|título" por linha>
"""
import re
import unicodedata

MIN_TEMA, MIN_SUB = 3, 4
EXIGE_DESDE = "2027-01-06"  # artigo com data a partir daqui precisa declarar OUTROS_TEMAS e SUBTEMA
PESSOAS = "grandes-empresarios"
EDITORIAS = [  # nome, temas ("/endereço/" = página que não é tema)
    ("Impostos", ["reforma-tributaria-2027", "credito-e-nota-fiscal", "simples-nacional-e-regimes"]),
    ("Dinheiro da empresa", ["preco-e-margem", "caixa-credito-e-dividas", "contabilidade-e-resultados"]),
    ("Contratos e clientes", ["contratos", "clientes-e-responsabilidade", "processos-e-cobranca", "licitacoes"]),
    ("Sócios e patrimônio", ["socios-e-sucessao", "imoveis", "marca-software-e-dados"]),
    ("Equipe e gestão", ["equipe-e-trabalho", "abrir-e-organizar"]),
    ("Setores", ["prestadores-de-servicos", "campo-e-agronegocio", "comercio-exterior", "setores-regulados", "/reforma-tributaria-por-setor/"]),
    ("Dados, economia e pessoas", ["/negocios-em-dados/", "economia-e-comportamento", PESSOAS]),
]
RESERVA = {"campo-e-agronegocio": "imoveis", "licitacoes": "abrir-e-organizar", "processos-e-cobranca": "clientes-e-responsabilidade",
           "contabilidade-e-resultados": "preco-e-margem", "comercio-exterior": "contratos", "setores-regulados": "abrir-e-organizar", "economia-e-comportamento": "abrir-e-organizar", PESSOAS: "abrir-e-organizar"}
# artigos de antes da árvore, ou de blocos já escritos com o tema antigo, que mudam de tema
TROCA = {
    "campo-e-agronegocio": "contrato-de-arrendamento-rural-modelo-e-regras nota-fiscal-produtor-rural-2027 cnpj-produtor-rural-2027 produtividade-agropecuaria-brasil-por-bioma",
    "licitacoes": "como-participar-de-licitacao-mei-pequena-empresa preco-em-licitacao-por-que-varia-entre-orgaos reequilibrio-de-contrato-publico-com-a-cbs vender-para-o-governo-faz-empresa-crescer-estudo",
    "processos-e-cobranca": "tempo-para-cobrar-contrato-na-justica-por-estado cliente-nao-pagou-como-cobrar-notificacao-extrajudicial divida-prescrita-ainda-pode-ser-cobrada assumir-o-erro-reduz-processos-estudo-michigan "
                            "cejusc-conciliacao-pre-processual-para-empresa cumprimento-de-sentenca-como-receber-o-valor-ganho domicilio-judicial-eletronico-multa-por-nao-confirmar-citacao "
                            "empresa-citada-prazo-de-15-dias-para-responder producao-antecipada-de-provas-quando-evita-o-processo quanto-custa-perder-um-processo-custas-e-honorarios testemunha-da-empresa-quem-pode-depor "
                            "acordo-parcelado-nao-pago-divida-volta-inteira",
    "contabilidade-e-resultados": "distribuir-lucro-sem-contabilidade-limite-lucro-presumido peps-ueps-custo-medio-qual-usar regime-de-caixa-e-competencia-lucro-sem-dinheiro retirada-de-socio-como-lancar "
                                  "distribuir-ou-reinvestir-o-lucro qual-loja-da-lucro-preco-interno-entre-filiais",
    "comercio-exterior": "exportacao-de-servicos-cbs-ibs-iss importacao-de-servicos-impostos-fornecedor-do-exterior receita-do-youtube-e-plataformas-do-exterior-imposto incoterms-fob-cif-ddp-quem-assume-o-risco",
    "economia-e-comportamento": "ataque-a-cuba-impactos-economia-brasileira brinde-para-cliente-aumenta-a-venda excesso-de-confianca-ao-abrir-empresa garantia-e-laudo-aumentam-o-preco-do-usado mensagem-de-cobranca-que-funciona "
                                "meta-individual-ou-em-equipe prova-social-aviso-de-mais-vendido-funciona quanto-custa-uma-reuniao vale-a-pena-formalizar-a-empresa custo-do-credito-por-cidade-numero-de-bancos",
}
SUBS = {  # tema: [(endereço, nome, expressão)], na ordem em que são testadas
    "reforma-tributaria-2027": [
        ("setores-e-casos", "Setores e casos", r"posto|prestador|cesta|seletivo|medic|zona franca|aplicativo|livro|cooperativa|restaurante|cashback|alug|nanoempre"),
        ("datas-e-aliquotas", "Datas e alíquotas", r"aliquota|cronograma|adiamento|2026|2027|2033|calend|o que sao|teste")],
    "credito-e-nota-fiscal": [
        ("nota-fiscal", "Nota fiscal", r"nota|ncm|cst|sped|inutiliz|devoluc|entrega futura|declara|esocial|dctf|obrigac|certificado"),
        ("credito-de-imposto", "Crédito de imposto", r"credit|ressarc|compensac|restitui|recuper|insumo|ativo|leasing"),
        ("fiscalizacao-e-defesa", "Fiscalização e defesa", r"fisc|malha|auto de|carf|multa|receita|decad|mandado|execu|arrol|cautelar|crime|consulta|domicilio|barreira|inscric|denuncia|procurac"),
        ("icms-iss-e-outros", "ICMS, ISS e outros tributos", r"icms|iss\b|ipi|ipva|iptu|taxa|difal|substituic|retenc|irrf|inss|rat|contribuic|imposto")],
    "simples-nacional-e-regimes": [
        ("simples-e-mei", "Simples e MEI", r"simples|mei\b|das\b|fator|sublimite|anexo|defis"),
        ("lucro-presumido-e-real", "Lucro presumido e real", r"presumido|real\b|jcp|prejuizo|lei do bem|incentivo|lucro|subvenc"),
        ("planejamento", "Planejamento tributário", r"planej|grupo|cnpj|sede|regime|ganho de capital|simula|dividendo|tributo|imposto")],
    "preco-e-margem": [
        ("formar-preco", "Formar o preço", r"preco|precific|markup|margem|desconto|combo|assinatura|brinde|liquidac|frete"),
        ("lucro-e-metas", "Lucro e metas", r"lucro|meta|equilibrio|venda|custo|cliente|indicador|orcamento|loja|sazonal")],
    "caixa-credito-e-dividas": [
        ("recuperacao-e-crise", "Recuperação e crise", r"recupera|turnaround|falenc|credores|crise|insolv|reestrutur|liquidac"),
        ("divida-de-tributos", "Dívidas com o governo", r"pgfn|fgts|tribut|execucao fiscal|execucao-fiscal|transac|precatorio|parcelamento|divida ativa"),
        ("garantias-e-aval", "Garantias e aval", r"aval|fia(nca|dor)|garanti|alienac|hipotec|penhor|trava|leilao"),
        ("banco-e-credito", "Banco e crédito", r"banc|credit|juro|financ|emprest|tarifa|iof|cartao|pix|boleto|capital de giro|capital-de-giro|cooperativa|cambio|hedge|price|conta |factor|duplic|receb|bndes|nota comercial|covenant|fintech|open|fidc|pronampe"),
        ("caixa-e-negociacao", "Caixa e negociação", r"caixa|fornecedor|renegoc|divida|pagamento|cobr|corte|cortar|bloque|inadimpl|parcel|prazo")],
    "contabilidade-e-resultados": [
        ("balanco-e-demonstracoes", "Balanço e demonstrações", r"balanc|dre\b|demonstr|ebitda|patrim|escritur|nota.? explic|ifrs|valor justo|intangiv|passivo|receita em|arrend|partidas|teste de rec|altman|indices"),
        ("custos-e-estoque", "Custos e estoque", r"custo|estoque|inventario|peps|deprecia|hora"),
        ("caixa-e-controles", "Caixa e controles", r"caixa|concilia|provis|orcamento|control|giro|adiant|reserva|payback|invest|aplicar"),
        ("contador-e-auditoria", "Contador e auditoria", r"contador|auditor|pericia|fraude|terceirizar"),
        ("lucro-e-retirada", "Lucro e retirada dos sócios", r"lucro|retirada|pro-labore|distribu")],
    "contratos": [
        ("multa-rescisao-e-reajuste", "Multa, rescisão e reajuste", r"multa|resci|reajust|distrat|encerr|cancel|revisao|renovac|aditivo|imprevist|quitac|descumpr|longo|onerosidade|dificuldade|cumprido|cumpriu|quebra"),
        ("validade-e-assinatura", "Validade e assinatura", r"assinat|verbal|testemunha|firma|validade|proposta|carta de|assinar|assinei|orcamento|adesao|interpreta|condicoes gerais|boa-fe|vontade"),
        ("clausulas", "Cláusulas", r"clausula|exclusiv|nao concorr|sigilo|foro|limite de resp|garantia|responsabilidade"),
        ("concorrencia", "Concorrência", r"concorren|cade\b|cartel|preco sug|tabela de preco|abaixo do custo|predator|leniencia|dominan|monopol|exclusividade de"),
        ("comercio-eletronico", "Comércio eletrônico", r"plataforma|marketplace|loja virtual|e-commerce|vendedor susp|anuncio|carrinho|avaliac|chargeback|rede social|live|assinatura recorr|dropship|frete"),
        ("tecnologia-e-marketing", "Tecnologia e marketing", r"software|site|sistema|marketing|influenc|nuvem|curso|evento|patroc|licenc|digital|plataforma|loja virtual|marketplace"),
        ("fornecimento-e-representacao", "Fornecimento e representação", r"fornec|distribu|represent|franqu|compra|consign|transport|armaz|industrial|faccao|parceria|consorcio|agencia|corretag|revend|tabela|entrega|comodato|locac|empreit|permuta|manutenc|servico|prestac|cessao|equip|subcontr|cadeia|venda")],
    "clientes-e-responsabilidade": [
        ("troca-garantia-e-entrega", "Troca, garantia e entrega", r"troca|garantia|defeito|vicio|recall|entrega|arrepend|reembolso|cancel|prazo|peca|servico mal|servico-mal|consert|devol|reparo|oficina|inmetro"),
        ("propaganda-preco-e-cobranca", "Propaganda, preço e cobrança", r"propaganda|anunc|preco|etiqueta|negativ|cobranc|crediario|superend|divida|pix|procon|consumidor.gov|sac\b|reclam|avaliac|boato"),
        ("seguros", "Seguros", r"segur|sinistro|apolice|d&o"),
        ("acidentes-e-indenizacao", "Acidentes e indenização", r"acident|indeniz|dano|queda|furto|morte|alergia|contamin|passou mal|cai|erro|respons|culpa|lucros cess|chance|estaciona|video|imagem|cachorro|bagagem|ofensa|revista|vazou|regresso|puni|learned|prova")],
    "processos-e-cobranca": [
        ("arbitragem-e-acordo", "Arbitragem e acordo", r"arbitr|mediac|concilia|acordo|cejusc|negoci|batna"),
        ("cobrar-na-justica", "Cobrar na Justiça", r"cobr|execu|sentenc|penhora|monitor|divida|bloque|cliente-nao-pagou|protesto|receber|bens"),
        ("defender-a-empresa", "Defender a empresa", r"citad|defe|testemunh|prova|audien|recurso|processo|custas|liminar|juizado|sumula|juiz|justica|acao|tribunal|advogado|preced")],
    "licitacoes": [
        ("participar-e-vencer", "Participar e vencer", r"preg|edital|dispensa|inexig|credenc|sicaf|atestado|recurso|impugn|microemp|empate|preco|amostra|diligen|participar|adesao|ata|consorcio|preferen|vender|chamamento|leiloes"),
        ("contrato-com-o-governo", "Contrato com o governo", r"contrato|aditivo|reajust|reequil|garantia|multa|pag|fiscal|punid|risco|precat|terceiriz|concess|integridade|estatal|sociar|socio")],
    "socios-e-sucessao": [
        ("holding", "Holding", r"holding|patrimonial|offshore|trust|bem-de-familia|bem de familia|blindag|integraliz|itbi"),
        ("heranca-e-doacao", "Herança e doação", r"heran|herd|doac|itcmd|inventario|testament|sucess|legitim|usufruto|famil|casament|regime de bens|divorc|filho|morte|falec|vida|partilha|uniao estavel|viuv|conjuge|idos|tutela|geracao"),
        ("compra-venda-e-investidor", "Compra, venda e investidor", r"compra|comprar|venda da|vender|investid|due|valor de uma|valuation|m&a|mutuo|startup|anjo|earn|aquisic|fus|incorpora|cisao|quotas|captac|debent|acoes|opc|vesting|cade|valor|bolsa"),
        ("lucros-e-pro-labore", "Lucros e pró-labore", r"lucro|dividend|labore|retirada|emprestimo|distribui"),
        ("entrada-e-saida-de-socio", "Entrada, saída e conflito de sócios", r"saida|haver|exclu|briga|empate|conflito|minorit|dissol|sair|retir|entrada|afast|voto|deslea|concorr"),
        ("contrato-social-e-administracao", "Contrato social e administração", r"contrato social|contrato-do|contrato-social|acordo|administr|junta|ata|registro|quorum|assemb|reuni|conselho|governan|capital|limitada|ltda|s/a|sociedade|socio|estatuto|scp|spe|procurac|filial|quotista")],
    "imoveis": [
        ("aluguel-comercial", "Aluguel comercial", r"alug|loca|inquil|despej|renovat|luvas|shopping|ponto|fundo de comercio|temporada|vigencia|built|sob medida"),
        ("obra-e-incorporacao", "Obra e incorporação", r"obra|constru|incorpora|spe|habite|terreno|loteam|afetac|empreit|outorga|superficie|laje|vizinho|servid"),
        ("condominio", "Condomínio", r"condom|sindic|portaria|assembleia|garagem|fachada|lojistas|infiltr"),
        ("compra-venda-e-registro", "Compra, venda e registro", r"compra|vend|sinal|gaveta|itbi|matric|usucap|adjudic|leilao|distrato|corret|registro|cartorio|multiprop|laudem|escritur|permuta|hipotec|tomba|desapropr|cessao|fundo imob|imovel|metro|area")],
    "marca-software-e-dados": [
        ("dados-e-lgpd", "Dados e LGPD", r"lgpd|dados|anpd|privac|cookie|consent|titular|biometr|encarreg|ransom|backup|camera|vazamento|cadastro|gdpr|anonim|gravac|curriculo|e-mail corp|legitimo int|pedido do tit|acesso do|cpf"),
        ("conduta-e-integridade", "Conduta e integridade", r"anticorrup|conduta|denuncia|lavagem|suborno|sanc|conflito de int|integrid|leniencia|cartel|fornecedor|cade"),
        ("ia-e-software", "Software e inteligência artificial", r"software|codigo|inteligencia|\bia\b|algorit|chat|robo|sistema|aplicativo|deepfake|automat"),
        ("direito-autoral-e-patente", "Direito autoral e patente", r"autor|patent|imagem|foto|musica|desenho|segredo|franq|licenc|royalt|know|invenc|obra|conteudo|personagem|pirat|video|texto|design|receita|embalag"),
        ("registro-de-marca", "Registro de marca", r"marca|inpi|nome|dominio|slogan|logotip|madri|perfil|importacao paralela|importacao-paralela|classe")],
    "equipe-e-trabalho": [
        ("demissao", "Demissão", r"demi|justa causa|resci|aviso-previo|aviso previo|desligam|abandono|estabilid|gravid|gestante|homolog|quitac|plr na sai|484|dispensa|fgts"),
        ("jornada-e-ferias", "Jornada e férias", r"jornada|hora|escala|ferias|ponto|banco de|noturn|folga|feriado|domingo|interval|sobreaviso|teletrab|hibrid|home|remoto|descanso|atraso|falta"),
        ("saude-e-seguranca", "Saúde e segurança", r"nr-|nr |insalub|pericul|acidente|atestado|saude|epi\b|burnout|assedio|afast|psicoss|cipa|ergon|doenca|exame|seguranca|inss|pcmso|calor"),
        ("salario-e-beneficios", "Salário e benefícios", r"salar|benefic|vale|plr|comiss|premio|bonus|refeic|equipar|gorjeta|ajuda|plano de|adicional|13|decimo|desconto|remuner|gratific|bolsa|custo"),
        ("contratar", "Contratar", r"contrat|pj\b|estag|aprendiz|experiencia|temporar|terceiriz|autonom|registro|vinculo|intermit|admiss|selec|entrevista|curr|cota|estrang|vaga|parente|conjuge|cooperat|domest|motorista|represent|freelanc"),
        ("processos-e-sindicato", "Processos, fiscalização e sindicato", r"sindic|convenc|acordo colet|greve|acao trab|process|fiscaliz|esocial|depoimento|prepost|grupo econ|sucess|dividas trab|dividas-trab|pericia|justica|mpt|auto de|horas extras na|execu"),
        ("ia-e-tecnologia-no-trabalho", "IA e tecnologia no trabalho", r"\bia\b|inteligencia|algorit|robo|automa|chatgpt|monitor|celular|whatsapp|rede social|prompt"),
        ("lideranca-e-conduta", "Liderança e conduta", r"meta|reuni|equipe|lider|gest|promoc|cargo|funcao|advert|suspens|regulament|sigilo|concorren|conduta|revista|namoro|roupa|uniforme|religi|discrim|transfer|treina|curso|funcionario|empregad|pesquisa|produtiv|cultura|rotativ")],
    "abrir-e-organizar": [
        ("projetos", "Projetos", r"projet|cronogram|escopo|kanban|scrum|agil|marco|pmo|stakeh|caminho critico|valor agregado|gantt|risco"),
        ("abrir-e-encerrar", "Abrir, registrar e encerrar", r"abrir|baixa|encerr|junta|alvara|licenc|cnpj|cnae|registro|ata|filial|certid|tipo de|no-meu-nome|formaliz|associac|fundac|cooperativ|entidade|igreja|oscip|estatut"),
        ("processos-e-gestao", "Processos e gestão", r"process|rotina|gest|indicador|manual|deleg|dono|decis|estrateg|compra|estoque|qualidade|reuni|control|planej|fornec|organiz|consult|curso|sistema|equipe|5s|pdca|swot|okr|melhoria|prior|terceiriz|cliente")],
    "setores-regulados": [
        ("saude", "Saúde", r"clinic|medic|pacient|anvisa|saude|hospit|farmac|odonto|dentist|exame|convenio|glosa|telemed|cirurg|prontuario|plano|estetic"),
        ("ensino", "Ensino", r"escola|aluno|mensalid|professor|curso|estudo|bullying|didatico|ensino|capital humano"),
        ("transporte", "Transporte", r"motorista|frete|caminh|transp|carga|logist|entrega|pedagio|multa de tran|rota|onibus|veicul|frota|tacogr|combust"),
        ("ambiente-e-energia", "Ambiente e energia", r"ambient|residuo|energia|solar|agua|embalag|licenca|contamin|carbono|poco|arvore|luz|telefon|agencia reg|carregador|ligacao|impacto|rebote|vigilancia|esg|externalid|apreens|esgoto|verde|passivo|regulad"),
        ("associacoes", "Associações e entidades", r"associa|entidade|doac|oscip|fundac|cooperativ|igreja|contas ao|patrocin|carona|eleicao"),
        ("turismo-e-eventos", "Turismo e eventos", r"hotel|turis|pousad|evento|ingress|bar\b|musica|viagem|festa|show|agencia|pacote|filme|espetac|ecad|restaur")],
    "campo-e-agronegocio": [
        ("terra-e-contratos", "Terra e contratos rurais", r"arrend|parceria|terra|imovel|georref|car\b|itr|usucap|incra|fazenda|estrang|pasto|servid|reserva legal|area|matric|posse|integrac|barter|contrat"),
        ("credito-e-safra", "Crédito e safra", r"cpr|credito|safra|segur|custeio|divida|recupera|proagro|preco|soja|boi|milho|cafe|leite|armaz|graos|fiagro|hedge|futuro|seca|clima"),
        ("impostos-e-nota-no-campo", "Impostos e nota no campo", r"nota|cnpj|impost|tribut|funrural|irpf|cbs|livro caixa|exporta|icms|itr|cooperat"),
        ("familia-e-equipe-no-campo", "Família e equipe no campo", r"sucess|famil|herd|holding|trabalh|empreg|safrista|nr-31|filho|mulher|socied")],
    "comercio-exterior": [
        ("porto-e-frete", "Porto e frete", r"porto|demurr|contein|navio|frete|armaz|avaria|embarque|agente|terminal|omissao|carga|seco|transito"),
        ("importar", "Importar", r"import|alfand|canal|radar|perdim|ncm|classific|duimp|antidump|subfatur|licenc|chin|ex-tarif|certific|oea|reexport|compras inter|aduan"),
        ("exportar-e-receber", "Exportar e receber", r"export|carta de|acordo|receita|cambio|mercosul|tarif|incoterm|viena|gravit|amostra|exterior")],
    "economia-e-comportamento": [
        ("como-o-cliente-decide", "Como o cliente decide", r"client|preco|desconto|isca|perda|prova social|prova-social|escass|padrao|fila|nps|leald|frete|dotac|pico|brinde|venda|anuncio|busca|cobranca|usado|arrepend|assinat|academ|consum"),
        ("como-a-empresa-decide", "Como a empresa decide", r"meta|salar|reuni|confian|incentiv|gerent|peter|entrev|curric|escritor|ellsberg|conta mental|formaliz|informal|produtiv|gest|decis|empreend|equipe|firma|empresa|estudo"),
        ("economia-e-numeros", "Economia e números", r"juro|selic|inflac|pib|ipca|dolar|desemp|econom|crise|imposto|banco|credito|renda|estatist|media|amostra|correl|risco|cidade|pais|guerra|cuba|comercio|mercado|monopol|curva|dados|numero|probab|bayes|grafico|indice")],
    "grandes-empresarios": [
        ("brasileiros", "Brasileiros", r"brasil|silvio|maua|diniz|matarazzo|luiza|klein|marinho|ermirio|chateaubriand|lemann"),
        ("estrangeiros", "De outros países", r"rockefeller|ford|carnegie|vanderbilt|morgan|disney|walton|kroc|jobs|toyoda|chanel|rothschild|kamprad|ortega|medici|fugger")],
}
LIGADOS = {  # tema: (área de atuação, ferramenta ou material, tema vizinho de outra editoria)
    "reforma-tributaria-2027": ("consultoria-tributaria", "/simulador-cbs-ibs/", "preco-e-margem"),
    "credito-e-nota-fiscal": ("consultoria-tributaria", "/glossario-reforma-tributaria/", "contabilidade-e-resultados"),
    "simples-nacional-e-regimes": ("consultoria-tributaria", "/materiais/simples-dentro-ou-fora-do-das/", "abrir-e-organizar"),
    "preco-e-margem": ("contabilidade-consultiva-e-financas", "/simulador-cbs-ibs/", "reforma-tributaria-2027"),
    "caixa-credito-e-dividas": ("reestruturacao-e-credito", "/materiais/planilha-fluxo-de-caixa-13-semanas/", "processos-e-cobranca"),
    "contabilidade-e-resultados": ("contabilidade-consultiva-e-financas", "/materiais/planilha-fluxo-de-caixa-13-semanas/", "socios-e-sucessao"),
    "contratos": ("contratos-empresariais", "/materiais/modelos-de-contrato-comentados/", "processos-e-cobranca"),
    "clientes-e-responsabilidade": ("responsabilidade-civil", "/diagnostico-empresarial/", "marca-software-e-dados"),
    "processos-e-cobranca": ("contratos-empresariais", "/materiais/roteiro-de-cobranca/", "caixa-credito-e-dividas"),
    "licitacoes": ("licitacoes-e-contratos-publicos", "/licitacoes-abertas/", "abrir-e-organizar"),
    "socios-e-sucessao": ("holding-e-sucessao", "/diagnostico-empresarial/", "contabilidade-e-resultados"),
    "imoveis": ("negocios-imobiliarios", "/oportunidades/", "socios-e-sucessao"),
    "marca-software-e-dados": ("marcas-e-propriedade-intelectual", "/diagnostico-empresarial/", "contratos"),
    "equipe-e-trabalho": ("trabalhista-preventivo", "/calculadora-custo-funcionario/", "abrir-e-organizar"),
    "abrir-e-organizar": ("gestao-administrativa-e-processos", "/calendario-empresarial-2027/", "simples-nacional-e-regimes"),
    "prestadores-de-servicos": ("consultoria-tributaria", "/simulador-cbs-ibs/", "contratos"),
    "campo-e-agronegocio": ("direito-rural-e-agronegocio", "/indices-economicos/", "imoveis"),
    "comercio-exterior": ("contratos-empresariais", "/indices-economicos/", "credito-e-nota-fiscal"),
    "setores-regulados": ("responsabilidade-civil", "/diagnostico-empresarial/", "clientes-e-responsabilidade"),
    "economia-e-comportamento": ("contabilidade-consultiva-e-financas", "/indices-economicos/", "preco-e-margem"),
    PESSOAS: ("societario-e-governanca", "/diagnostico-empresarial/", "socios-e-sucessao"),
}
OUTROS = {  # temas secundários dos artigos de antes do protocolo (31/12): só o tema que tem subtítulo próprio no texto
    "cortar-custos-fixos-aluguel-energia-folha-por-onde-comecar": "preco-e-margem",
    "divida-com-fornecedor-como-negociar-sem-perder-abastecimento": "contratos",
    "divida-prescrita-ainda-pode-ser-cobrada": "caixa-credito-e-dividas",
    "fiador-e-avalista-da-empresa-em-recuperacao-judicial": "processos-e-cobranca",
    "renegociacao-com-um-dos-avalistas-os-outros-continuam": "contratos",
    "turnaround-primeiros-100-dias-empresa-em-crise": "contabilidade-e-resultados",
    "aluguel-por-temporada-cbs-ibs-2027": "reforma-tributaria-2027",
    "cpf-na-nota-venda-sem-nota-cbs-ibs": "simples-nacional-e-regimes",
    "lgpd-fornecedor-contrato-quem-responde-vazamento": "contratos",
    "preco-em-licitacao-por-que-varia-entre-orgaos": "preco-e-margem",
    "reequilibrio-de-contrato-publico-com-a-cbs": "contratos reforma-tributaria-2027",
    "spe-incorporacao-imobiliaria-quando-usar": "socios-e-sucessao",
    "terceirizacao-quando-a-contratante-responde": "contratos",
    "brinde-bonificacao-amostra-gratis-cbs-ibs": "credito-e-nota-fiscal",
    "cliente-nao-pagou-imposto-da-venda-recuperar": "credito-e-nota-fiscal",
    "exportacao-de-servicos-cbs-ibs-iss": "prestadores-de-servicos",
    "importacao-de-servicos-impostos-fornecedor-do-exterior": "contratos",
    "receita-do-youtube-e-plataformas-do-exterior-imposto": "prestadores-de-servicos",
    "ressarcimento-cbs-ibs-prazo-30-60-180-dias": "caixa-credito-e-dividas",
    "comprar-empresa-dividas-trabalhistas-de-quem-sao": "socios-e-sucessao",
    "contratar-esposa-ou-parente-na-empresa": "socios-e-sucessao",
    "empresa-paga-curso-e-funcionario-sai": "contratos",
    "aval-e-fianca-o-que-o-socio-poe-em-risco": "socios-e-sucessao",
    "empresa-que-vende-imovel-quanto-paga-de-imposto": "reforma-tributaria-2027",
    "usado-na-troca-pelo-novo-conta-da-concessionaria": "preco-e-margem",
    "venda-de-carro-em-consignacao-contrato-nota-e-responsabilidade": "clientes-e-responsabilidade credito-e-nota-fiscal",
    "ataque-a-cuba-impactos-economia-brasileira": "comercio-exterior",
    "cbs-e-ibs-fora-do-das-simples-nacional": "reforma-tributaria-2027 credito-e-nota-fiscal",
    "alteracao-do-contrato-social-prazo-e-registro": "abrir-e-organizar",
    "carro-comprado-de-pessoa-fisica-credito-cbs-ibs": "preco-e-margem",
    "emolumento-de-cartorio-quem-paga-cbs-e-ibs": "reforma-tributaria-2027",
    "autopecas-estoque-monofasico-credito-2027": "simples-nacional-e-regimes reforma-tributaria-2027",
    "execucao-fiscal-quando-o-socio-responde": "socios-e-sucessao processos-e-cobranca",
    "conta-da-empresa-bloqueada-judicialmente": "processos-e-cobranca",
    "como-calcular-o-valor-de-uma-empresa-para-venda": "contabilidade-e-resultados",
    "lucro-presumido-ou-lucro-real-2027": "reforma-tributaria-2027",
    "recuperacao-de-creditos-tributarios-empresas": "simples-nacional-e-regimes",
    "contratar-pj-sem-vinculo-de-emprego": "simples-nacional-e-regimes",
    "locacao-comercial-prazo-renovacao-multa": "contratos",
    "contrato-de-prestacao-de-servicos-modelo-e-clausulas": "prestadores-de-servicos",
    "divida-de-fgts-como-negociar": "equipe-e-trabalho",
    "sair-do-simples-nacional-2027-prazo": "reforma-tributaria-2027",
    "impostos-revenda-de-veiculos-usados": "reforma-tributaria-2027",
    "tempo-para-cobrar-contrato-na-justica-por-estado": "contratos",
    "produtividade-agropecuaria-brasil-por-bioma": "contratos",
    "custo-de-vazamento-de-dados-brasil-2026": "contratos",
    "vender-para-o-governo-faz-empresa-crescer-estudo": "contratos",
    "controle-de-aluguel-sao-francisco-efeitos": "contratos",
    "lei-de-falencias-justica-lenta-custo-do-credito": "contratos",
    "cronograma-reforma-tributaria-2026-2033": "contratos",
    "cbs-e-ibs-na-nota-fiscal-campos-cst": "prestadores-de-servicos",
}
SUB_FIXO = {}  # "endereco-do-artigo": "subassunto"


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def sub_de(tema, slug, titulo):
    if slug in SUB_FIXO:
        return SUB_FIXO[slug]
    t = norm(slug + " " + titulo)
    return next((s for s, _, r in SUBS.get(tema, []) if re.search(r"(?<![a-z0-9])(?:" + r + ")", t)), None)


if __name__ == "__main__":
    import sys
    from collections import Counter
    n, fora = Counter(), []
    for l in open(sys.argv[1], encoding="utf-8"):
        tema, tit = l.rstrip("\n").split("|", 1)
        s = sub_de(tema, "", tit)
        n[tema, s] += 1
        if not s:
            fora.append(l.strip())
    for (t, s), q in sorted(n.items(), key=lambda x: (x[0][0], -x[1])):
        print(f"{t:28} {s or '-':34} {q}")
    print(f"{sum(n.values()) - len(fora)} de {sum(n.values())} com subassunto\n" + "\n".join(fora))
