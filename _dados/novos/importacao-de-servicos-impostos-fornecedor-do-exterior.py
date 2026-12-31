# -*- coding: utf-8 -*-
# contas A (retem): 50.000; IRRF 7.500; Cide 5.000; ISS 5% 2.500; CBS/IBS 5.250; IOF 3,5% de 42.500 = 1.487,50; total 64.237,50; liquido 58.987,50
# contas B (valor livre): 50.000/0,85 = 58.823,53; IRRF 8.823,53; Cide 5.882,35; ISS 2.941,18; CBS/IBS 6.176,47; IOF 1.750; total 75.573,53; liquido 69.397,06
# diferenca 10.409,56; x 12 = 124.914,72
ARTIGO = dict(slug="importacao-de-servicos-impostos-fornecedor-do-exterior", data="2026-12-31", chip=("contratos", "Tributário"), crumb="Importação de serviços",
 title="Importação de serviços: quanto custa a fatura do exterior",
 h1="Importação de serviços: quem recolhe CBS e IBS na fatura de fornecedor estrangeiro?",
 desc="Quem contrata recolhe CBS e IBS, mesmo no Simples. Some IR, Cide, ISS e IOF: uma fatura de R$ 50 mil pode custar R$ 59 mil ou R$ 69 mil.",
 alt="Moeda com o símbolo do dólar, seta e fatura",
 llms="impostos na importação de serviços, software e anúncios em 2027: adquirente contribuinte de CBS e IBS, crédito no regime regular, imposto de renda na fonte, Cide, ISS e IOF, contrato com valor líquido, SaaS e licença de software, retenção pelo banco de câmbio e fatura emitida por empresa brasileira do grupo.",
 curta="a empresa brasileira que contrata é a contribuinte, ainda que esteja no Simples. No regime regular, ela pode descontar o valor como crédito. O fornecedor estrangeiro responde junto, e o banco de câmbio separa o imposto quando ele não tem cadastro no Brasil. Somados aos demais tributos, uma fatura de R$ 50 mil em consultoria custa perto de R$ 59 mil, ou R$ 69 mil se o contrato prometer valor livre.",
 corpo="""
## Uma linha na fatura, seis no extrato
"Total due: US$ 8,772." O diretor aprova, o financeiro converte para R$ 50 mil e pede o câmbio. O banco pergunta a natureza do pagamento. O contador pergunta se houve retenção. A fatura tinha uma linha, e a empresa descobre que está comprando também imposto de renda, Cide, ISS, IOF e, a partir de março de 2027, CBS e IBS.

Quem recolhe CBS e IBS na fatura de fornecedor estrangeiro? A dúvida é de quem paga consultoria, software, hospedagem, anúncio ou projeto a empresa de fora. A resposta cabe em uma frase, mas o custo do contrato depende do conjunto. Este artigo abre a fatura linha por linha.

## O que a lei chama de importação de serviço
Há importação quando o fornecedor é residente no exterior e o consumo acontece no Brasil. Para consultoria, software e serviços remotos em geral, basta que quem contrata ou quem recebe esteja aqui (Brasil, 2025, art. 64, § 1º). O lugar em que o trabalho foi feito não muda isso.

O primeiro passo é ler quem emitiu a fatura. Anúncio comprado do Google por conta faturada em reais vem de empresa brasileira do grupo, com nota fiscal daqui. É compra interna. Nela, há um acréscimo comercial de 2,9% a partir de 1º de janeiro de 2027, que o próprio Google distingue de CBS e IBS (Google, 2026). Já a ferramenta assinada com sede em Dublin é importação.

Retenção é o imposto que quem paga desconta do fornecedor. Valor livre, ou "net of taxes", é a cláusula que transfere essa conta ao cliente.

## Quem deve cada tributo
Em CBS e IBS, o contribuinte é o adquirente, mesmo sem cadastro no regime regular (Brasil, 2025, arts. 63 e 64, § 5º, V). A alíquota é a do mesmo serviço no Brasil, e o regime regular toma crédito. O fornecedor estrangeiro responde de forma solidária. Quando ele ou a plataforma não têm inscrição aqui, a instituição de câmbio separa os tributos na remessa (art. 23).

O imposto de renda na fonte é de 15% sobre serviço técnico, assistência administrativa e royalties, e de 25% para prestação de serviços em geral (Brasil, 2018, arts. 746, 765 e 767). A Cide, de 10%, alcança contratos de serviço técnico e administrativo (Brasil, 2000, art. 2º). O Supremo a considerou constitucional em 2025, no recurso RE 928.943 (Cavalcante, 2025). O ISS da importação é retido pelo tomador, e o Simples o paga fora da guia única.

No software, a classificação muda a conta. A Receita trata a licença para uso próprio como royalty, com 15% na fonte (PwC, 2023). A assinatura na nuvem foi vista como serviço técnico, também com 15% (Tributo Devido, [s. d.]). Para a licença sem transferência de tecnologia, a lei dispensa a Cide (Brasil, 2000, art. 2º, § 1º-A).

## A mesma consultoria com duas cláusulas
A Tabela 1 calcula uma fatura de R$ 50 mil. Na primeira coluna, a empresa desconta o imposto de renda do fornecedor. Na segunda, o contrato promete que ele receberá R$ 50 mil limpos, e a base sobe para R$ 58.824. Nas duas, a contratante arca com o ISS.

TAB|Custo de uma consultoria estrangeira de R$ 50 mil (em R$)|elaboração própria, com IR de 15%, Cide de 10%, ISS hipotético de 5%, IOF de 3,5% e CBS e IBS de 10,5%.
| Linha | Com retenção | Valor livre |
| Base do serviço | 50.000 | 58.824 |
| IR na fonte, dentro da base | 7.500 | 8.824 |
| Fornecedor recebe | 42.500 | 50.000 |
| Cide | 5.000 | 5.882 |
| ISS | 2.500 | 2.941 |
| IOF sobre a remessa | 1.488 | 1.750 |
| CBS e IBS | 5.250 | 6.176 |
| Saída total de caixa | 64.238 | 75.574 |
| Custo após o crédito de CBS e IBS | 58.988 | 69.397 |

A cláusula de valor livre custa R$ 10.410 por fatura. Em doze faturas, R$ 124.915. A CBS e o IBS, que preocupam quem lê sobre a reforma, são a única linha que a empresa do regime regular recupera. Para a empresa do Simples, sem crédito, o custo é a saída total.

{grafico}

AD

O Gráfico 1 mostra que a distância cresce com o valor: cada R$ 10 mil de fatura acrescenta cerca de R$ 2,1 mil de diferença entre os dois contratos.

## As dúvidas que ainda pesam
O cálculo usa hipóteses que devem ser refeitas em cada caso. A alíquota do ISS varia por município. Acordos para evitar dupla tributação podem reduzir o imposto de renda. País de tributação favorecida eleva a retenção para 25%. A base de CBS e IBS inclui valores suportados pelo fornecedor e exclui o ISS (Brasil, 2025, art. 12); em nossa leitura, o reajuste do valor livre entra nela.

O calendário também conta. Nos serviços de janeiro e fevereiro, seguem PIS e Cofins de importação, de 1,65% e 7,6% (Brasil, 2004, art. 8º). Contrato anual pago em parcelas atravessa os dois sistemas, e cada parcela segue a data em que se torna devida ou é paga, o que vier antes.

Substituir o fornecedor de fora por um nacional resolve? Depende do que ele entrega. Na indústria dos Estados Unidos, entre 1992 e 2000, a compra de serviços no exterior respondeu por cerca de 10% do crescimento da produtividade do trabalho (Amiti; Wei, 2006). O estudo é antigo, trata de outro país e não inclui tributos como os nossos. A comparação útil é entre o custo de R$ 59 mil e o que o serviço devolve à operação.

O Brasil manda recursos para fora nessa conta com regularidade. Em novembro de 2026, o déficit em serviços foi de US$ 4,6 bilhões, com US$ 1 bilhão líquido em propriedade intelectual e US$ 0,9 bilhão em telecomunicação, computação e informações (Banco Central do Brasil, 2026).

## O que negociar antes de assinar
Quem contrata recolhe CBS e IBS, e quem está no regime regular os desconta. O que define o custo é a cláusula de impostos e a classificação do serviço.

Antes da próxima fatura, identifique quem a emite, peça o certificado de residência fiscal do fornecedor e escreva quem suporta cada retenção. Guarde contrato, fatura e comprovante de câmbio, que devem ser citados no documento fiscal da importação. Evite descrição genérica, como "services". Para comparar regimes, veja [CBS e IBS fora do DAS](/artigos/cbs-e-ibs-fora-do-das-simples-nacional/). O caminho inverso, de quem vende para fora, está em [exportação de serviços](/artigos/exportacao-de-servicos-cbs-ibs-iss/), e as cláusulas de prazo longo, em [contratos e reforma tributária](/artigos/contratos-longo-prazo-reforma-tributaria-clausulas/).
""",
 graficos=[{
  "titulo": "Custo da consultoria estrangeira após o crédito", "sub": "Em R$ mil, conforme a cláusula de impostos",
  "x": "Valor da fatura, em R$ mil", "eixo_x": [0, 20, 40, 60, 80, 100], "eixo_y": [0, 30, 60, 90, 120, 150],
  "rot": ("fatura de R$ {} mil", "R$ {} mil"), "fonte": "elaboração própria, com as alíquotas da Tabela 1.",
  "linhas": [
   ("Contrato com valor livre de impostos", "r", [(0, 0), (100, 138.8)], [(50, 69.4, (-6, -12, "end")), (100, 138.8, (-10, 0, "end"))]),
   ("Contrato com retenção do IR", "l", [(0, 0), (100, 118)], [(50, 59, (8, 22, "start")), (100, 118, (2, 30, "end"))]),
  ]}],
 refs=["AMITI, M.; WEI, S.-J. **Service offshoring and productivity**: evidence from the United States. Cambridge, MA: National Bureau of Economic Research, 2006. (NBER Working Paper, 11926). Disponível em: <https://www.nber.org/papers/w11926>. Acesso em: 31 dez. 2026.",
  "BANCO CENTRAL DO BRASIL. **Estatísticas do setor externo**. Brasília, DF, dez. 2026. Disponível em: <https://www.bcb.gov.br/content/estatisticas/hist_estatisticassetorexterno/202612_Texto_de_estatisticas_do_setor_externo.pdf>. Acesso em: 31 dez. 2026.",
  "BRASIL. **Decreto nº 9.580, de 22 de novembro de 2018**. Regulamento do Imposto sobre a Renda. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/decreto/d9580.htm>. Acesso em: 31 dez. 2026.",
  "BRASIL. **Lei Complementar nº 214, de 16 de janeiro de 2025**. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm>. Acesso em: 31 dez. 2026.",
  "BRASIL. **Lei nº 10.168, de 29 de dezembro de 2000**. Institui a Cide. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l10168.htm>. Acesso em: 31 dez. 2026.",
  "BRASIL. **Lei nº 10.865, de 30 de abril de 2004**. Dispõe sobre PIS e Cofins na importação. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2004/lei/l10.865.htm>. Acesso em: 31 dez. 2026.",
  "CAVALCANTE, I. Cide é constitucional e arrecadação deve ser investida em tecnologia, decide STF. **Consultor Jurídico**, Brasília, DF, 13 ago. 2025. Disponível em: <https://www.conjur.com.br/2025-ago-13/cide-e-constitucional-e-arrecadacao-deve-ser-investida-em-tecnologia-decide-stf/>. Acesso em: 31 dez. 2026.",
  "GOOGLE. **Ajuste local de preços de anúncios no Brasil**. Ajuda do Google Ads, 2026. Disponível em: <https://support.google.com/google-ads/answer/18857390?hl=pt-BR>. Acesso em: 31 dez. 2026.",
  "PWC. **Solução de Consulta Cosit nº 177, de 15 de agosto de 2023**: IRRF e licença de uso de software. São Paulo, 2023. Disponível em: <https://www.pwc.com.br/pt/consultoria-tributaria-societaria/thinking-about-taxes/tax-juris/2023/solucao-de-consulta-cosit---irrf---operacoes-com-licenca-de-uso-.html>. Acesso em: 31 dez. 2026.",
  "TRIBUTO DEVIDO. **Incidência de IRRF em remessas para o exterior por software as a service**: Solução de Consulta Cosit nº 191/2017. [S. l.], [s. d.]. Disponível em: <https://tributodevido.com.br/portal/incidencia-de-irrf-em-remessas-para-o-exterior-por-software-as-a-service/>. Acesso em: 31 dez. 2026."],
 pitch="", msg="", chamada="",
 faq=[("Empresa do Simples paga CBS e IBS na importação?", "Paga, e fora da guia única. A Lei do Simples lista a importação de serviços entre as situações em que CBS e IBS são recolhidos à parte, do mesmo modo que o ISS retido do fornecedor estrangeiro (Brasil, 2006, art. 13, § 1º). A empresa que permanece no regime único não toma crédito, e o imposto vira custo. Se ela optar por apurar CBS e IBS pelo regime regular, o crédito passa a ser possível. Para quem gasta muito com ferramentas e serviços de fora, essa linha deve entrar na comparação entre as duas opções."),
      ("Pago ferramenta de fora no cartão. Também conta?", "Conta. O meio de pagamento não afasta a importação. A lei prevê que plataformas digitais e fornecedores estrangeiros tenham cadastro no Brasil e recolham CBS e IBS, e a empresa contratante continua como contribuinte. Verifique na fatura se o imposto já foi cobrado e com qual número de inscrição. Peça o documento em nome e CNPJ da empresa, porque a assinatura feita no cartão pessoal de um sócio dificulta o crédito e a dedução. No cartão internacional, há ainda o IOF, cobrado pela administradora na fatura."),
      ("O fornecedor diz que não aceita desconto. O que fazer?", "Calcule antes de aceitar. Assegurar o valor cheio ao fornecedor significa assumir o imposto de renda dele e aumentar a base dos outros tributos. No exemplo, o custo passa de R$ 58.988 para R$ 69.397. Há saídas intermediárias: dividir o encargo, reduzir o preço, aplicar o acordo tributário entre os países, quando existir, ou entregar ao fornecedor o comprovante de retenção para que ele tente compensar no país de origem. Qualquer escolha deve estar no contrato, com a alíquota e o responsável por mudanças futuras da lei."),
      ("Reembolso de despesa para a matriz é importação?", "Pode ser. O nome dado à cobrança não decide a questão. Se a matriz estrangeira contratou um serviço em nome próprio e repassa parte do custo à filial brasileira, a fiscalização pode ver ali um serviço prestado pelo grupo. Para sustentar o reembolso, é preciso mostrar que a despesa era da filial, com documento do terceiro, critério de rateio definido antes e ausência de margem. Sem isso, os tributos da tabela podem ser exigidos. Contratos de rateio dentro do grupo pedem revisão antes de março, porque CBS e IBS acrescentam uma linha à discussão."),
      ("Que documentos preciso guardar?", "Guarde contrato assinado, fatura com descrição do serviço, comprovante do câmbio, guias de cada tributo, certificado de residência fiscal do fornecedor e prova da entrega. O regulamento da CBS determina que o documento fiscal da importação identifique o contrato de câmbio e a fatura, ou o documento que comprove a transação. Relatórios, e-mails e acessos mostram que o serviço existiu e para que serviu. Eles sustentam a dedução no lucro real e o crédito de CBS e IBS. Organize por fornecedor e por fatura, e não por tributo, para conseguir responder a uma intimação.")],
 fontes=[],
 leia=["exportacao-de-servicos-cbs-ibs-iss", "cbs-e-ibs-fora-do-das-simples-nacional", "contratos-longo-prazo-reforma-tributaria-clausulas"],
 casos=[
  ("Contrato consultoria ou projeto no exterior", "Além de CBS e IBS, há imposto de renda, Cide, ISS e IOF. Calculamos o custo de cada fatura e ajustamos a cláusula que define quem paga a retenção.", "Olá! Li o artigo sobre importação de serviços. Contrato consultoria no exterior e quero calcular o custo da fatura."),
  ("Pago software, nuvem ou assinatura de fora", "Licença para uso próprio e assinatura na nuvem recebem tratamentos diferentes, e a Cide pode aparecer em uma e não na outra. Classificamos cada ferramenta e o tributo que ela gera.", "Olá! Li o artigo sobre importação de serviços. Pago software do exterior e quero saber quais impostos incidem."),
  ("Compro anúncio em plataforma estrangeira", "Fatura emitida por empresa brasileira do grupo é compra interna, com nota e crédito próprios. Se vier de fora, é importação. Conferimos o emissor e o acréscimo cobrado em cada conta.", "Olá! Li o artigo sobre importação de serviços. Compro anúncios de plataforma estrangeira e quero conferir as faturas."),
 ],
 venda=dict(
  h="R$ 124.915 por ano dependem de uma cláusula de impostos",
  abre="No exemplo de R$ 50 mil por mês, a promessa de valor livre soma esse custo sem alterar o serviço. Depois da assinatura, sobra pedir favor ao fornecedor. O contador calcula as guias a partir do contrato que recebe. Nós entramos antes, no texto e na classificação:",
  faz=["calculamos o custo final da fatura nas duas cláusulas, com os tributos do seu município e regime;", "redigimos a cláusula de tributos, em português e inglês, com o responsável por cada retenção;", "classificamos os fornecedores de fora em serviço técnico, licença, assinatura na nuvem ou compra interna."],
  manda="Envie primeiro uma fatura recente e o contrato ou os termos aceitos no site. Na primeira reunião, mostramos as linhas de imposto que ela gera e o que dá para negociar.",
  prazo="CBS e IBS passam a ser cobrados em 1º de março de 2027.",
  msg="Olá! Li o artigo sobre importação de serviços. Quero calcular o custo de uma fatura de fornecedor do exterior."))
TEMA = "contratos"
AREA = "consultoria-tributaria"
ANCORA = "Importação de serviços: impostos da fatura do exterior"
CONVITE = ("O contrato promete valor livre de impostos ao fornecedor? Envie a cláusula e calculamos quanto ela custa.", None)
CAPA = ("contratos", lambda c: f'{c.coin(300, 330, 124, "US$", fs=82)}{c.arrow(450, 330, 630, 330)}{c.doc(680, 140, 290, 380, 9)}')
