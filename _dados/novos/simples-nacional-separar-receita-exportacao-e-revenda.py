# -*- coding: utf-8 -*-
# contas: mapa_mil/B036/contas.py, bloco 6. 18.600 x 8.730 + 2.141 + 1.788 = 12.659; diferença 5.941 no mês
ARTIGO = dict(slug="simples-nacional-separar-receita-exportacao-e-revenda", data="2027-02-03", chip=("credito", "Tributário"), crumb="Receitas separadas no DAS",
 title="Simples Nacional: separar exportação e revenda reduz o DAS",
 h1="Quais receitas a empresa do Simples deve separar para pagar um DAS menor?",
 desc="A mesma receita de R$ 175 mil gerou um DAS de R$ 18.600 ou de R$ 12.659. Veja o que mudou quando exportação e revenda foram separadas.",
 alt="Caixas divididas em três grupos ao lado de uma guia",
 llms="Segregação de receitas no Simples Nacional: exportação sem ICMS, ISS, IPI, PIS, Cofins, CBS e IBS e com receita acumulada própria; revenda com ICMS já recolhido por substituição; produção própria. Exemplo de fábrica com DAS de R$ 18.600 reduzido a R$ 12.659; mudança de março de 2027 no Anexo da indústria.",
 curta="a exportação, a revenda de produto com imposto já recolhido na origem, a produção própria e o serviço com ISS retido. Cada grupo tem tabela ou desconto próprio, e o sistema só aplica o benefício ao que foi informado em separado. Na fábrica do exemplo, a separação reduziu o DAS de janeiro de R$ 18.600 para R$ 12.659.",
 corpo="""
## Três vendas diferentes na mesma guia
Uma fábrica de móveis vendeu R$ 175 mil em janeiro. Foram R$ 90 mil de móveis feitos por ela no mercado interno, R$ 35 mil de colchões comprados prontos para revenda e R$ 50 mil de mesas embarcadas para o Uruguai. Na hora de apurar, o valor inteiro foi para uma linha só, a da indústria.

A guia saiu, foi paga e ninguém reclamou. O sistema não avisa quando a empresa paga a mais. Que parte desse imposto não era devida, e como separar as próximas? A dúvida alcança quem fabrica e revende, quem exporta de vez em quando e o comércio de produtos com imposto recolhido na indústria.

## Segregar é dizer ao sistema que venda foi aquela
Segregação de receitas é informar, na apuração mensal, quanto veio de cada tipo de venda. O DAS reúne vários tributos em um percentual só. A segregação mostra quais deles não cabem naquela venda.

Dois conceitos completam o quadro. Na substituição tributária, a indústria recolhe o ICMS de toda a cadeia, e a loja revende sem dever esse imposto outra vez. Na tributação monofásica, algo semelhante ocorre com PIS e Cofins em produtos como autopeças, perfumaria e bebidas.

O DAS único esconde essa diferença. Quem não a informa paga de novo um tributo que já estava no preço de compra.

## O que a lei manda destacar
O dever de separar está na própria lei do Simples (Brasil, 2006, art. 18, §§ 4º, 4º-A e 14).

- Revenda usa o Anexo I, e produção própria, o Anexo II. Em março isso muda, como veremos.
- Produto com ICMS por substituição ou tributo monofásico tem o percentual correspondente retirado.
- Exportação de mercadoria ou serviço fica sem ICMS, ISS, IPI, PIS e Cofins, e também sem CBS e IBS a partir de março.
- Serviço com ISS retido pelo cliente tem o ISS descontado.

A exportação tem uma vantagem a mais. Sua receita acumulada é contada à parte da receita interna, tanto para o limite de R$ 4,8 milhões quanto para a alíquota (art. 3º, §§ 14 e 15). A lei quer que o exportador pequeno chegue ao exterior sem imposto brasileiro sobre o consumo no preço, como ocorre com o grande.

## A guia de janeiro refeita
A fábrica faturou R$ 2,1 milhões em doze meses, sendo R$ 1,5 milhão no Brasil e R$ 600 mil no exterior. Janeiro segue as regras de 2026, por decisão do Comitê Gestor (Receita Federal do Brasil, 2026).

TAB|DAS de janeiro com a receita em uma linha e com a receita separada|elaboração própria, com os Anexos I e II da LC 123/2006.
| Venda | Valor | Alíquota efetiva | Retirado | DAS |
| Tudo na indústria | R$ 175.000 | 10,63% | nada | R$ 18.600 |
| Produção própria no Brasil | R$ 90.000 | 9,70% | nada | R$ 8.730 |
| Revenda com ICMS já recolhido | R$ 35.000 | 9,20% | ICMS | R$ 2.141 |
| Exportação | R$ 50.000 | 7,69% | ICMS, IPI, PIS e Cofins | R$ 1.788 |
= Total separado | R$ 175.000 | | | R$ 12.659 |

São R$ 5.941 a menos em um mês, ou 32% da guia. A maior parte vem da exportação, que custava R$ 5.314 na linha única e passou a R$ 1.788. Dois efeitos se somam ali: a retirada dos tributos e a alíquota menor, porque a receita do exterior começa a contagem do zero.

GRAF|Gráfico 1 – Redução do DAS por tipo de venda, em R$|Diferença entre a linha única e a receita separada, em janeiro|elaboração própria, com os dados da Tabela 1.
: Exportação = 3526 | 3.526 | *
: Revenda = 1579 | 1.579
: Produção própria = 836 | 836

Até a produção própria pagou menos no Gráfico 1, embora continue na mesma tabela. Sem os R$ 600 mil do exterior na soma, a alíquota efetiva da venda interna diminuiu.

AD

## Março muda a tabela da fábrica
A partir de 1º de março, a venda de produção própria passa para o Anexo I, o do comércio. O Anexo II fica para o produto que continuar sujeito ao IPI, situação restrita a parte dos itens que concorrem com a Zona Franca de Manaus (Brasil, 2025, art. 517). No exemplo, os R$ 90 mil pagariam 9,20%, e não 9,70%. A separação entre fabricado e revendido perde peso, e a de exportação ganha, porque CBS e IBS também saem da guia.

O resultado depende de provas. A exportação direta precisa da declaração aduaneira e da nota vinculada a ela. Na venda por comercial exportadora, a empresa do Simples emite a nota com fim específico, e a compradora tem 180 dias para embarcar. Se não embarca, é ela quem responde pelos tributos (Brasil, 2006, art. 18, § 7º). Para serviço, o Comitê exige o resultado fora do país e o ingresso do pagamento (Secretaria-Executiva do Comitê Gestor do Simples Nacional, 2026), tema do artigo sobre [exportação de serviços](/artigos/exportacao-de-servicos-cbs-ibs-iss/).

A conta se inverte em um caso. Quando o cliente do exterior recebe no Brasil, ou a mercadoria é entregue aqui, a venda é interna, mesmo paga em dólar. Marcar como exportação, então, cria uma diferença a recolher com multa. O mesmo vale para o produto que saiu da lista da substituição no seu estado: a lista muda, e a classificação de 2024 pode estar errada em 2027.

## No Reino Unido, a venda ao exterior paga o percentual cheio
O regime simplificado britânico do IVA aplica uma porcentagem fixa sobre todo o faturamento, inclusive sobre vendas com alíquota zero (Reino Unido, 2025). Como a exportação de bens costuma ter alíquota zero lá, o pequeno exportador que adere ao regime paga sobre uma venda que, na regra comum, não teria imposto. O sistema brasileiro permite o desconto e, em troca, exige a informação correta todo mês. A comparação tem limite: o regime britânico cobre só o IVA e aceita apenas empresas com até 150 mil libras de vendas tributáveis.

O grupo dos exportadores pequenos é menor do que parece. Um levantamento do Ipea e do Sebrae contou 11.525 micro e pequenas empresas exportadoras em 2011, com média de US$ 192,8 mil por ano e participação de 0,9% no valor exportado pelo país (Bedê; Moreira; Schmidt, 2013). Os dados são antigos, e servem para situar o exemplo: com qualquer câmbio acima de R$ 3,12, os R$ 600 mil da nossa fábrica ficam abaixo daquela média. Mesmo assim, a separação da exportação rendeu R$ 3.526 em um mês.

## Uma revisão que começa pelas últimas doze guias
A mesma venda custou R$ 18.600 ou R$ 12.659, conforme a informação prestada. O imposto a mais não volta sozinho.

Peça a relação de vendas de um mês, por produto, com o código fiscal e a situação do ICMS. Compare com as linhas da apuração. Se houver diferença, retifique o mês e repita a conferência até onde o prazo legal de cinco anos alcança. O valor pago a mais é corrigido pela Selic e pode ser restituído ou compensado com tributo da mesma espécie. Para organizar o trabalho, veja [recuperação de créditos](/artigos/recuperacao-de-creditos-tributarios-empresas/). Depois, ajuste o cadastro dos produtos antes da mudança de 1º de março.
""",
 graficos=[],
 refs=["BEDÊ, M. A.; MOREIRA, R. F. C.; SCHMIDT, F. H. Exportações de micro e pequenas empresas brasileiras: desafios e oportunidades. **Radar**: tecnologia, produção e comércio exterior, Brasília, DF, Ipea, p. 56-65, 2013. Disponível em: <https://repositorio.ipea.gov.br/server/api/core/bitstreams/b246d555-220f-4172-90a1-3dd1a0fb7857/content>. Acesso em: 31 dez. 2026.","BRASIL. **Lei Complementar nº 123, de 14 de dezembro de 2006**. Institui o Estatuto Nacional da Microempresa e da Empresa de Pequeno Porte. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm>. Acesso em: 31 dez. 2026.","BRASIL. **Lei Complementar nº 214, de 16 de janeiro de 2025**. Institui o IBS, a CBS e o Imposto Seletivo. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm>. Acesso em: 31 dez. 2026.","RECEITA FEDERAL DO BRASIL. **Simples Nacional**: mudanças na tributação decorrentes da Reforma Tributária ficam para março de 2027. Brasília, DF, 30 dez. 2026. Disponível em: <https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/dezembro/simples-nacional-mudancas-na-tributacao-decorrentes-da-reforma-tributaria-ficam-para-marco-de-2027>. Acesso em: 31 dez. 2026.","REINO UNIDO. HM Revenue & Customs. **Flat Rate Scheme for small businesses (VAT Notice 733)**. Londres, 18 dez. 2025. Disponível em: <https://gov.uk/guidance/flat-rate-scheme-for-small-businesses-vat-notice-733--2>. Acesso em: 31 dez. 2026.","SECRETARIA-EXECUTIVA DO COMITÊ GESTOR DO SIMPLES NACIONAL. **Perguntas e respostas**: Simples Nacional. Brasília, DF, 9 out. 2026. Disponível em: <https://www8.receita.fazenda.gov.br/SimplesNacional/Arquivos/manual/PerguntaoSN.pdf>. Acesso em: 31 dez. 2026."], pitch="", msg="", chamada="",
 faq=[("Como sei se o produto que revendo tem ICMS por substituição?", "A nota de compra informa. Procure a situação tributária do ICMS e o valor retido, que aparece em campo próprio, e confira o código do produto com a lista do seu estado. Produtos comuns nessa condição são bebidas, autopeças, material elétrico, tintas e medicamentos, com variações entre os estados. A lista muda, e por isso a conferência deve ser anual. O erro mais frequente está no cadastro da loja: o sistema copia a classificação de um item antigo para um novo, e centenas de vendas saem com o código errado. Corrija o cadastro primeiro, e só depois refaça a apuração, para não repetir o problema no mês seguinte."),
      ("Separar receitas aumenta o risco de fiscalização?", "A separação é um dever previsto na lei, e a informação errada para qualquer lado pode ser corrigida. O que chama atenção é a incoerência: declarar substituição tributária em produto que não está na lista, ou exportação sem declaração aduaneira. Antes de retificar vários meses, monte uma planilha com nota, produto, classificação e documento de apoio. Se o pedido de restituição for alto, ele será analisado, e a planilha responde às perguntas em dias. Retificar para menos sem documento é a pior combinação, porque o valor devolvido volta a ser cobrado com multa. Com prova, a revisão é rotina de escritório, como qualquer ajuste de declaração."),
      ("Vendo por plataforma para clientes de fora do Brasil. É exportação?", "Depende de quem envia a mercadoria e de como ela sai do país. Se a sua empresa emite a nota para o comprador estrangeiro e registra a saída na aduana, inclusive pelo despacho simplificado de remessas, há exportação. Se a plataforma compra de você no Brasil e revende lá fora, a sua venda é interna, salvo quando ela for comercial exportadora e a nota indicar o fim específico. Leia o contrato e veja quem aparece como exportador na declaração. Guarde também o comprovante do câmbio. Marketplaces costumam entregar um relatório mensal com o destino de cada pedido, que serve de base para separar as receitas."),
      ("A receita de exportação conta para o limite do Simples?", "Conta em um limite separado. A empresa pode ter até R$ 4,8 milhões no mercado interno e, adicionalmente, até R$ 4,8 milhões em exportação de mercadorias e serviços (Brasil, 2006, art. 3º, § 14). Quem exporta R$ 1 milhão e vende R$ 4,5 milhões no Brasil continua no regime, apesar de somar R$ 5,5 milhões. Os dois valores também não se misturam na alíquota. O benefício só funciona se a exportação foi informada em separado durante o ano inteiro. Se ficou na linha comum, a soma parece ter passado do teto, e será preciso retificar os meses para demonstrar que o limite foi respeitado."),
      ("Em quanto tempo recebo o que paguei a mais?", "Não há prazo fixo na lei para a devolução. O caminho mais rápido costuma ser a compensação, feita no próprio portal do Simples, com débitos do mesmo tributo e do mesmo ente. A restituição em dinheiro exige pedido separado para a parte federal, a do estado e a do município, porque cada um devolve o que recebeu. A correção é pela Selic, com 1% no mês do pagamento (Brasil, 2006, art. 21, § 6º). Conte com meses, e em alguns estados com mais de um ano. Por isso, a prioridade é corrigir a guia do mês atual, cuja economia aparece já no próximo vencimento, no dia 20.")],
 fontes=[], leia=["recuperacao-de-creditos-tributarios-empresas", "exportacao-de-servicos-cbs-ibs-iss", "autopecas-estoque-monofasico-credito-2027"],
 casos=[("Fabrico e também revendo", "Cruzamos as notas de um mês com as linhas da apuração, corrigimos o cadastro dos produtos e refazemos as guias que saíram maiores do que deviam.", "Olá! Li o artigo sobre separar receitas no Simples. Fabrico e revendo produtos."),
  ("Exporto de vez em quando", "Conferimos nota, declaração aduaneira e câmbio, separamos a receita acumulada do exterior e aplicamos a redução também aos meses passados.", "Olá! Li o artigo sobre separar receitas no Simples. Faço algumas exportações."),
  ("Acho que paguei DAS a mais", "Revisamos doze guias por amostra, estimamos o valor a recuperar e indicamos se compensa retificar os cinco anos antes de começar o trabalho.", "Olá! Li o artigo sobre separar receitas no Simples. Quero revisar as minhas guias.")],
 venda=dict(h="R$ 5.941 a menos no DAS de um único mês", abre="A fábrica do exemplo pagava em dia e pagava a mais. Nenhum sistema avisou, porque a guia foi calculada com o que a empresa informou. A diferença aparece quando se comparam nota, produto e linha da apuração, trabalho que une o fiscal e o contábil:",
  faz=["revisamos as doze últimas apurações com as notas de venda por tipo de receita;", "retificamos os meses com diferença e pedimos a restituição ou a compensação;", "ajustamos o cadastro dos produtos para a regra que começa em 1º de março."],
  manda="Envie primeiro o extrato da apuração de um mês e o relatório de vendas por produto. Depois do contato, marcamos a primeira reunião com a estimativa da diferença.", prazo="A nova regra da indústria no Simples começa em 1º de março de 2027.",
  msg="Olá! Li o artigo sobre separar receitas no Simples. Quero revisar o DAS da minha empresa."))
TEMA = "simples-nacional-e-regimes"
OUTROS_TEMAS = ["credito-e-nota-fiscal", "comercio-exterior"]
SUBTEMA = "simples-e-mei"
AREA = "consultoria-tributaria"
ANCORA = "separar receitas no Simples Nacional"
CONVITE = ("Fabrica, revende ou exporta no Simples? Envie uma apuração, e mostramos se o DAS saiu maior.", None)
CAPA = ("preco", lambda c: f'{c.doc(190, 130, 280, 380, 8)}{c.arrow(510, 330, 630, 330)}{c._barras(680, 490, [310, 210], {1}, 120, 40)}')
