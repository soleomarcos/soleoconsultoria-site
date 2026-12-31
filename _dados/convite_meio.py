# -*- coding: utf-8 -*-
"""Chamada de contato no meio dos artigos: slug → (pergunta e oferta, mensagem do WhatsApp).
Mensagem None: usa a do botão do fim do próprio artigo. Os artigos de Negócios em Dados têm a deles em estudos.py (CTAM)."""
_O = "Olá! Li o artigo sobre "
CONVITES = {
    "acordo-de-socios-o-que-incluir": ("Os sócios já discordaram sobre retirada, trabalho ou venda da parte de alguém? Colocamos essas regras por escrito com vocês.", None),
    "adiamento-reforma-tributaria-cbs-ibs-marco-2027": ("Tem preço, contrato ou estoque que depende de 1º de março? Vemos com você o que decidir antes dessa data.", None),
    "aliquota-cbs-ibs-2026-2027": ("Quer saber quanto essa alíquota representa nas vendas da sua empresa? Fazemos a conta com os seus números.", _O + "a alíquota da CBS e do IBS e quero fazer a conta da minha empresa."),
    "alteracao-do-contrato-social-prazo-e-registro": ("Vai mudar sócio, endereço ou atividade? Preparamos a alteração e conferimos o que precisa ir a registro.", None),
    "ataque-a-cuba-impactos-economia-brasileira": ("Sua empresa tem contrato ou pagamento em dólar? Verificamos quem suporta a variação do câmbio e o que dá para renegociar.", None),
    "autopecas-estoque-monofasico-credito-2027": ("Não sabe quanto do seu estoque gera crédito na virada? Conferimos com você e com o seu contador.", None),
    "carro-comprado-de-pessoa-fisica-credito-cbs-ibs": ("Compra carros de pessoa física? Verificamos se os documentos de compra sustentam o crédito.", None),
    "cbs-e-ibs-2026-ano-de-teste": ("Não sabe se as notas da sua empresa já saem com os campos de CBS e IBS? Conferimos com você e com o seu contador.", _O + "o ano de teste da CBS e do IBS e quero conferir a situação da minha empresa."),
    "cbs-e-ibs-fora-do-das-simples-nacional": ("Seus clientes são empresas que vão querer crédito? Comparamos as duas opções com os números da sua empresa.", None),
    "cbs-e-ibs-na-nota-fiscal-campos-cst": ("Teve nota rejeitada ou tem dúvida sobre o código de um produto? Envie o caso e vemos com você e com o seu contador.", _O + "os campos de CBS e IBS na nota fiscal e tenho uma dúvida da minha empresa."),
    "cbs-e-ibs-o-que-sao-e-diferencas": ("Quer saber o que esses dois tributos mudam no preço que você cobra? Fazemos a conta com os números da sua empresa.", _O + "a CBS e o IBS e quero saber o que muda na minha empresa."),
    "cliente-nao-pagou-como-cobrar-notificacao-extrajudicial": ("Tem cliente que prometeu pagar e não pagou? Verificamos os documentos que você tem e o melhor caminho de cobrança.", None),
    "cnpj-produtor-rural-2027": ("Não sabe se a sua fazenda entra na regra? Conferimos com a sua receita e com o que você produz.", None),
    "como-calcular-o-valor-de-uma-empresa-para-venda": ("Já recebeu uma proposta pela empresa? Conferimos a conta e as condições antes da sua resposta.", None),
    "como-dar-baixa-no-cnpj-encerrar-empresa": ("A empresa parou, mas o CNPJ continua aberto? Levantamos o que está pendente e a ordem para encerrar.", None),
    "como-participar-de-licitacao-mei-pequena-empresa": ("Encontrou um edital e não sabe se a sua empresa pode participar? Envie o link e verificamos as exigências.", None),
    "como-precificar-com-cbs-e-ibs": ("Quer testar essa conta em um produto ou contrato seu? Traga o custo e o preço atual, e refazemos com você.", _O + "como precificar com CBS e IBS e quero rever os preços da minha empresa."),
    "consultoria-reforma-tributaria-para-empresas": ("Não sabe se o seu caso pede consultoria? Conte a decisão que precisa tomar e dizemos se dá para resolver com o seu contador.", _O + "a consultoria em reforma tributária e quero saber se faz sentido para a minha empresa."),
    "conta-da-empresa-bloqueada-judicialmente": ("A conta está bloqueada agora? Envie o valor retido e a data da folha para vermos o que pedir primeiro.", None),
    "contador-ou-advogado-tributarista-qual-a-diferenca": ("Em dúvida sobre quem deve cuidar do seu caso? Conte o que aconteceu e indicamos o profissional certo.", None),
    "contratar-pj-sem-vinculo-de-emprego": ("Tem prestador com horário, chefe e pagamento fixo por mês? Analisamos o contrato e a rotina dele.", None),
    "contrato-de-arrendamento-rural-modelo-e-regras": ("O contrato da sua terra está vencendo ou nunca foi escrito? Preparamos ou revisamos o texto com você.", None),
    "contrato-de-prestacao-de-servicos-modelo-e-clausulas": ("Já tem um contrato em uso? Envie o texto e apontamos o que falta para o seu serviço.", None),
    "contratos-longo-prazo-reforma-tributaria-clausulas": ("Tem contrato que passa de março de 2027? Verificamos quem paga a diferença de imposto e o que renegociar.", _O + "contratos de longo prazo e quero revisar os da minha empresa."),
    "credito-de-cbs-e-ibs-como-funciona": ("Quer saber quais compras da sua empresa vão gerar crédito? Montamos essa lista com você e com o seu contador.", _O + "o crédito de CBS e IBS e quero saber o que a minha empresa aproveita."),
    "cronograma-reforma-tributaria-2026-2033": ("Quer saber quais dessas datas atingem a sua empresa? Montamos o calendário com os seus contratos e o seu regime.", None),
    "distrato-imovel-na-planta-quanto-devolver": ("Tem um distrato para responder? Conferimos o contrato e o valor a devolver antes da sua resposta.", None),
    "divida-de-fgts-como-negociar": ("Precisa do certificado do FGTS e tem débito em aberto? Vemos com você qual acordo cabe no caixa.", None),
    "emolumento-de-cartorio-quem-paga-cbs-e-ibs": ("É titular de cartório ou registra muitos atos por mês? Verificamos a regra do seu Estado e fazemos a conta.", None),
    "escala-5x2-o-que-muda-na-empresa": ("A sua empresa abre seis ou sete dias por semana? Montamos com você uma escala que feche com a equipe atual.", None),
    "execucao-fiscal-quando-o-socio-responde": ("Recebeu uma cobrança em seu nome por dívida da empresa? Envie a notificação e verificamos o prazo de defesa.", None),
    "financiamento-ou-capital-de-giro-custo-total": ("Recebeu uma proposta do banco? Envie antes de assinar, e calculamos o custo total com você.", _O + "financiamento e capital de giro e quero comparar uma proposta de crédito."),
    "holding-familiar-o-que-e-como-funciona": ("Já ofereceram uma holding para a sua família? Conferimos se ela compensa para os bens que vocês têm.", None),
    "impostos-revenda-de-veiculos-usados": ("Paga imposto sobre o preço cheio do carro ou só sobre a diferença? Conferimos com os números da sua loja.", None),
    "itcmd-2027-doacao-de-quotas": ("Está pensando em passar a empresa aos filhos? Comparamos doar agora ou esperar, com o valor da sua empresa.", None),
    "locacao-comercial-prazo-renovacao-multa": ("O aluguel do seu ponto vence nos próximos meses? Verificamos se você tem direito à renovação e até quando pedir.", None),
    "locadora-de-veiculos-credito-frota-e-seminovos": ("Vai comprar ou vender carros da frota em 2027? Calculamos o efeito no imposto antes da decisão.", None),
    "lucro-presumido-ou-lucro-real-2027": ("Quer ver os dois regimes lado a lado com os seus números? Fazemos a comparação junto com o seu contador.", None),
    "nota-fiscal-produtor-rural-2027": ("A cooperativa ou o comprador emite a nota por você? Verificamos se isso continua valendo para a sua fazenda.", None),
    "nr-1-riscos-psicossociais-o-que-a-empresa-precisa-fazer": ("Já teve afastamento por ansiedade ou estresse? Vemos com você o que falta nos documentos da empresa.", None),
    "pix-reforma-tributaria-2026-taxado": ("Recebe quase tudo por Pix ou cartão? Calculamos o efeito do split payment no seu caixa.", None),
    "planejamento-tributario-2027-empresas": ("Quer saber se o seu regime ainda é o mais barato em 2027? Comparamos as opções junto com o seu contador.", None),
    "pro-labore-o-que-e-como-calcular": ("Retira dinheiro da empresa sem separar pró-labore e lucro? Definimos com você os valores e o registro.", None),
    "produto-com-defeito-quem-responde-loja-ou-fabricante": ("Tem um cliente exigindo troca ou devolução agora? Conte o caso, e vemos quem deve responder.", None),
    "quanto-custa-demitir-um-funcionario": ("Vai desligar alguém este mês? Calculamos o custo e conferimos os documentos antes do aviso.", None),
    "recuperacao-de-creditos-tributarios-empresas": ("Alguém já ofereceu recuperar créditos da sua empresa? Verificamos se o direito existe e qual é o risco.", None),
    "recuperacao-judicial-o-que-e-como-funciona": ("As parcelas já não cabem no caixa? Antes de pensar em processo, vemos com você o que dá para negociar.", None),
    "reforma-tributaria-2027-o-que-muda": ("Quer saber por onde a sua empresa deve começar? Conte a atividade e o regime, e indicamos as primeiras decisões.", None),
    "reforma-tributaria-aluguel-venda-imoveis": ("Vai alugar, vender ou construir em 2027? Fazemos a conta do seu imóvel antes de você fechar o preço.", None),
    "reforma-tributaria-postos-de-combustiveis": ("Quer saber quanto de capital de giro o seu posto vai precisar? Fazemos a conta com os seus litros e prazos de compra.", "Olá! Tenho um posto de combustíveis, li o artigo e quero fazer a conta do capital de giro."),
    "reforma-tributaria-prestadores-de-servicos": ("Quer saber se a carga da sua atividade sobe ou desce? Fazemos a conta com o seu faturamento e a sua folha.", _O + "prestadores de serviços e quero fazer a conta da minha empresa."),
    "reforma-tributaria-simples-nacional-o-que-muda": ("Sua empresa é do Simples e vende para outras empresas? Verificamos se compensa mudar a forma de recolher.", _O + "o Simples Nacional na reforma e quero avaliar a minha empresa."),
    "registro-de-marca-no-inpi-passo-a-passo": ("Quer saber se o nome está livre antes de pagar a taxa? Fazemos a busca e dizemos qual é o risco.", None),
    "representacao-comercial-comissao-e-rescisao": ("Vai encerrar uma representação ou perdeu a sua? Calculamos a indenização a partir do contrato.", None),
    "saida-de-socio-como-calcular-haveres": ("Não há acordo sobre o valor da parte de quem sai? Fazemos a conta a partir do contrato social e do balanço.", None),
    "sair-do-simples-nacional-2027-prazo": ("Em dúvida se vale sair do Simples? Comparamos os regimes com a sua receita e a sua folha.", None),
    "split-payment-reforma-tributaria-quando-comeca": ("Usa o dinheiro do imposto como capital de giro até o vencimento? Calculamos quanto vai faltar no seu caixa.", _O + "o split payment e quero calcular o efeito no caixa da minha empresa."),
    "termo-de-exclusao-do-simples-nacional": ("Recebeu o termo de exclusão? Envie a data em que abriu a mensagem, e verificamos o prazo e as saídas.", None),
    "transacao-pgfn-divida-ativa-desconto": ("Tem dívida inscrita e não sabe qual acordo escolher? Comparamos desconto, entrada e parcela com você.", None),
    "tributacao-de-dividendos-acima-de-50-mil": ("Algum sócio retira mais de R$ 50 mil por mês? Planejamos as retiradas de 2027 com você e com o seu contador.", None),
    "vazamento-de-dados-o-que-fazer-lgpd": ("O vazamento já aconteceu? Conte quais dados saíram e quando, e vemos quem precisa ser avisado.", None),
}
# páginas de setor revisadas, em que o primeiro contato ficava depois da metade: frase própria, com a mensagem do fim da página
SETORES = {
    "autopecas": "Não sabe quanto do estoque da sua loja gera crédito na virada? Conferimos com você e com o seu contador.",
    "bares": "Quer ver essa conta com as vendas do seu bar? Fazemos com você e com o seu contador.",
    "cartorios": "Quer saber como fica o repasse na sua serventia? Verificamos a regra do seu Estado e fazemos a conta.",
    "comercio-de-veiculos-usados": "Quer ver a conta com um carro do seu estoque? Traga o preço de compra e o de venda, e fazemos com você.",
    "concessionarias-de-veiculos": "Quer ver o efeito nos novos, nos seminovos e na oficina? Fazemos a conta com os números da sua loja.",
    "locadoras-de-veiculos": "Vai renovar a frota em 2027? Calculamos o efeito da compra e da venda dos carros antes da decisão.",
    "postos-de-combustiveis": "Quer saber quanto de capital de giro o seu posto vai precisar? Fazemos a conta com os seus litros e prazos.",
    "produtores-rurais-pj": "Quer ver a conta com a safra e os insumos da sua fazenda? Fazemos com você e com o seu contador.",
}

from novos_artigos import junta_convites  # noqa: E402

junta_convites(CONVITES)

from chamadas_setores import SETORES_CH  # noqa: E402

SETORES.update({k: c["meio"] for k, c in SETORES_CH.items() if c.get("meio")})
