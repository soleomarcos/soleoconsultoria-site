# -*- coding: utf-8 -*-
"""Conteúdo do painel da página inicial em português (gerador: _ferramentas/painel.py).

Fotos: nomes de img/menu/ (lista e origem em _dados/menu.py). Perguntas e respostas saem de _dados/problemas.py
pelo id, então o texto da página inicial é sempre o mesmo da página da área. O navegador troca, pela data, a pergunta do dia,
as dúvidas de RESOLVER e os textos de LER: a página muda todo dia, inclusive no domingo, sem ninguém publicar.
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
# foto, assunto, área de atuação: cada bloco mostra um problema da área por dia, em ordem
RESOLVER = [
    ("contrato", "Contratos", "contratos-empresariais"), ("notas", "Impostos", "consultoria-tributaria"), ("socios", "Sócios", "societario-e-governanca"),
    ("industria", "Equipe", "trabalhista-preventivo"), ("reais", "Dívidas e crédito", "reestruturacao-e-credito"), ("obra", "Imóveis e construção", "negocios-imobiliarios"),
    ("rural", "Campo", "direito-rural-e-agronegocio"), ("dados", "Dados e LGPD", "lgpd-e-compliance"),
]
# uma por dia, na ordem: foto, assunto, pergunta, opções, posição da certa, id do problema (a explicação é a resposta curta dele,
# ou o texto do fim da linha, com os mesmos fatos, quando a resposta curta não combina com a pergunta)
PERGUNTAS = [
    ("notas", "Impostos", "A intimação eletrônica chegou e ninguém abriu. O prazo corre?", ("Corre", "Só depois que alguém abrir"), 0, "intimacao-eletronica"),
    ("contrato", "Contratos", "O contrato não fala em multa. A empresa pode cobrar multa no atraso?", ("Pode", "Não pode"), 1, "contrato-sem-multa"),
    ("predios", "Aluguel", "O contrato de aluguel pode exigir fiador e caução ao mesmo tempo?", ("Pode", "Não pode"), 1, "garantia-do-aluguel"),
    ("reais", "Dívidas", "A empresa tem tributos em aberto. Ela pode dar baixa no CNPJ?", ("Pode", "Só depois de quitar"), 0, "fechar-com-dividas"),
    ("lojista", "Equipe", "A partir de quantos empregados o controle de ponto é obrigatório?", ("Desde o primeiro", "Acima de 10", "Acima de 20"), 2, "controle-de-ponto"),
    ("socios", "Sócios", "Um sócio morreu e o contrato social não diz nada. Os herdeiros viram sócios?", ("Viram", "Não viram"), 1, "falecimento-de-socio"),
    ("dados", "Marca e software", "A empresa pagou pelo logotipo, sem contrato escrito. O desenho é dela?", ("É", "Não é"), 1, "dono-do-software"),
    ("feira", "Dados e LGPD", "Um cliente pediu para apagar os dados dele. As notas fiscais também saem?", ("Saem", "Ficam"), 1, "pedido-de-exclusao"),
    ("rural", "Campo", "A fazenda está arrendada e apareceu um comprador. O dono pode vender?", ("Pode", "Só no fim do contrato"), 0, "venda-de-terra-arrendada"),
    ("congresso", "Licitações", "O órgão público atrasou o pagamento. A empresa pode suspender o serviço?", ("Pode, depois de dois meses", "Não pode"), 0, "orgao-nao-paga"),
    ("manchete", "Impostos", "A empresa pagou imposto a mais. Até quando ela pode pedir o valor de volta?", ("Até 2 anos", "Até 5 anos", "Até 10 anos"), 1, "imposto-pago-a-mais",
     "Vale para o que foi pago nos últimos cinco anos. A empresa recebe por restituição ou compensa com tributos futuros."),
    ("obra", "Imóveis", "Comprador e vendedor fecharam o negócio sem avisar o corretor que os aproximou. Ele recebe a comissão?", ("Recebe", "Não recebe"), 0, "corretagem-sem-pagamento",
     "O corretor recebe quando o trabalho dele levou ao resultado, mesmo que as partes fechem sem avisá-lo ou se arrependam depois."),
    ("mercado", "Gestão", "A empresa mudou de endereço. Qual é o prazo para registrar a alteração?", ("30 dias", "90 dias", "Até o fim do ano"), 0, "alterar-contrato-social"),
    ("industria", "Dados e LGPD", "A empresa pode instalar câmera no vestiário, se houver aviso na porta?", ("Pode", "Não pode"), 1, "cameras-na-empresa",
     "Em banheiro, vestiário ou área de descanso, nunca. Nos demais locais a câmera é permitida, para segurança e com aviso visível."),
    ("dinheiro", "Holding", "A holding protege os bens contra uma dívida que já existe?", ("Protege", "Não protege"), 1, "holding-e-dividas"),
    ("mercado", "Clientes", "O cliente comprou pela internet e desistiu em cinco dias. A loja pode exigir o motivo?", ("Pode", "Não pode"), 1, "arrependimento-de-compra",
     "Na compra pela internet, o cliente pode desistir em até 7 dias do recebimento sem dizer o motivo. A loja devolve tudo, inclusive o frete."),
    ("carros", "Responsabilidade", "Um funcionário a serviço bateu o carro da empresa. Quem paga a vítima?", ("A empresa", "O funcionário"), 0, "acidente-com-veiculo"),
    ("notas", "Impostos", "A Receita Federal autuou a empresa. Qual é o prazo para responder?", ("10 dias úteis", "20 dias úteis", "60 dias úteis"), 1, "auto-de-infracao"),
    ("lojista", "Aluguel", "O dono do ponto não quer renovar. Com quantos anos de contrato escrito a loja pode exigir a renovação?", ("Dois", "Cinco", "Dez"), 1, "ponto-comercial",
     "A loja pode exigir a renovação se o contrato for escrito, somar cinco anos e ela explorar o mesmo ramo há três."),
    ("industria", "Equipe", "Empresa e empregado combinaram a saída, como a CLT permite. De quanto é a multa do FGTS?", ("20%", "40%", "Não há multa"), 0, "demissao-por-acordo",
     "No acordo previsto na CLT, a empresa paga metade do aviso indenizado e 20% de multa do FGTS. O empregado saca até 80% do saldo."),
    ("dados", "Dados e LGPD", "Vazaram dados e há risco para os clientes. Em quanto tempo a empresa avisa a ANPD?", ("Três dias úteis", "15 dias úteis", "30 dias úteis"), 0, "vazamento-de-dados",
     "A empresa avisa a ANPD e os titulares em três dias úteis, quando houver risco ou dano relevante."),
    ("rural", "Campo", "O dono quer a terra arrendada de volta no fim do contrato. Com quanto tempo de antecedência ele avisa?", ("30 dias", "Três meses", "Seis meses"), 2, "retomar-terra-arrendada"),
    ("socios", "Sócios", "Um investidor pode pôr dinheiro na empresa sem virar sócio?", ("Pode", "Não pode"), 0, "receber-investidor"),
    ("oficina", "Clientes", "O produto voltou com defeito. A loja é obrigada a trocar na hora?", ("É, sempre", "Em regra, não"), 1, "reclamacao-de-produto"),
    ("congresso", "Licitações", "A empresa foi inabilitada na licitação. Quantos dias úteis tem para recorrer?", ("Três", "Oito", "15"), 0, "fui-inabilitado",
     "São três dias úteis. A empresa precisa manifestar a intenção de recorrer na hora, ou perde o direito."),
    ("obra", "Imóveis", "Por quantos anos a construtora responde pela solidez da obra?", ("Um", "Três", "Cinco"), 2, "defeito-depois-da-entrega"),
    ("reais", "Dívidas", "A Justiça bloqueou a conta da empresa. Qual é o prazo para provar que o valor não podia ser bloqueado?", ("Cinco dias", "15 dias", "30 dias"), 0, "conta-bloqueada"),
    ("contrato", "Seguros", "A seguradora negou a indenização. Quanto tempo a empresa tem para contestar?", ("Um ano", "Três anos", "Cinco anos"), 0, "seguradora-negou",
     "O prazo é de um ano, contado da ciência da recusa. Peça a negativa por escrito e com o motivo."),
    ("feira", "Franquia", "Quantos dias antes da assinatura o franqueador entrega a Circular de Oferta?", ("Dois", "Cinco", "Dez"), 2, "abrir-franquia",
     "O franqueador entrega a Circular de Oferta dez dias antes da assinatura. A marca também precisa estar registrada ou pedida."),
    ("dinheiro", "Gestão", "O sócio recebe pró-labore e lucro. Em qual dos dois há INSS?", ("No pró-labore", "No lucro"), 0, "pro-labore-ou-lucro"),
    ("mercado", "Simples", "A empresa pagou no prazo os débitos do termo de exclusão do Simples. Ela continua no regime?", ("Continua", "Sai"), 0, "exclusao-do-simples"),
    ("socios", "Sócios", "A sociedade não tem prazo para acabar e um sócio quer sair. Com quanto tempo de antecedência ele avisa os outros?", ("30 dias", "60 dias", "90 dias"), 1, "socio-quer-sair"),
    ("predios", "Holding", "A família usa imóveis para formar o capital da holding. Há ITBI sobre esse valor?", ("Em regra, sim", "Em regra, não"), 1, "itbi-na-holding"),
    ("contrato", "Contratos", "A empresa já cumpriu parte do contrato e quer encerrar. A multa pode ser reduzida?", ("Pode", "Não pode"), 0, "rescindir-antes-do-prazo",
     "A multa deve ser reduzida quando parte do contrato já foi cumprida ou quando o valor é claramente excessivo."),
    ("industria", "Equipe", "O prestador PJ cumpre horário, recebe ordens e só atende a sua empresa. A Justiça pode dizer que é empregado?", ("Pode", "Não pode"), 0, "contratar-pj",
     "Prestador PJ precisa ter autonomia de verdade. Quem cumpre horário, recebe ordem e só trabalha para uma empresa pode ser considerado empregado."),
    ("notas", "MEI", "O MEI passou 15% do limite de faturamento. Quando ele vira microempresa?", ("No mês seguinte", "Em janeiro seguinte", "No início do mesmo ano"), 1, "passei-do-limite-do-mei"),
    ("dados", "Dados e LGPD", "Uma microempresa precisa nomear um encarregado de dados?", ("Precisa", "Em geral, não"), 1, "preciso-de-encarregado"),
    ("obra", "Imóveis", "O comprador desistiu do imóvel na planta, e a obra não tem patrimônio de afetação. De quanto pode ser a multa?", ("Até 10%", "Até 25%", "Até 50%"), 1, "comprador-desistiu",
     "Sem patrimônio de afetação, a multa vai até 25%. Com ele, até 50%. A construtora devolve o restante, menos a corretagem."),
    ("socios", "Sócios", "Um sócio cometeu falta grave. Os outros podem excluí-lo sem processo judicial?", ("Sempre", "Só se o contrato social previr", "Nunca"), 1, "briga-entre-socios",
     "A falta grave precisa ser provada. Se o contrato social não previr a exclusão, os sócios têm de ir à Justiça."),
    ("rural", "Campo", "Os herdeiros podem dividir a fazenda em partes de qualquer tamanho?", ("Podem", "Só até o tamanho mínimo da região"), 1, "sucessao-na-fazenda"),
    ("reais", "Dívidas", "Qual das duas opções pode reduzir juros e multas de impostos atrasados?", ("Parcelamento comum", "Transação"), 1, "tributos-atrasados",
     "Na transação, juros e multas podem cair conforme a capacidade de pagar da empresa. O parcelamento comum não dá desconto."),
    ("oficina", "Contratos", "O fornecedor entregou com defeito. A empresa pode segurar o pagamento até ele cumprir?", ("Pode", "Não pode"), 0, "fornecedor-falhou",
     "Enquanto o fornecedor não cumprir, a empresa pode segurar o pagamento. Também pode pedir desconto ou encerrar o contrato, com perdas e danos."),
    ("lojista", "Gestão", "Uma sociedade limitada pode ter um único sócio?", ("Pode", "Não pode"), 0, "tipo-de-empresa",
     "A limitada pode ter um único sócio e separa os bens da empresa e os do dono."),
    ("manchete", "Marcas", "A empresa encontrou uma foto na internet e quer usar na propaganda. Precisa de licença?", ("Precisa", "Não precisa"), 0, "imagens-e-ia"),
    ("industria", "Equipe", "A empresa faltou à audiência trabalhista e não apresentou defesa. O que acontece?", ("A audiência é remarcada", "Vale o que o trabalhador alegou"), 1, "acao-trabalhista",
     "Faltar sem defesa faz valer o que o trabalhador alegou. Por isso, comece pela data da audiência."),
    ("congresso", "Licitações", "A empresa recebeu multa em contrato público. Qual é o prazo de defesa?", ("Cinco dias úteis", "15 dias úteis", "30 dias úteis"), 1, "multa-em-contrato-publico"),
    ("dinheiro", "Holding", "O pai doou as quotas aos filhos com reserva de usufruto. Ele ainda vota nas decisões?", ("Vota", "Não vota"), 0, "doar-quotas-aos-filhos",
     "Com a reserva de usufruto, os filhos ficam com a propriedade das quotas e o pai mantém o voto e os lucros."),
    ("contrato", "Contratos", "O contrato entre duas empresas privadas não prevê repasse de tributos. O fornecedor pode reajustar sozinho por causa da CBS?", ("Pode", "Precisa negociar"), 1, "reajuste-por-causa-da-cbs",
     "Entre empresas privadas, sem previsão no contrato, o reajuste depende de negociação. Se o contrato já prevê o repasse de tributos, ele pode ser aplicado."),
    ("socios", "Compra de empresa", "Quem compra uma empresa pode herdar as dívidas trabalhistas dela?", ("Pode", "Não pode"), 0, "comprar-uma-empresa"),
    ("obra", "Imóveis", "O contrato traz, de forma clara, uma tolerância para o atraso da obra. De quantos dias ela pode ser?", ("60", "180", "360"), 1, "obra-atrasou",
     "Com a tolerância escrita de forma clara e destacada, o comprador não pode cobrar nada nos primeiros 180 dias."),
    ("feira", "Clientes", "O contrato pode limitar a indenização devida a um consumidor pessoa física?", ("Pode", "Não pode"), 1, "limitar-indenizacao",
     "Com consumidor pessoa física, não. Entre empresas, a limitação vale se a cláusula for clara e negociada."),
    ("notas", "Gestão", "O débito está parcelado. A empresa consegue uma certidão que vale como negativa?", ("Consegue", "Só depois de quitar"), 0, "certidao-negativa",
     "Com o débito parcelado ou suspenso, a empresa tira a certidão positiva com efeito de negativa, que vale o mesmo."),
    ("reais", "Dívidas", "A empresa perde dinheiro em cada venda. A recuperação judicial resolve?", ("Resolve", "Só adia o problema"), 1, "recuperacao-judicial",
     "A recuperação ajuda quando a operação dá resultado e o problema é a dívida vencida. Se a empresa perde dinheiro vendendo, primeiro tem de mudar o negócio."),
    ("lojista", "Marcas", "Um ex-funcionário usa a lista de clientes que levou da empresa. Pode ser crime?", ("Pode", "Não pode"), 0, "ex-funcionario-levou-clientes"),
    ("dados", "Dados e LGPD", "O vazamento de dados foi no fornecedor. A sua empresa pode responder perante o cliente?", ("Pode", "Só o fornecedor responde"), 0, "fornecedor-vazou-dados"),
    ("predios", "Holding", "O filho é casado em comunhão parcial e recebeu quotas em doação. As quotas são também do casal?", ("São", "Continuam só do filho"), 1, "genros-noras-e-regime-de-bens",
     "Na comunhão parcial, o bem doado continua só do filho. O que as quotas rendem, porém, entra na conta do casal."),
    ("congresso", "Licitações", "A CBS encareceu um contrato público e a empresa pediu reequilíbrio. Em quantos dias, prorrogáveis uma vez, sai a decisão?", ("30", "90", "180"), 1, "reequilibrio-contrato-publico",
     "A lei da reforma criou um pedido próprio de reequilíbrio, com decisão em 90 dias, prorrogáveis uma vez."),
    ("cozinha", "Gestão", "Toda empresa precisa de alvará para funcionar?", ("Toda empresa", "Menos as de baixo risco"), 1, "alvara-e-licencas",
     "A atividade de baixo risco pode funcionar sem alvará. Nas demais, funcionar sem licença pode levar a multa e interdição."),
    ("dinheiro", "Sócios", "Os sócios misturam as contas pessoais e as da empresa. Uma dívida da empresa pode alcançar os bens deles?", ("Pode", "Não pode"), 0, "bens-pessoais-do-socio",
     "Na sociedade limitada, em regra, os bens dos sócios ficam protegidos. Misturar as contas é um dos abusos que afastam essa proteção."),
    ("rural", "Campo", "A safra foi vendida por CPR de entrega física, com preço antecipado. Essa dívida entra na recuperação judicial?", ("Entra", "Fica fora"), 1, "cpr-sem-entrega",
     "A CPR de entrega física, com preço antecipado ou troca por insumo, fica fora da recuperação judicial e pode ser cobrada direto na Justiça."),
    ("reais", "Dívidas", "Quanto dos créditos de um grupo precisa aderir para a recuperação extrajudicial valer para todos dele?", ("Um terço", "Mais da metade", "Todos"), 1, "recuperacao-extrajudicial",
     "Com a adesão de mais da metade dos créditos de um grupo, o plano homologado vale para todos daquele grupo."),
    ("manchete", "Reputação", "Publicaram uma avaliação falsa da empresa. O que fazer primeiro?", ("Pedir a remoção", "Guardar a prova", "Responder em público"), 1, "avaliacao-negativa"),
    ("congresso", "Licitações", "A pequena empresa tem preferência quando a licitação empata?", ("Tem", "Não tem"), 0, "vender-para-o-governo",
     "A pequena empresa tem preferência no empate e ganha prazo extra para regularizar certidão."),
]
FERRAMENTAS = [
    ("lojista", "Diagnóstico empresarial", "Responda 16 perguntas e veja as três prioridades da empresa", "/diagnostico-empresarial/"),
    ("industria", "Custo de um funcionário", "Salário, encargos e provisões na mesma conta", "/calculadora-custo-funcionario/"),
    ("dinheiro", "Simulador de CBS e IBS", "Veja quanto o seu preço muda com os novos tributos", "/simulador-cbs-ibs/"),
    ("congresso", "Licitações abertas", "O que os órgãos públicos querem comprar, por setor", "/licitacoes-abertas/"),
]
# datas de 2026 que o calendário de 2027 não tem: data, prazo, detalhe
PRAZOS_2026 = [
    ("2026-12-30", "Editais 9 e 10 da Receita: fim da adesão", "Acordo para débitos em discussão"),
    ("2026-12-31", "Saída do Simples para 2027: último dia", "Em janeiro, só vale para 2028"),
]
# análise em destaque na página inicial, abaixo das notícias; aparece até a data "ate" (a da edição). None retira
ESPECIAL = dict(foto="porto", selo="Análise especial", titulo="Ataque a Cuba: o que muda na economia brasileira", url=T + "ataque-a-cuba-impactos-economia-brasileira/", ate="2027-01-15",
    texto="Cuba compra 0,05% do que o Brasil exporta. O estudo parte da troca de fornecedores de açúcar em 1960 e mostra por que o dólar, as sanções e o crédito pesam mais do que o comércio com a ilha.",
    fatos=[("0,05%", "das exportações brasileiras vão para Cuba"), ("0,77%", "de alta do dólar por um mês custa tanto quanto um ano de vendas à ilha"), ("80%", "da pauta são alimentos, fora do alvo declarado das sanções")])
# foto (caminho), texto, artigo, crédito da foto quando a licença pede. Três por dia, na ordem
W = "/img/menu/"
LER = [
    ("/img/estudos/imposto-das-janelas.webp", "O imposto das janelas e os limites tributários que decidem pela sua empresa", T + "imposto-das-janelas-limites-tributarios-empresa/",
     "Prédio em Southampton: Whilesteps, CC BY-SA 3.0, recortada."),
    ("/img/estudos/bass.webp", "A marca registrada em 1876 que continua válida, e o que ela ensina", T + "primeira-marca-registrada-bass-valor-da-marca/",
     "Quadro de Édouard Manet: domínio público."),
    (W + "boi.webp", "Por que o Cerrado dobrou a produtividade e a Caatinga ficou parada", T + "produtividade-agropecuaria-brasil-por-bioma/", ""),
    (W + "lojista.webp", "Preço, volume ou custo: onde 1% rende mais lucro para a empresa", T + "preco-ou-volume-1-por-cento-lucro-operacional/", ""),
    (W + "contrato.webp", "Cobrar um contrato leva 538 dias em Sergipe e 1.516 no Espírito Santo", T + "tempo-para-cobrar-contrato-na-justica-por-estado/", ""),
    (W + "industria.webp", "Gestão melhora resultado? O teste que comparou 28 fábricas na Índia", T + "pratica-de-gestao-produtividade-estudo-fabricas/", ""),
    (W + "socios.webp", "Filho ou executivo? O que 5.334 sucessões mostram sobre o resultado", T + "sucessao-familiar-desempenho-da-empresa-estudo/", ""),
    (W + "dados.webp", "Um vazamento de dados custa R$ 7,44 milhões no Brasil. E na sua empresa?", T + "custo-de-vazamento-de-dados-brasil-2026/", ""),
    (W + "predios.webp", "Controle de aluguel em São Francisco: quem ganhou e quem pagou a conta", T + "controle-de-aluguel-sao-francisco-efeitos/", ""),
    (W + "congresso.webp", "Vender para o governo faz a empresa crescer? O que 42 mil empresas mostram", T + "vender-para-o-governo-faz-empresa-crescer-estudo/", ""),
    (W + "reais.webp", "A mesma lei, duas comarcas: como a Justiça lenta reduz o crédito", T + "lei-de-falencias-justica-lenta-custo-do-credito/", ""),
    (W + "notas.webp", "Por que quase toda empresa brasileira é Ltda: a história de um decreto", T + "origem-da-sociedade-limitada-ltda-no-brasil/", ""),
]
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
