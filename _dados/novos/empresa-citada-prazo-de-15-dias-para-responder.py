# -*- coding: utf-8 -*-
# contas: /mnt/project-files/mapa_mil/B011/contas.py
ARTIGO = dict(slug="empresa-citada-prazo-de-15-dias-para-responder", data="2027-01-05", chip=("consult", "Processos"), crumb="Prazo da empresa citada",
 title="Empresa citada em processo: 15 dias úteis, contados de quando?",
 h1="A empresa foi citada: quando começam os 15 dias e o que muda se ninguém responder",
 desc="A carta entregue em dezembro de 2026 pode vencer em 04/02/2027. Veja como contar o prazo, as ações em que ele é menor e o custo de não responder.",
 alt="Carta de citação sobre a mesa ao lado de um calendário com o prazo de quinze dias",
 llms="prazo de defesa da empresa citada: arts. 219, 220, 224, 231, 334, 335, 344 a 346 e 349 do CPC, execução, monitória, execução fiscal, Juizado Especial e Justiça do Trabalho, contagem com o recesso de 20/12/2026 a 20/01/2027, conta de uma cobrança de R$ 180 mil com e sem defesa e decisões do STJ sobre revelia.",
 curta="no processo comum, a empresa tem 15 dias úteis, e a contagem raramente começa no dia em que a carta chega. Sem resposta, o juiz pode tomar como verdadeiros os fatos narrados por quem processou. A dívida não fica provada por inteiro só por isso, mas a discussão passa a depender dos documentos do outro lado. Execução, cobrança fiscal e ação trabalhista seguem prazos diferentes.",
 corpo="""
## A carta chegou em 7 de dezembro. Qual é o último dia?
A recepção de uma distribuidora assinou o aviso de recebimento em 7 de dezembro de 2026. O envelope trazia uma ação de cobrança de R$ 180 mil, aberta por um fornecedor. O gerente contou 15 dias no calendário, chegou a 22 de dezembro e concluiu que o prazo estava perdido. Errou por mais de um mês.

A empresa e os valores são um exemplo nosso. A conta certa tem três regras. A primeira é o dia de início: na citação por correio, vale a data em que o aviso assinado entra no processo, dias depois da entrega (Brasil, 2015, art. 231, I). A segunda é que só contam dias úteis (art. 219). A terceira é a pausa de 20 de dezembro a 20 de janeiro, quando os prazos ficam suspensos (art. 220).

Suponha que o aviso tenha sido juntado em 14 de dezembro, uma segunda-feira. O dia do começo fica fora (art. 224). Correm quatro dias úteis naquela semana, de 15 a 18. A contagem para e volta em 21 de janeiro. O 15º dia útil cai em 4 de fevereiro de 2027, uma quinta-feira, se não houver feriado local no caminho.

Quem assinou também importa pouco. A entrega ao funcionário responsável pela correspondência vale como citação da empresa (Brasil, 2015, art. 248, § 2º). "O porteiro não me avisou" é um problema interno.

## Nem toda ação dá 15 dias
O papel recebido diz que tipo de processo é, em geral no alto da primeira página. Antes de contar, localize essa palavra. Ela muda o prazo, o que se deve fazer nele e a consequência do silêncio.

TAB|Prazo da empresa conforme o tipo de processo|elaboração própria, com base em Brasil (1943, 1980, 1995, 2015).
| O que está escrito | Prazo | O que fazer nele | Se ninguém agir |
| Ação de cobrança ou de indenização (procedimento comum) | 15 dias úteis | Contestar, com todos os argumentos e documentos | Fatos podem ser tomados como verdadeiros |
| Execução de título (cheque, duplicata, contrato) | 3 dias para pagar; 15 dias úteis para se defender | Pagar com honorários pela metade, parcelar ou apresentar embargos | Penhora de contas e bens |
| Ação monitória | 15 dias úteis | Pagar, com honorários de 5%, ou apresentar embargos | A cobrança vira ordem de pagamento definitiva |
| Execução fiscal | 5 dias para pagar ou dar garantia; 30 dias para embargos depois da garantia | Conferir a certidão da dívida e escolher a garantia | Penhora |
| Reclamação trabalhista | Até a audiência | Comparecer com preposto, advogado e defesa | Revelia e confissão sobre os fatos |
| Juizado Especial Cível | Até a audiência | Comparecer e se defender | Fatos podem ser tomados como verdadeiros |

Há um detalhe no procedimento comum. Se o juiz marcar audiência de conciliação, os 15 dias começam depois dela (Brasil, 2015, art. 335, I). Faltar sem justificativa custa multa de até 2% do valor da causa (art. 334, § 8º). No exemplo, seriam até R$ 3.600 por uma cadeira vazia.

Na Justiça do Trabalho, a ausência é mais grave do que o atraso. A audiência pode ocorrer já a partir de cinco dias do recebimento da notificação (Brasil, 1943, art. 841). O preposto, a pessoa que fala pela empresa, precisa conhecer os fatos e não precisa ser empregado (art. 843, §§ 1º e 3º).

AD

## Quanto custa ficar em silêncio
Volte à cobrança de R$ 180 mil. A distribuidora tem comprovantes de R$ 62 mil que o fornecedor não abateu. Com a defesa, a condenação provável fica em R$ 118 mil. Sem ela, o juiz lê apenas a versão de quem cobra.

Some os honorários do advogado do vencedor, no mínimo legal de 10% (Brasil, 2015, art. 85, § 2º). Com defesa, a empresa desembolsa R$ 129.800. Sem defesa, R$ 198 mil. Juros, correção e custas ficaram fora, porque existem nos dois casos.

GRAF|Gráfico 1 – O silêncio pode custar R$ 68.200 em uma cobrança de R$ 180 mil|Desembolso da empresa no exemplo, em milhares de R$|elaboração própria, com honorários de 10% sobre a condenação
: Respondeu e provou os pagamentos = 129.8 | R$ 129,8 mil
: Não respondeu e foi condenada pelo total = 198 | R$ 198 mil | *

O Gráfico 1 mostra a diferença: R$ 68.200. Os comprovantes estavam no financeiro e ninguém os levou ao processo a tempo.

## A defesa é uma só, e não aceita segunda parte
A contestação precisa trazer todos os argumentos de uma vez, mesmo os que parecem se contradizer (Brasil, 2015, art. 336). A distribuidora pode dizer que já pagou R$ 62 mil, que parte da mercadoria chegou estragada e que uma das notas prescreveu. O que ficar de fora, em regra, não volta.

Cada fato do outro lado também pede resposta própria. Escrever apenas que "tudo é falso" equivale a não responder (art. 341). Por isso o prazo de 15 dias úteis é curto. Parte dele vai embora na busca de notas e mensagens, e o advogado só consegue escrever bem com esse material em mãos.

## Perdeu o prazo? O que ainda dá para fazer
A falta de resposta tem nome, revelia, e a lei permite ao juiz presumir verdadeiros os fatos da outra parte (Brasil, 2015, art. 344). O Superior Tribunal de Justiça (2022) trata essa presunção como relativa. Ela cede quando a história é inverossímil ou contraria os documentos do processo, e o valor pedido continua sujeito a prova.

A empresa revel pode entrar a qualquer momento, no estado em que o processo estiver (art. 346, parágrafo único). Pode também produzir provas, se chegar antes de a fase delas acabar (art. 349). Um comprovante juntado antes da sentença ainda serve. Os argumentos que só cabem na contestação, porém, ficam para trás. Entre eles está a cláusula de arbitragem, que perde efeito se não for alegada na primeira defesa (art. 337, § 6º).

## Por que empresas e pessoas não respondem
O silêncio é comum em outros países. Nos Estados Unidos, estudos reunidos pela organização Pew (2020) indicam que mais de 70% das ações de cobrança em alguns tribunais terminam sem defesa do devedor. Greiner e Matthews (2015) testaram em Boston, por sorteio, cartas simples enviadas a pessoas processadas por dívida. Elas explicavam o que fazer e praticamente dobraram a participação.

Os dois trabalhos tratam de consumidores, e o processo americano é outro. O que dá para copiar é a carta simples. Quem recebe a citação na sua empresa precisa saber, em uma folha, para quem mandar e em quantas horas. Se ela não existe na sua empresa, escreva-a antes da próxima carta.

## As primeiras 48 horas
1. Fotografe o envelope e anote a data e quem recebeu.
2. Localize o número do processo, o tipo de ação e o valor pedido.
3. Abra o processo eletrônico e confira a data em que a citação foi registrada.
4. Separe contrato, notas, comprovantes, mensagens e o nome de quem viveu o caso.
5. Interrompa conversas informais com a outra parte sobre reconhecer a dívida até a leitura do processo.

Se a citação chegou pelo portal da Justiça, a contagem é outra, e a falta de confirmação gera multa: veja a página sobre o [Domicílio Judicial Eletrônico](/artigos/domicilio-judicial-eletronico-multa-por-nao-confirmar-citacao/). Para saber se a cobrança ainda vale, confira os prazos de [dívida prescrita](/artigos/divida-prescrita-ainda-pode-ser-cobrada/). E, antes de decidir entre lutar e propor acordo, faça a conta de [quanto custa perder um processo](/artigos/quanto-custa-perder-um-processo-custas-e-honorarios/).
""",
 graficos=[],
 refs=["BRASIL. **Decreto-Lei nº 5.452, de 1º de maio de 1943**. Aprova a Consolidação das Leis do Trabalho. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452.htm>. Acesso em: 31 dez. 2026.",
  "BRASIL. **Lei nº 6.830, de 22 de setembro de 1980**. Dispõe sobre a cobrança judicial da Dívida Ativa da Fazenda Pública. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l6830.htm>. Acesso em: 31 dez. 2026.",
  "BRASIL. **Lei nº 9.099, de 26 de setembro de 1995**. Dispõe sobre os Juizados Especiais Cíveis e Criminais. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l9099.htm>. Acesso em: 31 dez. 2026.",
  "BRASIL. **Lei nº 10.406, de 10 de janeiro de 2002**. Institui o Código Civil. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm>. Acesso em: 31 dez. 2026.",
  "BRASIL. **Lei nº 13.105, de 16 de março de 2015**. Código de Processo Civil. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13105.htm>. Acesso em: 31 dez. 2026.",
  "GREINER, D. J.; MATTHEWS, A. **The problem of default, part I**. Cambridge: Harvard Law School, 2015. Resumo. Disponível em: <https://hls.harvard.edu/bibliography/the-problem-of-default-part-i>. Acesso em: 31 dez. 2026.",
  "PEW CHARITABLE TRUSTS. **How debt collectors are transforming the business of state courts**. Washington, DC, maio 2020. Disponível em: <https://www.pew.org/research-and-analysis/reports/2020/05/how-debt-collectors-are-transforming-the-business-of-state-courts>. Acesso em: 31 dez. 2026.",
  "SUPERIOR TRIBUNAL DE JUSTIÇA. **Efeitos da revelia no processo civil: as alegações do autor, o silêncio do réu e a análise do juiz**. Brasília, 4 set. 2022. Disponível em: <https://www.stj.jus.br/sites/portalp/Paginas/Comunicacao/Noticias/2022/04092022-Efeitos-da-revelia-no-processo-civil-as-alegacoes-do-autor--o-silencio-do-reu-e-a-analise-do-juiz.aspx>. Acesso em: 31 dez. 2026."],
 pitch="", msg="", chamada="",
 faq=[("O prazo de 15 dias conta sábado, domingo e feriado?", "Não. No processo civil, os prazos em dias contam apenas os dias úteis (Brasil, 2015, art. 219), e a Justiça do Trabalho segue a mesma lógica (Brasil, 1943, art. 775). Feriados da cidade e do Estado do tribunal também ficam fora, mas é a parte quem precisa conferir o calendário local. Entre 20 de dezembro e 20 de janeiro, a contagem para e depois continua de onde estava. Quem recebeu a citação em 14 de dezembro usa quatro dias úteis antes da pausa e tem mais onze a partir de 21 de janeiro. Prazos do contrato e de notificações particulares seguem outra regra e costumam ser em dias corridos."),
      ("A carta foi recebida por um funcionário sem poderes. A citação vale?", "Vale, na maior parte dos casos. A lei aceita a entrega a quem tenha poderes de gerência ou ao funcionário responsável pelo recebimento de correspondências (Brasil, 2015, art. 248, § 2º). A recepção terceirizada do condomínio comercial costuma entrar na mesma discussão. A citação cai quando o endereço não era mais da empresa ou quando a carta foi entregue a pessoa estranha, e isso precisa de prova: alteração contratual registrada, contrato de aluguel encerrado, foto da fachada. Se a empresa comparecer ao processo por conta própria, a falha fica suprida e o prazo passa a correr desse momento (art. 239, § 1º)."),
      ("Dá para pedir mais prazo ao juiz?", "O prazo para contestar é fixado em lei, e o pedido de extensão raramente é aceito. Há três caminhos previstos. O primeiro é a audiência de conciliação, que joga o início dos 15 dias para depois dela (Brasil, 2015, art. 335, I). O segundo é um acordo entre as partes, apresentado ao juiz, para mudar o calendário do processo. O terceiro é provar justa causa, um fato alheio à vontade que impediu o ato, como a indisponibilidade do sistema do tribunal. Férias do sócio, troca de contador ou demora em localizar documentos não entram nessa lista. Em execução, o pedido de parcelamento em até seis vezes também precisa ser feito dentro do prazo dos embargos (art. 916)."),
      ("Posso responder sem advogado?", "No processo comum, na execução e na monitória, não: a defesa precisa ser assinada por advogado. No Juizado Especial Cível, a empresa pode comparecer sem ele em causas de até 20 salários mínimos, que em 2027 equivalem a R$ 34.860, mas o recurso exige advogado (Brasil, 1995, arts. 9º e 41). Na Justiça do Trabalho, a lei permite que a empresa se apresente sozinha na primeira instância. A permissão não reduz o risco: a defesa tem de trazer todos os argumentos de uma vez, e o que não for contestado de modo específico pode ser considerado verdadeiro (Brasil, 2015, art. 341). Em causas pequenas, compare o valor pedido com o custo da defesa."),
      ("Fui citado por uma dívida que já paguei. Basta mandar o comprovante?", "Não basta mandar ao credor. O comprovante precisa entrar no processo, com a petição, dentro do prazo. Junte o recibo, o extrato bancário e a nota a que o pagamento se refere, e explique a ligação entre os três, porque um PIX sem descrição permite dizer que quitava outra compra. Se a cobrança alcança valor já pago, o Código Civil prevê a devolução em dobro do que foi pedido a mais (Brasil, 2002, art. 940), desde que a má-fé fique provada, e o pedido pode ser feito na própria defesa. Na falta de recibo, mensagens em que o fornecedor confirma a entrada do dinheiro também servem de prova.")],
 fontes=[], leia=["divida-prescrita-ainda-pode-ser-cobrada", "conta-da-empresa-bloqueada-judicialmente", "domicilio-judicial-eletronico-multa-por-nao-confirmar-citacao"],
 casos=[("A citação chegou e não sei quando vence", "O último dia depende do tipo de ação e da data em que a citação entrou no processo. Abrimos os autos, contamos os dias úteis do seu tribunal e entregamos a data por escrito.", "Olá! Minha empresa recebeu uma citação e preciso saber até que dia posso responder."),
        ("O prazo já passou", "A empresa pode entrar no processo no ponto em que ele está e ainda juntar provas, se a fase não terminou. Verificamos também se a carta foi entregue no endereço certo.", "Olá! Minha empresa perdeu o prazo de defesa em um processo e quero saber o que ainda pode ser feito."),
        ("É uma ação trabalhista", "O que conta é a data da audiência. Preparamos a defesa, os controles de ponto e o preposto, que precisa conhecer os fatos e fala em nome da empresa.", "Olá! Recebi uma notificação trabalhista com audiência marcada e preciso organizar a defesa da empresa.")],
 venda=dict(h="R$ 68.200: a diferença entre responder e deixar o prazo passar",
  abre="No exemplo desta página, a perda veio de recibos que ficaram no financeiro enquanto o prazo corria. Mesmo quando a dívida existe, a defesa corrige o valor e abre a negociação. Ao receber a citação, a Soléo Consultoria Empresarial trabalha com você nesta ordem:",
  faz=["conta o prazo nos autos, com o recesso e os feriados do seu tribunal, e informa o último dia por escrito;", "monta a lista de documentos por argumento: o que foi pago, o que não foi entregue, o que prescreveu;", "compara o custo de defender, de parcelar e de propor acordo antes de a contestação ser protocolada."],
  manda="Envie primeiro a foto de todas as páginas recebidas e a data em que chegaram. Com o número do processo, localizamos o prazo e dizemos quais documentos separar.",
  prazo="15 dias úteis no processo comum; em execução, 3 dias para pagar com os honorários pela metade.",
  msg="Olá! Minha empresa foi citada em um processo. Quero conferir o prazo e organizar a resposta."))
TEMA = "clientes-e-responsabilidade"
AREA = "responsabilidade-civil"
ANCORA = "Empresa citada: como contar os 15 dias e o que fazer nas primeiras 48 horas"
CONVITE = ("Recebeu uma citação e não sabe o último dia? Contamos o prazo no processo, com os feriados do seu tribunal.", None)
CAPA = ("consult", lambda c: f'{c.doc(230,130,300,390,9)}{c.arrow(565,325,675,325)}{c._cal(720,175,"DIAS","15")}')
