# -*- coding: utf-8 -*-
ARTIGO = dict(slug="lean-em-servicos-cortar-espera-antes-do-trabalho", data="2027-02-25", chip=("consult", "Processos"), crumb="Lean em serviços",
 title="Lean em serviços: corte a espera antes de apressar a equipe",
 h1="Lean em serviços: por que um conserto de cinco horas leva doze dias e qual espera cortar primeiro",
 desc="Em um conserto de 12 dias, o trabalho ocupa 5h30. Veja como medir a espera, qual cortar primeiro e o que os estudos em hospital e software mostram.",
 alt="Calendário de doze dias, ampulheta e calendário de sete dias, ligados por setas",
 llms="lean em empresa de serviços: como medir tempo de espera e tempo de trabalho; exemplo de assistência técnica com 96 horas úteis e 5h30 de trabalho; clínica de fertilização em Jacarta que reduziu a passagem de 22h00 para 8h22 (Muharam e Firman, 2022); revisão de 22 estudos em saúde com resultado fraco (Moraros, Lemstra e Nwankwo, 2016); 92 projetos de software enxutos contra 1.111 comuns (Staats, Brunner e Upton, 2011); hospital de Cascavel sem diferença estatística no tempo de permanência.",
 curta="meça um pedido real, da chegada à entrega, e anote quanto tempo alguém trabalhou nele. Em serviço, quase tudo costuma ser fila. Corte primeiro a espera mais longa que depende só de você. Pedir pressa à equipe mexe na menor parte do prazo, e a pesquisa mostra que o método falha quando vira cobrança.",
 corpo='''
## Diário de uma geladeira parada
**Segunda, 8h.** O restaurante liga: a geladeira não gela. O técnico vai no dia seguinte e gasta uma hora e meia entre caminho e exame.

**Quarta.** O pedido está na mesa de quem faz orçamento. Alguém leva meia hora para montar, no fim do segundo dia.

**Sexta.** O orçamento foi enviado. Ninguém ligou para o cliente. A aprovação chega três dias úteis depois.

**Semana seguinte.** A peça é comprada. Meia hora de trabalho, quatro dias de transportadora.

**Décimo segundo dia útil.** O técnico troca o compressor em três horas. O restaurante agradece com uma nota de duas estrelas, porque ficou mais de duas semanas comprando gelo.

O técnico não demorou. A geladeira é que passou doze dias esperando alguém olhar para ela.

## Lean é tirar a espera, e o nome atrapalha
**Lean**, ou produção enxuta, é um método de gestão que nasceu na Toyota. Ele separa o que o cliente pagaria para receber do que só ocupa tempo: fila, transporte, retrabalho, pergunta repetida. Muita empresa entende o nome como "trabalhar com menos gente". O efeito disso costuma ser mais fila.

Em serviço há uma dificuldade a mais. Na fábrica, a pilha de peças paradas está à vista. No escritório e na oficina, o que está parado é um e-mail, um orçamento, uma assinatura. Ninguém tropeça nisso.

Por isso o primeiro passo é medir, e dá para fazer com papel.

## A conta do pedido da geladeira
Anote duas colunas para cada etapa: quantas horas úteis se passaram e quantas alguém trabalhou.

TAB|Doze dias úteis de um conserto, etapa por etapa|elaboração própria, com valores de exemplo e dia útil de 8 horas.
| Etapa | Tempo que passou | Trabalho | O que se esperava |
| Pedido e visita | 16 h | 1h30 | Vaga na agenda |
| Orçamento | 16 h | 0h30 | Quem calcula |
| Aprovação | 24 h | 0h | Resposta do cliente |
| Compra da peça | 32 h | 0h30 | Transportadora |
| Conserto e teste | 8 h | 3h | Encaixe no dia |
= Total | 96 h | 5h30 | 94% do prazo é espera

O trabalho ocupa **5,7% do prazo**. Essa proporção tem nome, eficiência do fluxo, mas a conta é uma divisão simples: 5h30 por 96 horas.

Agora compare dois planos.

**Plano A: apressar.** O técnico passa a trabalhar 20% mais rápido. Ganho: 1 hora e 6 minutos em doze dias. O cliente não nota, e o risco de conserto malfeito sobe.

**Plano B: cortar fila.** O técnico monta o orçamento na própria visita, com uma tabela de preços no celular. As dez peças que mais quebram ficam em estoque, e a espera pela peça cai de 32 para 8 horas. Ganho: 40 horas. O prazo vai de doze para **sete dias úteis**, com o mesmo trabalho.

O plano B ainda mexe no caixa. Com 40 consertos por mês a R$ 1.200, a oficina fatura R$ 48 mil. Entregar perto de uma semana antes adianta o recebimento de cerca de R$ 11.200, que deixam de depender do banco. Desse ganho, desconte o dinheiro parado nas dez peças.

AD

## Uma clínica cortou 13 horas sem correr
Em Jacarta, na Indonésia, uma clínica de fertilização acompanhou 20 pacientes antes e 20 depois de mudar o fluxo de exames e consultas. A passagem caiu de 22 horas para 8 horas e 22 minutos. O tempo em que alguém cuidava da paciente quase não mudou: 1h53 antes, 1h50 depois (Muharam; Firman, 2022).

GRAF|Gráfico 1 – Horas de espera e de atendimento por paciente em Jacarta|horas e minutos|Muharam e Firman (2022).
: Espera, antes = 100 | 20h07
: Espera, depois = 32 | 6h32 | *
: Atendimento, antes = 9 | 1h53
: Atendimento, depois = 9 | 1h50 | *

Tudo saiu da fila. A amostra é pequena, e é de uma clínica só. Ela serve para mostrar onde o tempo estava.

## Quando não funcionou
Aqui a história deixa de ser propaganda. Uma revisão juntou 22 estudos sobre o método em saúde. Só um tinha grupo de comparação. No levantamento com enfermeiros da província canadense de Saskatchewan, **as quinze respostas sobre condições de trabalho foram negativas** (Moraros; Lemstra; Nwankwo, 2016).

No Brasil, há as duas leituras. O programa federal Lean nas Emergências divulgou queda de 43% na superlotação em 97 hospitais (Medicina S/A, 2022). Já o estudo de um pronto-socorro de Cascavel, no Paraná, achou permanência média 30% menor e, ao testar os dados, não encontrou diferença estatística entre antes e depois (Rocha et al., 2021). Traduzindo: a variação normal do hospital pode explicar a queda.

Em software, pesquisadores compararam 92 projetos que usaram o método com 1.111 comuns na mesma empresa indiana. Os enxutos gastaram menos esforço e atrasaram menos. Em defeitos, não houve diferença clara (Staats; Brunner; Upton, 2011).

O que separa os casos? A leitura que fazemos é esta: dá certo quando o alvo é a fila e quem faz o trabalho ajuda a redesenhá-lo. Dá errado quando vira cronômetro. Quem for medir pessoas precisa olhar também o risco de adoecimento, que a [NR-1 passou a exigir no controle da empresa](/artigos/nr-1-riscos-psicossociais-o-que-a-empresa-precisa-fazer/).

## Qual espera atacar na segunda-feira
Nem toda fila merece o mesmo esforço. Use três perguntas, nesta ordem.

1. **Ela depende só de mim?** O orçamento parado depende. A transportadora, não.
2. **É longa em todos os pedidos ou só naquele?** Meça dez, e não um.
3. **O que acontece com a próxima etapa?** Acelerar orçamento sem técnico livre só muda a fila de lugar.

A aprovação do cliente, com 24 horas e nenhum trabalho, parece fora do seu controle. Está dentro em parte. Um telefonema no mesmo dia, com a pergunta "falta alguma informação para decidir?", costuma render mais do que um segundo e-mail. Vale também pôr validade no orçamento.

Há também uma espera que você não corta e pode explicar. O cliente que recebe na quarta-feira a mensagem "a peça saiu de Curitiba e chega na sexta" não liga para perguntar. Cada ligação dessas interrompe alguém que estava montando o orçamento de outro cliente, e a fila cresce um pouco. Um aviso por etapa, enviado por quem mudou o pedido de mesa, custa um minuto.

Depois do corte, meça de novo os mesmos dez pedidos, com a mesma regra. Se o prazo caiu e a reclamação subiu, o corte foi no lugar errado. Um bom retrato do que a disciplina de medir faz, e de quanto demora, está no estudo das [fábricas têxteis da Índia](/artigos/pratica-de-gestao-produtividade-estudo-fabricas/).

Quando a falha que gera retrabalho é esquecimento, a ferramenta é outra: uma [lista curta de verificação](/artigos/checklist-na-empresa-como-montar-e-fazer-usar/).

E a geladeira? No plano B, ela volta a funcionar no sétimo dia. Ninguém correu.
''',
 refs=["MEDICINA S/A. **Lean nas Emergências reduz em 43% a superlotação de hospitais**. 4 maio 2022. Disponível em: <https://medicinasa.com.br/lean-emergencias/>. Acesso em: 1 jan. 2027.", "MORAROS, J.; LEMSTRA, M.; NWANKWO, C. Lean interventions in healthcare: do they actually work? A systematic literature review. **International Journal for Quality in Health Care**, v. 28, n. 2, p. 150-165, 2016. Disponível em: <https://pmc.ncbi.nlm.nih.gov/articles/PMC4833201>. Acesso em: 1 jan. 2027.", "MUHARAM, R.; FIRMAN, F. Lean management improves the process efficiency of controlled ovarian stimulation monitoring in IVF treatment. **Journal of Healthcare Engineering**, 2022. Disponível em: <https://pmc.ncbi.nlm.nih.gov/articles/PMC8942643/>. Acesso em: 1 jan. 2027.", "ROCHA, D. O. et al. Impacto da metodologia Lean na permanência dos pacientes de um pronto socorro. **Cogitare Enfermagem**, v. 26, 2021. Disponível em: <https://revistas.ufpr.br/cogitare/article/view/71970>. Acesso em: 1 jan. 2027.", "STAATS, B. R.; BRUNNER, D. J.; UPTON, D. M. Lean principles, learning, and knowledge work: evidence from a software services provider. **Journal of Operations Management**, v. 29, n. 5, p. 376-390, 2011. Versão dos autores. Disponível em: <https://core.ac.uk/download/132270302.pdf>. Acesso em: 1 jan. 2027."],
 pitch="Medimos dez pedidos do começo ao fim, mostramos onde o prazo se perde e redesenhamos a etapa que trava.",
 msg="Olá! Li o artigo sobre lean em serviços e quero descobrir onde o nosso prazo se perde.",
 chamada="Você escolhe dez pedidos já entregues, e recebe o mapa de espera e trabalho com o primeiro corte a fazer.",
 faq=[
  ("Lean serve para empresa com poucos funcionários?", "Serve, e costuma ser mais simples de aplicar, porque quem decide está perto do problema. Com cinco pessoas, dá para seguir dez pedidos em uma semana com uma folha e um relógio. Não é preciso contratar certificação nem comprar sistema. O ponto fraco da empresa pequena é outro: a mesma pessoa vende, orça e executa, e a fila se forma na mesa dela. Nesse caso, separar um horário fixo por dia para orçamento pode render mais do que qualquer quadro na parede. Meça antes e depois, com os mesmos dez tipos de pedido, para saber se adiantou."),
  ("Como medir o tempo de espera sem um sistema?", "Cole uma folha em cada pedido. A cada etapa, quem recebe anota a hora em que o pedido chegou, a hora em que começou a mexer nele e a hora em que terminou. A diferença entre chegar e começar é a espera. Dez pedidos bastam para ver o padrão. Use horas úteis, para que o fim de semana não entre como fila, e escolha pedidos comuns, não os mais complicados. Some por etapa e procure a maior espera. Se as datas já estiverem em mensagens e notas, dá para reconstruir os dez últimos pedidos em uma tarde."),
  ("Lean significa demitir?", "Não. O método corta espera, retrabalho e transporte. Usado para reduzir gente antes de arrumar o fluxo, ele tende a aumentar a fila, porque a mesma quantidade de pedidos passa por menos mãos. Há ainda um efeito sobre a colaboração: quem acha que vai perder o emprego ao mostrar uma folga esconde a folga. Por isso, diga no começo o que será feito com o tempo liberado. Atender mais pedidos, reduzir hora extra ou fazer manutenção preventiva são destinos que a equipe entende e ajuda a alcançar. Se a empresa precisa reduzir o quadro, trate isso em separado, com a conta do desligamento."),
  ("Em quanto tempo aparece resultado?", "O corte de uma fila que depende só da empresa pode aparecer já nos pedidos da semana seguinte, como o orçamento feito durante a visita. O resultado no caixa demora um ciclo de recebimento a mais. O difícil é manter: sem alguém que meça todo mês, a espera volta aos poucos. Não prometa percentual com base em caso de outra empresa, porque boa parte dos estudos não tem grupo de comparação. Compare a sua empresa com ela mesma, na mesma época do ano, e guarde a medição de antes, que quase ninguém guarda."),
 ],
 fontes=[],
 leia=["checklist-na-empresa-como-montar-e-fazer-usar", "pratica-de-gestao-produtividade-estudo-fabricas", "cortar-custos-fixos-aluguel-energia-folha-por-onde-comecar"],
 casos=[
  ("O cliente reclama de prazo e a equipe vive ocupada", "Seguimos dez pedidos do início ao fim e separamos espera de trabalho. O resultado mostra qual etapa segura o prazo e quanto se ganha ao mexer nela.", "Olá! Li o artigo sobre lean em serviços. Os clientes reclamam do prazo e a equipe está sempre ocupada."),
  ("O orçamento demora mais do que o serviço", "Montamos a tabela de preços e a regra de quem aprova o quê, para que o orçamento saia na visita e a ligação ao cliente aconteça no mesmo dia.", "Olá! Li o artigo sobre lean em serviços. O nosso orçamento demora mais do que o próprio serviço."),
  ("Já tentamos lean e a equipe abandonou", "Ouvimos quem executa, tiramos o que virou burocracia e recomeçamos por uma fila só, com medição simples e um responsável por ela.", "Olá! Li o artigo sobre lean em serviços. Já tentamos implantar e a equipe abandonou."),
 ],
 venda={"h": "Sete dias em vez de doze, com R$ 11.200 recebidos antes", "abre": "No exemplo, duas esperas respondiam por 40 horas do prazo e dependiam só da oficina. O trabalho continuou o mesmo, 5h30 por conserto. Na sua empresa, a fila pode estar em outro lugar, e adivinhar costuma sair caro. Nosso trabalho tem começo e fim:", "faz": ["acompanhamos dez pedidos reais e entregamos o mapa de espera e trabalho;", "calculamos o efeito de cada corte no prazo e no caixa;", "escrevemos a nova rotina com quem executa e voltamos para medir depois de 60 dias."], "manda": "Envie primeiro as datas de dez pedidos já entregues: chegada, orçamento, aprovação e entrega. Devolvemos a maior espera e o que ela custa.", "prazo": None, "msg": "Olá! Li o artigo sobre lean em serviços e quero medir a espera nos nossos pedidos."},
)
TEMA = "abrir-e-organizar"
OUTROS_TEMAS = []
SUBTEMA = "processos-e-gestao"
AREA = "gestao-administrativa-e-processos"
ANCORA = "Lean em serviços: qual espera cortar primeiro"
CONVITE = ("Quantos dias o último pedido levou, e quantas horas alguém trabalhou nele? Envie as datas, e mostramos onde está a fila.", None)
CAPA = ("consult", lambda c: f'{c._cal(100, 190, "DIAS", "12")}{c.arrow(395, 340, 480, 340)}<g filter="url(#sh)"><g transform="translate(525 150) scale(1)"><path d="M20 20 H180 V60 q0 70 -66 120 q66 50 66 120 V340 H20 V300 q0 -70 66 -120 q-66 -50 -66 -120 z" fill="url(#cream)"/><path d="M44 84 H156 q-14 46 -56 80 q-42 -34 -56 -80 z M36 324 q0 -56 64 -92 q64 36 64 92 z" fill="#c9a24b"/><path d="M0 0 H200 V26 H0 z M0 334 H200 V360 H0 z" fill="#0d1f45"/></g></g>{c.arrow(755, 340, 840, 340)}{c._cal(865, 190, "DIAS", "7")}')
