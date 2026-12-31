# -*- coding: utf-8 -*-
"""Temas (tags) do site, trilhas de leitura e páginas ligadas a cada tema (rodada 11).

`trilha` é a ordem de leitura sugerida: o bloco "Continue lendo" aponta para o item seguinte.
`mais` são páginas que também recebem a tag. O tema principal de uma página é o primeiro em
PRINCIPAL ou, na falta, o primeiro tema que a contém. Página nova sem tema cai em REFORMA.
"""

A, R, S = "/artigos/", "/areas-de-atuacao/", "/reforma-tributaria-por-setor/"
SIM, GLO, DIA, AUL, PAR, BOL = ("/simulador-cbs-ibs/", "/glossario-reforma-tributaria/", "/diagnostico-empresarial/", "/aulas/", "/exemplo-de-parecer/", "/boletim/")
B = "/boletim/"
REFORMA = "reforma-tributaria-2027"

TEMAS = [
 dict(slug=REFORMA, nome="Reforma Tributária em 2027", curto="Reforma 2027",
  title="Reforma Tributária em 2027: por onde começar",
  desc="Guia de leitura sobre a Reforma Tributária em 2027: o que são CBS e IBS, datas, alíquotas, adiamento para março e o que fazer em cada mês.",
  intro=["Em 1º de março de 2027 a CBS começa a ser cobrada e o PIS e a Cofins saem de cena. O IBS segue simbólico até 2028 e cresce de 2029 a 2032, enquanto o ICMS e o ISS encolhem até acabar em 2033. Durante anos a sua empresa vai lidar com os dois sistemas ao mesmo tempo.",
         "Se você está começando, leia nesta ordem: o que são os dois tributos, quando cada coisa acontece, quanto custa e o que ainda pode mudar no STF. Depois passe para o tema que mais pesa no seu negócio: preço, contratos, nota fiscal ou regime tributário."],
  trilha=[A+"cbs-e-ibs-o-que-sao-e-diferencas/", A+"cronograma-reforma-tributaria-2026-2033/", A+"adiamento-reforma-tributaria-cbs-ibs-marco-2027/", A+"aliquota-cbs-ibs-2026-2027/", A+"reforma-tributaria-2027-o-que-muda/", A+"cbs-e-ibs-2026-ano-de-teste/", A+"pix-reforma-tributaria-2026-taxado/", A+"consultoria-reforma-tributaria-para-empresas/", A+"cursos-gratuitos-reforma-tributaria-gestao/"],
  mais=[A+"planejamento-tributario-2027-empresas/", R+"consultoria-tributaria/", SIM, GLO, AUL, B+"2026-12-21-cbs-ibs-1-janeiro-2027-stf-senado/", B+"2026-12-22-cbs-ibs-adiados-1-marco-2027/", S],
  problemas=["nota-com-cbs-e-ibs", "simples-por-dentro-ou-por-fora", "reajuste-por-causa-da-cbs", "formar-preco"]),
 dict(slug="credito-e-nota-fiscal", nome="Crédito tributário e nota fiscal", curto="Crédito e nota",
  title="Crédito de CBS e IBS e nota fiscal: guia de leitura",
  desc="Como funciona o crédito de CBS e IBS, quais despesas geram crédito, o que muda na nota fiscal, os códigos CST e cClassTrib e o split payment.",
  intro=["No sistema novo, o imposto que a sua empresa paga nas compras volta como crédito. Só que isso depende do fornecedor. Se ele emite a nota errada, usa o código errado ou não paga o tributo, quem fica sem o crédito é você.",
         "Aqui estão o funcionamento do crédito, a lista do que gera e do que não gera, a tabela de códigos da nota e o efeito do split payment, que separa o imposto no momento do pagamento."],
  trilha=[A+"credito-de-cbs-e-ibs-como-funciona/", A+"usado-na-troca-pelo-novo-conta-da-concessionaria/", A+"emolumentos-de-cartorio-credito-para-a-empresa/", A+"carro-comprado-de-pessoa-fisica-credito-cbs-ibs/", A+"emolumento-de-cartorio-quem-paga-cbs-e-ibs/", A+"locadora-de-veiculos-credito-frota-e-seminovos/", A+"autopecas-estoque-monofasico-credito-2027/", A+"recuperacao-de-creditos-tributarios-empresas/", A+"cbs-e-ibs-na-nota-fiscal-campos-cst/", A+"split-payment-reforma-tributaria-quando-comeca/", A+"pix-reforma-tributaria-2026-taxado/"],
  mais=[A+"cbs-e-ibs-2026-ano-de-teste/", R+"consultoria-tributaria/", R+"gestao-administrativa-e-processos/", SIM, GLO],
  problemas=["nota-com-cbs-e-ibs", "imposto-pago-a-mais", "auto-de-infracao", "intimacao-eletronica"]),
 dict(slug="preco-e-margem", nome="Preço, margem e lucro", curto="Preço e margem",
  title="Preço, margem e lucro: guia para empresas",
  desc="Como formar preço com CBS e IBS, calcular margem, dar desconto sem perder lucro e descobrir por que a empresa vende bem e o dinheiro não sobra.",
  intro=["Muita empresa descobre que o preço está errado quando o caixa acaba. Quase sempre faltou descontar o imposto que já está dentro do preço, somar o custo que cresce junto com a venda ou ver que aquele desconto comia a margem inteira.",
         "Comece pelo método de precificação, com exemplos calculados com a alíquota de 2027. Depois teste os seus números no simulador e veja como o prazo de recebimento muda o resultado."],
  trilha=[A+"como-precificar-com-cbs-e-ibs/", A+"aliquota-cbs-ibs-2026-2027/", A+"reforma-tributaria-prestadores-de-servicos/", A+"financiamento-ou-capital-de-giro-custo-total/"],
  mais=[A+"pro-labore-o-que-e-como-calcular/", SIM, DIA, R+"contabilidade-consultiva-e-financas/", A+"credito-de-cbs-e-ibs-como-funciona/", A+"reforma-tributaria-postos-de-combustiveis/"],
  problemas=["formar-preco", "vende-e-nao-sobra", "quanto-posso-retirar", "misturar-contas"]),
 dict(slug="contratos", nome="Contratos com clientes e fornecedores", curto="Contratos",
  title="Contratos empresariais: guia de leitura",
  desc="Cobrança, multa, rescisão, reajuste, repasse de CBS e IBS e ponto comercial: o que ler para revisar os contratos da empresa.",
  intro=["Ninguém abre o contrato quando está tudo bem. Você vai abrir no dia do atraso, da rescisão ou da mudança de imposto, e é aí que faz falta a cláusula que ninguém escreveu.",
         "Comece pelos contratos que atravessam março de 2027, porque neles o preço pode ficar errado de um mês para o outro. Em seguida, resolva os pontos que mais geram disputa: multa, juros, prazo, garantia e limite de responsabilidade."],
  trilha=[A+"contrato-de-prestacao-de-servicos-modelo-e-clausulas/", A+"multa-contratual-quanto-pode-cobrar/", A+"contrato-com-distribuidora-multa-galonagem-e-saida-do-posto/", A+"venda-de-carro-em-consignacao-contrato-nota-e-responsabilidade/", A+"representacao-comercial-comissao-e-rescisao/", A+"ataque-a-cuba-impactos-economia-brasileira/", A+"contratos-longo-prazo-reforma-tributaria-clausulas/", A+"cliente-nao-pagou-como-cobrar-notificacao-extrajudicial/", R+"contratos-empresariais/", R+"responsabilidade-civil/", A+"reforma-tributaria-aluguel-venda-imoveis/"],
  mais=[A+"contrato-de-arrendamento-rural-modelo-e-regras/", A+"distrato-imovel-na-planta-quanto-devolver/", A+"como-precificar-com-cbs-e-ibs/", "/servicos/", PAR, DIA],
  problemas=["cliente-nao-paga", "contrato-sem-multa", "rescindir-antes-do-prazo", "fornecedor-falhou", "reajuste-por-causa-da-cbs", "ponto-comercial"]),
 dict(slug="simples-nacional-e-regimes", nome="Simples Nacional e regime tributário", curto="Simples e regimes",
  title="Simples Nacional ou lucro presumido: guia de leitura",
  desc="Como escolher o regime tributário para 2027, o que muda no Simples com CBS e IBS, limite do MEI, exclusão do Simples e planejamento tributário.",
  intro=["O regime que você escolhe decide quanto a empresa paga, quanto crédito o cliente toma e quanta obrigação tem para entregar por mês. Em 2027 tem uma data nova no calendário. De 1º a 31 de março, a empresa do Simples decide se recolhe CBS e IBS fora do DAS no segundo semestre.",
         "Leia primeiro o que muda no Simples. Depois veja as oito decisões do planejamento de 2027 e, se a sua empresa presta serviço, a comparação por tipo de atividade."],
  trilha=[A+"sair-do-simples-nacional-2027-prazo/", A+"cbs-e-ibs-fora-do-das-simples-nacional/", A+"lucro-presumido-ou-lucro-real-2027/", A+"termo-de-exclusao-do-simples-nacional/", A+"impostos-revenda-de-veiculos-usados/", A+"reforma-tributaria-simples-nacional-o-que-muda/", A+"planejamento-tributario-2027-empresas/", A+"reforma-tributaria-prestadores-de-servicos/", A+"reforma-tributaria-2027-o-que-muda/"],
  mais=[R+"consultoria-tributaria/", R+"contabilidade-consultiva-e-financas/", SIM, A+"credito-de-cbs-e-ibs-como-funciona/"],
  problemas=["simples-ou-lucro-presumido", "simples-por-dentro-ou-por-fora", "passei-do-limite-do-mei", "exclusao-do-simples"]),
 dict(slug="caixa-credito-e-dividas", nome="Caixa, crédito e dívidas", curto="Caixa e dívidas",
  title="Caixa, crédito e dívidas da empresa: guia de leitura",
  desc="Capital de giro, custo efetivo total, renegociação com banco, transação tributária, bloqueio de conta e recuperação: o que ler antes de decidir.",
  intro=["Antes de pedir empréstimo, descubra por que falta dinheiro. Pode ser prazo mal negociado, margem baixa, retirada alta ou dívida cara. O empréstimo só ajuda no primeiro caso, e por pouco tempo.",
         "Veja como comparar crédito pelo custo total, o que fazer antes de atrasar uma parcela e quando vale usar os editais de negociação de tributos ou uma recuperação."],
  trilha=[A+"transacao-pgfn-divida-ativa-desconto/", A+"renegociar-divida-com-banco-como-ler-a-proposta/", A+"aval-e-fianca-o-que-o-socio-poe-em-risco/", A+"conta-da-empresa-bloqueada-judicialmente/", A+"execucao-fiscal-quando-o-socio-responde/", A+"divida-de-fgts-como-negociar/", A+"financiamento-ou-capital-de-giro-custo-total/", A+"cliente-nao-pagou-como-cobrar-notificacao-extrajudicial/", A+"recuperacao-judicial-o-que-e-como-funciona/", A+"split-payment-reforma-tributaria-quando-comeca/", B+"2026-12-23-transacao-tributaria-prazo-30-dezembro/", R+"reestruturacao-e-credito/"],
  mais=[A+"como-dar-baixa-no-cnpj-encerrar-empresa/", R+"contabilidade-consultiva-e-financas/", DIA, A+"reforma-tributaria-postos-de-combustiveis/"],
  problemas=["divida-com-banco", "tributos-atrasados", "conta-bloqueada", "recuperacao-judicial", "recuperacao-extrajudicial", "fechar-com-dividas"]),
 dict(slug="socios-e-sucessao", nome="Sócios, holding e sucessão", curto="Sócios e sucessão",
  title="Sócios, holding familiar e sucessão: guia de leitura",
  desc="Contrato social, saída de sócio, distribuição de lucros, holding familiar, ITBI, doação de quotas e o que acontece com a empresa na sucessão.",
  intro=["Quando a sociedade começa, ninguém quer falar de saída. Mas um dia alguém vai perguntar quanto vale a parte de quem sai, quem decide no empate, o que acontece se um sócio morrer e como a empresa passa para os filhos sem parar.",
         "Comece pela holding familiar, que reúne quase todas elas. Depois veja as regras de entrada e saída de sócios e o que mudou no imposto sobre dividendos, doação e ITBI em 2026."],
  trilha=[A+"pro-labore-o-que-e-como-calcular/", A+"alteracao-do-contrato-social-prazo-e-registro/", A+"tributacao-de-dividendos-acima-de-50-mil/", A+"acordo-de-socios-o-que-incluir/", A+"saida-de-socio-como-calcular-haveres/", A+"holding-familiar-o-que-e-como-funciona/", A+"itcmd-2027-doacao-de-quotas/", A+"como-calcular-o-valor-de-uma-empresa-para-venda/", R+"holding-e-sucessao/", R+"societario-e-governanca/", A+"planejamento-tributario-2027-empresas/"],
  mais=[S+"holdings/", A+"reforma-tributaria-aluguel-venda-imoveis/", DIA],
  problemas=["socio-quer-sair", "briga-entre-socios", "pro-labore-ou-lucro", "bens-pessoais-do-socio", "itbi-na-holding", "doar-quotas-aos-filhos"]),
 dict(slug="equipe-e-trabalho", nome="Equipe e relações de trabalho", curto="Equipe",
  title="Equipe e relações de trabalho: guia para empresas",
  desc="Contratação de PJ, ponto, horas extras, justa causa, acordo de demissão, NR-1 e ação trabalhista: respostas diretas para quem emprega.",
  intro=["O ponto que ninguém confere, o prestador que virou empregado, o acordo feito por fora. Nada disso incomoda no dia. Só que, quando a ação chega, ela cobra os últimos cinco anos de uma vez.",
         "Os textos desta página tratam do que mais gera processo e do que mudou em 2026, como a escala 5x2 em feriados, o vale-refeição e os riscos psicossociais da NR-1, cujas multas estão suspensas até março de 2027."],
  trilha=[A+"contratar-pj-sem-vinculo-de-emprego/", A+"quanto-custa-demitir-um-funcionario/", A+"escala-5x2-o-que-muda-na-empresa/", A+"nr-1-riscos-psicossociais-o-que-a-empresa-precisa-fazer/", R+"trabalhista-preventivo/", B+"2026-11-26-escala-5x2-portaria-mte-2041-o-que-muda/", B+"2026-11-27-vale-refeicao-pat-decreto-12712-trf1/"],
  mais=["/servicos/adequacao-escala-5x2/", S+"terceirizacao-de-mao-de-obra/", S+"limpeza-e-conservacao/", S+"vigilancia-e-seguranca/", R+"gestao-administrativa-e-processos/"],
  problemas=["contratar-pj", "controle-de-ponto", "justa-causa", "demissao-por-acordo", "nr-1-riscos-psicossociais", "acao-trabalhista"]),
 dict(slug="clientes-e-responsabilidade", nome="Clientes, consumidor e responsabilidade", curto="Clientes e consumidor",
  title="Direito do consumidor para empresas: guia de leitura",
  desc="Troca, devolução, arrependimento, acidente com veículo, avaliação falsa, seguro negado e limite de indenização: o que a empresa deve e não deve fazer.",
  intro=["Reclamação respondida no prazo e com a regra certa costuma sair barata. O que sai caro é a mesma reclamação voltar todo mês porque ninguém anotou a causa.",
         "Aqui estão os prazos que o consumidor tem, o que a empresa pode recusar, como agir em um acidente e como usar contrato e seguro para limitar o prejuízo."],
  trilha=[A+"produto-com-defeito-quem-responde-loja-ou-fabricante/", R+"responsabilidade-civil/", R+"contratos-empresariais/", R+"lgpd-e-compliance/"],
  mais=[A+"vazamento-de-dados-o-que-fazer-lgpd/", A+"distrato-imovel-na-planta-quanto-devolver/", S+"e-commerce/", S+"comercio-de-veiculos-usados/", S+"oficinas-mecanicas/", DIA],
  problemas=["reclamacao-de-produto", "arrependimento-de-compra", "acidente-com-veiculo", "avaliacao-negativa", "seguradora-negou", "limitar-indenizacao"]),
 dict(slug="marca-software-e-dados", nome="Marca, software e dados", curto="Marca e dados",
  title="Marca, software e LGPD: guia de leitura para empresas",
  desc="Registro de marca no INPI, dono do software e do logotipo, segredo comercial, franquia, imagens com IA, vazamento de dados e LGPD na prática.",
  intro=["O nome, o sistema, a carteira de clientes e os dados muitas vezes valem mais do que tudo o que está no balanço. E são fáceis de perder, porque só ficam protegidos se alguém registrou, fez contrato e controla o acesso.",
         "Comece pelo registro da marca, que tem passo a passo e prazos. Depois confira quem é o dono do que foi encomendado e o que a LGPD exige de uma empresa do seu porte."],
  trilha=[A+"registro-de-marca-no-inpi-passo-a-passo/", A+"vazamento-de-dados-o-que-fazer-lgpd/", R+"marcas-e-propriedade-intelectual/", R+"lgpd-e-compliance/"],
  mais=[S+"software-e-saas/", S+"consultoria-em-ti/", S+"marketing-e-publicidade/", S+"produtoras-audiovisuais/"],
  problemas=["usam-minha-marca", "recebi-notificacao-de-marca", "dono-do-software", "ex-funcionario-levou-clientes", "vazamento-de-dados", "lista-de-contatos"]),
 dict(slug="imoveis", nome="Imóveis: aluguel, venda e construção", curto="Imóveis",
  title="Reforma Tributária nos imóveis: guia de leitura",
  desc="CBS e IBS no aluguel, na venda e na construção, holding de imóveis, ITBI, ponto comercial e as decisões de imobiliárias e construtoras até março.",
  intro=["Imóvel ganhou regime próprio na reforma, com redução de 50% na venda e na construção e de 70% no aluguel. Quem tem poucos imóveis pode ficar de fora. Quem vive deles precisa rever o contrato, o preço e em nome de quem os imóveis estão.",
         "Leia o guia de aluguel e venda, veja a página do seu tipo de negócio e, se os imóveis são da família, compare com a holding. O STF decidiu em outubro de 2026 que o ITBI não incide sobre o imóvel usado para formar o capital."],
  trilha=[A+"reforma-tributaria-aluguel-venda-imoveis/", A+"empresa-que-vende-imovel-quanto-paga-de-imposto/", A+"locacao-comercial-prazo-renovacao-multa/", A+"distrato-imovel-na-planta-quanto-devolver/", A+"contrato-de-arrendamento-rural-modelo-e-regras/", A+"nota-fiscal-produtor-rural-2027/", A+"cnpj-produtor-rural-2027/", S+"imobiliarias-e-corretores/", S+"locacao-de-imoveis-proprios/", S+"construtoras/", A+"holding-familiar-o-que-e-como-funciona/"],
  mais=[S+"incorporadoras/", S+"compra-e-venda-de-imoveis-e-loteadoras/", S+"administradoras-de-imoveis-e-condominios/", S+"obras-de-infraestrutura/", S+"instalacoes-e-reformas/", S+"coworking-e-escritorios/", S+"holdings/", R+"negocios-imobiliarios/", R+"direito-rural-e-agronegocio/", AUL],
  problemas=["ponto-comercial", "comprador-desistiu", "inquilino-nao-paga", "itbi-na-holding", "retomar-terra-arrendada"]),
 dict(slug="prestadores-de-servicos", nome="Prestadores de serviços", curto="Serviços",
  title="Reforma Tributária para prestadores de serviços: guia",
  desc="Serviços têm pouco crédito e muita folha. Veja reduções de 30% e 60%, a escolha do regime, o contrato e o preço para clientes empresas e pessoas físicas.",
  intro=["Quem presta serviço gasta com gente, e folha não gera crédito. Por isso você sente a reforma mais do que uma indústria, a não ser que a sua atividade tenha redução de alíquota ou que os seus clientes sejam empresas que aproveitam o imposto da nota.",
         "Descubra se a sua profissão está entre as 18 com redução de 30%, compare os três exemplos com números e ajuste contrato e preço antes de março."],
  trilha=[A+"reforma-tributaria-prestadores-de-servicos/", A+"reforma-tributaria-simples-nacional-o-que-muda/", A+"como-precificar-com-cbs-e-ibs/", A+"contratos-longo-prazo-reforma-tributaria-clausulas/"],
  mais=[S+x+"/" for x in ("engenharia", "arquitetura", "escritorios-de-contabilidade", "escritorios-de-advocacia", "consultoria-empresarial", "consultoria-em-ti", "software-e-saas", "marketing-e-publicidade", "clinicas-medicas", "call-center", "representantes-comerciais")],
  problemas=["simples-ou-lucro-presumido", "contratar-pj", "cliente-nao-paga", "formar-preco"]),
 dict(slug="abrir-e-organizar", nome="Abrir, organizar e gerir a empresa", curto="Abrir e gerir",
  title="Abrir, organizar e gerir a empresa: guia de leitura",
  desc="Tipo de empresa, MEI, alvará, certidões, contrato social, licitação e rotina: o que resolver primeiro para a empresa funcionar sem depender do dono.",
  intro=["O CNPJ sai em poucos dias. Organizar a empresa leva mais tempo, e quase ninguém ensina como se faz: que tipo escolher, que licença tirar, como manter certidão em dia e como passar para a equipe o que hoje só o dono sabe.",
         "Se você não sabe por onde começar, responda ao diagnóstico de 16 perguntas. No fim ele mostra o que resolver primeiro na sua empresa e como começar."],
  trilha=[DIA, A+"como-participar-de-licitacao-mei-pequena-empresa/", A+"como-dar-baixa-no-cnpj-encerrar-empresa/", R+"gestao-administrativa-e-processos/", R+"contabilidade-consultiva-e-financas/", A+"cursos-gratuitos-reforma-tributaria-gestao/"],
  mais=[R+"societario-e-governanca/", R+"licitacoes-e-contratos-publicos/", "/servicos/", "/monte-seu-pacote/", PAR],
  problemas=["tipo-de-empresa", "certidao-negativa", "alvara-e-licencas", "vender-para-o-governo", "dispensa-de-licitacao", "licitacao-so-para-pequenas", "tudo-depende-de-mim", "alterar-contrato-social"]),]

# tema principal, quando a página está em mais de um
PRINCIPAL = {
 A+"contador-ou-advogado-tributarista-qual-a-diferenca/": "simples-nacional-e-regimes",
 A+"cliente-nao-pagou-como-cobrar-notificacao-extrajudicial/": "caixa-credito-e-dividas",
 A+"pro-labore-o-que-e-como-calcular/": "socios-e-sucessao",
 A+"nota-fiscal-produtor-rural-2027/": "imoveis",
 A+"cnpj-produtor-rural-2027/": "imoveis",
 A+"contrato-de-arrendamento-rural-modelo-e-regras/": "imoveis",
 A+"distrato-imovel-na-planta-quanto-devolver/": "imoveis",
 A+"vazamento-de-dados-o-que-fazer-lgpd/": "marca-software-e-dados",
 A+"como-dar-baixa-no-cnpj-encerrar-empresa/": "abrir-e-organizar",
 A+"aliquota-cbs-ibs-2026-2027/": REFORMA, A+"como-precificar-com-cbs-e-ibs/": "preco-e-margem",
 A+"reforma-tributaria-prestadores-de-servicos/": "prestadores-de-servicos", A+"planejamento-tributario-2027-empresas/": "simples-nacional-e-regimes",
 A+"financiamento-ou-capital-de-giro-custo-total/": "caixa-credito-e-dividas", A+"split-payment-reforma-tributaria-quando-comeca/": "credito-e-nota-fiscal",
 A+"reforma-tributaria-aluguel-venda-imoveis/": "imoveis", A+"reforma-tributaria-postos-de-combustiveis/": "preco-e-margem",
 R+"consultoria-tributaria/": "simples-nacional-e-regimes", R+"responsabilidade-civil/": "clientes-e-responsabilidade", R+"contabilidade-consultiva-e-financas/": "preco-e-margem",
 R+"gestao-administrativa-e-processos/": "abrir-e-organizar", R+"negocios-imobiliarios/": "imoveis", R+"direito-rural-e-agronegocio/": "imoveis", R+"licitacoes-e-contratos-publicos/": "abrir-e-organizar", R+"lgpd-e-compliance/": "marca-software-e-dados", DIA: "abrir-e-organizar",
 "/servicos/adequacao-escala-5x2/": "equipe-e-trabalho",
 "/calculadora-custo-funcionario/": "equipe-e-trabalho", "/calendario-empresarial-2027/": "abrir-e-organizar",
 S+"holdings/": "imoveis", A+"cursos-gratuitos-reforma-tributaria-gestao/": "abrir-e-organizar", SIM: "preco-e-margem",
 A+"sair-do-simples-nacional-2027-prazo/": "simples-nacional-e-regimes", A+"impostos-revenda-de-veiculos-usados/": "simples-nacional-e-regimes",
 A+"transacao-pgfn-divida-ativa-desconto/": "caixa-credito-e-dividas", A+"tributacao-de-dividendos-acima-de-50-mil/": "socios-e-sucessao",
 A+"contrato-de-prestacao-de-servicos-modelo-e-clausulas/": "contratos", A+"termo-de-exclusao-do-simples-nacional/": "simples-nacional-e-regimes",
 A+"divida-de-fgts-como-negociar/": "caixa-credito-e-dividas", A+"locacao-comercial-prazo-renovacao-multa/": "imoveis", A+"acordo-de-socios-o-que-incluir/": "socios-e-sucessao",
 # Negócios em Dados (estudos.py)
 "/negocios-em-dados/": "abrir-e-organizar", "/decisoes-e-economia/": "caixa-credito-e-dividas",
 A+"imposto-das-janelas-limites-tributarios-empresa/": "simples-nacional-e-regimes",
 A+"preco-ou-volume-1-por-cento-lucro-operacional/": "preco-e-margem",
 A+"tempo-para-cobrar-contrato-na-justica-por-estado/": "contratos",
 A+"produtividade-agropecuaria-brasil-por-bioma/": "imoveis",
 A+"pratica-de-gestao-produtividade-estudo-fabricas/": "abrir-e-organizar",
 A+"sucessao-familiar-desempenho-da-empresa-estudo/": "socios-e-sucessao",
 A+"custo-de-vazamento-de-dados-brasil-2026/": "marca-software-e-dados",
 A+"vender-para-o-governo-faz-empresa-crescer-estudo/": "prestadores-de-servicos",
 A+"primeira-marca-registrada-bass-valor-da-marca/": "marca-software-e-dados",
 A+"controle-de-aluguel-sao-francisco-efeitos/": "imoveis",
 A+"lei-de-falencias-justica-lenta-custo-do-credito/": "caixa-credito-e-dividas",
 A+"assumir-o-erro-reduz-processos-estudo-michigan/": "clientes-e-responsabilidade",
 A+"origem-da-sociedade-limitada-ltda-no-brasil/": "socios-e-sucessao",
 A+"contratar-pj-sem-vinculo-de-emprego/": "equipe-e-trabalho",
 A+"recuperacao-de-creditos-tributarios-empresas/": "credito-e-nota-fiscal",
 A+"itcmd-2027-doacao-de-quotas/": "socios-e-sucessao",
 A+"execucao-fiscal-quando-o-socio-responde/": "caixa-credito-e-dividas",
 A+"conta-da-empresa-bloqueada-judicialmente/": "caixa-credito-e-dividas",
 A+"como-calcular-o-valor-de-uma-empresa-para-venda/": "socios-e-sucessao",
 A+"lucro-presumido-ou-lucro-real-2027/": "simples-nacional-e-regimes",
 A+"cbs-e-ibs-fora-do-das-simples-nacional/": "simples-nacional-e-regimes",
 A+"representacao-comercial-comissao-e-rescisao/": "contratos",
 A+"alteracao-do-contrato-social-prazo-e-registro/": "socios-e-sucessao",
 A+"quanto-custa-demitir-um-funcionario/": "equipe-e-trabalho",
 A+"carro-comprado-de-pessoa-fisica-credito-cbs-ibs/": "credito-e-nota-fiscal",
 A+"emolumento-de-cartorio-quem-paga-cbs-e-ibs/": "credito-e-nota-fiscal",
 A+"locadora-de-veiculos-credito-frota-e-seminovos/": "credito-e-nota-fiscal",
 A+"autopecas-estoque-monofasico-credito-2027/": "credito-e-nota-fiscal",
 A+"ataque-a-cuba-impactos-economia-brasileira/": "contratos",
 A+"aval-e-fianca-o-que-o-socio-poe-em-risco/": "caixa-credito-e-dividas",
 A+"renegociar-divida-com-banco-como-ler-a-proposta/": "caixa-credito-e-dividas",
 A+"multa-contratual-quanto-pode-cobrar/": "contratos",
 A+"empresa-que-vende-imovel-quanto-paga-de-imposto/": "imoveis",
 A+"usado-na-troca-pelo-novo-conta-da-concessionaria/": "credito-e-nota-fiscal",
 A+"contrato-com-distribuidora-multa-galonagem-e-saida-do-posto/": "contratos",
 A+"venda-de-carro-em-consignacao-contrato-nota-e-responsabilidade/": "contratos",
 A+"emolumentos-de-cartorio-credito-para-a-empresa/": "credito-e-nota-fiscal",
 A+"trabalho-hibrido-estudo-1612-funcionarios/": "equipe-e-trabalho",
}
# temas dos setores: pelo grupo ou regime de cada nicho; todo setor também recebe REFORMA
SETOR_TEMA = {"imoveis": "imoveis", "red30": "prestadores-de-servicos"}
SETOR_PADRAO = ["preco-e-margem"]

# materiais com cadastro (materiais.py): entram no tema de cada um
from materiais_info import M as _MAT  # noqa: E402
PRINCIPAL["/materiais/"] = "abrir-e-organizar"
for _m in _MAT:
    PRINCIPAL[f"/materiais/{_m['slug']}/"] = _m["tema"]
    next(t for t in TEMAS if t["slug"] == _m["tema"])["mais"].append(f"/materiais/{_m['slug']}/")

# árvore de conteúdos e artigos de _dados/novos/
from novos_artigos import junta_temas  # noqa: E402
from arvore import MIN_TEMA, OUTROS, PESSOAS, RESERVA, TROCA  # noqa: E402
from temas_novos import TEMAS_NOVOS  # noqa: E402
SECUNDARIOS = {}  # /artigos/<slug>/: temas secundários declarados no arquivo do artigo
_NOVO = {t["slug"]: t for t in TEMAS_NOVOS}
junta_temas(PRINCIPAL, SECUNDARIOS, [t["slug"] for t in TEMAS] + list(_NOVO))


def _liga_arvore():
    """Leva os artigos para os temas novos e inclui no site só os que já têm o mínimo de artigos."""
    from pathlib import Path
    raiz = Path(__file__).resolve().parents[1]
    ha = lambda s: (raiz / "_dados/novos" / f"{s}.py").exists() or (raiz / "artigos" / s / "index.html").exists()
    velho = dict(PRINCIPAL)
    for tema, ss in TROCA.items():
        PRINCIPAL.update({f"/artigos/{s}/": tema for s in ss.split() if ha(s)})
    por = {t: [u for u, x in PRINCIPAL.items() if x == t and u.startswith("/artigos/")] for t in _NOVO}
    for slug, us in por.items():
        if len(us) >= (1 if slug == PESSOAS else MIN_TEMA):
            TEMAS.append({**_NOVO[slug], "trilha": us, "mais": []})
            continue
        for u in us:  # ainda sem página: o artigo fica no tema antigo ou no de reserva
            PRINCIPAL[u] = velho[u] if velho.get(u) not in (None, slug) else RESERVA[slug]
    ok = {t["slug"] for t in TEMAS}
    for s, xs in OUTROS.items():  # o que está declarado no arquivo do artigo vale mais
        if not SECUNDARIOS.get(f"/artigos/{s}/"):
            SECUNDARIOS[f"/artigos/{s}/"] = xs.split()
    for u, xs in SECUNDARIOS.items():
        SECUNDARIOS[u] = [x for x in xs if x in ok and x != PRINCIPAL.get(u)]


_liga_arvore()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).parent))
    from problemas import PROBLEMAS
    ids = {p[0] for v in PROBLEMAS.values() for p in v}
    raiz = Path(__file__).resolve().parents[1]
    for t in TEMAS:
        for u in t["trilha"] + t["mais"]:
            assert (raiz / u.strip("/") / "index.html").exists(), u
        assert set(t["problemas"]) <= ids, set(t["problemas"]) - ids
    print(len(TEMAS), "temas ok")
