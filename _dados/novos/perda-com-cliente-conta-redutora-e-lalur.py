# -*- coding: utf-8 -*-
ARTIGO = dict(slug="perda-com-cliente-conta-redutora-e-lalur", data="2027-01-08", chip=("consult", "Escritórios contábeis"), crumb="Perda com cliente e e-Lalur",
 title="Perda com cliente: conta redutora e ajuste no e-Lalur",
 h1="Perda com cliente: a estimativa do balanço e o ajuste que falta no e-Lalur",
 desc="Estimar R$ 40 mil de perda e deduzir R$ 40 mil é o erro comum. Veja a tabela por idade, a adição, a exclusão e o saldo da Parte B.",
 alt="Lista de clientes por atraso ao lado de duas folhas, uma contábil e uma fiscal",
 llms="perda estimada com clientes: CPC 48 (5.5.15 e 5.5.17) e NBC TG 1001 (11.10 e 11.11) na contabilidade; adição da estimativa e exclusão da reversão no lucro real (Receita Federal, perguntas 92 e 109 a 113); Lei 9.430/1996, arts. 9º a 12; exemplo com estimativa de R$ 40 mil, perda fiscal de R$ 25 mil e diferença temporária de R$ 15 mil.",
 curta="a contabilidade registra a perda provável assim que a venda a prazo existe, em conta que reduz clientes. O imposto só aceita a perda depois de cumprir valor, atraso e cobrança. No lucro real, a estimativa é adicionada na Parte A do e-Lalur, a perda aceita é excluída, e o saldo fica controlado na Parte B até a diferença desaparecer.",
 corpo="""
## Duas perdas para o mesmo cliente
O auditor pergunta quanto a empresa espera não receber. O fiscal pergunta quanto a lei já deixa abater. São perguntas diferentes, com respostas em datas diferentes, e muitos balancetes trazem um número só para as duas.

O caso mais comum é este: a empresa do lucro real estima R$ 40 mil de perda, lança a despesa e apura o imposto sobre o lucro já reduzido. Meses depois, um cliente realmente se torna perda dedutível, e o escritório abate de novo. O lançamento contábil estava certo nas duas vezes. Faltou o ajuste fiscal.

## A linguagem dos dois livros
**Perda estimada** é o valor que a empresa espera não receber, calculado antes de a perda acontecer. Fica em conta redutora, ao lado de clientes. **Perda dedutível** é a que cumpre a Lei nº 9.430. **Adição** e **exclusão** são os ajustes que transformam o lucro contábil em lucro real, feitos na Parte A do e-Lalur. A **Parte B** guarda os valores que voltarão em períodos futuros.

**Diferença temporária** é a distância entre as duas medidas, que se desfaz com o tempo.

## Primeiro livro: quanto a empresa espera perder
A norma atual pede que a empresa registre a perda esperada, mesmo antes de o atraso aparecer. Para clientes de venda comum, sem financiamento relevante, a estimativa cobre toda a vida do crédito desde o primeiro dia (CPC, 2026, item 5.5.15). Ela considera histórico, situação atual e previsão razoável (item 5.5.17). A norma das pequenas empresas também pede a conta retificadora (CFC, 2021, itens 11.10 e 11.11).

Na prática, use uma tabela por idade. Pegue as vendas de dois anos, veja quanto de cada faixa deixou de ser pago e aplique o percentual ao saldo de hoje.

TAB|Clientes por idade e perda estimada em dezembro|cálculo próprio, com percentuais de exemplo tirados do histórico da empresa.
| Situação do título | Saldo | Perda histórica | Estimativa |
| A vencer | R$ 700 mil | 1% | R$ 7 mil |
| Vencido até 60 dias | R$ 150 mil | 4% | R$ 6 mil |
| De 61 a 180 dias | R$ 100 mil | 12% | R$ 12 mil |
| Acima de 180 dias | R$ 50 mil | 30% | R$ 15 mil |
=| Total | R$ 1 milhão | | R$ 40 mil |

O primeiro percentual surpreende: há perda em título que ainda não venceu. Ela é pequena e realista, porque sempre alguém deixa de pagar. O lançamento é débito em despesa com perda estimada e crédito na conta redutora, por R$ 40 mil, ou só pela diferença se já houver saldo.

## Segundo livro: quanto o imposto aceita
A Receita manda adicionar a provisão ao lucro e excluir quando ela for revertida (Receita Federal do Brasil, 2024, pergunta 92). O que se deduz é a perda que cumpre os requisitos de valor, atraso e cobrança. O texto sobre [cliente que não pagou](/artigos/cliente-nao-pagou-imposto-da-venda-recuperar/) traz as faixas e o que provar em cada uma.

No exemplo, dois títulos vencidos há mais de seis meses, de R$ 12 mil e R$ 13 mil, cabem na faixa de até R$ 15 mil por operação, sem ação judicial (Brasil, 1996, art. 9º, § 7º). A perda fiscal é de **R$ 25 mil**.

O registro que deixa rastro tem dois passos. Reverta R$ 25 mil da estimativa e lance R$ 25 mil como perda, creditando clientes. O resultado contábil não muda, e o e-Lalur ganha uma adição de R$ 40 mil, uma exclusão de R$ 25 mil pela reversão e um saldo de R$ 15 mil na Parte B.

## O preço de cada esquecimento
Suponha lucro de R$ 500 mil antes da estimativa e alíquota somada de 34%. Com a despesa de R$ 40 mil, o lucro contábil é de R$ 460 mil. O lucro real correto é 460 + 40 − 25 = R$ 475 mil, com R$ 161.500 de IRPJ e CSLL.

GRAF|Gráfico 1 – Abater duas vezes é o erro mais caro|Diferença em relação ao imposto correto, em R$|cálculo próprio, com o exemplo do texto e alíquota de 34%
: Deduziu a estimativa inteira = 5100 | R$ 5.100 a menos
: Adicionou e esqueceu a exclusão = 8500 | R$ 8.500 a mais
: Deduziu a estimativa e depois a perda = 13600 | R$ 13.600 a menos | *

AD

O segundo erro não gera multa e, por isso, ninguém avisa: a empresa pagou R$ 8.500 que não devia. O primeiro e o terceiro deixam imposto em aberto, com juros e risco de autuação. A Parte B é o que permite provar o caminho de cada real.

Os R$ 15 mil restantes geram R$ 5.100 de imposto diferido no ativo, se houver expectativa de lucro futuro para usá-lo. Uma empresa com prejuízos seguidos precisa pensar duas vezes antes de registrar esse valor.

## O que desfaz o ajuste
Três eventos mudam a conta depois do fechamento:

- **o cliente paga:** o valor recuperado entra no lucro real (Brasil, 1996, art. 12), e a estimativa correspondente é revertida;
- **a empresa desiste da ação antes de cinco anos:** a perda deduzida volta para a base (art. 10, § 1º);
- **a estimativa muda:** em junho, com outra tabela, só a diferença passa pelo resultado e pela Parte A.

A premissa mais sensível é o percentual da última faixa. Se a perda acima de 180 dias for de 60%, em vez de 30%, a estimativa sobe para R$ 55 mil, e o saldo da Parte B, para R$ 30 mil. O imposto a pagar continua o mesmo, porque a adição anula a despesa. O lucro distribuível é que diminui.

## E quem está no Simples ou no presumido?
Nesses regimes, a perda não reduz o imposto, e o e-Lalur não existe. A estimativa continua útil: um balanço que mostra R$ 1 milhão a receber, quando R$ 40 mil não virão, engana o sócio na distribuição de lucro e o banco na análise. A objeção de que "dá trabalho" se responde com a tabela acima, que tem quatro linhas.

Uma pesquisa com empresas brasileiras de energia, na adoção da norma, não encontrou impacto significativo no resultado e notou que nem todas divulgaram os critérios (Alves et al., 2020). O setor tem perfil próprio, com muitos consumidores e contas pequenas, então o resultado não vale para uma distribuidora com vinte clientes. O segundo achado, sim: sem critério escrito, ninguém consegue refazer a conta.

Nos Estados Unidos, a lei também separa os livros. O imposto só aceita a dívida que perdeu valor, no todo ou em parte, e a reserva por estimativa deixou de ser dedutível para a maioria das empresas em 1986 (Estados Unidos, 2026). A distância entre estimar e deduzir, portanto, não é uma invenção brasileira.

## A rotina que evita o problema
Contabilidade estima, imposto espera, e a Parte B liga os dois. Com critério escrito e revisão trimestral, o ajuste leva minutos.

Abra a Parte B dos clientes do lucro real e compare o saldo com a conta redutora. Se forem diferentes, há um ajuste esquecido, e o prazo para recuperar o que foi pago a mais é de cinco anos. Títulos vencidos que ainda têm chance pedem cobrança documentada, com [notificação](/artigos/cliente-nao-pagou-como-cobrar-notificacao-extrajudicial/) ou [protesto](/artigos/nota-fiscal-pode-ser-protestada-duplicata/). A Soléo Consultoria Empresarial prepara a prova da cobrança e revisa os casos com o escritório, na área [para contadores](/para-contadores/).
""",
 refs=["ALVES, A. T. A. da R. B. A.; BORDIN, M. P. R.; GONZALES, A.; SANTOS, F. de A. O impacto da adoção do IFRS 9 (CPC 48) nas perdas esperadas em crédito de liquidação duvidosa (PECLD) nas empresas brasileiras do setor de energia elétrica. **Revista Ambiente Contábil**, v. 12, n. 1, 2020. Resumo. Disponível em: <https://periodicos.ufrn.br/ambiente/article/view/19616>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei nº 9.430, de 27 de dezembro de 1996**. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l9430.htm>. Acesso em: 31 dez. 2026.", "CFC. CONSELHO FEDERAL DE CONTABILIDADE. **NBC TG 1001, de 18 de novembro de 2021**. Contabilidade para pequenas empresas. Disponível em: <https://www.normaslegais.com.br/legislacao/nbc-tg-1001-2021.htm>. Acesso em: 31 dez. 2026.", "CPC. COMITÊ DE PRONUNCIAMENTOS CONTÁBEIS. **Pronunciamento Técnico CPC 48**: instrumentos financeiros. Revisão 17. Brasília, DF. Disponível em: <https://conteudo.cvm.gov.br/cvm_institucional/export/sites/cvm/menu/regulados/normascontabeis/cpc/CPC_48_Rev_17.pdf>. Acesso em: 31 dez. 2026.", "ESTADOS UNIDOS. **26 U.S. Code § 166**: bad debts. Cornell Law School, Legal Information Institute. Disponível em: <https://www.law.cornell.edu/uscode/text/26/166>. Acesso em: 31 dez. 2026.", "RECEITA FEDERAL DO BRASIL. **Perguntas e respostas da pessoa jurídica 2024**. Brasília, DF, 2024. Disponível em: <https://www.gov.br/receitafederal/pt-br/centrais-de-conteudo/publicacoes/perguntas-e-respostas/ecf/2024-perguntas-e-respostas-da-pessoa-juridica.pdf>. Acesso em: 31 dez. 2026."],
 casos=[
  ("A estimativa foi deduzida sem ajuste", "Refazemos a apuração dos períodos abertos, medimos a diferença e indicamos a forma de corrigir antes de uma eventual fiscalização.", "Olá! Um cliente deduziu a perda estimada sem adicionar no Lalur e quero corrigir."),
  ("Há perdas antigas que ninguém excluiu", "Conferimos valor, atraso e prova de cobrança de cada título e calculamos o que ainda pode ser recuperado nos cinco anos.", "Olá! Quero verificar perdas com clientes que não foram deduzidas no lucro real."),
  ("Faltam provas de cobrança", "Organizamos a cobrança dos títulos em aberto, com notificação, protesto ou ação, conforme a faixa de valor que a lei exige.", "Olá! Preciso documentar a cobrança de clientes para deduzir a perda."),
 ],
 venda=dict(h="R$ 8.500 pagos a mais por uma exclusão esquecida",
  abre="No exemplo, eram dois títulos pequenos. Em uma carteira com centenas de clientes, a mesma falha se repete todos os anos sem que ninguém reclame. Cruzamos a conta redutora com a Parte B e mostramos onde está a diferença:",
  faz=["lista dos títulos que já cumprem a lei e dos que ainda faltam;", "cálculo do imposto pago a mais ou a menos, por período;", "cobrança documentada dos títulos que dependem de prova para a dedução."],
  manda="Você envia a posição de clientes por vencimento, a Parte B do e-Lalur e o balancete.",
  prazo=None, msg="Olá! Li o artigo sobre perda com clientes e e-Lalur e quero revisar um cliente."),
 pitch="Cruzamos a conta redutora com o e-Lalur e achamos o ajuste que falta.",
 msg="Olá! Li o artigo sobre perda com clientes e e-Lalur e quero revisar um cliente.",
 chamada="Informe o saldo de clientes, a perda estimada no balanço e o que foi adicionado no último ano.",
 faq=[
  ("A estimativa pode ser um percentual único sobre as vendas?", "Pode servir como ponto de partida em empresa muito pequena, com clientes parecidos e pouca inadimplência. O problema é que ele não reage quando os atrasos aumentam. A tabela por idade usa os mesmos dados e mostra a piora no mês em que ela começa. Se a empresa tem poucos clientes grandes, nenhum percentual funciona bem, e o melhor é analisar cada um: situação, garantia, acordo e chance de receber. Escreva o critério escolhido nas notas explicativas."),
  ("Protesto substitui a ação judicial para deduzir a perda?", "Para os valores em que a lei exige ação, o artigo 9º-A da Lei nº 9.430 permite trocar a providência judicial pelo protesto, e o credor arca com as despesas (Brasil, 1996). O prazo de atraso continua valendo. Guarde a certidão do protesto e mantenha a cobrança ativa, porque a desistência pode desfazer a dedução. Para títulos pequenos, a lei já dispensa a ação, e o protesto entra como forma de receber, não como requisito fiscal."),
  ("O que fazer com o cliente que é empresa do mesmo dono?", "A perda com empresa controlada, coligada ou com sócio e parentes próximos não é dedutível, mesmo com atraso longo e cobrança provada. Na contabilidade, a estimativa continua obrigatória se o recebimento for duvidoso. O ajuste no e-Lalur, nesse caso, é uma adição que nunca será excluída, chamada de permanente. Separe esses títulos em conta própria e revise se a operação era venda ou empréstimo entre empresas, porque o tratamento muda bastante."),
  ("Se o cliente voltar a pagar em parcelas, como fica?", "Cada parcela recebida entra no lucro real, até o limite do que foi deduzido. Se houve acordo homologado pela Justiça, a lei manda devolver à base a soma do que foi recebido com o saldo renegociado. Na contabilidade, registre o novo crédito e refaça a estimativa com o histórico do próprio cliente, que já falhou uma vez. Ele não volta para a faixa de 1% só porque assinou um papel novo. Guarde o acordo junto da memória de cálculo."),
 ],
 fontes=[], leia=["cliente-nao-pagou-imposto-da-venda-recuperar", "duplicata-descontada-juros-iof-recompra-lancamento", "nota-fiscal-pode-ser-protestada-duplicata"])
TEMA = "contabilidade-e-resultados"
OUTROS_TEMAS = ["simples-nacional-e-regimes"]
SUBTEMA = "balanco-e-demonstracoes"
AREA = "contabilidade-consultiva-e-financas"
ANCORA = "Perda com cliente e e-Lalur"
CONVITE = ("A conta redutora bate com a Parte B? Envie os dois saldos, e mostramos o ajuste que falta.", None)
CAPA = ("consult", lambda c: f'{c.doc(190, 140, 260, 360, 8)}{c.coin(590, 320, 90, "40", fs=84)}{c.arrow(700, 320, 790, 320)}{c.coin(890, 320, 90, "25", fill="url(#cream)", fs=84)}')
