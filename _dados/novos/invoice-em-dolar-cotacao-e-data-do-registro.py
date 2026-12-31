# -*- coding: utf-8 -*-
ARTIGO = dict(slug="invoice-em-dolar-cotacao-e-data-do-registro", data="2027-01-14", chip=("consult", "Escritórios contábeis"), crumb="Invoice em dólar",
 title="Invoice em dólar: que cotação e que data usar no registro",
 h1="Invoice em dólar: que cotação e que data usar no registro contábil",
 desc="Registrar a invoice pelo valor que caiu no banco altera receita e imposto. Veja a conta de US$ 20 mil em três datas e a opção que só se faz em janeiro.",
 alt="Figura de um documento, uma seta e uma moeda",
 llms="registro contábil e fiscal de invoice em dólar: CPC 02 (R2), itens 21 a 29; MP 2.158-35/2001, art. 30 (variação cambial por liquidação ou competência); SC Cosit 84/2023 e 150/2026; exemplo de US$ 20 mil com taxas de 5,40, 5,50 e 5,55; diferença de imposto de R$ 489,60 por invoice no presumido; Boz et al. (2020).",
 curta="a receita entra pela cotação do dia em que o serviço foi prestado, e não pela do dia em que o dinheiro chegou. O que o câmbio muda depois disso é variação cambial, registrada em conta separada. Para o imposto, essa variação conta no recebimento, salvo opção pelo regime de competência feita em janeiro.",
 corpo="""
## Três cotações na mesma invoice
A empresa de software prestou o serviço em 15 de março, emitiu a invoice de US$ 20 mil no mesmo dia e recebeu em 20 de abril. O dólar mudou nas três consultas que o analista fez: na data do serviço, no fim do mês e no recebimento.

Ele lançou R$ 111 mil, o valor que o banco creditou. O saldo da conta fechou, e o balanço ficou errado. Que cotação vale para a receita, e onde entra a diferença? O dono da empresa encontra a parte dele em [exportação de serviços](/artigos/exportacao-de-servicos-cbs-ibs-iss/). Aqui está a do contador.

## Receita em uma conta, câmbio em outra
**Moeda funcional** é a do ambiente econômico em que a empresa opera, em geral o real. **Taxa à vista** é a cotação do dia. **Variação cambial** é o ganho ou a perda causado pela mudança dessa taxa entre o registro e o recebimento. **Liquidação** é o recebimento.

A norma contábil manda converter a operação pela taxa à vista da data em que ela acontece. Uma média do mês é aceita quando o câmbio não oscila muito (Comitê de Pronunciamentos Contábeis, 2010, itens 21 e 22). No fechamento, o que ainda está a receber é convertido pela taxa daquele dia (item 23). A diferença vai para o resultado (item 28).

O motivo é separar duas histórias. A receita mostra quanto a empresa vendeu. A variação mostra o que o câmbio fez com quem esperou para receber. Misturadas, um mês fraco com dólar em alta parece bom.

TAB|A mesma invoice em três datas|elaboração própria, com base em Comitê de Pronunciamentos Contábeis (2010). Taxas hipotéticas.
| Data | Fato | Taxa | Valor em R$ | Registro |
| 15 de março | Serviço prestado | 5,40 | 108.000 | Receita e contas a receber |
| 31 de março | Fechamento | 5,50 | 110.000 | Variação ativa de 2.000 |
| 20 de abril | Recebimento | 5,55 | 111.000 | Variação ativa de 1.000 e baixa |

## O imposto olha para outra data
Para o imposto de renda, a contribuição social, o PIS e a Cofins, a regra padrão considera a variação cambial na liquidação da operação. A empresa pode optar pela competência, e aí o fechamento de cada mês já conta. A escolha vale para o ano inteiro e deve ser feita em janeiro (Brasil, 2001, art. 30).

No exemplo, com a regra padrão, os R$ 2 mil de março ficam no balanço e entram no imposto só em abril, junto com os R$ 1 mil. Quem usa essa regra precisa de um controle por invoice, porque o balanço e o imposto andam em datas distintas.

Veja o efeito no lucro presumido de uma prestadora que não atinge o adicional. A receita de R$ 108 mil, com presunção de 32% e alíquotas de 15% e 9%, gera R$ 8.294,40. A variação de R$ 3 mil é somada por inteiro à base e gera R$ 720. Total: R$ 9.014,40.

Se tudo fosse lançado como receita de R$ 111 mil, a conta daria R$ 8.524,80.

GRAF|Gráfico 1 – IRPJ e CSLL da invoice, conforme o registro|Lucro presumido, sem adicional, em R$|elaboração própria, com base em Brasil (1995; 2001)
: Receita e variação separadas = 9014.4 | R$ 9.014,40 | *
: Tudo como receita = 8524.8 | R$ 8.524,80

AD

São R$ 489,60 a menos por invoice, e R$ 5.875,20 em doze meses iguais. O registro pelo valor do banco parece neutro, mas deixa imposto em aberto. O sentido se inverte se o dólar cair. Com recebimento a 5,30, entrariam R$ 106 mil. A receita continua em R$ 108 mil, e a perda de R$ 2 mil não reduz a base do presumido, que parte da receita. No lucro real, a perda é despesa.

A premissa mais importante é o prazo. Com recebimento no mesmo dia, as três taxas são uma só, e o problema desaparece.

## Compra ou venda, abertura ou fechamento?
A Receita respondeu para exportação de mercadorias: usa-se a taxa de compra, do boletim de abertura do Banco Central, na data do embarque (Receita Federal do Brasil, 2023). A resposta não tratou de serviços. Aplicar o mesmo critério a serviço é razoável, porque quem tem dólar a receber vai vendê-lo ao banco, que paga a taxa de compra. Mas é uma leitura nossa, e a política deve estar escrita.

A escolha entre compra e venda parece detalhe, mas se repete em toda invoice. Com diferença de um centavo entre as duas taxas, US$ 20 mil mudam em R$ 200. O valor é pequeno, e o problema maior é a falta de padrão: um mês com taxa de compra e outro com taxa de venda impede que o fiscal, ou o próximo contador, refaça a conta.

Outra solução de consulta, de 2026, esclareceu que a variação cambial de serviço ao exterior não obriga a empresa a ir para o lucro real, embora entre na conta do limite de R$ 78 milhões (Receita Federal do Brasil, 2026).

Há ainda o adiantamento. Quando o cliente paga antes, a norma contábil fixa a taxa na data do pagamento, e a parte já recebida não sofre nova variação. E a plataforma que retém comissão exige registrar o valor cheio, com a taxa dela como despesa, assunto do texto sobre [receita de plataformas do exterior](/artigos/receita-do-youtube-e-plataformas-do-exterior-imposto/).

Um estudo do Fundo Monetário Internacional reuniu dados de mais de cem países e mostrou que o dólar é usado em faturas muito além do comércio com os Estados Unidos (Boz *et al.*, 2020). Isso explica por que o cliente cobra em dólar até de comprador europeu. O estudo trata sobretudo de mercadorias, e a prática em serviços pode ser diferente. Para o registro, a moeda da invoice é a que manda, seja qual for o país.

## O que decidir em janeiro
A receita usa a taxa da data do serviço. O câmbio posterior tem conta própria. Escreva uma política de uma página com quatro itens: fonte da cotação, tipo de taxa, data do fato e regime da variação para o imposto.

Até o fim de janeiro, decida com o cliente se mantém a regra da liquidação ou opta pela competência, e registre o motivo. Quem recebe em até 30 dias costuma ficar bem com a primeira. Quem tem contratos longos deve simular as duas.

Guarde por invoice o contrato, a prova da data do serviço, o contrato de câmbio e a tela da cotação. Se o sócio retira o dinheiro logo depois do recebimento, use a [ficha de lucros por sócio](/artigos/lucro-acima-de-50-mil-no-mes-controle-por-socio/). O estudo de receita em moeda estrangeira está entre os mais de 200 serviços da área [para contadores](/para-contadores/).
""",
 refs=["BOZ, E. *et al.* **Patterns in invoicing currency in global trade**. Washington, DC: International Monetary Fund, 2020. (IMF Working Paper, 20/126). Disponível em: <https://www.imf.org/en/Publications/WP/Issues/2020/07/17/Patterns-in-Invoicing-Currency-in-Global-Trade-49574>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei nº 9.249, de 26 de dezembro de 1995**. Imposto de renda das pessoas jurídicas e CSLL. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l9249.htm>. Acesso em: 31 dez. 2026.", "BRASIL. **Medida Provisória nº 2.158-35, de 24 de agosto de 2001**. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/mpv/2158-35.htm>. Acesso em: 31 dez. 2026.", "COMITÊ DE PRONUNCIAMENTOS CONTÁBEIS. **CPC 02 (R2)**: efeitos das mudanças nas taxas de câmbio e conversão de demonstrações contábeis. 2010. Disponível em: <https://conteudo.cvm.gov.br/cvm_institucional/export/sites/cvm/menu/regulados/normascontabeis/cpc/CPC_02_R2_rev_13.pdf>. Acesso em: 31 dez. 2026.", "RECEITA FEDERAL DO BRASIL. **Solução de Consulta Cosit nº 84, de 12 de abril de 2023**. Receita de exportação e variação cambial. Disponível em: <https://www.normaslegais.com.br/legislacao/solucao-de-consulta-cosit-84-2023.htm>. Acesso em: 31 dez. 2026.", "RECEITA FEDERAL DO BRASIL. **Solução de Consulta Cosit nº 150, de 14 de agosto de 2026**. Variação cambial de serviços ao exterior. Disponível em: <https://www.normaslegais.com.br/legislacao/solucao-de-consulta-cosit-150-2026.htm>. Acesso em: 31 dez. 2026."],
 casos=[("O escritório registra pelo valor do banco", "Refazemos as invoices do ano com a data correta, separamos a variação cambial de cada uma e calculamos a diferença de imposto.", "Olá! Sou contador e quero corrigir o registro das invoices em dólar de um cliente."),
  ("O cliente tem contratos longos em dólar", "Comparamos o imposto por liquidação e por competência, com três hipóteses de câmbio e o prazo real de recebimento, antes da opção de janeiro.", "Olá! Sou contador e quero simular a variação cambial de um cliente que exporta serviços."),
  ("Atendo vários prestadores que recebem do exterior", "Montamos a política de cotação, a planilha por invoice e o roteiro de documentos para a equipe usar com todos.", "Olá! Sou contador e atendo vários clientes que recebem em moeda estrangeira.")],
 venda=dict(h="R$ 489,60 por invoice ficaram fora do imposto",
  abre="O lançamento pelo crédito do banco fecha a conciliação e abre uma diferença que se repete todo mês. Em um ano de invoices iguais, são R$ 5.875,20. Uma política escrita e uma planilha resolvem, e a opção de janeiro pode ser decidida com números. Nós preparamos isso com você:",
  faz=["política de cotação e de data, com fundamento para serviço, mercadoria e adiantamento;", "planilha por invoice, com receita, variação do mês e variação na liquidação;", "simulação da opção anual entre liquidação e competência, com hipóteses de câmbio."],
  manda="Você envia as invoices, os contratos de câmbio e o razão de clientes no exterior.",
  prazo="A opção pela competência da variação cambial é feita em janeiro e vale para o ano inteiro.", msg="Olá! Sou contador, li o artigo sobre invoice em dólar e quero revisar o registro de um cliente."),
 pitch="Organizamos a cotação, a data e a variação cambial das invoices da sua carteira.",
 msg="Olá! Sou contador, li o artigo sobre invoice em dólar e quero revisar o registro de um cliente.",
 chamada="Informe o regime do cliente, o número de invoices por mês e o prazo médio de recebimento.",
 faq=[("Posso usar a cotação média do mês?", "A norma contábil aceita a média da semana ou do mês para as operações do período, desde que o câmbio não tenha variado muito. A empresa com dezenas de invoices pequenas ganha tempo com isso. Para poucas invoices de valor alto, use a taxa do dia. A escolha deve ser igual em todos os meses e constar da política. Para o imposto, tenha mais cautela: as respostas da Receita que consultamos usam a taxa de uma data determinada, e a média pode gerar diferença a explicar."),
  ("Dinheiro mantido em conta no exterior tem variação?", "Tem. O saldo em moeda estrangeira da empresa é um item que se converte no fechamento, e a variação vai para o resultado. A liquidação da invoice acontece quando o cliente paga, mesmo que a empresa deixe o valor lá fora. A partir daí, a variação é da conta bancária. Separe as duas etapas: contas a receber até o pagamento, banco no exterior depois. Se a empresa usa a conta para pagar fornecedores, registre cada saída pela taxa do dia em que aconteceu."),
  ("Esqueci de optar em janeiro. O que acontece?", "Fica valendo a regra padrão, que considera a variação cambial na liquidação. A lei admite mudança durante o ano só em caso de oscilação elevada do câmbio, reconhecida em ato do governo. Portanto, sem opção, mantenha o controle por invoice e deixe a variação não realizada fora do imposto até o recebimento. Aproveite para preparar os números do ano seguinte. Um lembrete no calendário fiscal, na segunda quinzena de janeiro, para todos os clientes com contrato em moeda estrangeira, evita que a escolha passe em branco."),
  ("A nota fiscal deve sair em reais por qual cotação?", "A nota de serviço é emitida em reais, e o valor deve ser coerente com a taxa da data do fato usada na contabilidade. Alguns sistemas municipais pedem a informação da moeda e do câmbio. Emita na data da prestação sempre que possível, porque nota emitida só depois do recebimento leva a cotações diferentes entre documento e balanço. Se houver diferença, guarde a memória que liga nota, invoice e contrato de câmbio. A partir de 2027, confira também o preenchimento dos campos de exportação para IBS e CBS.")],
 fontes=[], leia=["lucro-acima-de-50-mil-no-mes-controle-por-socio", "exportacao-de-servicos-cbs-ibs-iss", "receita-do-youtube-e-plataformas-do-exterior-imposto"])
TEMA = "comercio-exterior"
OUTROS_TEMAS = ["contabilidade-e-resultados"]
SUBTEMA = "exportar-e-receber"
AREA = "consultoria-tributaria"
ANCORA = "Invoice em dólar: cotação e data do registro"
CONVITE = ("Seu cliente recebe em dólar? Envie uma invoice e o comprovante de câmbio, e mostramos o registro.", None)
CAPA = ("consult", lambda c: f'{c.doc(230, 140, 290, 390, 9)}{c.arrow(580, 330, 710, 330)}{c.coin(880, 330, 118, "US$", fs=120)}')
