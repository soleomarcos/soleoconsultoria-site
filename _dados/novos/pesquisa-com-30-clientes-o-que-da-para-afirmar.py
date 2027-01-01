# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='pesquisa-com-30-clientes-o-que-da-para-afirmar',
    data='2027-02-18',
    chip=('consult', 'Gestão'),
    crumb='Pesquisa com 30 clientes',
    title='Pesquisa com 30 clientes: o que dá para afirmar',
    h1='Pesquisa com trinta clientes: o que a amostra permite afirmar e o que ela esconde',
    desc='Se 18 de 30 clientes aprovam, a aprovação real fica entre 42% e 75%. Tabela pronta para ler o resultado, e o que trinta respostas descobrem muito bem.',
    alt='Prancheta com trinta marcas de resposta e uma faixa de incerteza',
    llms='amostra de 30 clientes: intervalo de Wilson com 95% de confiança (18 de 30: 42% a 75%; 0 de 30: até 11,4%); margem por tamanho de amostra; chance de um problema aparecer (10% dos clientes: 95,8%); Agresti e Coull (1998); Griffin e Hauser (1993), 20 a 30 entrevistas revelam mais de 90% das necessidades; Eypasch e outros (1995), regra do três; viés de seleção; comparação de dois grupos.',
    curta='ela descobre quase todos os problemas comuns e mede mal as porcentagens. Se 18 de 30 clientes aprovam uma mudança, a aprovação na clientela inteira pode estar entre 42% e 75%. Use trinta respostas para saber o que perguntar, para descartar ideias ruins e para decisões que dá para desfazer. Para escolher entre opções parecidas, é preciso mais gente.',
    corpo='''
## A planilha de sexta-feira
Uma clínica veterinária quer abrir aos domingos. A recepcionista perguntou a trinta clientes, durante a semana, se viriam. Dezoito disseram que sim.

Na reunião, o número vira 60%. Com ele, alguém calcula o movimento de domingo, o plantão de dois profissionais e o prazo para pagar o investimento. Ninguém volta à planilha.

O passo de dezoito respostas para “60% dos clientes” parece natural, e é onde mora o erro. O que essas trinta pessoas permitem dizer sobre as outras duas mil do cadastro?

## Três palavras antes da conta
**População** é o grupo sobre o qual se quer decidir: todos os clientes da clínica. **Amostra** é a parte que foi ouvida.

**Margem de erro** mede quanto o resultado pode mudar só porque outras trinta pessoas poderiam ter sido ouvidas. Ela costuma vir com **95% de confiança**: se a pesquisa fosse repetida muitas vezes, com clientes sorteados, o intervalo calculado conteria o valor verdadeiro em cerca de 95 de cada cem vezes.

Há uma palavra a mais, que a margem não cobre. **Viés** é o erro de ouvir o grupo errado. A recepcionista falou com quem já vai durante a semana, e o domingo interessa a quem não consegue ir nesses dias. Trinta ou três mil entrevistas assim errariam na mesma direção.

## Como ler cada resultado de trinta
A fórmula de margem ensinada nos cursos funciona mal com poucos casos. Com trinta respostas, o intervalo que promete 95% acerta, em média, 87,5%. Agresti e Coull (1998, p. 120-122) recomendam outro, conhecido como intervalo de Wilson, que acerta 95,2%. A tabela o aplica.

TAB|O que cada resultado de trinta clientes permite afirmar sobre todos|cálculo próprio, intervalo de Wilson com 95% de confiança, clientes escolhidos por sorteio.
| Disseram sim | Porcentagem na amostra | Faixa provável na clientela |
| 0 de 30 | 0% | 0% a 11% |
| 3 de 30 | 10% | 3% a 26% |
| 9 de 30 | 30% | 17% a 48% |
| 15 de 30 | 50% | 33% a 67% |
| 18 de 30 | 60% | 42% a 75% |
| 21 de 30 | 70% | 52% a 83% |
| 27 de 30 | 90% | 74% a 97% |
| 30 de 30 | 100% | 89% a 100% |

Procure a linha da clínica. Dezoito em trinta não prova nem que a maioria quer o domingo, porque a faixa começa em 42%. Seriam necessárias 21 respostas positivas para afirmar que mais da metade aprova.

A primeira linha também surpreende. Se ninguém reclamou, ainda pode haver um cliente insatisfeito em cada nove. Existe um atalho para esse caso: divida 3 pelo número de respostas (Eypasch et al., 1995). Três dividido por trinta dá 10%, perto dos 11% da tabela.

## Para que trinta bastam, e bem
A mesma amostra que mede mal porcentagens é ótima para **descobrir**. Se um problema atinge 10% dos clientes, a chance de aparecer ao menos uma vez em trinta conversas é de 95,8%. Ele só escapa se trinta pessoas seguidas não o tiverem: 0,9 multiplicado por si mesmo trinta vezes, o que dá 4,2%.

GRAF|Gráfico 1 – Chance de um problema aparecer em trinta conversas|Em %, conforme a parte dos clientes afetada|cálculo próprio, 1 menos (1 menos a parte afetada) elevado a 30.
: Afeta 2% dos clientes = 45.5 | 45%
: Afeta 5% = 78.5 | 79%
: Afeta 10% = 95.8 | 96% | *
: Afeta 20% = 99.9 | quase 100%

O gráfico separa o que a conversa encontra do que ela deixa passar. O defeito frequente aparece. O raro, que afeta um cliente em cinquenta, escapa mais da metade das vezes, e para ele servem os registros de reclamação.

Uma pesquisa americana sobre bolsas térmicas e recipientes para levar comida chegou a resultado parecido por outro caminho. Entrevistas com vinte pessoas já traziam mais de 90% das necessidades que trinta revelavam, e os autores recomendaram de vinte a trinta conversas por grupo de clientes (Griffin; Hauser, 1993).

AD

## A conta do domingo
Com a faixa na mão, o plano da clínica muda de forma. Ela tem 2.000 clientes e espera que um em cada dez dos que disseram sim apareça em um domingo qualquer.

Com 60%, seriam 1.200 interessados e 120 visitas por domingo. Com a parte baixa da faixa, 42%, seriam 84. Com a alta, 75%, 150. Se o plantão custa R$ 4.000 e cada visita deixa R$ 40, o domingo se paga com 100 visitas.

O número da reunião dizia lucro. A faixa diz que pode haver **R$ 640 de prejuízo ou R$ 2.000 de ganho** por domingo. E a taxa de um em dez é outro palpite, que nenhuma das trinta respostas mediu: quem diz que iria nem sempre vai.

A saída barata é abrir quatro domingos, com data para avaliar. O teste custa no máximo R$ 16.000 e troca intenção por comparecimento.

## Mais gente reduz a dúvida, mas devagar
A margem cai com a raiz quadrada do tamanho. Para cortar a dúvida pela metade, são precisas quatro vezes mais respostas.

Com 30 pessoas e resultado perto de 50%, a margem é de 17 pontos para cada lado. Com 100, de 10. Com 400, de 5. Com 1.000, de 3. Entre 30 e 100, o ganho é grande, e costuma valer o trabalho. Acima de 400, a maioria das pequenas empresas paga por uma precisão que não muda a decisão.

Comparar grupos exige ainda mais. Quem testa um [reajuste de preço](/artigos/aversao-a-perda-aumento-de-preco-cliente/) em dois grupos de clientes encontra esse limite. Com quinze homens e quinze mulheres, só uma diferença perto de 36 pontos se distingue do acaso. “Elas gostaram mais, 60% a 47%” é, com esse tamanho, uma frase sobre duas pessoas.

Uma exceção ajuda quem vende para poucas empresas. Se a clientela inteira tem 60 nomes, ouvir 30 é ouvir metade, e a margem de 17 pontos cai para 12. Com 30 de 35, cai para cerca de 6, e a maior dúvida passa a ser a sinceridade.

## Uma rotina para a próxima pesquisa
Escreva antes o que fará com cada resultado: “com 21 ou mais, testamos; com 15 ou menos, desistimos; entre os dois, ouvimos mais gente”. Isso impede que o número seja lido conforme a vontade de quem perguntou.

Sorteie os nomes no cadastro, em vez de ouvir quem está no balcão. Pergunte sobre o passado, como “quantas vezes precisou de nós em um domingo no último ano?”, porque a lembrança erra menos do que a promessa. E apresente a faixa junto da porcentagem. Se o plano só funciona na ponta otimista da faixa, ele ainda precisa de teste, como o que mostramos no texto sobre a [lembrança que o cliente leva da visita](/artigos/regra-do-pico-e-do-fim-atendimento/). Para dados que já existem prontos, como idade e número de moradores, o [Censo da sua cidade](/artigos/demografia-clientes-2035-censo-cidade/) responde melhor do que qualquer questionário.

Antes de gastar com o domingo, a clínica deveria ligar para setenta nomes sorteados. Junto com a resposta, anotaria a data da última necessidade fora do horário.
''',
    refs=["AGRESTI, A.; COULL, B. A. Approximate is better than “exact” for interval estimation of binomial proportions. **The American Statistician**, v. 52, n. 2, p. 119-126, 1998. Disponível em: <https://math.unm.edu/~james/Agresti1998.pdf>. Acesso em: 1 jan. 2027.", "BRASIL. **Lei nº 13.709, de 14 de agosto de 2018**. Lei Geral de Proteção de Dados Pessoais. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>. Acesso em: 1 jan. 2027.", "EYPASCH, E. et al. Probability of adverse events that have not yet occurred: a statistical reminder. **BMJ**, v. 311, n. 7005, p. 619-620, 1995. Disponível em: <https://pmc.ncbi.nlm.nih.gov/articles/PMC2550668>. Acesso em: 1 jan. 2027.", "GRIFFIN, A.; HAUSER, J. R. **The voice of the customer**. Cambridge, MA: Massachusetts Institute of Technology, 1993. (Working Paper n. 3449). Disponível em: <https://dspace.mit.edu/bitstream/handle/1721.1/2425/SWP-3449-27000178.pdf>. Acesso em: 1 jan. 2027."],
    pitch='Montamos a pergunta, o sorteio e a regra de decisão da sua pesquisa, e traduzimos o resultado em faixa de faturamento.',
    msg='Olá! Li o artigo sobre pesquisa com 30 clientes e quero ajuda para montar a pesquisa da minha empresa.',
    chamada='Você conta a decisão que precisa tomar e quantos clientes tem, e recebe o tamanho da amostra e a pergunta certa.',
    faq=[
        ('Quantos clientes preciso ouvir, afinal?', 'Depende do que será decidido. Para descobrir problemas e palavras do cliente, de vinte a trinta conversas por grupo costumam bastar. Para estimar uma porcentagem com margem de dez pontos, cerca de cem. Com cinco pontos, perto de quatrocentas. O tamanho da clientela pesa pouco quando ela passa de alguns milhares, e pesa muito quando é pequena. Comece pela decisão: se você faria a mesma coisa com 45% ou com 75%, não precisa de mais gente. Se a resposta mudaria o investimento, compare o custo de mais setenta ligações com o prejuízo de errar, e a conta quase sempre favorece ligar.'),
        ('Enquete no WhatsApp ou no Instagram vale como pesquisa?', 'Vale para recolher ideias, e pouco para medir. Responde quem quer, e quem quer costuma estar muito satisfeito ou muito irritado. Mil votos assim podem errar mais do que cem ligações sorteadas, porque o número alto não corrige o grupo errado. Para aproveitar a enquete, compare quem respondeu com o cadastro: idade, tempo de casa, valor gasto. Se forem parecidos, a confiança aumenta. Se não, use as respostas para escrever as perguntas e faça a medição com nomes sorteados. Evite também perguntar com a resposta embutida, como “você gostaria de mais conforto?”, porque quase todos dirão que sim.'),
        ('O que faço se só metade responder?', 'Insista com os que faltaram antes de procurar substitutos. Quem não atende pode ser justamente o cliente ocupado, ou o que já decidiu ir embora, e trocá-lo por alguém disponível muda o resultado. Tente três vezes, em horários diferentes, e anote quem não respondeu. No final, compare os dois grupos no que o cadastro mostra, como última compra e valor médio. Se forem diferentes, diga isso ao lado da porcentagem. Uma frase como “ouvimos 30 de 60 sorteados, e os ausentes compram menos” vale mais para quem decide do que uma casa decimal a mais no resultado.'),
        ('Trinta serve para calcular o valor médio gasto?', 'Serve com cuidado, porque valores em dinheiro variam muito. Se trinta clientes gastam em média R$ 180 e o desvio-padrão, que mede o quanto eles diferem entre si, é de R$ 120, a média verdadeira pode estar entre R$ 135 e R$ 225. Um único comprador grande puxa o resultado inteiro. Por isso, veja também o valor do meio, aquele que separa a metade que gasta menos da que gasta mais. Melhor ainda é não perguntar: o sistema de vendas tem o gasto de todos os clientes, sem amostra e sem erro de memória. Use a entrevista para o que o sistema não registra.'),
        ('Preciso de autorização para entrevistar clientes?', 'Ouvir a opinião de um cliente é permitido, e nome, telefone e resposta ligada à pessoa são dados pessoais. Diga quem é a empresa, para que serve a pesquisa e que responder é opcional. Guarde as respostas separadas dos nomes, se puder, e defina quando serão apagadas. Não use a entrevista como desculpa para vender, porque a finalidade informada é a que vale (Brasil, 2018, art. 6º, I). Se a pesquisa tratar de saúde, religião ou de crianças, a proteção é maior, e convém rever o roteiro antes. Se um instituto fizer o trabalho, o contrato deve dizer o que ele pode fazer com a lista.'),
    ],
    fontes=[],
    leia=['demografia-clientes-2035-censo-cidade', 'regra-do-pico-e-do-fim-atendimento', 'pratica-de-gestao-produtividade-estudo-fabricas'],
    casos=[
        ('Fiz a pesquisa e não sei ler o resultado', 'Calculamos a faixa de cada resposta, apontamos o que ela permite afirmar e mostramos que decisão já pode ser tomada com o que você tem.', 'Olá! Li o artigo sobre pesquisa com 30 clientes. Já fiz a pesquisa e quero ajuda para ler o resultado.'),
        ('Vou investir com base em uma pesquisa', 'Transformamos a faixa em faturamento mínimo e máximo, comparamos com o custo do projeto e desenhamos um teste antes do gasto maior.', 'Olá! Li o artigo sobre pesquisa com 30 clientes. Vou investir com base em uma pesquisa e quero conferir a conta.'),
        ('Quero ouvir clientes e não sei começar', 'Definimos a decisão, o tamanho da amostra, o sorteio no cadastro e as perguntas, com a regra do que fazer em cada resultado.', 'Olá! Li o artigo sobre pesquisa com 30 clientes. Quero ouvir meus clientes e preciso montar a pesquisa.'),
    ],
    venda={'h': 'De 42% a 75%: a faixa que a reunião não viu nos 60%', 'abre': 'Um plano montado sobre a porcentagem solta pode dar lucro no papel e prejuízo no primeiro mês. A pesquisa já foi feita, e falta traduzi-la em dinheiro e em uma regra de decisão. O nosso trabalho vai da pergunta ao caixa:', 'faz': ['tamanho da amostra e sorteio dos nomes, conforme a decisão a tomar;', 'faixa de cada resposta convertida em receita mínima e máxima;', 'teste curto, com custo limite e data para continuar ou parar.'], 'manda': 'Envie primeiro as perguntas e as respostas, sem nomes, e diga que decisão depende delas. Devolvemos o que já dá para afirmar.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre pesquisa com 30 clientes e quero transformar as respostas em faixa de receita.'},
)
TEMA = 'economia-e-comportamento'
OUTROS_TEMAS = ['abrir-e-organizar']
SUBTEMA = 'economia-e-numeros'
AREA = 'gestao-administrativa-e-processos'
ANCORA = 'O que uma pesquisa com 30 clientes permite afirmar'
CONVITE = ('O que a sua pesquisa permite afirmar? Envie as respostas, e calculamos a faixa e o efeito no caixa.', None)
CAPA = ("consult", lambda c: f'{c.doc(190, 150, 330, 410, 6)}{c.arrow(560, 350, 690, 350)}{c.coin(880, 350, 150, "30", fs=130)}')
