# -*- coding: utf-8 -*-
# números: painel de adesão da NFS-e em 28/10/2026 (5.466 municípios ativos; 3.062 no Emissor Nacional; 2.404 por diferença)
ARTIGO = dict(slug="nota-fiscal-de-servico-nacional-o-que-muda", data="2027-03-08", chip=("consult", "Nota fiscal"), crumb="NFS-e nacional",
 title="Nota fiscal de serviço nacional: quem usa e o que muda",
 h1="Nota de serviço: uso o emissor nacional ou o portal da prefeitura?",
 desc="MEI e Simples emitem no sistema nacional. As demais empresas seguem a escolha da cidade. Veja o seu caso e os seis campos que mais geram erro na nota.",
 alt="Nota de serviço única ligando várias prefeituras",
 llms="NFS-e nacional em 2027: MEI usa o Emissor Nacional em qualquer cidade; ME e EPP do Simples também, desde 1º/11/2026 (Resolução CGSN 191/2026), por site, aplicativo ou API. Lucro presumido e real seguem o sistema que o município escolheu. Municípios podem manter emissor próprio se compartilharem as notas, até 31/12/2032 (LC 214, art. 62). Campos de IBS e CBS para o Simples a partir de 1º/3/2027 (Ato Conjunto RFB/CGIBS 27/2026).",
 curta="depende do regime da empresa. MEI e optantes do Simples emitem no sistema nacional, em qualquer cidade do país. Empresas do lucro presumido e do lucro real usam o que o município escolheu: o emissor nacional ou o portal próprio, que precisa enviar os dados ao ambiente nacional. Não se usam os dois no mesmo mês.",
 corpo="""
## O portal de sempre parou de aceitar a nota
Durante dez anos, a empresa entrou no site da prefeitura, preencheu os mesmos campos e baixou o PDF. Em novembro de 2026, o botão desapareceu. Não foi defeito: ela está no Simples, e a prefeitura deixou de poder autorizar a nota dela.

Emissor nacional ou municipal? A resposta vale para o prestador de serviço e também para quem recebe as notas, porque o modelo, o número e os campos mudaram.

## Um padrão, duas portas de entrada
NFS-e é a Nota Fiscal de Serviço eletrônica. O padrão nacional é um formato único, com os mesmos campos em todo o país. O Emissor Nacional é o programa gratuito do governo que gera a nota nesse formato, pelo site, pelo celular ou ligado ao sistema da empresa. O ambiente nacional é o arquivo central, onde todas as notas ficam guardadas.

São coisas diferentes, e confundi-las causa a maior parte das dúvidas. Um município pode continuar com o próprio portal, desde que use o formato comum e envie cada nota ao arquivo central. A lei impôs essa regra a partir de 2026 e até o fim de 2032, quando o ISS acaba (Brasil, 2025, art. 62).

## Encontre a sua empresa
TAB|Onde emitir a nota de serviço em 2027|elaboração própria, com base em Brasil (2025, art. 62), CGNFS-e (2026, itens 5.3, 5.7, 20.1 e 20.4) e CRCSP (2026).
| Empresa | Onde emite | IBS e CBS na nota |
| MEI | Emissor Nacional, em qualquer cidade | Imposto em valor fixo, pago no DAS |
| Microempresa e pequena empresa do Simples | Emissor Nacional, desde 1º/11/2026 | A partir de 1º/3/2027 |
| Lucro presumido ou real, cidade com emissor nacional | Emissor Nacional | Já exigido |
| Lucro presumido ou real, cidade com portal próprio | Portal da prefeitura | Já exigido |
| Locação e condomínio, sem ISS | Emissor Nacional, com códigos próprios | A partir de 1º/3/2027 |

A segunda linha da Tabela 1 é a que mais gera erro. A obrigação vale mesmo que a cidade mantenha o portal próprio. Quem tinha um programa integrado à prefeitura precisa apontá-lo para o sistema nacional. E há um efeito pouco comentado: a empresa com pedido de opção ou exclusão do Simples ainda em discussão também deve usar o emissor nacional, por prevenção (CGNFS-e, 2026, item 20.1).

Se a empresa sair do Simples, a resposta se inverte. Ela volta a seguir a escolha da cidade, e o programa precisa ser reconfigurado na mesma virada de mês. Quem estuda essa saída deve incluir a troca no cronograma, junto com os [prazos da mudança de regime](/artigos/sair-do-simples-nacional-2027-prazo/).

AD

## Mais da metade das cidades já usa a porta nacional
Os 5.571 municípios do painel oficial aparecem como participantes do padrão (Portal da NFS-e, 2026). Participar não é o mesmo que usar o emissor. No fim de outubro de 2026, 5.466 estavam em operação.

GRAF|Gráfico 1 – Municípios em operação na NFS-e, conforme o sistema de emissão|Situação em 28/10/2026; a segunda barra foi obtida por diferença|elaboração própria, com dados reproduzidos por Nota Gateway (2026).
: Emissor Nacional = 3062 | 3.062 | *
: Portal próprio ou outro = 2404 | 2.404

Pelo Gráfico 1, 56% dos municípios em operação usam o emissor nacional. Nos demais, duas empresas vizinhas podem emitir em sistemas diferentes, só porque uma está no Simples. Para quem presta serviço em várias cidades, a mudança ajuda: em vez de um cadastro e uma senha por prefeitura, há um só lugar. Para quem contrata, a conferência fica mais fácil, porque todas as notas têm o mesmo desenho.

Suponha que uma empresa do Simples atenda clientes em oito cidades e mantivesse quatro cadastros municipais. Agora usa um. Mas os quatro continuam existindo para alvará, taxa e pendências antigas, e ninguém os encerra por ela. Baixe as notas antigas de cada portal antes que o acesso mude.

## Seis campos que pedem atenção
**Código do serviço.** Ele define o imposto e a cidade. O contribuinte informa onde o serviço foi feito, e o sistema calcula o município do ISS. Veja [qual cidade recebe o imposto](/artigos/iss-qual-municipio-prestador-ou-cliente/) antes de escolher.

**Endereço do cliente.** Na cessão de mão de obra, use o da unidade que recebe a equipe.

**Retenção do ISS.** Só é aceita quando o imposto pertence à cidade do cliente. O texto livre da descrição não vale para o sistema.

**Valor do ISS no Simples.** Aparece em branco. Está correto: o imposto é calculado uma vez por mês, no DAS.

**Mês de competência.** Pode ser anterior à emissão, nunca posterior. Nota de serviço de março emitida em abril deve dizer março.

**IBS e CBS.** As empresas fora do Simples já informam. As do Simples começam em 1º de março de 2027 (Comitê Gestor do IBS; Receita Federal do Brasil, 2026). Preencha com o código do serviço e a classificação corretos, e confira os [campos da CBS e do IBS](/artigos/cbs-e-ibs-na-nota-fiscal-campos-cst/).

O último ponto é de prazo. Errou? O cancelamento segue a regra do município, com limite de 730 dias quando ele não fixa outro. A substituição não permite trocar o cliente. Se o imposto já foi pago, o caminho muda, e está em [serviço cancelado depois da nota](/artigos/servico-cancelado-depois-da-nota-imposto-pago/).

## O que o governo passa a enxergar
Com um arquivo único, as prefeituras e a Receita veem a nota quase na hora. A diferença entre o que foi emitido e o que foi declarado fica visível sem visita de fiscal. No Peru, pequenas empresas que negociavam com parceiros obrigados à nota eletrônica declararam 11% mais vendas no ano da obrigação (Bellon et al., 2022). Lemos o resumo. O efeito chegou antes da obrigação delas, pela relação com os clientes.

Isso não quer dizer que todo prestador omitia receita. Quer dizer que a declaração mensal precisa nascer da soma das notas. Se o PGDAS-D traz um número e o arquivo nacional traz outro, a pergunta virá. Não sabemos, ainda, com que frequência os municípios menores farão esse cruzamento.

## Lista para a próxima segunda-feira
Confirme o regime da empresa e encontre a linha dela na Tabela 1. Se estiver no Simples e ainda emitir pelo portal antigo, regularize o acesso pelo gov.br e peça ao fornecedor do programa a ligação com o sistema nacional. Cadastre os serviços mais usados, com código, cidade e retenção conferidos.

Depois, emita uma nota de valor baixo e compare com a antiga. Baixe e guarde o arquivo XML, que é o documento válido; o PDF é só a imagem. Por fim, compare as notas de novembro em diante com as declarações. Se houver diferença, corrija antes do fechamento do mês. Uma hora de conferência agora custa menos do que explicar meses depois.
""",
 graficos=[], refs=["BELLON, M.; DABLA-NORRIS, E.; KHALID, S.; PALIZA, J. C.; CHANG, J.; VILLENA, P. **Digitalization and tax compliance spillovers**: evidence from a VAT e-invoicing reform in Peru. Washington, DC: International Monetary Fund, 2022. (IMF Working Paper, 22/57). Resumo disponível em: <https://www.imf.org/en/publications/wp/issues/2022/03/18/digitalization-and-tax-compliance-spillovers-evidence-from-a-vat-e-invoicing-reform-in-peru-515162>. Acesso em: 1º jan. 2027.", "BRASIL. **Lei Complementar nº 214, de 16 de janeiro de 2025**. Institui o IBS, a CBS e o Imposto Seletivo. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm>. Acesso em: 1º jan. 2027.", "CGNFS-E. Comitê Gestor da Nota Fiscal de Serviço Eletrônica. **Perguntas frequentes**. Brasília, DF, 2026. Disponível em: <https://www.gov.br/nfse/pt-br/perguntas-frequentes>. Acesso em: 1º jan. 2027.", "COMITÊ GESTOR DO IBS; RECEITA FEDERAL DO BRASIL. **Ato Conjunto RFB/CGIBS nº 27, de 22 de dezembro de 2026**. Brasília, DF, 2026. Disponível em: <https://www.cgibs.gov.br/upload/arquivos/202612/23212123-ato-conjunto-rfb-cgibs-27pdf-261223-212048.pdf>. Acesso em: 1º jan. 2027.", "CRCSP. Conselho Regional de Contabilidade do Estado de São Paulo. **NFS-e nacional será obrigatória para ME e EPP a partir de 1º de novembro de 2026**. São Paulo, 2026. Disponível em: <https://online.crcsp.org.br/portal/noticias/noticia.asp?c=11276>. Acesso em: 1º jan. 2027.", "NOTA GATEWAY. **Monitoramento de adesão dos municípios ao Emissor Nacional**. 28 out. 2026. Disponível em: <https://notagateway.com.br/adesao-municipios-nfse/>. Acesso em: 1º jan. 2027.", "PORTAL DA NFS-E. **Monitoramento das adesões dos municípios**. Brasília, DF, 2026. Disponível em: <https://www.gov.br/nfse/pt-br/municipios/monitoramento-adesoes>. Acesso em: 1º jan. 2027."], pitch="", msg="", chamada="",
 faq=[("Ainda preciso de inscrição municipal?", "Na maioria das cidades, sim. O emissor nacional valida a empresa pela base do CNPJ, e em muitos casos a nota sai sem o número da inscrição. Mas o cadastro municipal continua servindo para alvará, taxa de funcionamento, enquadramento especial e certidão. Uma empresa que emite nota no sistema nacional sem cadastro na prefeitura pode ser cobrada por falta de licença. Confira no site do seu município se a inscrição é automática na abertura da empresa. Se mudou de endereço, atualize os dois lugares, porque o município do prestador na nota vem do cadastro."),
      ("A nota nacional é aceita em todas as cidades?", "Sim. Ela tem validade em todo o território nacional. Alguns clientes, sobretudo órgãos públicos e empresas com sistema antigo, ainda pedem a nota no modelo da prefeitura. Explique que o modelo mudou por lei e envie o arquivo XML e a chave de acesso, com a qual qualquer pessoa consulta a nota no portal nacional. Se o sistema do cliente rejeitar o arquivo, peça por escrito o motivo. Não emita uma segunda nota no portal antigo para atender ao pedido: seriam duas receitas para o mesmo serviço, e as duas seriam cobradas."),
      ("Posso emitir parte das notas no portal e parte no nacional?", "Não no mesmo mês. Cada contribuinte tem um só lugar de emissão por competência, e o sistema bloqueia o outro. Essa regra evita nota duplicada e falha na numeração. Se a mudança ocorrer no meio de um mês, confira a data de autorização que a prefeitura registrou para o seu CNPJ. Notas de meses anteriores que ficaram por emitir precisam respeitar essa data, e podem exigir pedido ao município. Por isso vale fechar o mês no sistema antigo antes de começar no novo e guardar um relatório de tudo que foi emitido."),
      ("Aluguel agora precisa de nota de serviço?", "Precisa de documento fiscal quando quem aluga é contribuinte do IBS e da CBS. Desde 23 de dezembro de 2026, o emissor nacional tem códigos próprios para locação de imóveis, locação de bens móveis, bens imateriais fora da lista do ISS e taxas de condomínio. A obrigação para essas operações começa em 1º de março de 2027. Isso não transforma o aluguel em serviço sujeito a ISS: a nota é a mesma, mas o código informa que não há ISS. Pessoa física com poucos imóveis segue regras de limite próprias, que devem ser conferidas antes."),
      ("Quanto custa usar o emissor nacional?", "O programa do governo é gratuito, no site e no aplicativo. O custo aparece na integração: empresas que emitem muitas notas precisam ligar o próprio sistema ao nacional, e o fornecedor pode cobrar por isso. Compare o preço com o tempo gasto na digitação. Para cinco notas por mês, o site resolve. Para duzentas, a integração reduz erro de código e de cliente. Peça ao fornecedor que teste cancelamento, substituição e retenção, e não só a emissão simples. É nesses três pontos que a falha aparece, em geral no último dia do mês.")],
 fontes=[], leia=["cbs-e-ibs-na-nota-fiscal-campos-cst", "iss-qual-municipio-prestador-ou-cliente", "servico-cancelado-depois-da-nota-imposto-pago"],
 casos=[("Estou no Simples e uso o portal antigo", "Conferimos a situação do CNPJ, orientamos a troca de sistema e comparamos as notas emitidas desde novembro com as declarações mensais.", "Olá! Li o artigo sobre a nota de serviço nacional. Estou no Simples e uso o portal antigo."),
  ("Atendo clientes em várias cidades", "Montamos a tabela de serviços com código, município do ISS e retenção de cada um, pronta para quem emite as notas.", "Olá! Li o artigo sobre a nota de serviço nacional. Atendo várias cidades."),
  ("Emiti notas com erro", "Separamos o que se cancela, o que se substitui e o que precisa de pedido à prefeitura, com o efeito em cada imposto.", "Olá! Li o artigo sobre a nota de serviço nacional. Emiti notas com erro.")],
 venda=dict(h="Um código errado se repete em todas as notas desde 1º/11/2026", abre="A troca de sistema foi feita às pressas em muitas empresas. O código copiado do portal antigo pode mandar o imposto para outra cidade ou informar uma retenção que não existe. Nós conferimos uma amostra das notas e corrigimos a origem do problema, para o erro parar de se repetir:",
  faz=["revisamos código, município e retenção dos serviços que a empresa mais vende;", "comparamos as notas com o PGDAS-D ou com as demais declarações;", "indicamos o que cancelar, substituir ou levar à prefeitura."],
  manda="Diga o regime da empresa, a cidade, os serviços prestados e quantas notas são emitidas por mês. Um arquivo XML recente ajuda.", prazo=None,
  msg="Olá! Li o artigo sobre a nota de serviço nacional. Minha empresa fica em "))
TEMA = "credito-e-nota-fiscal"
OUTROS_TEMAS = ["prestadores-de-servicos"]
SUBTEMA = "nota-fiscal"
AREA = "consultoria-tributaria"
ANCORA = "nota fiscal de serviço nacional"
CONVITE = ("Mudou de sistema e ficou em dúvida sobre a nota? Mande um XML recente e conferimos.", None)
CAPA = ("consult", lambda c: f'{c.store(110, 340, 0.85)}{c.store(110, 130, 0.85)}{c.arrow(320, 310, 460, 310)}{c.doc(510, 130, 260, 360, 8)}{c.arrow(810, 310, 930, 310)}{c.coin(1030, 310, 75, "ok", fs=50)}')
