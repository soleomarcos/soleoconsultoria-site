# -*- coding: utf-8 -*-
ARTIGO = dict(slug="cclasstrib-errado-revisao-do-cadastro", data="2027-01-11", chip=("consult", "Escritórios contábeis"), crumb="Revisão do cadastro",
 title="cClassTrib errado: por onde começar a revisão do cadastro",
 h1="cClassTrib errado no cadastro: quais itens conferir primeiro e que erro muda o valor do imposto",
 desc="São 3.000 itens e 150 horas para ver tudo. Com três filtros, 420 itens cobrem o que pesa. Veja a ordem e o erro que custa R$ 2.100 em um mês.",
 alt="Etiqueta de preço ao lado de um documento com linhas marcadas",
 llms="revisão de cClassTrib em cadastro grande: seis dígitos, os três primeiros iguais ao CST; Informe Técnico 2025.002 v. 1.80 (uso até 4/1/2027); três filtros (itens com redução, itens de maior venda, itens em grupo suspeito); três efeitos do erro (imposto a mais, a menos, fundamento errado); caso Pringles (Reino Unido, 2009).",
 curta="comece pelos itens marcados com alíquota reduzida ou zero, passe para os que concentram as vendas e termine nos que ficaram na regra geral sem ninguém ter escolhido. Dos erros possíveis, dois mudam o valor: pagar 10,5% onde a lei reduz e reduzir onde a lei não autoriza. O terceiro mantém o valor e deixa a nota com o fundamento errado.",
 corpo="""
## A nota passou, e o código estava errado
O emissor de notas aceita o código que combina com os outros campos. Ele não sabe o que há dentro da caixa. Uma barra de chocolate classificada como alimento com redução passa pela validação, sai com imposto menor e só chama atenção quando alguém lê o cadastro. O contrário também acontece: o arroz da cesta básica sai com imposto cheio, e o cliente reclama do preço, não do código.

Em um cadastro de milhares de itens, quais conferir primeiro, e que erro muda o valor do imposto? A pergunta é do escritório que atende supermercado, farmácia, distribuidora ou loja de materiais, em que o cadastro cresceu por anos e a classificação nova foi preenchida em lote.

## O que os seis dígitos dizem
O **cClassTrib** é o código de classificação tributária do item. Tem seis dígitos, e os três primeiros repetem o **CST**, que indica o tipo de tratamento: tributação integral, alíquota reduzida, isenção e assim por diante. Os três últimos apontam o motivo, isto é, o dispositivo da lei que dá aquele tratamento (Brasil, 2026e).

O código não substitui a **NCM**, a classificação do produto usada há décadas. As duas trabalham juntas. A NCM diz o que a mercadoria é. O cClassTrib diz por que ela paga aquele imposto. Como várias reduções da lei listam produtos por NCM, um erro na primeira contamina a segunda.

O leiaute completo, com o exemplo de arquivo, está em [CBS e IBS na nota: campos e CST](/artigos/cbs-e-ibs-na-nota-fiscal-campos-cst/). Aqui interessa a revisão.

## Três erros, três consequências
A lei parte de uma regra geral e lista exceções. A cesta básica tem alíquota zero para os produtos do Anexo I. Outros alimentos têm redução de 60% se estiverem no Anexo VII, com a NCM indicada (Brasil, 2025, arts. 125 e 135). Fora da lista, vale a alíquota cheia, ainda que o produto pareça igual ao vizinho de prateleira.

TAB|O que cada erro provoca|elaboração própria, com base em Brasil (2025; 2026; 2026e).
| Erro no cadastro | Efeito no valor | Quem percebe | Correção |
| Item com direito a redução na regra geral | Imposto a mais | O comprador, pelo preço | Documento fiscal que reduz o valor, com aceite quando o comprador teve crédito |
| Item sem direito com código de redução | Imposto a menos | A Receita, pela nota | Complemento do imposto e acréscimos |
| Código de redução trocado por outro do mesmo percentual | Nenhum, no mês | Ninguém, até uma conferência | Ajuste do cadastro e registro da data |

A terceira linha costuma ser ignorada porque não custa nada hoje. Ela importa por dois motivos. As listas mudam em datas diferentes, e o item amarrado ao motivo errado mudará com a lista errada. Além disso, a prova que sustenta a redução depende do motivo declarado.

A tabela oficial também muda. A versão 1.80, de dezembro de 2026, incluiu códigos como o de automóveis para pessoas com deficiência e o da contranota de produtor rural, com entrada em uso até 4 de janeiro de 2027 (Brasil, 2026e). Cadastro revisado em setembro pode já estar velho.

## A ordem que cabe em 21 horas
Um supermercado tem 3.000 itens ativos e vende R$ 500.000 por mês. A três minutos por item, a revisão completa toma 150 horas. Quase nenhum cliente paga por isso, e nem precisa.

1. **Itens com código de redução ou de alíquota zero.** São 180 no exemplo. O risco é de imposto a menos, que volta com acréscimos. Confira cada um contra a lista do anexo, pela NCM e pela descrição.
2. **Itens de maior venda na regra geral.** Ordene por faturamento e pare quando chegar a 80% do total. Aqui, são 240. O risco é pagar a mais no que mais vende.
3. **O resto, por família.** Em vez de abrir item a item, procure o que destoa: um queijo com código diferente dos outros queijos, um produto novo sem código próprio.

As duas primeiras etapas somam 420 itens e 21 horas. São 14% do cadastro.

GRAF|Gráfico 1 – Dois filtros reduzem a revisão a 14% do cadastro|Horas de conferência, a três minutos por item|elaboração própria, com cadastro de exemplo de 3.000 itens
: Cadastro inteiro = 150 | 150 h
: Itens com redução = 9 | 9 h | *
: Itens de maior venda = 12 | 12 h | *

AD

O gráfico compara esforço, e o ganho vem do valor corrigido. Dois achados mostram o tamanho. O arroz, com R$ 20.000 de venda mensal, estava na regra geral. Recolhia 10,5%, ou R$ 2.100, onde a lei manda zero. O chocolate, com R$ 15.000, estava com redução de 60%. Recolhia R$ 630, e o devido era R$ 1.575: faltam R$ 945 por mês.

Repare que os dois erros não se compensam. O imposto a mais do arroz depende de correção nota a nota, e o a menos do chocolate é dívida. Somá-los e concluir que o cliente está "na média" esconde as duas coisas.

## Quando essa ordem falha
A regra dos 80% supõe que as vendas se concentram em poucos itens. Em farmácia de manipulação ou loja de peças, a cauda pode somar mais do que o topo. Nesse caso, troque o corte por família de produto. A ordem também muda para quem vende a empresas: ali, imposto a mais vira crédito do comprador, e o erro para menos passa a ser quase todo o problema.

Há itens que continuarão em dúvida depois da leitura. O caso mais conhecido é britânico. Por lá, alimentos em geral têm alíquota zero, e batatas fritas de pacote não. A fabricante das Pringles sustentou que o produto, com cerca de 40% de batata, não era batata frita. Em 2009, o tribunal de apelação decidiu que era, com base no que uma pessoa comum diria, e havia até £ 100 milhões em discussão (CMS, 2009). A diferença é que o Brasil amarra boa parte das listas à NCM, o que reduz a margem de interpretação. A lição permanece: em item de fronteira, escreva o motivo da escolha antes que alguém pergunte.

## O que fica pronto no fim da semana
Exporte o cadastro com cinco colunas: item, NCM, CST, cClassTrib e venda do mês. Aplique os três filtros, corrija os dois erros que mudam valor e anote, ao lado de cada item com redução, o anexo e a linha que o autorizam. Defina também quem cadastra produto novo, porque é por ali que o erro volta. Para notas já emitidas com valor errado, o caminho depende de o comprador ter tido crédito, e a [nota de devolução](/artigos/nota-fiscal-de-devolucao-cbs-ibs-icms/) não serve para isso. Se a redução depender de documento e não só de lista, siga a [tabela de provas da alíquota reduzida](/artigos/aliquota-reduzida-cbs-documentos-que-provam/).
""",
 refs=["BRASIL. **Lei Complementar nº 214, de 16 de janeiro de 2025**. Institui o IBS, a CBS e o Imposto Seletivo. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm>. Acesso em: 31 dez. 2026.", "BRASIL. **Decreto nº 12.955, de 29 de abril de 2026**. Regulamenta a CBS. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/D12955.htm>. Acesso em: 31 dez. 2026.", "BRASIL. Receita Federal; COMITÊ GESTOR DO IBS. **Informe Técnico nº 2025.002, versão 1.80**: tabelas de classificação do IBS e da CBS. Dez. 2026e. Disponível em: <https://www.reformatributaria.com/wp-content/uploads/2026/12/IT-2025_002-v.1.80-Informe_Tecnico_cClassTrib_IBS_CBS.pdf>. Acesso em: 31 dez. 2026.", "CMS. **Are Pringles crisps? The Court of Appeal decides** (HMRC v Procter & Gamble UK [2009] EWCA Civ 407). 2009. Disponível em: <https://cms.law/en/gbr/legal-updates/are-pringles-crisps-the-court-of-appeal-decides>. Acesso em: 31 dez. 2026."],
 casos=[
  ("Meu cliente tem milhares de itens e nenhum foi revisto", "Recebemos o cadastro em planilha, aplicamos os filtros e devolvemos os itens de maior peso com o código certo e o dispositivo que o autoriza.", "Olá! Quero revisar o cClassTrib do cadastro de um cliente do meu escritório."),
  ("O sistema preencheu tudo com a regra geral", "Separamos o que tem direito a redução ou alíquota zero, calculamos quanto foi pago a mais e indicamos como corrigir as notas emitidas.", "Olá! O sistema do meu cliente classificou tudo na regra geral. Quero saber o que está errado."),
  ("Há um produto que ninguém sabe classificar", "Lemos composição, uso e descrição, comparamos com a lista da lei e entregamos a posição por escrito, com o ponto que ainda gera dúvida.", "Olá! Preciso de uma posição escrita sobre a classificação de um produto na CBS."),
 ],
 venda=dict(h="420 itens revistos no lugar de 3.000",
  abre="A revisão não precisa cobrir o cadastro para proteger o cliente. Precisa achar os itens que mudam o valor e deixar escrito por que cada redução existe. Fazemos essa parte, e o emissor de notas continua com a equipe do cliente:",
  faz=["conferência dos itens com redução e dos mais vendidos, com o dispositivo da lei ao lado;", "conta do que foi recolhido a mais ou a menos por item;", "regra para o cadastro de produtos novos, em uma página."],
  manda="Você envia o cadastro em planilha, com NCM, código atual e venda por item.",
  prazo=None, msg="Olá! Li o artigo sobre cClassTrib errado e quero revisar o cadastro de um cliente."),
 pitch="Conferimos os códigos dos itens que mais pesam e entregamos a revisão por escrito.",
 msg="Olá! Li o artigo sobre cClassTrib errado e quero revisar o cadastro de um cliente.",
 chamada="Informe o ramo do cliente, o número de itens ativos e o sistema que emite as notas.",
 faq=[
  ("A nota é rejeitada quando o cClassTrib está errado?", "Só em parte dos casos. A validação cruza campos: o código precisa existir na tabela, combinar com o CST e ser aceito naquele tipo de documento. Se você escolher um código válido e coerente, mas impróprio para o produto, a nota é autorizada. Por isso a ausência de rejeição não prova que a classificação está certa. Use as rejeições como primeira pista de cadastro mal preenchido e a conferência contra os anexos da lei como a verificação de verdade."),
  ("Quem responde pelo código errado, o cliente ou o contador?", "Perante o Fisco, responde o contribuinte que emitiu a nota. Entre cliente e escritório, depende do contrato: se a classificação dos itens está no escopo, o erro pode ser cobrado do escritório. Muitos contratos antigos falam em escrituração e nada dizem sobre cadastro. Convém escrever quem classifica o item novo, quem aprova e em que prazo o cliente informa composição e uso. Sem isso, a dúvida aparece justamente quando houver valor a pagar."),
  ("Posso usar a tabela que o fornecedor do sistema mandou?", "Pode, como ponto de partida. Tabelas prontas associam NCM a código, e isso funciona quando a lei lista o produto pela NCM. Falha quando a redução depende de outro dado, como registro sanitário, destinação ou quem compra. Também falha com NCM errada na origem. Pergunte ao fornecedor a data e a versão do informe técnico que ele usou e confira os itens com redução um a um, porque é neles que a associação automática mais erra."),
  ("De quanto em quanto tempo preciso revisar?", "Faça uma revisão completa dos itens com redução a cada nova versão da tabela oficial, que saiu várias vezes em 2026, e a cada mudança dos anexos. Para o restante, um exame trimestral dos itens novos costuma bastar. Monte um relatório com três linhas: itens criados no período, itens com código alterado e itens com redução sem o dispositivo anotado. Se as três estiverem em ordem, o cadastro continua confiável até a próxima versão."),
 ],
 fontes=[], leia=["cbs-e-ibs-na-nota-fiscal-campos-cst", "aliquota-reduzida-cbs-documentos-que-provam", "nota-fiscal-de-devolucao-cbs-ibs-icms"])
TEMA = "credito-e-nota-fiscal"
OUTROS_TEMAS = []
SUBTEMA = "nota-fiscal"
AREA = "consultoria-tributaria"
ANCORA = "cClassTrib errado: por onde começar a revisão"
CONVITE = ("Quer testar a classificação de um cliente? Envie os 20 itens que ele mais vende, e conferimos com você.", None)
CAPA = ("consult", lambda c: f'{c.doc(230, 140, 290, 390, 9)}{c.arrow(580, 330, 710, 330)}{c.coin(880, 330, 118, "200", fs=86)}')
