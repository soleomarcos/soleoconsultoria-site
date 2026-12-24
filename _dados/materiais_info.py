# -*- coding: utf-8 -*-
"""Materiais com cadastro (/materiais/). Página, amostra e texto de cada um.
Os arquivos completos NÃO ficam neste repositório, que é público: estão no Drive do atendimento@ e saem por e-mail
(_materiais/apps_script/Codigo.gs). A chave de cada material aqui é a mesma do script.
ENDPOINT é o endereço do app da Web publicado; vazio, o pedido não é enviado e o gerador avisa."""
ENDPOINT = "https://script.google.com/macros/s/AKfycbzleZaiZggaHsjDuXsOwR24SJBnzy8cwwnfbzRw9n0zH7bjeWquZMwa-caTzj5gUhkP/exec"

A, R, T = "/artigos/", "/areas-de-atuacao/", "/temas/"
MTE = ("Perguntas e respostas sobre o fim da escala 6x1 (Ministério do Trabalho e Emprego)", "https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/fim-da-escala-6-x-1")
P2041 = ("Portaria MTE 2.041/2026, texto compilado (Ministério do Trabalho e Emprego)", "https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/legislacao/portarias-1/portarias-vigentes-3/Portaria2041de19denovembrode2026compiladaem11.12.26.pdf")
CLT = ("CLT, texto atualizado (Planalto)", "https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452compilado.htm")
CC = ("Código Civil (Planalto)", "https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm")
LC214 = ("Lei Complementar 214/2025 (Planalto)", "https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm")

GRUPOS = [
    ("jornada", "Jornada 5x2", "Desde 16 de dezembro de 2026, o limite é de 42 horas por semana, com dois dias de descanso. Em 16 de dezembro de 2027, cai para 40."),
    ("marco", "Decisões de março", "A CBS começa a ser cobrada em 1º de março de 2027. Até o dia 31, a empresa do Simples escolhe se recolhe CBS e IBS dentro ou fora do DAS."),
    ("rotina", "Caixa, contratos e equipe", "O que se repete todo mês na empresa: pagar, cobrar, contratar, avaliar e corrigir."),
]
PERFIS = [("dono", "Dono ou sócio"), ("gerente", "Gerente ou RH"), ("funcionario", "Funcionário"), ("contador", "Contador")]

M = [
 dict(slug="jornada-5x2-empresa", grupo="jornada", perfis=["dono", "gerente", "contador"], tema="equipe-e-trabalho",
  nome="Kit da jornada 5x2 para empresas", curto="Custo da mudança em 42 e 40 horas, comunicado à equipe, termo aditivo e lista de conferência.",
  title="Jornada 5x2 na empresa: planilha de custo e aditivo",
  desc="Calcule o custo da jornada de 42 e 40 horas e receba o comunicado à equipe, o termo aditivo comentado e a lista de conferência. Grátis, por e-mail.",
  h1="Kit da jornada 5x2: custo, comunicado e aditivo",
  lead="A redução para 42 horas já vale, e a de 40 chega em dezembro de 2027. Este kit mostra quanto a mudança custa em cada função e traz os documentos para registrar a nova jornada com a equipe.",
  arquivos=[("Excel", "Planilha de custo", "Compara hora extra e contratação em cada função, com 42 e com 40 horas."),
            ("Word", "Comunicado, aditivo e lista de conferência", "Modelos com campos para preencher e comentários em cada cláusula.")],
  amostras=[("Resumo da planilha com o custo por mês em 42 e 40 horas", "Resumo da planilha, com os dados de exemplo."), ("Início da lista de conferência da empresa", "Início da lista de conferência, em Word.")],
  corpo="""<h2>O que mudou na jornada</h2>
<table><thead><tr><th scope="col">Item</th><th scope="col">Até 15/12/2026</th><th scope="col">De 16/12/2026 a 15/12/2027</th><th scope="col">A partir de 16/12/2027</th></tr></thead><tbody>
<tr><td>Limite por semana</td><td>44 horas</td><td>42 horas</td><td>40 horas</td></tr>
<tr><td>Descanso por semana</td><td>1 dia</td><td>2 dias</td><td>2 dias</td></tr>
<tr><td>Divisor do valor da hora</td><td>220</td><td>210</td><td>200</td></tr>
<tr><td>Salário do mês</td><td>Valor do contrato</td><td>Não diminui</td><td>Não diminui</td></tr></tbody></table>
<h2>Onde aparece o custo</h2>
<p>O salário fica igual, mas a hora passa a valer mais. Quem ganha R$ 2.100 tinha a hora em R$ 9,55 e agora tem em R$ 10,00. A hora extra sobe na mesma proporção.</p>
<p>O segundo efeito são as horas que deixam de ser trabalhadas. A empresa pode repor com hora extra, contratar ou reorganizar os turnos. No exemplo da planilha, repor 16 horas por semana custa R$ 1.474 por mês com hora extra e R$ 6.040 com a contratação. Quando as horas a repor aumentam, a comparação muda, e por isso a conta é feita função por função.</p>
<h2>Os cinco dias de 8h24</h2>
<p>Para chegar às 42 horas em cinco dias, muitas empresas adotaram 8h24 por dia. O STF manteve esse horário sem hora extra até 15 de dezembro de 2027, se a norma coletiva não previr outra distribuição. Dias de duração diferente dependem de negociação coletiva.</p>""",
  passos=["Preencha o regime da empresa, o faturamento e a margem de contribuição.", "Liste as funções, com o número de pessoas, o salário e as horas de hoje. Marque quais horas precisam ser repostas.", "Compare hora extra e contratação e veja quanto é preciso vender para pagar a diferença.", "Leia a convenção coletiva, ajuste o aditivo e entregue o comunicado à equipe."],
  faq=[("A empresa pode reduzir o salário junto com a jornada?", "Não. A redução da jornada não autoriza reduzir o salário. O que muda é o divisor usado para calcular o valor da hora."),
       ("Preciso assinar um aditivo com cada empregado?", "A regra vale mesmo sem aditivo. O documento serve para registrar horário, descansos e salário, o que ajuda se houver fiscalização ou ação trabalhista."),
       ("A fiscalização já pode multar?", "Nos primeiros 90 dias, a primeira visita é de orientação, conforme a portaria do Ministério do Trabalho e Emprego. Esse período termina em meados de março de 2027."),
       ("A regra vale para quem trabalha em contrato com órgão público?", "Os dois descansos por semana valem desde já. A redução de horas, para quem fica dedicado ao contrato, começa com o aditivo do contrato ou, no máximo, um ano depois da publicação da Emenda.")],
  rel=["planilha-escala-5x2", "modelo-advertencia-e-suspensao"], links=[("/servicos/adequacao-escala-5x2/", "Serviço de adequação à escala 5x2"), ("/calculadora-custo-funcionario/", "Calculadora: quanto custa um funcionário"), (R+"trabalhista-preventivo/", "Trabalhista preventivo")],
  fontes=[MTE, P2041], msg="Olá! Vi o kit da jornada 5x2 e quero adequar os horários e contratos da minha empresa.",
  cta=("Sua escala passa das 42 horas?", "Envie os horários e o número de pessoas por função. Analisamos a convenção coletiva, o custo e os contratos com você.")),

 dict(slug="planilha-escala-5x2", grupo="jornada", perfis=["gerente", "dono"], tema="equipe-e-trabalho",
  nome="Planilha de escala 5x2", curto="Monte quatro semanas de escala e veja na hora folga, domingo, descanso e cobertura que não fecham.",
  title="Planilha de escala 5x2 com conferência automática",
  desc="Monte a escala 5x2 de quatro semanas em Excel. A planilha confere as duas folgas, os domingos, as 11 horas de descanso, o limite de horas e a cobertura.",
  h1="Planilha de escala 5x2 que confere as folgas",
  lead="Escreva o turno de cada pessoa e a planilha aponta o que não fecha: semana sem duas folgas, domingos seguidos, descanso curto entre turnos, horas acima do limite ou dia sem gente suficiente.",
  arquivos=[("Excel", "Escala 5x2 de quatro semanas", "Para até vinte pessoas e seis turnos, com um exemplo de loja já preenchido. A cobertura diária é calculada para os dois turnos principais.")],
  amostras=[("Escala de quatro semanas com turnos e folgas de oito pessoas", "Escala de exemplo, com a cobertura de cada turno embaixo."), ("Aba de turnos, com horários e número mínimo de pessoas por dia", "Turnos e número mínimo de pessoas por dia.")],
  corpo="""<h2>O que a planilha confere</h2>
<table><thead><tr><th scope="col">Regra</th><th scope="col">Como a planilha avalia</th></tr></thead><tbody>
<tr><td>Descanso semanal</td><td>Dois dias em cada semana, contada de segunda a domingo</td></tr>
<tr><td>Horas da semana</td><td>42 agora. Em 16/12/2027, troque o limite para 40</td></tr>
<tr><td>Dias seguidos</td><td>No máximo seis</td></tr>
<tr><td>Entre um turno e outro</td><td>Pelo menos 11 horas</td></tr>
<tr><td>Domingo no comércio</td><td>Folga ao menos uma vez a cada três semanas</td></tr>
<tr><td>Domingo nas demais atividades</td><td>Folga, de preferência, uma vez a cada quatro semanas</td></tr>
<tr><td>Domingo para mulheres</td><td>Escala quinzenal (CLT, art. 386)</td></tr></tbody></table>
<h2>As folgas não precisam ser juntas</h2>
<p>A empresa pode dar sábado e domingo ou dividir os descansos, como terça e domingo. Para loja, restaurante e outros negócios que abrem todos os dias, folgas separadas facilitam a cobertura. A convenção coletiva pode trazer regra própria, então leia a sua antes de publicar a escala.</p>
<h2>O que fica fora da conta</h2>
<p>Feriados, hora noturna reduzida, 12x36 e turnos ininterruptos seguem outras regras, e a planilha não os confere. Ao virar o mês, confira também os últimos dias da escala anterior, porque a sequência de dias trabalhados continua.</p>""",
  passos=["Na aba Turnos, informe os horários e quantas pessoas você precisa por dia.", "Na aba Escala, escreva a primeira segunda-feira, os nomes e a regra de domingo de cada pessoa.", "Preencha os 28 dias com o código do turno ou F para folga.", "Corrija o que ficar em vermelho e deixe a escala impressa em local visível."],
  faq=[("Como funciona a escala 5x2?", "São cinco dias de trabalho e dois de descanso remunerado em cada semana, juntos ou separados. Desde 16/12/2026, o limite é de 42 horas semanais."),
       ("O empregado pode trabalhar no dia da folga?", "Pode, se a empresa der outra folga na mesma semana ou pagar o dia em dobro. As horas também contam para o limite semanal."),
       ("A planilha abre no Google Planilhas?", "Abre. Envie o arquivo ao seu Drive e abra com o Google Planilhas. As fórmulas são comuns, sem macro."),
       ("Serve para a escala 12x36?", "Não. A 12x36 continua permitida, mas tem conta própria.")],
  rel=["jornada-5x2-empresa", "avaliacao-de-desempenho"], links=[("/servicos/adequacao-escala-5x2/", "Serviço de adequação à escala 5x2"), (R+"trabalhista-preventivo/", "Trabalhista preventivo"), (T+"equipe-e-trabalho/", "Equipe e trabalho: guia de leitura")],
  fontes=[MTE, P2041, CLT], msg="Olá! Vi a planilha de escala 5x2 e preciso de ajuda com a escala da minha equipe.",
  cta=("A escala não fecha com a equipe atual?", "Conte quantas pessoas você tem e os horários de funcionamento. Avaliamos com você turnos, contratação e acordo coletivo.")),

 dict(slug="guia-escala-5x2-funcionario", grupo="jornada", perfis=["funcionario"], tema="equipe-e-trabalho",
  nome="Guia da escala 5x2 para o funcionário", curto="Folgas, valor da hora e uma planilha para comparar o ponto com o contracheque.",
  title="Escala 5x2: guia do funcionário e planilha de horas",
  desc="Entenda as duas folgas, o limite de 42 horas e o novo valor da hora extra. Receba o guia em PDF e a planilha para conferir o ponto e o contracheque.",
  h1="Escala 5x2: o que mudou para quem trabalha com carteira assinada",
  lead="Você passou a ter dois dias de descanso pagos por semana e limite de 42 horas, sem redução do salário. O guia explica cada ponto, e a planilha compara as suas horas com o que veio no contracheque.",
  arquivos=[("PDF", "Guia do funcionário", "Três páginas com as regras, dúvidas comuns e uma mensagem pronta para o RH."),
            ("Excel", "Confira as suas horas", "Você lança o ponto e a planilha estima as horas extras do período.")],
  amostras=[("Primeira página do guia da escala 5x2", "Primeira página do guia."), ("Planilha para anotar entrada, intervalo e saída de cada dia", "Planilha de horas, com um exemplo preenchido.")],
  corpo="""<h2>Quanto vale a sua hora agora</h2>
<table><thead><tr><th scope="col">Salário de R$ 2.100</th><th scope="col">Conta</th><th scope="col">Valor da hora</th></tr></thead><tbody>
<tr><td>Antes, com 44 horas</td><td>2.100 ÷ 220</td><td>R$ 9,55</td></tr>
<tr><td>Agora, com 42 horas</td><td>2.100 ÷ 210</td><td>R$ 10,00</td></tr>
<tr><td>A partir de 16/12/2027, com 40 horas</td><td>2.100 ÷ 200</td><td>R$ 10,50</td></tr></tbody></table>
<p>Quatro horas extras no mês, com adicional de 50%, dão R$ 60,00. Se as horas extras são habituais, soma-se 1/6 pelo reflexo no descanso, mais R$ 10,00.</p>
<h2>Quem escolhe os dias de folga</h2>
<p>A empresa define os dias, respeitando a convenção coletiva e o rodízio dos domingos. As folgas podem ser separadas. Se você trabalhar no dia da folga, recebe outra na mesma semana ou o dia pago em dobro.</p>
<h2>Se a conta não fechar</h2>
<p>Peça ao RH o espelho de ponto e a explicação do cálculo. Muitas diferenças vêm de ponto não registrado, banco de horas ou da tolerância de minutos. O guia traz uma mensagem pronta para esse pedido.</p>""",
  passos=["Peça o espelho de ponto do mês e confira os horários.", "Conte as folgas de cada semana.", "Lance entradas e saídas na planilha.", "Compare a estimativa com as linhas de hora extra do contracheque."],
  faq=[("Meu salário pode diminuir com a nova jornada?", "Não. O limite de horas caiu, mas o salário do mês continua igual."),
       ("Eu já trabalhava 40 horas. Muda alguma coisa?", "A sua jornada não diminui, mas você também passa a ter duas folgas por semana."),
       ("Cinco dias de 8h24 geram hora extra?", "Não, até 15 de dezembro de 2027, se a norma coletiva não disser outra coisa. O STF manteve essa regra em dezembro de 2026."),
       ("Vale para empregado doméstico e aprendiz?", "Sim. Estagiários seguem outra lei, e algumas categorias têm jornada própria.")],
  rel=["planilha-escala-5x2", "avaliacao-de-desempenho"], links=[(T+"equipe-e-trabalho/", "Equipe e trabalho: guia de leitura"), ("/boletim/", "Boletim Empresarial Diário")],
  fontes=[MTE, P2041, CLT], msg="Olá! Vi o guia da escala 5x2 no site e quero falar sobre a jornada na empresa.",
  cta=("Você cuida de uma equipe?", "Se a escala, o ponto ou os contratos da empresa ainda não foram ajustados, fale conosco.")),

 dict(slug="simples-dentro-ou-fora-do-das", grupo="marco", perfis=["dono", "contador"], tema="simples-nacional-e-regimes",
  nome="Simples: CBS e IBS dentro ou fora do DAS", curto="Planilha que compara os dois caminhos e guia com o que fazer em janeiro, fevereiro e março.",
  title="Simples 2027: CBS e IBS dentro ou fora do DAS",
  desc="Compare quanto sobra para a empresa do Simples com CBS e IBS dentro ou fora do DAS e veja o crédito do cliente. Planilha e guia grátis, por e-mail.",
  h1="Simples em 2027: recolher CBS e IBS dentro ou fora do DAS",
  lead="De 1º a 31 de março, a empresa do Simples escolhe como recolhe CBS e IBS de julho a dezembro. A planilha faz a conta com os seus números, e o guia mostra o que decidir antes dessa data.",
  arquivos=[("Excel", "Dentro ou fora do DAS", "Compara imposto, crédito do cliente e o que sobra para a empresa nos dois caminhos."),
            ("PDF", "As decisões de março de 2027", "Três páginas para todos os regimes, com tarefas de janeiro a março.")],
  amostras=[("Comparação entre CBS e IBS no DAS e por fora", "Comparação de uma empresa de serviços do Anexo III."), ("Trecho do guia com a decisão por regime de tributação", "Trecho do guia em PDF.")],
  corpo="""<h2>Um exemplo com números</h2>
<p>Uma empresa de serviços do Anexo III, com receita de R$ 1,2 milhão em 12 meses e R$ 100 mil no mês, compra R$ 20 mil com nota e vende 70% a empresas que tomam crédito.</p>
<table><thead><tr><th scope="col">Por mês</th><th scope="col">Tudo no DAS</th><th scope="col">CBS e IBS por fora</th></tr></thead><tbody>
<tr><td>DAS</td><td>R$ 13.030</td><td>R$ 10.393</td></tr>
<tr><td>CBS e IBS a recolher por fora</td><td>Não há</td><td>R$ 7.942</td></tr>
<tr><td>Crédito que os clientes empresas recebem</td><td>R$ 1.514</td><td>R$ 7.191</td></tr>
<tr><td>Sobra depois de tributos e compras</td><td>R$ 64.870</td><td>R$ 65.243</td></tr></tbody></table>
<p>A diferença de R$ 373 por mês é pequena e ainda precisa pagar o custo de apurar mais dois tributos. O crédito do cliente, porém, fica quase cinco vezes maior, e isso pode decidir uma venda.</p>
<h2>Quem costuma ganhar em cada caminho</h2>
<p>Quem vende quase tudo ao consumidor, em geral, fica melhor no DAS, porque o consumidor não toma crédito. A exceção é quem compra muito com nota e trabalha com margem pequena, como um mercado. Quem vende a empresas do Lucro Presumido ou Real precisa simular.</p>
<h2>A data ainda pode mudar?</h2>
<p>O início da cobrança em 1º de março vem do acordo homologado no Supremo Tribunal Federal em 21/12/2026. O acordo está em vigor e ainda será analisado pelo plenário. O manual da Receita Federal prevê a opção em março, mas até 24/12/2026 não localizamos o ato com os dias exatos de 2027. Confira o Portal do Simples Nacional antes de registrar a escolha.</p>""",
  passos=["Liste os maiores clientes e o regime de cada um.", "Preencha receita, compras com nota e percentual de vendas a empresas.", "Compare a sobra e o crédito do cliente nos dois caminhos.", "Teste outros valores. Se o resultado muda com facilidade, a decisão pede uma análise mais completa."],
  faq=[("Quem não escolher sai do Simples?", "Não. Quem não fizer a opção continua recolhendo tudo no DAS."),
       ("Por quanto tempo vale a escolha de março?", "Vale para o semestre de julho a dezembro de 2027."),
       ("Recolher por fora tira a empresa do Simples?", "Não. Só a CBS e o IBS passam a ser apurados pelo regime regular. Os demais tributos continuam no DAS."),
       ("A planilha serve para MEI?", "Não. MEI, receita acima de R$ 3,6 milhões, Imposto Seletivo e receitas em mais de um anexo pedem cálculo próprio.")],
  rel=["triagem-carteira-simples", "planilha-fluxo-de-caixa-13-semanas"], links=[(A+"reforma-tributaria-simples-nacional-o-que-muda/", "Simples Nacional na reforma: o que muda"), (A+"como-precificar-com-cbs-e-ibs/", "Como formar preço com CBS e IBS")],
  fontes=[LC214, ("Portal do Simples Nacional (Receita Federal)", "https://www8.receita.fazenda.gov.br/SimplesNacional/")], msg="Olá! Usei o material sobre CBS e IBS dentro ou fora do DAS e quero decidir com os números da minha empresa.",
  cta=("A escolha vale para o semestre inteiro", "Envie o extrato do DAS e a lista dos maiores clientes. Fazemos a comparação com você antes de 31 de março.")),

 dict(slug="triagem-carteira-simples", grupo="marco", perfis=["contador"], tema="simples-nacional-e-regimes",
  nome="Triagem da carteira do contador", curto="Uma linha por cliente e a ordem de quem precisa de conversa antes de 31 de março.",
  title="Triagem de clientes do Simples para março de 2027",
  desc="Planilha para contadores: classifique a carteira do Simples por prioridade na opção de CBS e IBS fora do DAS e veja a diferença estimada por cliente.",
  h1="Triagem da carteira: quais clientes do Simples atender primeiro",
  lead="Nem todo cliente do Simples precisa de simulação completa até 31 de março. A planilha usa oito dados de cada empresa, estima a diferença entre os dois caminhos e indica por quem começar.",
  arquivos=[("Excel", "Triagem da carteira", "Até duzentas empresas, com prioridade, diferença estimada, resumo e mensagem para pedir os dados.")],
  amostras=[("Planilha com uma linha por empresa e os dados de cada uma", "Uma linha por empresa. Os exemplos podem ser apagados."), ("Resumo da carteira com prioridade, quantidade e o que fazer", "Resumo da carteira e calendário de trabalho.")],
  corpo="""<h2>Como a prioridade é definida</h2>
<table><thead><tr><th scope="col">Prioridade</th><th scope="col">O que fazer</th></tr></thead><tbody>
<tr><td>Alta</td><td>Conversar em janeiro ou fevereiro, com números reais e a lista de clientes da empresa</td></tr>
<tr><td>Média</td><td>Simular de novo com o faturamento de janeiro e perguntar aos três maiores clientes</td></tr>
<tr><td>Baixa</td><td>Registrar por escrito que a empresa fica no DAS e o motivo</td></tr>
<tr><td>Analisar à parte</td><td>Receita acima de R$ 3,6 milhões em 12 meses ou MEI</td></tr></tbody></table>
<h2>Um calendário que cabe no escritório</h2>
<p>A triagem pronta até 22 de janeiro deixa fevereiro para as conversas de prioridade alta. O fechamento interno sugerido é 19 de março, com folga para problema de acesso ao portal. O prazo final é 31 de março.</p>
<h2>Registre também quem fica no DAS</h2>
<p>O cliente que não muda precisa saber que a escolha foi analisada. Uma mensagem com o motivo evita a pergunta de julho, quando um comprador pedir o crédito cheio.</p>""",
  passos=["Envie aos clientes a mensagem da planilha e peça os dados.", "Preencha uma linha por empresa.", "Filtre a prioridade alta e marque as conversas.", "Registre a decisão e a data em cada linha."],
  faq=[("De onde saem os dados de cada empresa?", "A receita e o anexo estão no extrato do DAS. As compras com nota vêm dos documentos fiscais, e o percentual de vendas a empresas pode ser estimado com o cliente."),
       ("A planilha substitui a simulação completa?", "Não. Ela mostra por onde começar. Para decidir, faça a simulação com os números reais do cliente."),
       ("Funciona para clientes do Lucro Presumido?", "Eles aparecem como “Fora desta escolha”, porque já ficam no regime regular de CBS e IBS."),
       ("Vocês trabalham junto com o contador?", "Sim. O cliente continua com o escritório, e nós entramos na parte jurídica e tributária que você indicar.")],
  rel=["simples-dentro-ou-fora-do-das", "roteiro-de-cobranca"], links=[("/parceiros/", "Trabalho em parceria com contadores"), (A+"credito-de-cbs-e-ibs-como-funciona/", "Como funciona o crédito de CBS e IBS")],
  fontes=[LC214, ("Portal do Simples Nacional (Receita Federal)", "https://www8.receita.fazenda.gov.br/SimplesNacional/")], msg="Olá! Sou contador, vi a triagem da carteira do Simples e quero conversar sobre um trabalho em parceria.",
  cta=("Precisa de apoio nos casos mais difíceis?", "Trabalhamos com o seu escritório nas simulações, nos contratos e nos pareceres, sem disputar a contabilidade do cliente.")),

 dict(slug="planilha-fluxo-de-caixa-13-semanas", grupo="rotina", perfis=["dono", "gerente"], tema="caixa-credito-e-dividas",
  nome="Fluxo de caixa de 13 semanas", curto="Veja em que semana o dinheiro aperta e quanto o sócio pode retirar sem comprometer o caixa.",
  title="Planilha de fluxo de caixa de 13 semanas",
  desc="Planilha de fluxo de caixa semanal: descubra em que semana falta dinheiro, teste atraso de clientes e separe a retirada do sócio. Grátis, por e-mail.",
  h1="Planilha de fluxo de caixa para as próximas 13 semanas",
  lead="Treze semanas são um trimestre, tempo suficiente para cobrar, negociar ou adiar uma compra antes de faltar dinheiro. A planilha mostra a semana mais apertada e separa a conta da empresa da conta do sócio.",
  arquivos=[("Excel", "Caixa de 13 semanas", "Lançamentos que se repetem sozinhos, gráfico, teste de atraso de clientes e aviso de saldo baixo.")],
  amostras=[("Resumo do caixa com menor saldo, retirada e gráfico", "Resumo com o menor saldo e o gráfico das duas contas."), ("Entradas e saídas da empresa em cada semana", "Entradas e saídas, semana a semana.")],
  corpo="""<h2>Por que olhar por semana</h2>
<p>O resultado do mês pode ser positivo e, ainda assim, faltar dinheiro no dia da folha. No exemplo da planilha, a empresa começa com R$ 22.000 e termina o trimestre com R$ 64.300. Na segunda semana, porém, o saldo cai para R$ 7.600, abaixo da reserva de R$ 10.000.</p>
<h2>O que fazer quando aparece uma semana no vermelho</h2>
<table><thead><tr><th scope="col">Ordem</th><th scope="col">Medida</th><th scope="col">Custo</th></tr></thead><tbody>
<tr><td>1</td><td>Cobrar os atrasados</td><td>Nenhum juro</td></tr>
<tr><td>2</td><td>Oferecer desconto para pagamento à vista</td><td>O desconto</td></tr>
<tr><td>3</td><td>Negociar prazo com fornecedor antes do vencimento</td><td>Em geral, baixo</td></tr>
<tr><td>4</td><td>Adiar compra e retirada</td><td>Nenhum juro</td></tr>
<tr><td>5</td><td>Tomar crédito, comparando o custo efetivo total</td><td>Juros, tarifas e seguro</td></tr></tbody></table>
<h2>Empresa e sócio em contas separadas</h2>
<p>A retirada sai da empresa e entra na conta do sócio, com valor e data definidos. Quando o gasto pessoal passa da retirada, a diferença costuma sair da empresa sem registro. A planilha compara os dois números e calcula a retirada que mantém a reserva.</p>""",
  passos=["Informe a primeira segunda-feira e os saldos de hoje.", "Lance o que vai entrar e sair. O que se repete é lançado uma vez só.", "Teste o atraso de clientes: troque 100% por 80%.", "Atualize os saldos toda segunda-feira."],
  faq=[("Qual a diferença entre fluxo de caixa e lucro?", "O lucro considera a venda quando ela acontece. O caixa considera a data em que o dinheiro entra ou sai. Uma venda a prazo pode dar lucro hoje e só pagar contas em 60 dias."),
       ("Preciso saber usar Excel?", "Basta preencher as células de fundo claro. As fórmulas já estão prontas, sem macro."),
       ("Qual reserva mínima devo usar?", "Um ponto de partida é o valor de uma folha de pagamento. Ajuste conforme a variação das suas vendas."),
       ("A planilha funciona no celular?", "Ela abre no Google Planilhas e no Excel do celular, mas o preenchimento é mais fácil no computador.")],
  rel=["roteiro-de-cobranca", "simples-dentro-ou-fora-do-das"], links=[(A+"financiamento-ou-capital-de-giro-custo-total/", "Financiamento ou capital de giro: como comparar o custo"), (A+"pro-labore-o-que-e-como-calcular/", "Pró-labore: como definir o valor")],
  fontes=[], msg="Olá! Usei a planilha de caixa de 13 semanas e quero analisar o caixa e as dívidas da minha empresa.",
  cta=("Faltou dinheiro em alguma semana?", "Envie o resumo da planilha. Analisamos com você o que renegociar, o que cobrar e se o crédito faz sentido.")),

 dict(slug="modelos-de-contrato-comentados", grupo="rotina", perfis=["dono", "gerente"], tema="contratos",
  nome="Quatro contratos comentados", curto="Prestação de serviço, confidencialidade, parceria e distrato, com a explicação de cada cláusula.",
  title="Modelos de contrato comentados: serviço e parceria",
  desc="Quatro modelos em Word para empresas: prestação de serviço, confidencialidade, parceria comercial e distrato, com comentário em cada cláusula. Grátis.",
  h1="Quatro modelos de contrato, comentados cláusula por cláusula",
  lead="Um modelo sem explicação costuma ser assinado com a cláusula errada. Nestes quatro contratos entre empresas, os comentários dizem para que serve cada cláusula e o que costuma dar problema.",
  arquivos=[("Word", "Quatro contratos comentados", "Dez páginas, com campos em amarelo para preencher e comentários para apagar antes de assinar.")],
  amostras=[("Primeiras cláusulas do contrato de prestação de serviço, com comentários", "Primeiras cláusulas do contrato de prestação de serviço."), ("Quadro que explica quando usar cada contrato", "Quando usar cada contrato e o erro mais comum.")],
  corpo="""<h2>Qual contrato usar</h2>
<table><thead><tr><th scope="col">Contrato</th><th scope="col">Quando usar</th><th scope="col">Erro mais comum</th></tr></thead><tbody>
<tr><td>Prestação de serviço</td><td>Consultoria, manutenção, marketing, tecnologia</td><td>Escopo vago: o cliente pede mais e o preço não acompanha</td></tr>
<tr><td>Confidencialidade</td><td>Antes de abrir números, clientes ou projetos</td><td>Assinar depois de enviar os documentos</td></tr>
<tr><td>Parceria comercial</td><td>Indicação de clientes ou venda conjunta</td><td>Não dizer de quem é o cliente quando a parceria termina</td></tr>
<tr><td>Distrato</td><td>Encerrar um contrato de comum acordo</td><td>Parar de prestar ou de pagar sem quitação por escrito</td></tr></tbody></table>
<h2>Três cláusulas que merecem atenção</h2>
<p><b>Escopo.</b> Escreva o que está incluído e também o que não está: número de revisões, visitas e horas de suporte. É a cláusula que mais evita disputa.</p>
<p><b>Multa.</b> A multa não pode passar do valor da obrigação principal, e o juiz deve reduzi-la se for excessiva. Para cobrar prejuízo acima da multa, o contrato precisa prever isso.</p>
<p><b>Foro.</b> Desde 2024, a cidade escolhida precisa ter relação com o domicílio de uma das partes ou com o lugar da obrigação.</p>
<h2>Testemunhas ainda são necessárias?</h2>
<p>Com duas testemunhas, o contrato que traz dívida certa e vencida pode ser cobrado por execução, sem passar antes por uma ação mais longa. Na assinatura eletrônica com integridade conferida por provedor, elas são dispensadas.</p>""",
  passos=["Escolha o contrato pelo quadro da primeira página.", "Confira o CNPJ e quem pode assinar pela outra empresa.", "Preencha os campos em amarelo e leia os comentários.", "Apague os comentários, anexe a proposta e assine."],
  faq=[("Posso usar os modelos com consumidor?", "Não. Os modelos são para contratos entre empresas. Venda a consumidor segue o Código de Defesa do Consumidor."),
       ("Servem para contratar um prestador que trabalha todo dia na empresa?", "Se a pessoa cumpre horário e recebe ordens, o contrato de serviço não afasta o vínculo de emprego. Analise o caso antes de assinar."),
       ("O contrato precisa de firma reconhecida?", "Em regra, não. Para esses quatro modelos, a assinatura das partes basta, e as testemunhas facilitam a cobrança."),
       ("Vocês revisam o contrato preenchido?", "Sim. Envie o arquivo e o contexto da negociação. A primeira conversa é gratuita, e a revisão é feita por proposta.")],
  rel=["roteiro-de-cobranca", "jornada-5x2-empresa"], links=[(R+"contratos-empresariais/", "Contratos empresariais"), (A+"contratos-longo-prazo-reforma-tributaria-clausulas/", "Cláusulas de tributos em contratos longos")],
  fontes=[CC, ("Código de Processo Civil, arts. 63 e 784 (Planalto)", "https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13105.htm"), ("Lei 9.610/1998, direitos autorais (Planalto)", "https://www.planalto.gov.br/ccivil_03/leis/l9610.htm")], msg="Olá! Vi os contratos comentados no site e quero revisar um contrato da minha empresa.",
  cta=("Vai assinar um contrato importante?", "Envie a minuta. Apontamos as cláusulas que trazem risco e sugerimos a redação para negociar.")),

 dict(slug="roteiro-de-cobranca", grupo="rotina", perfis=["dono", "gerente"], tema="caixa-credito-e-dividas",
  nome="Roteiro de cobrança", curto="Calendário, mensagens prontas, acordo de parcelamento e confissão de dívida.",
  title="Roteiro de cobrança: mensagens e acordo de dívida",
  desc="Calendário de cobrança do lembrete ao protesto, sete mensagens prontas, acordo de parcelamento e confissão de dívida em Word. Grátis, por e-mail.",
  h1="Roteiro de cobrança de clientes, do lembrete ao acordo",
  lead="Cobrar cedo, por escrito e com respeito ajuda a receber sem perder o cliente. O roteiro diz o que enviar em cada dia e traz os documentos para fechar um acordo que possa ser cobrado depois.",
  arquivos=[("Word", "Roteiro de cobrança", "Cinco páginas com calendário, sete mensagens, roteiro da ligação, acordo de parcelamento e confissão de dívida.")],
  amostras=[("Calendário da cobrança e valores que podem ser cobrados", "Primeira página do roteiro."), ("Mensagens de cobrança para WhatsApp e e-mail", "Mensagens para copiar e ajustar.")],
  corpo="""<h2>O calendário da cobrança</h2>
<table><thead><tr><th scope="col">Dia</th><th scope="col">O que fazer</th><th scope="col">Canal</th></tr></thead><tbody>
<tr><td>3 dias antes</td><td>Lembrete com valor, vencimento e forma de pagar</td><td>WhatsApp ou e-mail</td></tr>
<tr><td>1 dia depois</td><td>Mensagem curta, tratando o atraso como esquecimento</td><td>WhatsApp</td></tr>
<tr><td>5 dias depois</td><td>Ligação para entender o motivo e combinar data</td><td>Telefone</td></tr>
<tr><td>10 dias depois</td><td>Proposta de acordo com prazo para resposta</td><td>E-mail</td></tr>
<tr><td>20 dias depois</td><td>Aviso formal</td><td>E-mail e carta</td></tr>
<tr><td>30 dias depois</td><td>Protesto, acordo assinado ou ação</td><td>Cartório ou Justiça</td></tr></tbody></table>
<h2>Quanto você pode cobrar</h2>
<p>Use o que está no contrato. O mais comum é multa de 2%, juros de 1% ao mês e correção pelo IPCA. Uma fatura de R$ 5.000 com 45 dias de atraso soma R$ 100 de multa e R$ 75 de juros, ou R$ 5.175 antes da correção. Se o contrato não prevê encargos, não cabe multa: valem a correção pelo IPCA e a taxa legal de juros.</p>
<h2>O que evitar</h2>
<p>Cobrar em grupo de WhatsApp, por colegas ou parentes, ou ligar várias vezes por dia pode gerar indenização. Do consumidor que paga cobrança indevida, a lei manda devolver em dobro o que foi pago a mais, salvo engano justificável.</p>""",
  passos=["Separe os títulos vencidos por número de dias de atraso.", "Envie a mensagem da etapa correspondente.", "Registre por escrito o que foi combinado em cada ligação.", "Feche o acordo com o modelo adequado: parcelamento para valor menor, confissão de dívida para valor maior."],
  faq=[("Em quanto tempo a dívida prescreve?", "Dívida com valor certo em contrato ou documento assinado prescreve, em regra, em cinco anos. O protesto cambial ou o reconhecimento da dívida interrompe o prazo, uma única vez."),
       ("Posso protestar sem avisar o cliente?", "Em regra, a lei não exige aviso da empresa, porque o cartório intima o devedor. O aviso ajuda a receber sem esse passo."),
       ("Qual a diferença entre o acordo e a confissão de dívida?", "Os dois reconhecem a dívida. A confissão é mais completa, com garantia e testemunhas, e serve para valores maiores."),
       ("Posso suspender o serviço?", "Pode, se o contrato prevê e o cliente foi avisado. Em serviço essencial ou venda a consumidor, há regras próprias.")],
  rel=["modelos-de-contrato-comentados", "planilha-fluxo-de-caixa-13-semanas"], links=[(A+"cliente-nao-pagou-como-cobrar-notificacao-extrajudicial/", "Cliente não pagou: como cobrar e notificar"), (A+"tempo-para-cobrar-contrato-na-justica-por-estado/", "Quanto tempo leva cobrar na Justiça, por estado")],
  fontes=[CC, ("Lei 14.905/2024, juros e correção (Planalto)", "https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2024/lei/l14905.htm"), ("Código de Defesa do Consumidor, art. 42 (Planalto)", "https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm")], msg="Olá! Vi o roteiro de cobrança no site e tenho clientes em atraso.",
  cta=("O cliente parou de responder?", "Envie o contrato, as notas e as mensagens. Dizemos se cabe protesto, acordo ou ação, e quanto tempo costuma levar.")),

 dict(slug="modelo-advertencia-e-suspensao", grupo="rotina", perfis=["gerente", "dono"], tema="equipe-e-trabalho",
  nome="Advertência e suspensão", curto="Registro dos fatos, roteiro da conversa e modelos para o gestor aplicar a medida certa.",
  title="Modelo de advertência e suspensão de funcionário",
  desc="Modelos em Word de advertência e suspensão, registro de ocorrência e roteiro da conversa com o empregado, com as regras para a medida valer. Grátis.",
  h1="Advertência e suspensão: modelos e roteiro da conversa",
  lead="Uma advertência mal escrita ou aplicada tarde perde o efeito. O material ajuda o gestor a registrar o fato, ouvir a pessoa e escolher uma medida proporcional.",
  arquivos=[("Word", "Advertência e suspensão", "Cinco páginas: quadro de medidas, registro de ocorrência, roteiro da conversa e os dois modelos.")],
  amostras=[("Quadro com a medida usual para cada situação", "Primeira página, com o quadro de medidas."), ("Formulário de registro de ocorrência", "Registro de ocorrência, para preencher no mesmo dia.")],
  corpo="""<h2>Qual medida cabe em cada caso</h2>
<table><thead><tr><th scope="col">Situação</th><th scope="col">Medida usual</th></tr></thead><tbody>
<tr><td>Primeira falta leve, como atraso</td><td>Conversa com registro ou advertência verbal</td></tr>
<tr><td>Falta leve repetida ou falta média</td><td>Advertência por escrito</td></tr>
<tr><td>Repetição depois da advertência ou falta séria</td><td>Suspensão de 1 a 5 dias, conforme o caso</td></tr>
<tr><td>Ato grave, como furto ou agressão</td><td>Avaliar justa causa, com provas e orientação jurídica</td></tr></tbody></table>
<h2>Cinco regras para a medida se sustentar</h2>
<ul><li>Aplique assim que os fatos estiverem apurados. A demora sem motivo é lida como perdão.</li><li>Não puna duas vezes o mesmo fato.</li><li>Compare com o histórico e com o que foi feito em casos iguais.</li><li>Escreva data, hora, local e o que aconteceu, sem adjetivos sobre a pessoa.</li><li>Converse em particular e não desconte multa do salário.</li></ul>
<h2>E se a pessoa não quiser assinar?</h2>
<p>A assinatura confirma que ela recebeu o documento, e não que concorda. Se houver recusa, leia o texto na presença de duas testemunhas, que assinam no lugar indicado do modelo.</p>""",
  passos=["Preencha o registro de ocorrência no mesmo dia.", "Ouça a versão da pessoa antes de decidir.", "Escolha a medida pelo quadro e pelo histórico.", "Entregue o documento em local reservado e guarde a via assinada."],
  faq=[("Quantas advertências são necessárias para a justa causa?", "A lei não fixa um número. O que conta é a gravidade, a repetição e a proporção entre a falta e a medida."),
       ("Qual o prazo máximo da suspensão?", "Trinta dias seguidos. Acima disso, a CLT trata como dispensa sem justa causa."),
       ("Os dias de suspensão são descontados?", "Sim. A pessoa também perde a remuneração do descanso daquela semana. Confira com a folha o efeito nas férias."),
       ("Posso advertir quem tem estabilidade?", "Pode, mas consulte o jurídico antes. O mesmo vale para quem está em tratamento de saúde ou fez denúncia recente.")],
  rel=["avaliacao-de-desempenho", "jornada-5x2-empresa"], links=[(R+"trabalhista-preventivo/", "Trabalhista preventivo"), (A+"nr-1-riscos-psicossociais-o-que-a-empresa-precisa-fazer/", "NR-1 e riscos psicossociais")],
  fontes=[CLT, P2041], msg="Olá! Vi o modelo de advertência no site e preciso de orientação sobre um caso na minha empresa.",
  cta=("O caso é grave ou já se repetiu?", "Conte o que aconteceu antes de comunicar a decisão. Avaliamos as provas e a medida com você.")),

 dict(slug="avaliacao-de-desempenho", grupo="rotina", perfis=["gerente", "dono"], tema="equipe-e-trabalho",
  nome="Avaliação de desempenho", curto="Formulário, planilha com pesos, exemplos de comentários e roteiro da conversa.",
  title="Avaliação de desempenho: planilha e formulário",
  desc="Planilha de avaliação de desempenho com seis critérios e pesos, formulário em Word, doze exemplos de comentários e roteiro da conversa. Grátis, por e-mail.",
  h1="Avaliação de desempenho para equipes pequenas",
  lead="Seis critérios, uma nota com fato que a sustente e uma conversa de até 40 minutos. O material foi feito para gestor que avalia a própria equipe e não tem um departamento de RH por trás.",
  arquivos=[("Excel", "Planilha de avaliação", "Calcula a nota final com pesos e reúne até cinquenta pessoas em um resumo."),
            ("Word", "Formulário, exemplos e roteiro", "Três páginas para usar na conversa individual.")],
  amostras=[("Exemplos de comentários para reconhecer e para corrigir", "Exemplos de comentários por critério."), ("Critérios, pesos e significado de cada nota", "Critérios e pesos, que você pode ajustar.")],
  corpo="""<h2>Os seis critérios</h2>
<table><thead><tr><th scope="col">Critério</th><th scope="col">Peso sugerido</th><th scope="col">O que observar</th></tr></thead><tbody>
<tr><td>Qualidade do trabalho</td><td>25%</td><td>Entrega certa na primeira vez, com pouca correção</td></tr>
<tr><td>Prazo e organização</td><td>20%</td><td>Cumpre o combinado e avisa quando algo vai atrasar</td></tr>
<tr><td>Atendimento e relacionamento</td><td>20%</td><td>Trata clientes e colegas com respeito e resolve o que pode</td></tr>
<tr><td>Autonomia e iniciativa</td><td>15%</td><td>Age sem esperar ordem no que é da sua função</td></tr>
<tr><td>Aprendizado</td><td>10%</td><td>Aplica o que foi orientado e pede ajuda na hora certa</td></tr>
<tr><td>Regras e segurança</td><td>10%</td><td>Respeita horário, procedimentos e segurança</td></tr>
</tbody></table>
<h2>Troque o rótulo pelo fato</h2>
<table><thead><tr><th scope="col">Evite</th><th scope="col">Prefira</th></tr></thead><tbody>
<tr><td>“Você é desorganizado.”</td><td>“Três pedidos de novembro ficaram sem registro no sistema.”</td></tr>
<tr><td>“Precisa ter mais atitude.”</td><td>“Quando o caixa ficar sem troco, peça a reposição sem esperar o gerente.”</td></tr>
<tr><td>“Seu trabalho é ótimo.”</td><td>“A vitrine que você montou em dezembro vendeu a coleção em dez dias.”</td></tr></tbody></table>
<h2>O que não entra na nota</h2>
<p>Afastamento por saúde, licença-maternidade e atividade sindical ficam fora da avaliação. Falta disciplinar também: ela é tratada quando acontece, em outro documento. E não prometa aumento ou promoção que ainda não foi aprovada.</p>""",
  passos=["Ajuste os critérios e os pesos e mostre à equipe antes de avaliar.", "Dê notas de 1 a 5 e escreva o fato que sustenta cada uma.", "Converse em particular, com exemplos do período inteiro.", "Combine uma ou duas ações para os próximos três meses e marque a nova data."],
  faq=[("De quanto em quanto tempo avaliar?", "Para equipes pequenas, a cada seis meses, com uma conversa curta aos três meses sobre o que foi combinado."),
       ("A avaliação serve para definir salário?", "Ela pode ajudar, mas a planilha não compara salários. Diferença entre pessoas na mesma função segue a regra de equiparação da CLT."),
       ("O empregado precisa assinar?", "É recomendável. A assinatura registra que a conversa aconteceu e o que foi combinado."),
       ("Uma nota baixa justifica a demissão?", "A empresa pode dispensar sem justa causa sem depender da nota. Para justa causa, a avaliação não substitui a apuração de uma falta grave.")],
  rel=["modelo-advertencia-e-suspensao", "planilha-escala-5x2"], links=[(A+"pratica-de-gestao-produtividade-estudo-fabricas/", "O que a prática de gestão fez pela produtividade"), (R+"gestao-administrativa-e-processos/", "Gestão administrativa e processos")],
  fontes=[CLT], msg="Olá! Vi o material de avaliação de desempenho e quero estruturar cargos e regras para a minha equipe.",
  cta=("Quer cargos, metas e regras por escrito?", "Conte quantas pessoas você tem e como a equipe está dividida. Montamos a estrutura com você.")),
]
