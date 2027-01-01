# -*- coding: utf-8 -*-
# contas: mapa_mil/B081/contas.py, A1. Comércio no lucro presumido, 5,93% (1,2 IRPJ + 1,08 CSLL + 3,65 PIS/Cofins), sem adicional, sem ICMS, sem juros
ARTIGO = dict(slug="deposito-em-conta-sem-nota-omissao-de-receita", data="2027-02-26", chip=("consult", "Fiscalização"), crumb="Depósito sem nota",
 title="Depósito bancário sem nota: quando vira omissão de receita",
 h1="Depósito em conta sem nota fiscal: quando a Receita trata como venda?",
 desc="O extrato mostra mais dinheiro do que as notas? Veja que depósitos a empresa precisa explicar, quais saem da conta e que documento prova cada um.",
 alt="Extrato bancário ao lado de documentos que explicam cada depósito",
 llms="Lei 9.430, art. 42: depósito cuja origem a empresa intimada não comprova é presumido receita omitida. Exemplo de R$ 300 mil em depósitos sem nota: R$ 90 mil de transferência própria saem por lei, R$ 50 mil sem explicação geram R$ 5.188,75 de tributos e multa no lucro presumido, contra R$ 31.132,50 sobre tudo. Súmula CARF 239: identificar o depositante não basta. Simples: maior alíquota da lei (LC 123, art. 39, § 2º-A).",
 curta="quando a empresa é intimada e não prova, com documento, de onde veio o dinheiro. Até lá, a diferença entre extrato e notas é só uma pergunta. Transferência entre contas da própria empresa sai da soma por lei; empréstimo, aporte e dinheiro de terceiros saem se houver contrato, rastro bancário e registro contábil.",
 corpo="""
## R$ 900 mil no banco, R$ 600 mil em notas
Uma loja de materiais elétricos recebeu R$ 900 mil em suas contas durante um ano e emitiu R$ 600 mil em notas. Os sócios sabem explicar a diferença de R$ 300 mil: houve um empréstimo, dinheiro que passou de uma conta para outra, um reforço de caixa. O contador, porém, só tem o extrato.

Se a Receita perguntar, quem precisa provar o quê? A resposta interessa a toda empresa que mistura, na mesma conta, venda e dinheiro de outra natureza, e mais ainda à que vende por Pix, cartão e boleto em bancos diferentes.

## O depósito muda o lado da prova
Omissão de receita é a venda que não foi declarada. Em regra, cabe ao fisco demonstrá-la. Para depósitos, a lei criou uma presunção, isto é, uma conclusão tirada de um fato conhecido até que alguém prove o contrário. O fato conhecido é o crédito na conta. A conclusão é que ele veio de venda escondida.

A presunção depende de duas condições. O titular da conta precisa ser intimado, e precisa deixar de comprovar a origem com documentação hábil e idônea, ou seja, com papel que qualquer um possa conferir (Brasil, 1996, art. 42). Sem intimação, não há presunção. E cada depósito é examinado sozinho: explicar o total não resolve (§ 3º).

A regra existe porque só o dono da conta sabe por que recebeu. O fisco também não precisa mostrar que o dinheiro foi gasto (Carf, 2026d, Súmula 26). Em troca, a lei manda excluir as transferências entre contas da mesma empresa.

Os bancos já informam à Receita os valores globais movimentados por mês. A própria Receita afirma que movimentação não é sinônimo de renda e que o dado serve para avaliar risco, sem gerar cobrança sozinho (Receita Federal do Brasil, 2025).

## Os R$ 300 mil, depósito por depósito
Separamos a diferença da loja em cinco grupos, com valores de exemplo.

GRAF|Gráfico 1 – De que é feita a diferença entre extrato e notas, em R$ mil|Loja de exemplo, total de R$ 300 mil no ano|elaboração própria, com dados de exemplo.
: Transferência entre contas próprias = 90 | 90
: Empréstimo do banco = 80 | 80
: Aporte do sócio = 50 | 50
: Devolução de fornecedor = 30 | 30
: Sem explicação = 50 | 50 | *

No lucro presumido, a loja paga 5,93% sobre a venda, somando IRPJ, CSLL, PIS e Cofins. O ano é anterior a 2027, quando essas duas contribuições ainda eram cobradas. Se a empresa não responder, nem apontar quais entradas vieram das próprias contas, a base pode chegar aos R$ 300 mil. São R$ 17.790 de tributos e R$ 13.342,50 de multa de 75%, ou R$ 31.132,50, fora juros e ICMS.

Com quatro grupos provados, restam R$ 50 mil. A conta cai para R$ 2.965 de tributos e R$ 2.223,75 de multa, no total de R$ 5.188,75. Os R$ 25.943,75 de diferença são o valor da pasta de documentos.

Agora mude uma premissa. O sócio fez o aporte em dinheiro vivo e só o mencionou na declaração pessoal. Em agosto de 2026, o tribunal administrativo manteve uma cobrança em que os empréstimos dos sócios estavam justamente assim, declarados por eles e sem prova da entrega (Carf, 2026b). A base da loja sobe para R$ 100 mil, e a conta dobra para R$ 10.377,50.

AD

## Nome do depositante não é origem
Muita defesa termina cedo demais, com a lista de quem depositou. A Súmula 239 do Carf diz que identificar o depositante não basta (Carf, 2026d). Falta responder por que ele pagou. Usamos três perguntas para cada linha do extrato: quem enviou, por qual negócio e onde isso foi registrado na época.

TAB|O que prova cada tipo de depósito e onde a prova costuma falhar|elaboração própria, com base em Brasil (1996, art. 42) e Carf (2026a; 2026b; 2026d).
| Depósito | O que prova | Onde falha |
| Entre contas próprias | Os dois extratos, mesma data e valor | Conta antiga sem extrato |
| Empréstimo de banco | Contrato e crédito de valor igual | Crédito líquido de tarifas, sem demonstrativo |
| Aporte ou empréstimo de sócio | Contrato, transferência da conta dele e lançamento contábil | Dinheiro em espécie |
| Dinheiro de cliente para pagar terceiro | Contrato, pedido de pagamento e o pagamento feito | Repasse sem ligação com o depósito |
| Devolução de fornecedor | Nota de devolução e comprovante | Nota cancelada sem troca de mensagens |
| Venda sem nota | Nada a exclui | O valor é tributado pela regra normal |

A quarta linha da Tabela 1 vem de um caso ganho. Uma empresa de logística recebia adiantamentos para pagar despesas dos clientes. Cheques, extratos, e-mails com ordens de pagamento e contratos, lidos em conjunto, mostraram que o dinheiro não era receita dela (Carf, 2026a).

A última linha pede atenção. Provar que o depósito foi uma venda afasta a presunção, mas o imposto continua devido, pelas normas do tipo de receita (Brasil, 1996, art. 42, § 2º). Em nossa leitura, ainda vale a pena: a empresa discute a alíquota certa e evita ser tratada pelo percentual mais alto.

## No Simples, a alíquota pode ser a maior da lei
As presunções valem para o Simples Nacional. Quando a origem da receita omitida não é identificada, a cobrança usa a maior alíquota prevista na lei complementar (Brasil, 2006, arts. 34 e 39, § 2º-A, incluído em 2026). Uma loja que paga 7% pode ser cobrada por percentual várias vezes maior.

Nem toda cobrança resiste. Em fevereiro de 2026, um auto caiu porque o fiscal descreveu depósitos sem origem e aplicou o artigo que trata de dinheiro de sócios (Carf, 2026c). Conferir a regra citada no auto é o primeiro passo da defesa. E a presunção, sozinha, não autoriza a [multa por fraude](/artigos/multa-qualificada-de-100-e-150-prova-de-fraude/) (Carf, 2026d, Súmula 25).

## Nos Estados Unidos, a maquininha também informa
Desde 2011, as operadoras de cartão informam ao fisco americano as vendas de cada pequeno negócio. Slemrod et al. (2017), lidos por resumo, acharam efeito geral pequeno. Entre os que declaravam valor próximo do informado, a receita subiu até 24%, mas as despesas declaradas subiram junto. A diferença para o Brasil é o passo seguinte: aqui, o depósito que a empresa intimada não explica é tratado como receita. Por isso o arquivo de provas pesa mais.

## Como fechar o ano sem essa dúvida
A diferença entre extrato e notas só vira receita quando a empresa, intimada, não documenta a origem. Faça a conciliação todo mês: marque no extrato cada entrada que não é venda e guarde o documento junto. Use uma conta só para vendas. Formalize aporte e empréstimo antes do Pix. Se já há intimação, responda depósito por depósito, dentro do prazo, e peça prorrogação por escrito se o banco demorar a entregar extratos. Comece pelos valores maiores, porque poucos documentos podem retirar da soma a maior parte do dinheiro. Para evitar o segundo problema, o do dinheiro do sócio que entra e sai sem nome, veja como formalizar o [pró-labore](/artigos/pro-labore-o-que-e-como-calcular/). E confira se a Receita já cruza os seus números na [malha da pessoa jurídica](/artigos/malha-fiscal-pessoa-juridica-o-que-a-receita-cruza/).
""",
 graficos=[], refs=["BRASIL. **Lei nº 9.430, de 27 de dezembro de 1996**. Dispõe sobre a legislação tributária federal. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l9430compilada.htm>. Acesso em: 1º jan. 2027.", "BRASIL. **Lei Complementar nº 123, de 14 de dezembro de 2006**. Estatuto Nacional da Microempresa e da Empresa de Pequeno Porte. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm>. Acesso em: 1º jan. 2027.", "CARF. Conselho Administrativo de Recursos Fiscais. **Acórdão nº 1002-004.224**. Processo nº 19515.004727/2010-74. Brasília, DF, 2026a. Notícia da decisão em Rota da Jurisprudência. Disponível em: <https://rotadajurisprudencia.com.br/2026/04/carf-reconhece-decadencia-parcial-e-afasta-acusacao-de-omissao-de-receitas-contra-empresa-de-logistica/>. Acesso em: 1º jan. 2027.", "CARF. Conselho Administrativo de Recursos Fiscais. **Acórdão nº 1002-004.354**. Processo nº 10920.005902/2009-51. Brasília, DF, 2026b. Notícia da decisão. Disponível em: <https://rotadajurisprudencia.com.br/2026/08/por-voto-de-qualidade-carf-mantem-cobranca-por-omissao-de-receitas-em-contas-clandestinas/>. Acesso em: 1º jan. 2027.", "CARF. Conselho Administrativo de Recursos Fiscais. **Acórdão nº 1301-007.968**. Brasília, DF, 2026c. Notícia da decisão. Disponível em: <https://rotadajurisprudencia.com.br/2026/02/carf-anula-autuacao-por-saldo-credor-de-caixa-produzido-pela-fiscalizacao-e-afasta-cobranca-por-erro-na-capitulacao-de-depositos/>. Acesso em: 1º jan. 2027.", "CARF. Conselho Administrativo de Recursos Fiscais. **Súmulas CARF**: matérias comuns às turmas da Câmara Superior. Brasília, DF, 2026d. Disponível em: <https://www.gov.br/carf/pt-br/jurisprudencia/sumulas-carf/pleno>. Acesso em: 1º jan. 2027.", "RECEITA FEDERAL DO BRASIL. **e-Financeira**: perguntas e respostas. Brasília, DF, 2025. Disponível em: <https://www.gov.br/receitafederal/pt-br/centrais-de-conteudo/publicacoes/perguntas-e-respostas/e-financeira/perguntas-e-respostas-e-financeira-pdf-final-1.pdf/@@download/file>. Acesso em: 1º jan. 2027.", "SLEMROD, J.; COLLINS, B.; HOOPES, J. L.; RECK, D.; SEBASTIANI, M. Does credit-card information reporting improve small-business tax compliance? **Journal of Public Economics**, v. 149, p. 1-19, 2017. Resumo disponível em: <https://ideas.repec.org/a/eee/pubeco/v149y2017icp1-19.html>. Acesso em: 1º jan. 2027."], pitch="", msg="", chamada="",
 faq=[("Receber por Pix sem nota já é omissão de receita?", "Se o Pix pagou uma venda, a nota é devida e a falta dela é omissão, qualquer que seja o meio de pagamento. Se o Pix foi empréstimo, reembolso ou transferência da própria empresa, não há venda e não há o que tributar. A dificuldade está em mostrar a diferença meses depois. Escreva o motivo na descrição do Pix, guarde o contrato ou a mensagem que o originou e lance na contabilidade no mesmo mês. O extrato com a palavra empréstimo ajuda, mas só convence quando vem acompanhado do contrato e das parcelas pagas de volta."),
      ("A Receita vê cada depósito da minha conta?", "Pelo que a própria Receita explicou em 2025, os bancos enviam valores globais de entrada e saída por mês, sem detalhar quem pagou ou por quê. O detalhe aparece depois, se houver fiscalização: a empresa é intimada a apresentar os extratos e, se não o fizer, eles podem ser pedidos ao banco. O dado global já permite comparar o que entrou com o que foi declarado. Uma empresa que declara R$ 600 mil e movimenta R$ 900 mil tem uma diferença visível. Ela pode ser perfeitamente regular, desde que alguém saiba explicá-la com documento."),
      ("Vendas na conta pessoal do sócio também entram?", "Entram, e costumam trazer o pior resultado. Quando se prova que o dinheiro na conta de uma pessoa pertence a outra, a receita é cobrada do verdadeiro dono, no caso a empresa. Há ainda uma súmula do Carf que aceita a multa mais alta quando os valores passam por contas de pessoas interpostas, ou seja, usadas no lugar do titular. Pare de receber na conta pessoal, avise os clientes da conta correta e apure o que já entrou. Corrigir antes de qualquer intimação permite pagar sem multa de ofício, com os acréscimos de atraso."),
      ("Quanto tempo devo guardar extratos e contratos?", "O prazo comum para a cobrança é de cinco anos, contados do fato ou do início do ano seguinte, conforme o caso. Como regra prática, guarde seis anos completos, e contratos de empréstimo até cinco anos depois da última parcela. No caso da empresa de logística julgado em 2026, os depósitos eram de 2005, e a defesa dependeu de cheques e e-mails daquela época. Baixe os extratos em PDF todo mês, porque o banco pode cobrar pela segunda via e a conta encerrada deixa de aparecer no aplicativo. Salve junto o documento que explica cada entrada que não é venda."),
      ("Posso usar o saldo de um mês para explicar o depósito do mês seguinte?", "Não como explicação geral. O Carf tem súmula dizendo que depósitos de um mês não comprovam a origem de depósitos dos meses seguintes. A ideia de que o mesmo dinheiro saiu e voltou precisa de rastro: o saque, com data e valor, e o novo depósito em valor compatível e poucos dias depois, com o motivo registrado no caixa. Se a empresa saca para pagar fornecedores e deposita a sobra, o livro-caixa deve mostrar os dois movimentos. Sem isso, cada entrada é tratada como dinheiro novo, e a mesma nota de cem reais pode ser tributada duas vezes.")],
 fontes=[], leia=["malha-fiscal-pessoa-juridica-o-que-a-receita-cruza", "multa-qualificada-de-100-e-150-prova-de-fraude", "pro-labore-o-que-e-como-calcular"],
 casos=[("Recebi intimação sobre depósitos", "Separamos cada depósito por origem, dizemos qual documento falta e preparamos a resposta dentro do prazo, com o imposto que sobra calculado.", "Olá! Li o artigo sobre depósito sem nota. Recebi uma intimação da Receita."),
  ("Meu extrato é maior do que minhas notas", "Conciliamos doze meses de conta com as notas emitidas e mostramos o que é venda, o que tem prova e o que precisa ser corrigido.", "Olá! Li o artigo sobre depósito sem nota. Quero conferir meu extrato."),
  ("O sócio põe e tira dinheiro da empresa", "Organizamos aportes, empréstimos e retiradas em contratos e lançamentos, para que o dinheiro do sócio deixe de parecer venda no extrato.", "Olá! Li o artigo sobre depósito sem nota. O sócio movimenta a conta da empresa.")],
 venda=dict(h="Os mesmos R$ 300 mil podem custar R$ 31 mil ou R$ 5 mil", abre="Na loja do exemplo, a venda sem explicação era de R$ 50 mil. O restante tinha motivo legítimo e estava sem papel. Montar essa prova com calma, antes de uma intimação, leva menos tempo do que reconstruir o ano com prazo correndo. É o trabalho que fazemos com a sua empresa e o seu contador:",
  faz=["classificamos cada entrada do extrato que não tem nota;", "indicamos o documento que prova a origem e o que ainda pode ser obtido;", "calculamos o que precisa ser declarado e o custo de fazer isso agora."],
  manda="Envie primeiro o total de entradas no banco e o total de notas do ano. Não mande extrato nem dado de cliente nesta mensagem.", prazo=None,
  msg="Olá! Li o artigo sobre depósito sem nota. A diferença entre meu extrato e minhas notas é de R$ "))
TEMA = "credito-e-nota-fiscal"
OUTROS_TEMAS = ["contabilidade-e-resultados"]
SUBTEMA = "fiscalizacao-e-defesa"
AREA = "consultoria-tributaria"
ANCORA = "depósito em conta sem nota"
CONVITE = ("Seu extrato mostra mais do que as notas? Envie os dois totais do ano, e dizemos o que precisa de prova.", None)
CAPA = ("consult", lambda c: f'{c.doc(170, 130, 250, 360, 7)}{c.arrow(470, 310, 620, 310)}{c.store(680, 210, 1.3)}{c.coin(560, 470, 72, "R$")}')
