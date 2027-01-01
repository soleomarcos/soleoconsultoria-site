# -*- coding: utf-8 -*-
# contas: mapa_mil/B081/contas.py, A7. Serviços, presunção de 32%, receita de R$ 600 mil no trimestre; adicional de IRPJ de R$ 13.200 fora da DCTFWeb; 20% de mora; Selic de 13,75% em 12 meses; ofício 75%, metade com pagamento no prazo de defesa
ARTIGO = dict(slug="malha-fiscal-pessoa-juridica-o-que-a-receita-cruza", data="2027-02-26", chip=("consult", "Fiscalização"), crumb="Malha da empresa",
 title="Malha fiscal da pessoa jurídica: o que a Receita cruza",
 h1="Como a Receita encontra divergência nas declarações da empresa?",
 desc="Veja que campos da ECF, da EFD e da DCTFWeb são comparados, como ler o demonstrativo e quanto custa corrigir antes ou depois do auto de infração.",
 alt="Duas declarações lado a lado com um valor diferente destacado",
 llms="Malha fiscal da PJ (parâmetro 10.002): compara IRPJ e CSLL a pagar na ECF (registros P300 e P500) com o maior valor entre DCTF e DCOMP, por trimestre. Outra operação compara PIS/Cofins da EFD-Contribuições com a DCTF. 2026: 29.061 avisos de IRPJ/CSLL. Diferença de R$ 13.200 após 12 meses: R$ 17.655 se corrigida no prazo do aviso, R$ 24.915 em auto com multa de 75%, R$ 19.965 se o auto for pago no prazo de defesa.",
 curta="comparando o que a própria empresa escreveu em declarações diferentes. Se a ECF mostra imposto a pagar de R$ 59 mil e a DCTFWeb confessa R$ 46 mil, o sistema aponta R$ 13 mil. O aviso chega pela caixa postal do e-CAC com prazo para corrigir; depois dele vem o auto, com multa de 75%.",
 corpo="""
## Um número em um lugar, outro número no outro
Uma empresa de engenharia fechou o trimestre, pagou o imposto e seguiu em frente. Dezoito meses depois, aparece no e-CAC a mensagem "Aviso malha fiscal PJ". A contadora jura que tudo foi declarado. De fato foi, com valores diferentes em duas declarações.

Que comparações a Receita faz, e como corrigir antes de virar auto? As perguntas interessam a quem está no lucro presumido ou no real. Em junho de 2026, só a operação de IRPJ e CSLL avisou 29.061 empresas, com R$ 4,91 bilhões em diferenças (Receita Federal do Brasil, 2026b).

## Quem calcula, quem confessa e quem paga
Malha fiscal é a conferência automática entre declarações. Ela não é fiscalização: nenhum auditor visitou a empresa, e ninguém pediu documentos.

Três papéis ajudam a entendê-la. A ECF *calcula*: demonstra como a receita virou IRPJ e CSLL. A DCTFWeb *confessa*: lista os débitos que a empresa reconhece dever. Desde os fatos de 2025, ela recebe também IRPJ, CSLL, PIS e Cofins, por um módulo de inclusão (Receita Federal do Brasil, 2024, arts. 8º e 9º). O DARF *paga*.

Os três deveriam ter o mesmo valor. Quando o cálculo é maior do que a confissão, sobra um imposto que a empresa apurou e não reconheceu. Sem confissão, a Receita não pode cobrar direto. Precisa lançar, isto é, fazer o auto, e é aí que entra a multa de 75% (Brasil, 1996, art. 44, I). Essa diferença explica por que o aviso existe: ele dá a chance de confessar antes do auto.

## O que o sistema compara
TAB|Cruzamentos de declarações da pessoa jurídica|elaboração própria, com base em Receita Federal do Brasil (2026a; 2026c).
| Um lado | Outro lado | O que a diferença costuma ser |
| IRPJ a pagar na ECF (P300) | DCTF ou DCOMP, o maior | Adicional de 10% esquecido |
| CSLL a pagar na ECF (P500) | DCTF ou DCOMP, o maior | Valor provisório nunca corrigido |
| Receita do IRPJ (P200) | Receita da CSLL (P400) | Presunção lançada em um só |
| Receita do resultado (P150) | Receitas do presumido (P200 e P400) | Venda fora da base |
| Meses da ECF | Meses de opção pelo Simples | Período errado após exclusão |
| PIS e Cofins da EFD-Contribuições | DCTF | Apuração retificada sem retificar o débito |

A palavra "maior", nas duas primeiras linhas, tem efeito prático. O sistema pega o maior valor entre o declarado na DCTF e o compensado em DCOMP, e não a soma. Quem pagou uma parte e compensou a outra, sem declarar o total na DCTF, aparece com diferença que talvez não exista. A última coluna da Tabela 1 traz causas prováveis, na nossa leitura; o manual aponta o campo, e não o motivo.

Os cruzamentos de receita trazem a pergunta mais séria. O manual pede que a empresa verifique se houve omissão. Ali, corrigir pode significar pagar mais do que o aviso informa.

AD

## De onde saíram os R$ 13.200
A empresa de engenharia faturou R$ 600 mil no trimestre. No lucro presumido, 32% da receita de serviços é tratada como lucro: R$ 192 mil. O IRPJ é de 15%, R$ 28.800. Sobre o que passa de R$ 60 mil no trimestre há um adicional de 10%, R$ 13.200. A CSLL, de 9%, soma R$ 17.280. Total: R$ 59.280.

A ECF trouxe os R$ 59.280. A DCTFWeb foi enviada com R$ 46.080, sem o adicional. Um ano depois do vencimento, com Selic de 13,75%, os juros são de R$ 1.815.

GRAF|Gráfico 1 – Quanto custa a mesma diferença de R$ 13.200, conforme o momento, em R$|Doze meses após o vencimento, Selic de 13,75%|elaboração própria, com Brasil (1991, art. 6º; 1996, arts. 44 e 61).
: Corrigida no prazo do aviso = 17655 | 17.655 | *
: Auto pago no prazo de defesa = 19965 | 19.965
: Auto com multa cheia = 24915 | 24.915

No prazo do aviso, soma-se multa de atraso de 20%, R$ 2.640. No auto, a multa é de R$ 9.900, ou R$ 4.950 se a empresa pagar dentro do prazo de defesa. Responder ao aviso economiza R$ 7.260 em relação ao auto cheio, 55% do imposto em discussão.

E se o erro estivesse na ECF? Suponha que a receita correta fosse R$ 456 mil, com imposto de R$ 43.612,80, e que a nota de um contrato cancelado tivesse entrado na ECF e ficado fora da DCTFWeb. A confissão, então, estaria mais perto da verdade do que o cálculo. Pagar os R$ 13.200 seria pagar imposto sobre venda que não houve. O caminho passa a ser retificar a ECF, com a prova do cancelamento.

Esse é o ponto em que a conclusão se inverte. O aviso mostra uma diferença, e cabe à empresa descobrir qual lado está certo.

## Quantas empresas resolvem antes do auto
Na edição anterior da operação de PIS e Cofins, 75% das 3.062 empresas avisadas regularizaram, sem penalidade (Receita Federal do Brasil, 2026c). Na de IRPJ e CSLL de 2025, 15.999 das 28.443 foram autuadas, o que deixa 43,8% fora do auto (Receita Federal do Brasil, 2026b). A Receita não explica a distância entre os resultados. Uma hipótese é o tamanho: a operação menor pode reunir empresas com mais estrutura.

No Equador, o fisco avisou empresas que haviam declarado receita menor do que a informada por terceiros. A maioria não respondeu. As que corrigiram a receita aumentaram também os custos, em 96 centavos para cada dólar (Carrillo; Pomeranz; Singhal, 2017, lido por resumo). O imposto quase não subiu. O resultado mostra o que tende a vir depois: quem ajusta a receita e sobe a despesa junto atrai nova pergunta, agora sobre a despesa.

Há limites para corrigir. A DCTFWeb retificadora não produz efeito se reduzir débito já enviado à PGFN ou alterar tributo de fiscalização iniciada (Receita Federal do Brasil, 2024, art. 13, § 2º). O direito de retificar acaba em cinco anos.

Em 2025, a malha digital trabalhou com mais de 20 indícios e enviou 101,5 mil comunicados a pessoas e empresas (Receita Federal do Brasil, 2026d). A lista completa não é publicada.

## Como responder em uma semana
A Receita encontra a divergência porque a empresa a declarou. Corrigir antes do auto depende de saber qual declaração está errada.

Siga a ordem do demonstrativo. Baixe os anexos da mensagem e anote o prazo. Separe por trimestre a ECF, o recibo da DCTFWeb, as compensações e os DARFs. Ache a causa: adicional, compensação não declarada, código errado, receita a mais ou a menos. Depois retifique o lado errado e pague a diferença com os acréscimos. Se foi só o código do DARF, peça a correção do documento, sem pagar de novo.

Para não voltar à lista, faça a mesma comparação antes de transmitir a ECF de julho. Compensou parte do imposto? Confira o [PER/DCOMP](/artigos/per-dcomp-compensacao-de-tributos-federais/) do período. A diferença está na receita? Comece pelos [depósitos sem nota](/artigos/deposito-em-conta-sem-nota-omissao-de-receita/). Está na escrituração? Veja [quem entrega cada SPED](/artigos/sped-fiscal-e-contabil-quem-e-obrigado-a-entregar/).
""",
 graficos=[], refs=["BRASIL. **Lei nº 8.218, de 29 de agosto de 1991**. Dispõe sobre impostos e contribuições federais. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l8218.htm>. Acesso em: 1º jan. 2027.", "BRASIL. **Lei nº 9.430, de 27 de dezembro de 1996**. Dispõe sobre a legislação tributária federal. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l9430compilada.htm>. Acesso em: 1º jan. 2027.", "CARRILLO, P.; POMERANZ, D.; SINGHAL, M. Dodging the taxman: firm misreporting and limits to tax enforcement. **American Economic Journal: Applied Economics**, v. 9, n. 2, p. 144-164, 2017. Resumo disponível em: <https://econpapers.repec.org/RePEc:aea:aejapp:v:9:y:2017:i:2:p:144-64>. Acesso em: 1º jan. 2027.", "RECEITA FEDERAL DO BRASIL. **Instrução Normativa RFB nº 2.237, de 4 de dezembro de 2024**. Dispõe sobre a DCTFWeb. Brasília, DF, 2024. Disponível em: <https://www.normasbrasil.com.br/norma/instrucao-normativa-2237-2024_469863.html>. Acesso em: 1º jan. 2027.", "RECEITA FEDERAL DO BRASIL. **Malha Fiscal Digital**: orientações do parâmetro 10.002, lucro presumido. Brasília, DF, 2026a. Disponível em: <https://www.gov.br/receitafederal/pt-br/assuntos/orientacao-tributaria/declaracoes-e-demonstrativos/revisao-de-declaracao-malha/orientacoes-adicionais-10-002.pdf>. Acesso em: 1º jan. 2027.", "RECEITA FEDERAL DO BRASIL. **Receita Federal inicia nova edição da ação de conformidade Insuficiência de Declaração e Recolhimento de IRPJ/CSLL**. Brasília, DF, 3 jun. 2026b. Disponível em: <https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/junho/receita-federal-inicia-nova-edicao-da-acao-de-conformidade-201cinsuficiencia-de-declaracao-e-recolhimento-de-irpj-csll201d>. Acesso em: 1º jan. 2027.", "RECEITA FEDERAL DO BRASIL. **Receita Federal oferece oportunidade de regularização de divergências de PIS e Cofins**. Brasília, DF, 27 ago. 2026c. Disponível em: <https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/agosto/receita-federal-oferece-oportunidade-de-regularizacao-de-divergencias-de-pis-e-cofins>. Acesso em: 1º jan. 2027.", "RECEITA FEDERAL DO BRASIL. **Relatório anual da fiscalização 2025-2026**. Brasília, DF, 2026d. Disponível em: <https://www.gov.br/receitafederal/pt-br/centrais-de-conteudo/publicacoes/relatorios/fiscalizacao/relatorio-anual-da-fiscalizacao-2025-2026.pdf>. Acesso em: 1º jan. 2027."], pitch="", msg="", chamada="",
 faq=[("Onde aparece o aviso de malha da empresa?", "Na caixa postal do e-CAC, com acesso pelo certificado ou pela conta gov.br de quem representa a empresa. A mensagem principal traz o demonstrativo, e mensagens separadas trazem os anexos. Nas duas operações de 2026, a Receita também mandou carta pelo correio. Empresas acompanhadas como maiores contribuintes recebem por um canal próprio. Desconfie de e-mail ou mensagem de celular com boleto ou link: entre no portal digitando o endereço e confira se o aviso está lá. Cadastre telefone e e-mail no domicílio eletrônico para ser avisado de mensagem nova e dê procuração ao contador para que os dois acompanhem."),
      ("Cair na malha impede de tirar certidão negativa?", "O aviso, sozinho, não é dívida constituída. Enquanto a diferença está só no demonstrativo, ela ainda não foi confessada nem lançada, e em regra não aparece como pendência de débito. A situação muda em dois momentos: quando a empresa retifica a DCTFWeb e não paga, porque passa a dever o que confessou, e quando o auto fica definitivo. Declaração não entregue é outra história e bloqueia a certidão. Se a empresa vai disputar licitação ou pedir crédito, emita a certidão antes de retificar e programe o pagamento ou o parcelamento para o mesmo dia da correção."),
      ("Posso parcelar o valor da diferença?", "Em regra, sim. Retificada a DCTFWeb, o débito passa a constar da conta da empresa e pode entrar no parcelamento comum da Receita, com a multa de atraso e a Selic. Faça o pedido dentro do prazo do aviso, porque a verificação feita depois dele olha se a diferença foi declarada e tratada. No exemplo de R$ 17.655, parcelar evita a multa de R$ 9.900, ainda que some juros. Compare com o custo de um empréstimo antes de alongar demais. E não deixe a parcela atrasar: o cancelamento do parcelamento devolve a cobrança do saldo de uma vez."),
      ("Recebi o aviso, mas acho que está tudo certo. Preciso responder?", "Leia o que o texto do aviso pede. Nas operações de insuficiência de declaração, a Receita orienta a corrigir as declarações, sem necessidade de ir a uma unidade. Se a diferença nasce da forma de comparar, como no caso em que parte foi compensada e parte declarada, o ajuste da DCTFWeb costuma resolver o cruzamento. Se a ECF está errada, retifique-a. Não fazer nada é o pior caminho, porque o sistema repete a conta depois do prazo e encontra a mesma diferença. Guarde a demonstração do seu cálculo: ela será a base da defesa se o auto vier."),
      ("Empresa do Simples também cai em malha?", "Cai, com outros cruzamentos. A apuração do Simples é comparada com notas emitidas, vendas em cartão e compras, e a divergência pode gerar aviso da Receita, do Estado ou do município. A ECF e a DCTFWeb de IRPJ não fazem parte desse conjunto, porque a empresa não as entrega para os tributos do DAS. O caso misto é o da empresa que saiu do Simples no meio do ano: os meses de fora precisam de ECF, e o período informado tem de coincidir com a data da exclusão. É uma das inconsistências listadas no manual da Receita.")],
 fontes=[], leia=["per-dcomp-compensacao-de-tributos-federais", "deposito-em-conta-sem-nota-omissao-de-receita", "sped-fiscal-e-contabil-quem-e-obrigado-a-entregar"],
 casos=[("Recebi o aviso e o prazo está correndo", "Comparamos ECF, DCTFWeb, compensações e DARFs por trimestre, apontamos o lado errado e entregamos o passo a passo da correção.", "Olá! Li o artigo sobre malha fiscal. Recebi um aviso e quero responder no prazo."),
  ("O aviso virou auto de infração", "Conferimos cálculo, multa e prazo, comparamos o pagamento com desconto e a defesa e mostramos o custo de cada caminho.", "Olá! Li o artigo sobre malha fiscal. Recebi um auto de infração."),
  ("Quero conferir antes de enviar a ECF", "Fazemos a mesma comparação da Receita, com os seus números, trimestre a trimestre, e corrigimos as diferenças antes da transmissão, em julho.", "Olá! Li o artigo sobre malha fiscal. Quero conferir a ECF antes de enviar.")],
 venda=dict(h="R$ 7.260 separam o aviso respondido do auto cheio", abre="No exemplo, a diferença era de R$ 13.200 e nascia de um único campo. Achar esse campo leva pouco tempo para quem sabe onde olhar. O que toma tempo é decidir qual declaração está certa e refazer as outras sem criar nova divergência. Nós cuidamos dessa parte com o seu contador:",
  faz=["lemos o demonstrativo e refazemos a conta de cada trimestre;", "indicamos o que retificar, pagar, parcelar ou explicar;", "montamos a conferência que evita o próximo aviso."],
  manda="Diga o tributo, o ano e o prazo que aparecem na mensagem. Com o demonstrativo em mãos, a análise começa no mesmo dia.", prazo=None,
  msg="Olá! Li o artigo sobre malha fiscal da empresa. O aviso é sobre o ano de "))
TEMA = "credito-e-nota-fiscal"
OUTROS_TEMAS = ["contabilidade-e-resultados"]
SUBTEMA = "fiscalizacao-e-defesa"
AREA = "consultoria-tributaria"
ANCORA = "malha fiscal da pessoa jurídica"
CONVITE = ("Recebeu aviso de malha? Diga o tributo e o prazo, e mostramos qual declaração conferir.", None)
CAPA = ("consult", lambda c: f'{c.doc(190, 140, 240, 340, 4)}{c.doc(520, 140, 240, 340, 6)}{c.coin(960, 310, 105, "≠")}')
