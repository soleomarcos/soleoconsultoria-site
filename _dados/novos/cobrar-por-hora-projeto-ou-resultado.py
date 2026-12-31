# -*- coding: utf-8 -*-
# contas: mapa_mil/B029/contas.py, bloco 5. 100 + 75 + 64 = 239 h; x 150 = 35.850; x 90 = 21.510; êxito 41.253 / 150.000 = 27,5%
ARTIGO = dict(slug="cobrar-por-hora-projeto-ou-resultado", data="2027-02-01", chip=("preco", "Preço"), crumb="Hora, projeto ou resultado",
 title="Cobrar por hora, projeto ou resultado: o preço do risco",
 h1="Como cobrar por serviço: hora, projeto ou resultado, e quanto acrescentar pelo risco?",
 desc="O mesmo serviço pede R$ 30 mil por hora, R$ 35,8 mil fechado ou 27,5% do resultado. Veja como o risco entra no preço de quem presta.",
 alt="Documento de proposta, seta e moeda com símbolo de porcentagem",
 llms="como cobrar por serviço do ponto de vista de quem presta: hora, preço fechado e remuneração por resultado; horas esperadas, acréscimo de 19,5% no preço fechado, percentual mínimo de êxito conforme a chance, parte fixa mais parte variável; Código Civil arts. 129, 594, 596, 597 e 603; estudos com fornecedor indiano e manutenção de motores de avião.",
 curta="cobre por hora quando o tamanho do trabalho depende do cliente, por projeto quando você já fez muitos parecidos, e por resultado quando pode influenciar e medir esse resultado. Cada passo transfere risco para quem presta e pede preço maior. No exemplo, R$ 30 mil por hora equivalem a R$ 35,8 mil no preço fechado e a 27,5% de um ganho de R$ 300 mil com metade das chances.",
 corpo="""
## Três propostas para o mesmo trabalho
Um estúdio de engenharia recebeu o pedido de um cliente industrial: reduzir o consumo de energia da fábrica. O sócio calculou 200 horas, a R$ 150, e chegou a R$ 30 mil. O cliente respondeu que preferia preço fechado. Na reunião seguinte, fez outra oferta: nada de fixo, e uma parte da economia.

Quanto cada formato precisa valer para que o estúdio ganhe o mesmo? A questão é de quem vende serviço: engenharia, arquitetura, tecnologia, marketing, manutenção, consultoria. Quem aceita os três pelo mesmo valor está dando desconto sem perceber.

## Quem fica com cada risco
Todo serviço tem duas incertezas. Uma é a do esforço: quantas horas vai levar. A outra é a do efeito: se o trabalho dará o resultado que o cliente espera. O formato de cobrança decide com quem fica cada uma.

- Por hora, o cliente assume as duas. Paga o tempo gasto, com qualquer resultado.
- Por projeto, com preço fechado, o prestador assume a do esforço. Se levar mais tempo, a diferença é dele.
- Por resultado, também chamado de êxito, o prestador assume ambas e ainda espera para receber.

Dois números ligam risco e preço. Horas esperadas são a média das durações possíveis, cada uma pesada pela chance de ocorrer. Ganho esperado é o que sobra, em média, depois do custo. Um preço compensa o risco quando o ganho esperado é pelo menos o que se teria cobrando por hora.

## O que o contrato precisa dizer
Todo serviço lícito pode ser contratado por remuneração (Brasil, 2002, art. 594), e na falta de acordo sobre o valor quem decide é o juiz ou o árbitro, pelo costume do lugar, o tempo e a qualidade (art. 596). O pagamento vem depois do serviço, salvo combinação diferente (art. 597). Para o preço fechado, isso significa que as parcelas por etapa precisam estar escritas.

A remuneração por resultado depende de um acontecimento futuro e incerto, que a lei chama de condição (art. 121). Enquanto ele não ocorre, o prestador não tem o direito de receber (art. 125). Há uma proteção: se a parte a quem o resultado prejudica impede de má-fé que ele aconteça, a lei o considera ocorrido (art. 129). O cliente que engaveta o projeto pronto para não pagar pode cair nessa regra, e a prova é de quem cobra. Por isso o contrato deve dizer o que é o resultado, quem mede, em que data e o que ocorre se o cliente não executar.

Algumas profissões regulamentadas têm normas próprias sobre honorário por êxito. Elas vêm antes da conta a seguir.

## Do preço por hora ao percentual mínimo
O estúdio consultou os últimos projetos. Metade levou as 200 horas previstas, 30% levaram 250 e 20% chegaram a 320. As horas esperadas são 100 + 75 + 64 = 239. O custo de cada hora, com equipe e estrutura, é de R$ 90. A economia prevista para o cliente é de R$ 300 mil, e o estúdio atribui 50% de chance a ela. Os valores não incluem tributos.

TAB|Quanto cobrar em cada formato para ter o mesmo ganho|elaboração própria, com os dados do exemplo e juros de 25,12% ao ano (Banco Central do Brasil, 2026).
| Formato | Preço | Ganho esperado | Pior caso |
| Hora, a R$ 150 | R$ 35.850 em média | R$ 14.340 | R$ 12.000 |
| Projeto pelo valor das 200 horas | R$ 30.000 | R$ 8.490 | R$ 1.200 |
| Projeto com o risco no preço | R$ 35.850 | R$ 14.340 | R$ 7.050 |
| Resultado, pago em 12 meses | 27,5% da economia | R$ 14.340, após juros | Perda de R$ 21.510 ou mais |
| R$ 15.000 fixos mais resultado | 15,0% da economia | R$ 14.340, após juros | Perda de R$ 6.510 ou mais |

O acréscimo do preço fechado é de 19,5%. Ele paga as 39 horas que, em média, aparecem além da previsão, e a margem fica igual à da cobrança por hora. Quem fecha por R$ 30 mil aceita ganhar 41% menos.

No formato por resultado, o preço precisa cobrir também os juros sobre o custo de R$ 21.510 durante um ano, R$ 5.403. São R$ 41.253, que só chegam em metade dos casos. Divididos por R$ 150 mil, a economia esperada, dão 27,5%. Com R$ 15 mil fixos, o percentual cai para 15%, e a perda possível também.

{grafico}

AD

## O que muda quando a chance é outra
O Gráfico 1 mostra que a chance de sucesso pesa mais do que qualquer outro item. Com 80%, bastam 17,2% da economia. Com 30%, seriam 45,8%, e nesse ponto poucos clientes aceitam. Um percentual de 10% ou 15% só paga o risco inteiro quando o prestador tem muita certeza ou recebe uma parte fixa.

A escolha se inverte em duas situações. Se o tamanho do trabalho depende do cliente, que muda o pedido ou demora a entregar dados, nenhuma conta de horas esperadas é confiável, e a hora volta a ser o formato mais seguro, com limite mensal combinado. E, se o prestador fez dezenas de projetos iguais e trabalha em 150 horas, o preço fechado passa a favorecê-lo: ele fica com o ganho da própria eficiência, que na hora iria para o cliente.

O cálculo usa médias, e médias protegem quem faz muitos projetos. Um escritório com três contratos por ano pode pegar três casos ruins seguidos. Para ele, o pior caso da Tabela 1 importa mais do que o ganho esperado, e perder R$ 21.510 pode ser demais.

## O que fornecedores experientes escolhem
Um estudo analisou 93 projetos de um grande fornecedor indiano de programas de computador e estimou o que ele prefere: preço fechado nos projetos maiores, mais longos e com equipes maiores, e cobrança por tempo quando havia risco de perder pessoas da equipe no meio do caminho (Gopal; Sivaramakrishnan, 2008). Quem conhece a própria produtividade ganha com o preço fechado, e quem não controla a equipe evita assumi-lo.

A remuneração por resultado também muda o trabalho. Na manutenção de motores de avião, a confiabilidade foi de 25% a 40% maior nos contratos pagos por desempenho do que nos pagos por tempo e material (Guajardo et al., 2012). O fabricante conhece o motor, mede cada hora de voo e controla a oficina. Um prestador que não mede e não controla assume o risco sem poder diminuí-lo. Dos dois trabalhos, lemos os resumos.

## Como responder à próxima proposta
Hora, projeto e resultado podem render o mesmo, desde que o preço suba com o risco: R$ 35,8 mil no fechado, 27,5% no êxito, ou R$ 15 mil mais 15%.

Levante as horas de dez projetos parecidos e calcule a média com os estouros. Defina qual perda o seu caixa suporta e recuse o formato que a ultrapassa. Se aceitar resultado, peça uma parte fixa que cubra pelo menos o custo e escreva medição, data e o que acontece se o cliente parar. O modelo de cláusulas está em [contrato de prestação de serviços](/artigos/contrato-de-prestacao-de-servicos-modelo-e-clausulas/). Para somar os tributos de 2027, veja [a Reforma para prestadores](/artigos/reforma-tributaria-prestadores-de-servicos/) e [como precificar com CBS e IBS](/artigos/como-precificar-com-cbs-e-ibs/).
""",
 graficos=[{"titulo": "Percentual mínimo sobre o resultado, conforme a chance de sucesso", "sub": "Em % da economia de R$ 300 mil obtida pelo cliente", "x": "Chance de o resultado acontecer, em %", "eixo_x": [30, 40, 50, 60, 70, 80, 90], "eixo_y": [0, 10, 20, 30, 40, 50], "rot": ("chance de {}%", "{}% da economia"),
  "fonte": "elaboração própria, com os dados da Tabela 1.", "esq": 56,
  "linhas": [("Só resultado", "r", [(30, 45.8), (40, 34.4), (50, 27.5), (60, 22.9), (70, 19.6), (80, 17.2), (90, 15.3)], [(30, 45.8, (10, -4, "start"))]),
   ("R$ 15 mil fixos mais resultado", "l", [(30, 25), (40, 18.7), (50, 15), (60, 12.5), (70, 10.7), (80, 9.4), (90, 8.3)], [(30, 25, (6, 26, "start"))])]}],
 refs=["BANCO CENTRAL DO BRASIL. **Sistema Gerenciador de Séries Temporais**: séries 432, 20722 e 20723. Brasília, DF, 2026. Disponível em: <https://www3.bcb.gov.br/sgspub/>. Acesso em: 31 dez. 2026.","BRASIL. **Lei nº 10.406, de 10 de janeiro de 2002**. Institui o Código Civil. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm>. Acesso em: 31 dez. 2026.","GOPAL, A.; SIVARAMAKRISHNAN, K. On vendor preferences for contract types in offshore software projects: the case of fixed price vs. time and materials contracts. **Information Systems Research**, v. 19, n. 2, p. 202-220, 2008. Resumo disponível em: <https://ideas.repec.org/a/inm/orisre/v19y2008i2p202-220.html>. Acesso em: 31 dez. 2026.","GUAJARDO, J. A. et al. Impact of performance-based contracting on product reliability: an empirical analysis. **Management Science**, v. 58, n. 5, p. 961-979, 2012. Resumo disponível em: <https://repository.upenn.edu/oid_papers/181>. Acesso em: 31 dez. 2026."], pitch="", msg="", chamada="",
 faq=[("Como calcular o valor da minha hora?", "Some os custos de um ano, inclusive a remuneração de quem trabalha, aluguel, programas, férias e dias sem projeto, e divida pelas horas que você consegue cobrar. Esse número é menor do que as horas trabalhadas: vendas, propostas e administração não são cobradas de ninguém. Se a estrutura custa R$ 216 mil por ano e há 2.400 horas cobráveis, a hora custa R$ 90. Acrescente o ganho desejado e os tributos. No exemplo do artigo, o preço de R$ 150 deixa R$ 60 por hora antes dos tributos. Refaça a conta uma vez por ano, porque salários e horas vendidas mudam."),
      ("Que percentual cobrar por resultado?", "Divida o que você precisa receber pela economia ou receita esperada do cliente, já multiplicada pela chance de ela ocorrer. No exemplo, R$ 41.253 divididos por metade de R$ 300 mil dão 27,5%. Com chance de 80%, seriam 17,2%. Se o cliente só aceita 10%, há três saídas: pedir uma parte fixa, aumentar a certeza com um diagnóstico pago antes, ou recusar. Um percentual que parece alto pode render menos do que a hora. Verifique também se a sua profissão tem norma sobre honorário por êxito, porque ela pode limitar ou proibir esse formato."),
      ("O cliente não executou o projeto. Posso cobrar o êxito?", "Pode haver direito, se ficar provado que ele impediu o resultado de má-fé para não pagar. O Código Civil considera ocorrida a condição que a parte prejudicada por ela impediu maliciosamente (Brasil, 2002, art. 129). A prova é difícil quando o cliente alega falta de dinheiro ou mudança de prioridade. O contrato resolve melhor: preveja um valor devido se o cliente não executar em certo prazo, a obrigação de entregar os dados da medição e uma parte fixa que cubra o custo. Guarde o projeto entregue, a data de recebimento e as cobranças por escrito, que mostram que a sua parte foi feita."),
      ("O que fazer quando o projeto de preço fechado estoura as horas?", "Primeiro, separe a causa. Se o pedido mudou, o excesso é serviço novo e deve ser cobrado à parte, com aceite por escrito antes da execução. Se o pedido é o mesmo e a estimativa falhou, o custo é seu, e o contrato não muda por isso. Para evitar a discussão, descreva o que está incluído, o número de revisões e o valor da hora adicional. Avise ao chegar a 80% das horas previstas, enquanto ainda é possível ajustar o que falta. Registre o total gasto em cada projeto: essa lista é a base das horas esperadas da próxima proposta."),
      ("Posso ser dispensado no meio do contrato sem receber?", "Se o contrato tem prazo ou obra determinada e o cliente dispensa sem justa causa, ele deve pagar o que já venceu e metade do que caberia até o fim (Brasil, 2002, art. 603). Em contrato sem prazo, vale o aviso prévio que a lei ou as partes fixarem (art. 599). No preço fechado, a dúvida é quanto do serviço estava feito, e as parcelas por etapa resolvem. No êxito, a dispensa antes do resultado é o maior risco: escreva que o percentual continua devido se o resultado vier, em certo prazo, do trabalho já entregue. Sem essa frase, a cobrança depende de perícia.")],
 fontes=[], leia=["contrato-de-prestacao-de-servicos-modelo-e-clausulas", "reforma-tributaria-prestadores-de-servicos", "como-precificar-com-cbs-e-ibs"],
 casos=[("O cliente quer preço fechado", "Usamos as horas dos seus projetos anteriores para calcular o acréscimo do risco e escrevemos o que está incluído, as revisões e o valor da hora adicional.", "Olá! Li o artigo sobre cobrar por hora, projeto ou resultado. O cliente quer preço fechado."),
  ("O cliente só paga se der resultado", "Calculamos o percentual mínimo pela chance de sucesso e pelo prazo, negociamos uma parte fixa e definimos medição, data e o que ocorre se ele parar.", "Olá! Li o artigo sobre cobrar por hora, projeto ou resultado. Recebi proposta de ganhar só por resultado."),
  ("Trabalho muito e sobra pouco", "Em geral, há projetos fechados abaixo das horas gastas. Comparamos previsão e gasto dos últimos contratos e refazemos o valor da hora e a tabela de preços.", "Olá! Li o artigo sobre cobrar por hora, projeto ou resultado. Trabalho muito e sobra pouco.")],
 venda=dict(h="Fechar por R$ 30 mil custou 41% do ganho ao estúdio", abre="As 200 horas previstas viraram 239 na média, e ninguém tinha feito essa soma. O preço da proposta parecia o mesmo, e o risco tinha mudado de lado. Antes da próxima negociação, vale ter três preços prontos e um contrato que sustente cada um. É assim que ajudamos:",
  faz=["calculamos as horas esperadas e o preço mínimo de cada formato com os seus projetos;", "redigimos o contrato com escopo, etapas, medição do resultado e cobrança do serviço extra;", "preparamos a resposta à proposta do cliente e acompanhamos a negociação."],
  manda="Envie primeiro as horas previstas e gastas dos últimos projetos, ou a proposta que está na mesa. Depois do contato, marcamos a primeira reunião e mostramos o preço de cada formato.", prazo=None,
  msg="Olá! Li o artigo sobre cobrar por hora, projeto ou resultado. Quero calcular o preço dos meus serviços."))
TEMA = "preco-e-margem"
OUTROS_TEMAS = ["prestadores-de-servicos", "contratos"]
SUBTEMA = "formar-preco"
AREA = "contabilidade-consultiva-e-financas"
ANCORA = "Cobrar por hora, projeto ou resultado"
CONVITE = ("Recebeu proposta para ganhar só por resultado? Envie os termos, e calculamos o percentual que paga o risco.", None)
CAPA = ("preco", lambda c: f'{c.doc(200, 140, 270, 370, 8)}{c.arrow(520, 330, 650, 330)}{c.coin(840, 330, 130, "%", fs=130)}')
