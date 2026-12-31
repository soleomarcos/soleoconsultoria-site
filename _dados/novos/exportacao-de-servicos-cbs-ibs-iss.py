# -*- coding: utf-8 -*-
# contas (preço fixo, tributo por dentro): US$ 10.000 x 5,70 = 57.000; ISS 5% = 2.850; CBS e IBS = (57.000 - 2.850) / 1,105 x 10,5% = 5.145,48; soma 7.995,48; x 12 = 95.945,72
# sem ISS: 57.000 x 10,5/110,5 = 5.416,29; 40% no Brasil = 2.166,52; 10 pontos = 541,63
ARTIGO = dict(slug="exportacao-de-servicos-cbs-ibs-iss", data="2026-12-31", chip=("consult", "Tributário"), crumb="Exportação de serviços",
 title="Exportação de serviços paga CBS, IBS e ISS em 2027?",
 h1="Exportação de serviços: quando a empresa não paga CBS, IBS nem ISS",
 desc="Não paga CBS nem IBS quando quem contrata e quem usa estão no exterior. No ISS, conta onde o resultado aparece. Veja a prova e a conta de US$ 10 mil.",
 alt="Contrato, seta e moeda com o símbolo do dólar",
 llms="exportação de serviços e imunidade de CBS e IBS em 2027: residente no exterior e consumo no exterior, adquirente e destinatário fora do país, parcela consumida no Brasil, serviços ligados à exportação de mercadorias, créditos mantidos, ISS e resultado do serviço nas decisões do STJ, mudança indiana de 2026 sobre intermediação.",
 curta="não paga CBS nem IBS quando o contratante e quem recebe o serviço estão no exterior e o consumo acontece lá. Receber em dólar, sozinho, não prova nada. O ISS segue outra regra até 2032: se o resultado do serviço aparecer no Brasil, o município cobra. Em um contrato de US$ 10 mil por mês, errar essa classificação pode custar perto de R$ 96 mil por ano.",
 corpo="""
## Três contratos que pareciam exportação
Em 2006, o Superior Tribunal de Justiça julgou o caso de uma empresa que consertava turbinas de avião para clientes estrangeiros. O pagamento vinha de fora. O tribunal manteve o ISS, porque o serviço começava e terminava aqui, com a turbina pronta (Ferraz, 2024).

Dez anos depois, outra empresa projetou no Brasil obras que seriam erguidas na França. O tribunal reconheceu a exportação. Em 2019, uma terceira cuidou da logística de espetáculos de artistas estrangeiros em cidades brasileiras. O ISS foi mantido (Ferraz, 2024).

Nos três casos havia contrato com estrangeiro e dinheiro entrando. O que prova que o serviço foi consumido no exterior? A pergunta interessa a quem vende software, engenharia, design, consultoria, atendimento e marketing para fora. Em 2027, ela passa a ter duas respostas, uma para CBS e IBS e outra para o ISS.

## Quem contrata, quem recebe e onde se usa
CBS e IBS são os tributos sobre consumo que passam a ser cobrados em [1º de março de 2027](/artigos/adiamento-reforma-tributaria-cbs-ibs-marco-2027/), com alíquota somada de 10,5%. A exportação é imune: a Constituição e a lei proíbem a cobrança e preservam os créditos das compras.

A lei trabalha com duas figuras. Adquirente é quem contrata e deve pagar. Destinatário é quem recebe o serviço. Uma agência brasileira pode ser contratada por uma empresa portuguesa para treinar a equipe da filial em Campinas. O adquirente está em Lisboa, e o destinatário está aqui.

O ISS é o imposto municipal sobre serviços e continua até 2032, com redução a partir de 2029. Ele tem lista e critério próprios. Por isso, a mesma nota pode ser exportação para um tributo e serviço interno para o outro.

## O teste da CBS e do IBS
A regra geral exige dois elementos: fornecimento a residente no exterior e consumo no exterior (Brasil, 2025, art. 80). O consumo é considerado externo em duas situações. Na primeira, a lei localiza a operação fora do país, como no serviço ligado a imóvel situado lá ou prestado fisicamente em um evento estrangeiro. Na segunda, que alcança consultoria, software e a maior parte do trabalho remoto, adquirente e destinatário precisam estar, os dois, no exterior (art. 80, § 1º-A).

Existem atalhos. Conserto de bem que entra no país só para o serviço e depois sai é exportação para CBS e IBS. O caso das turbinas teria hoje, para esses tributos, resposta diferente da que recebeu no ISS. Frete, despacho, seguro e comissão de agente também contam, se ligados à exportação de mercadoria, com a nota do serviço citando a da exportação (Brasil, 2026, art. 92, §§ 2º e 3º).

Se o consumo for dividido, só a parte externa fica livre (art. 93). Mesmo imune, a operação exige nota fiscal eletrônica (Brasil, 2025, art. 60, § 2º, I).

## O contrato de US$ 10 mil em quatro versões
Uma empresa de tecnologia cobra US$ 10 mil por mês. Com câmbio hipotético de R$ 5,70, são R$ 57 mil. O preço está fechado, e o cliente não aceita pagar mais: se houver imposto, ele sai de dentro desse valor. A Tabela 1 muda só o uso.

TAB|Tributos mensais de um contrato de R$ 57 mil (em R$)|elaboração própria, com CBS e IBS de 10,5% e ISS hipotético de 5% (Brasil, 2003; 2025).
| Situação | CBS e IBS | ISS | Total |
| Sistema usado só pela matriz no exterior | 0 | 0 | 0 |
| Sistema usado 60% fora e 40% na filial brasileira | 2.167 | A discutir | 2.167 |
| Conserto aqui de equipamento que volta ao exterior | 0 | 2.850 | 2.850 |
| Serviço contratado de fora e usado no Brasil | 5.145 | 2.850 | 7.995 |

Da primeira para a última linha, o contrato perde R$ 7.995 por mês, ou R$ 95.946 por ano. O cliente é o mesmo e paga em dólar nas duas. A diferença está no lugar em que o serviço é aproveitado, e esse dado precisa estar escrito em algum documento.

{grafico}

AD

O Gráfico 1 trata da segunda linha. Cada dez pontos percentuais de uso no Brasil custam cerca de R$ 542 por mês em CBS e IBS no contrato de R$ 57 mil. A proporção precisa de critério verificável, como número de licenças, usuários ou horas por país.

## Onde a prova costuma falhar
O ISS deixa livre a exportação, mas exclui os serviços "desenvolvidos no Brasil, cujo resultado aqui se verifique" (Brasil, 2003, art. 2º). A lei não define resultado. No julgado das turbinas, contou o lugar em que o trabalho terminou. Nos dois seguintes, contou o lugar em que ele teve utilidade para o cliente. São turmas diferentes e fatos distintos, sem tese obrigatória, e cada município faz a sua leitura.

Em CBS e IBS, a dúvida nova é o destinatário. Se a contratante estrangeira pertence a um grupo com empresa no Brasil, a fiscalização pode perguntar quem usou o relatório. Contrato em inglês com o endereço de fora responde só à metade da pergunta.

A regra brasileira segue a orientação da Organização para a Cooperação e Desenvolvimento Econômico, que atribui o imposto ao país onde está a empresa cliente (OCDE, 2016). Nem todos os países chegaram lá ao mesmo tempo. A Índia tratava a intermediação para clientes estrangeiros como serviço interno, por considerar o endereço do prestador. A regra caiu em 30 de março de 2026, e a comissão de fora passou a poder ser exportação (Grant Thornton Bharat, 2026).

Exportar serviço continua restrito a poucas empresas. No Reino Unido, 6,2% delas exportavam serviços em 2005, e a venda externa respondia por cerca de 31% do faturamento das que só exportavam (Breinlich; Criscuolo, 2010). O estudo usa pesquisas oficiais britânicas e não mede o efeito de impostos. A proporção mostra o tamanho do risco: um terço da receita depende de uma classificação.

## O que reunir antes da próxima fatura
Sem CBS e IBS, a exportação depende de contratante e destinatário no exterior. Sem ISS, depende de o resultado aparecer lá. São duas provas, guardadas na mesma pasta.

Até 1º de março, inclua no contrato quem usa o serviço, em que país e para quê. Peça ao cliente uma declaração anual de uso e guarde entregas, acessos e relatórios. Se houver uso no Brasil, separe preço e nota. Mantenha os créditos das compras, que podem ser pedidos de volta conforme os prazos de [ressarcimento de CBS e IBS](/artigos/ressarcimento-cbs-ibs-prazo-30-60-180-dias/). Quem recebe de plataformas encontra a regra própria em [receita do YouTube e do exterior](/artigos/receita-do-youtube-e-plataformas-do-exterior-imposto/), e quem paga fornecedor de fora, em [importação de serviços](/artigos/importacao-de-servicos-impostos-fornecedor-do-exterior/). O quadro geral do setor está em [prestadores de serviços](/artigos/reforma-tributaria-prestadores-de-servicos/).
""",
 graficos=[{
  "titulo": "CBS e IBS por mês, conforme o uso do serviço no Brasil", "sub": "Em R$, contratos mensais em reais",
  "x": "Parte do serviço consumida no Brasil, em %", "eixo_x": [0, 20, 40, 60, 80, 100], "eixo_y": [0, 1000, 2000, 3000, 4000, 5000, 6000],
  "rot": ("{}% no Brasil", "R$ {}"), "fonte": "elaboração própria, com alíquota de 10,5% dentro do preço, sem ISS.",
  "linhas": [
   ("Contrato de R$ 57 mil", "r", [(0, 0), (100, 5416)], [(40, 2167, (-6, -10, "end")), (100, 5416, (-10, -4, "end"))]),
   ("Contrato de R$ 28,5 mil", "l", [(0, 0), (100, 2708)], [(40, 1083, (8, 20, "start")), (100, 2708, (-4, 28, "end"))]),
  ]}],
 refs=["BRASIL. **Decreto nº 12.955, de 29 de abril de 2026**. Regulamenta a CBS. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/D12955.htm>. Acesso em: 31 dez. 2026.",
  "BRASIL. **Lei Complementar nº 116, de 31 de julho de 2003**. Dispõe sobre o ISS. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp116.htm>. Acesso em: 31 dez. 2026.",
  "BRASIL. **Lei Complementar nº 214, de 16 de janeiro de 2025**. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm>. Acesso em: 31 dez. 2026.",
  "BREINLICH, H.; CRISCUOLO, C. International trade in services: a portrait of importers and exporters. **VoxEU**, Londres, 2010. Disponível em: <https://www.cepr.org/voxeu/columns/international-trade-services-portrait-importers-and-exporters>. Acesso em: 31 dez. 2026.",
  "FERRAZ, D. ISS, exportação de serviços e a jurisprudência do STJ (parte 1): início e evolução. **Consultor Jurídico**, São Paulo, 24 jan. 2024. Disponível em: <https://www.conjur.com.br/2024-jan-24/iss-exportacao-de-servicos-e-a-jurisprudencia-do-stj-parte-1-inicio-e-evolucao/>. Acesso em: 31 dez. 2026.",
  "GRANT THORNTON BHARAT. **GST on intermediary services**. Nova Délhi, 2026. Disponível em: <https://www.grantthornton.in/en/insights/articles/gst-on-intermediary-services/>. Acesso em: 31 dez. 2026.",
  "OCDE. **Recommendation of the Council on the application of value added tax/goods and services tax to the international trade in services and intangibles**. Paris, 2016. Disponível em: <https://legalinstruments.oecd.org/public/doc/350/066a17c7-cc61-48c0-a065-436815d8a823.htm>. Acesso em: 31 dez. 2026."],
 pitch="", msg="", chamada="",
 faq=[("Receber em dólar basta para provar a exportação?", "Não. A entrada de moeda estrangeira era um dos requisitos para a isenção de PIS e Cofins, regra que ainda vale em janeiro e fevereiro de 2027. Para CBS e IBS, a lei olha o domicílio de quem contrata e de quem recebe, além do lugar do consumo (Brasil, 2025, art. 80). O comprovante de câmbio ajuda a mostrar quem pagou, e por isso deve ser guardado. Ele não informa onde o serviço foi usado. Um pagamento em reais feito por empresa estrangeira também pode corresponder a uma exportação, se os demais elementos estiverem presentes."),
      ("Empresa do Simples exporta serviço sem imposto?", "Paga menos, desde que separe a receita. No cálculo mensal do Simples, a exportação é informada à parte, e as parcelas de tributos sobre consumo saem da guia (Brasil, 2006, art. 18, §§ 4º-A e 14). Imposto de renda, contribuição social e previdência patronal continuam. A lei também admite um limite adicional de receita de exportação para quem está perto do teto do regime. O erro mais comum é lançar tudo como receita interna, por falta de um campo no controle de vendas. Veja se os últimos cinco anos foram informados corretamente."),
      ("Preciso emitir nota fiscal para cliente do exterior?", "Precisa. A obrigação de emitir documento eletrônico alcança operações imunes, isentas e com alíquota zero (Brasil, 2025, art. 60, § 2º, I). A fatura em inglês enviada ao cliente é documento comercial e não substitui a nota. Preencha o país do tomador, a moeda, o código do serviço e a indicação de exportação, com o apoio do contador. Os dados devem coincidir com o contrato e com o câmbio. Se a nota sair com tomador brasileiro, por engano do cadastro, a própria empresa terá declarado uma operação tributada."),
      ("Tenho cliente estrangeiro com filial no Brasil. E agora?", "Defina quem contrata, quem recebe e quem usa. Se a matriz contrata e apenas ela aproveita o serviço, a filial não interfere. Se a filial usa parte, a parte brasileira é tributada, e só o restante é exportação (Brasil, 2026, art. 93). O melhor é fazer dois itens de preço, com critério de divisão descrito no contrato, em vez de estimar depois. A filial do regime regular pode ter direito a crédito sobre a parcela dela, se a nota for emitida em seu nome. Isso costuma facilitar a conversa com o cliente sobre a separação."),
      ("Os créditos das minhas compras são perdidos?", "Não. A empresa do regime regular que exporta mantém os créditos do que comprou para prestar o serviço (Brasil, 2025, art. 79). Como a venda não gera imposto a pagar, o crédito tende a sobrar. Ele pode compensar débitos das vendas internas ou ser pedido em dinheiro, com prazos de análise que variam de 30 a 180 dias. No planejamento de caixa, considere que esse valor sai na compra e volta depois. Empresa que só exporta e gasta muito com fornecedores sente mais essa espera do que a que também vende no Brasil.")],
 fontes=[],
 leia=["ressarcimento-cbs-ibs-prazo-30-60-180-dias", "importacao-de-servicos-impostos-fornecedor-do-exterior", "reforma-tributaria-prestadores-de-servicos"],
 casos=[
  ("Meu cliente só opera no exterior", "Contratante e usuário fora do país deixam a venda sem CBS e IBS. Falta provar que o resultado também aparece lá, para afastar o ISS. Revisamos contrato, nota e registros de uso com esse foco.", "Olá! Li o artigo sobre exportação de serviços. Meu cliente só opera no exterior e quero conferir contrato e notas."),
  ("O cliente tem filial ou usuários no Brasil", "A parte usada aqui paga CBS e IBS, e o restante segue como exportação. Escrevemos o critério de divisão por licença, usuário ou hora, e separamos preço e nota.", "Olá! Li o artigo sobre exportação de serviços. Meu cliente tem filial no Brasil e preciso separar o que é exportação."),
  ("A prefeitura cobrou ISS sobre a exportação", "O município olha onde o resultado do serviço aparece. Lemos a autuação, comparamos com as decisões do Superior Tribunal de Justiça e reunimos as provas de uso no exterior para a defesa.", "Olá! Li o artigo sobre exportação de serviços. Recebi cobrança de ISS sobre serviço prestado para o exterior."),
 ],
 venda=dict(
  h="R$ 95.946 por ano: o preço de um contrato mal classificado",
  abre="A soma é de CBS, IBS e ISS sobre um contrato de US$ 10 mil por mês, tratado como serviço interno. O câmbio e o preço não mudam o resultado; o texto do contrato e a prova de uso, sim. A nota e a defesa dependem dessas duas peças, e são elas que preparamos:",
  faz=["redigimos a cláusula de adquirente, destinatário e local de uso, em português e inglês;", "montamos a pasta de prova de cada contrato, com declaração do cliente, entregas e acessos;", "revisamos as notas emitidas para fora e calculamos o que foi pago a mais ou ficou em risco."],
  manda="Envie primeiro o contrato ou a proposta aceita e a última nota emitida para o cliente. Na primeira reunião, dizemos em qual linha da tabela ele está e que documento falta.",
  prazo="A cobrança de CBS e IBS começa em 1º de março de 2027.",
  msg="Olá! Li o artigo sobre exportação de serviços. Quero conferir se o meu contrato com cliente do exterior é exportação."))
TEMA = "prestadores-de-servicos"
AREA = "consultoria-tributaria"
ANCORA = "Exportação de serviços sem CBS, IBS e ISS"
CONVITE = ("Vende serviço para fora e não sabe se a prova é suficiente? Envie o contrato e apontamos o documento que falta.", None)
CAPA = ("rt", lambda c: f'{c.doc(200, 140, 270, 370, 8)}{c.arrow(510, 330, 690, 330)}{c.coin(850, 330, 124, "US$", fs=82)}')
