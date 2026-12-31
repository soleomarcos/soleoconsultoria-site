# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='ia-para-triar-curriculo-risco-de-discriminacao',
    data='2027-02-11',
    chip=('rt', 'Trabalho e IA'),
    crumb='IA na triagem de currículo',
    title='IA no recrutamento: discriminação e quem responde pelo filtro',
    h1='IA para triar currículo: quem responde quando o filtro discrimina',
    desc='O programa cortou 332 de 400 currículos. Veja a conta que mostra se ele prejudica um grupo, quem responde pelo erro e o que pedir ao fornecedor.',
    alt='Figura de várias pessoas, uma seta e um documento com sinal de conferido',
    llms='inteligência artificial na triagem de currículos e discriminação no Brasil: Lei 9.029/1995, arts. 1º e 3º; CLT, art. 373-A; LGPD, arts. 6º, 20 e 42; conta de taxas de seleção por grupo com 400 currículos (20% e 12,5%, razão de 62,5%); regra americana dos quatro quintos; casos Workday e iTutorGroup; estudo de Wilson e Caliskan (2024).',
    curta='diante do candidato, responde a empresa que contrata, porque a decisão de não chamar é dela, mesmo quando quem cortou foi um programa. O fornecedor pode responder junto se descumpriu a lei ou as suas instruções, e o contrato define quanto você recupera dele. A lei proíbe critério discriminatório por idade, sexo, raça, deficiência e outros motivos, sem distinguir se foi pessoa ou máquina. Para saber se o filtro erra, compare a taxa de aprovação de cada grupo.',
    corpo='''
## A recusa chegou à 1h50 da manhã
Derek Mobley se candidatou a uma vaga e recebeu o não menos de uma hora depois, à 1h50 da madrugada. Era uma entre mais de cem recusas. As vagas eram de empresas diferentes, e o sistema de seleção era o mesmo. Mobley processou a Workday, dona do programa, por discriminação de raça, idade e deficiência (Seyfarth Shaw, 2024; HR Dive, 2026). A empresa nega.

O horário chama a atenção porque ninguém lê currículo àquela hora. Se um programa corta a pessoa certa pelo motivo errado, a conta vai para quem abriu a vaga ou para quem vendeu o filtro? A pergunta interessa a qualquer empresa que receba mais currículos do que consegue ler, inclusive a que usa o recurso de “candidatos recomendados” de um site de vagas e nem sabe que há um filtro ali.

## Como um critério neutro vira corte por idade
Triagem automática é o programa que dá nota, ordena ou elimina currículos. Alguns seguem regra escrita, como “exigir CNH”. Outros aprendem com exemplos: recebem o histórico de contratações e procuram gente parecida.

O segundo tipo traz um risco pouco visível, o do dado substituto. É a informação neutra que anda junto com outra proibida. O ano da formatura revela a idade. O CEP pode revelar renda e, em muitas cidades, cor. Um intervalo de dois anos sem emprego aparece mais no currículo de mães. O programa não precisa saber o sexo de ninguém para tratar homens e mulheres de forma diferente.

## A lei olha para o efeito na vaga
A Lei 9.029 proíbe qualquer prática discriminatória e limitativa para o acesso ao trabalho por motivo de sexo, origem, raça, cor, estado civil, situação familiar, deficiência, reabilitação profissional e idade, entre outros (Brasil, 1995, art. 1º). A CLT veda recusar emprego por sexo, idade, cor, situação familiar ou gravidez, salvo quando a natureza da atividade exigir de forma notória e pública (Brasil, 1943, art. 373-A, II). Nenhuma das duas pergunta que ferramenta foi usada.

A multa administrativa é de dez vezes o maior salário pago pelo empregador, com 50% a mais na reincidência, e a empresa fica proibida de tomar empréstimo em banco oficial (Brasil, 1995, art. 3º). Em uma empresa cujo maior salário é R$ 8.000, são R$ 80.000 na primeira vez e R$ 120.000 na segunda. A indenização ao candidato é outra conta.

A Lei Geral de Proteção de Dados (LGPD) soma três deveres. Não tratar dados para fim discriminatório (Brasil, 2018, art. 6º, IX). Rever, a pedido, a decisão tomada só por máquina que defina o perfil profissional da pessoa (art. 20). E informar os critérios usados, preservado o segredo comercial (art. 20, § 1º).

TAB|Quem responde pelo corte, conforme a origem do erro|elaboração própria, com base em Brasil (1943; 1995; 2018, arts. 20 e 42)
| Origem do corte | Diante do candidato | O que a empresa precisa ter guardado |
| A empresa pediu “até 35 anos” ou “sem filhos” | Só a empresa | Nada salva esse critério: retire |
| O programa aprendeu com contratações antigas | A empresa, e o fornecedor se descumpriu a lei ou as instruções | Teste por grupo e resposta do fornecedor |
| A agência de recrutamento usou IA sem avisar | A empresa e a agência | Contrato que obrigue a informar e a testar |
| O programa inventou fato sobre o candidato | A empresa que usou a informação | Registro de quem leu o currículo original |

A última linha tem fonte oficial: a Agência Nacional de Proteção de Dados (ANPD) avisa que, ao analisar currículos, a IA generativa pode produzir fatos infundados sobre a vida da pessoa (ANPD, 2024). Na Tabela 1, a empresa aparece nas quatro linhas. O fornecedor entra em algumas, e o que ele devolve depende do [contrato da ferramenta](/artigos/contrato-de-inteligencia-artificial-clausulas/).

## Quatrocentos currículos e uma divisão
Suponha uma vaga com 400 currículos: 240 de pessoas com até 45 anos e 160 acima disso. O programa aprova 68, ou 17%. O total não diz nada sobre discriminação, e por isso a Tabela 2 separa os grupos.

TAB|Taxa de aprovação por idade no exemplo|elaboração própria. O corte de 80% vem da regra americana (Estados Unidos, [2026])
| Grupo | Currículos | Aprovados | Taxa |
| Até 45 anos | 240 | 48 | 20% |
| Acima de 45 | 160 | 20 | 12,5% |
| Razão entre as taxas | | | 62,5% |

A conta é 12,5 dividido por 20, o que dá 62,5%. Nos Estados Unidos, razão abaixo de 80% costuma ser tratada como indício de efeito adverso sobre o grupo (Estados Unidos, [2026]). No Brasil não existe esse número em lei. Usamos a regra como alarme, porque ela é simples e obriga a olhar.

Para chegar a 80%, o grupo mais velho precisaria de 16% de aprovação, ou 26 pessoas em vez de 20. Seis nomes separam o filtro suspeito do aceitável. O passo seguinte é abrir os currículos cortados na faixa de cima e procurar o que se repete: ano de formatura, cargo com nome antigo, curso que mudou de nome.

Em vaga pequena, a conclusão perde força. Com 12 candidatos mais jovens e 8 mais velhos, aprovar três e um dá razão de 50%. Uma única pessoa a mais no segundo grupo leva a 100%. Nesse tamanho, some as seleções do ano antes de concluir.

AD

## O teste em que só o nome mudava
Wilson e Caliskan (2024) pegaram 554 currículos e 571 descrições de vaga, trocaram apenas o nome do candidato e deixaram três modelos de linguagem escolherem. O Gráfico 1 mostra em quantos testes cada grupo foi preferido de forma estatisticamente relevante.

GRAF|Gráfico 1 – Mesmo currículo, nome diferente|Testes em que o grupo foi preferido, em %|Wilson e Caliskan (2024)
: Nomes associados a pessoas brancas = 85.1 | 85,1% | *
: Nomes associados a pessoas negras = 8.6 | 8,6%
: Nomes masculinos = 51.9 | 51,9% | *
: Nomes femininos = 11.1 | 11,1%

A diferença entre as barras não vem da experiência, que era igual. O estudo tem limites: nomes americanos, currículos encurtados e modelos que ordenam texto, sem testar um produto pronto de seleção. O teste serve para o seu caso como método. Pegue dez currículos reais, troque nome, idade e endereço e veja se a nota muda.

Pessoas também discriminam, e o programa não inventou o problema. A diferença está na escala, porque o recrutador cansado erra em alguns currículos, e o programa repete o mesmo erro em todos, com registro de cada um.

## Dois processos que chegaram antes
Em 2023, a iTutorGroup pagou US$ 365 mil para encerrar uma ação do governo americano. O programa recusava mulheres a partir de 55 anos e homens a partir de 60, e mais de 200 pessoas ficaram de fora (Estados Unidos, 2023). Ali a regra de idade estava escrita no sistema.

O caso da Workday discute o contrário, a regra que ninguém escreveu. A Justiça aceitou examinar se o fornecedor age como representante de quem contrata quando recebe a tarefa de recusar e aprovar (Seyfarth Shaw, 2024). Em março de 2026, os pedidos por idade seguiam de pé, sem decisão final (HR Dive, 2026).

No Brasil, não localizamos condenação publicada por triagem feita com IA. O projeto do [marco legal da IA](/artigos/marco-legal-da-ia-no-brasil-o-que-preparar/) põe recrutamento entre os usos de alto risco. Enquanto ele não vira lei, valem as regras acima.

## O que fazer antes da próxima vaga
Pergunte ao fornecedor, por escrito, se o sistema elimina ou só ordena, com que dados aprendeu e que teste por grupo já fez. Desligue a eliminação automática e deixe uma pessoa com poder real de reverter. Retire do que o programa lê o nome, a foto, a idade, o estado civil e o endereço completo. Avise o candidato, no anúncio, de que há triagem automática e por qual endereço pedir revisão. A resposta a esse pedido segue o mesmo desenho da [revisão de crédito](/artigos/decisao-automatica-de-credito-e-preco-direito-de-revisao/).

Uma exceção: a vaga reservada a pessoa com deficiência usa justamente esse dado, para incluir. O que a lei veda é usar a informação para afastar.

A cada trimestre, refaça a divisão da Tabela 2 e guarde a folha com data. Se alguém perguntar por que não foi chamado, ela mostra que a empresa olhou.
''',
    refs=["ANPD. AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS. **Radar tecnológico nº 3**: inteligência artificial generativa. Brasília, DF, 2024. Versão em inglês. Disponível em: <https://www.gov.br/anpd/pt-br/centrais-de-conteudo/documentos-tecnicos-orientativos/radar-tecnologico-inteligencia-artificial-generativa-versao-em-lingua-inglesa.pdf/@@display-file/file>. Acesso em: 31 dez. 2026.","BRASIL. **Decreto-lei nº 5.452, de 1º de maio de 1943**. Consolidação das Leis do Trabalho. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452.htm>. Acesso em: 31 dez. 2026.","BRASIL. **Lei nº 9.029, de 13 de abril de 1995**. Práticas discriminatórias na relação de trabalho. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l9029.htm>. Acesso em: 31 dez. 2026.","BRASIL. **Lei nº 13.709, de 14 de agosto de 2018**. Lei Geral de Proteção de Dados Pessoais. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>. Acesso em: 31 dez. 2026.","ESTADOS UNIDOS. Equal Employment Opportunity Commission. **iTutorGroup to pay $365,000 to settle EEOC discriminatory hiring suit**. Washington, DC, 11 set. 2023. Disponível em: <https://www.eeoc.gov/newsroom/itutorgroup-pay-365000-settle-eeoc-discriminatory-hiring-suit>. Acesso em: 31 dez. 2026.","ESTADOS UNIDOS. **Code of Federal Regulations**: título 29, § 1607.4. Uniform guidelines on employee selection procedures, 1978. Washington, DC, [2026]. Disponível em: <https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XIV/part-1607>. Acesso em: 31 dez. 2026.","HR DIVE. **Workday plaintiffs submit amended complaint, reupping physical disability and state law bias claims**. Washington, DC, 2026. Disponível em: <https://www.hrdive.com/news/workday-plaintiffs-submit-amended-complaint-reupping-physical-disability-and-state-law-bias-claims/814227/>. Acesso em: 31 dez. 2026.","SEYFARTH SHAW. **Mobley v. Workday**: court holds AI service providers could be directly liable for employment discrimination under “agent” theory. Chicago, jul. 2024. Disponível em: <https://seyfarth.com/news-insights/mobley-v-workday-court-holds-ai-service-providers-could-be-directly-liable-for-employment-discrimination-under-agent-theory.html>. Acesso em: 31 dez. 2026.","WILSON, K.; CALISKAN, A. **Gender, race, and intersectional bias in resume screening via language model retrieval**. arXiv:2407.20371, 2024. Disponível em: <https://arxiv.org/abs/2407.20371>. Acesso em: 31 dez. 2026."],
    pitch='O programa corta e a empresa responde. A conta por grupo mostra se há problema antes que o candidato mostre.',
    msg='Olá! Li o artigo sobre IA na triagem de currículos e quero verificar o filtro que usamos.',
    chamada='Você diz qual sistema usa e quantos currículos recebeu na última vaga, e devolvemos a conta por grupo e as perguntas ao fornecedor.',
    faq=[
        ('É proibido usar IA para selecionar currículo no Brasil?', 'Não. Até 31 de dezembro de 2026, nenhuma lei brasileira proíbe a triagem automática. O que a lei proíbe é o critério discriminatório, venha de pessoa ou de programa (Brasil, 1995, art. 1º). Também existe o dever de rever, a pedido, a decisão tomada só por máquina e de explicar os critérios usados (Brasil, 2018, art. 20). O projeto de lei em discussão no Congresso trata recrutamento como uso de alto risco, com documentação e supervisão humana. A empresa que já testa por grupo e guarda o resultado chega a essa fase com boa parte do trabalho feito.'),
        ('O candidato pode pedir para saber por que foi recusado?', 'Pode, quando a recusa saiu de tratamento só automatizado dos dados dele. A empresa informa os critérios e o procedimento em linguagem clara, sem abrir o código do programa, e refaz a análise (Brasil, 2018, art. 20). Se uma pessoa decidiu de verdade, com liberdade para discordar da nota, esse artigo não se aplica da mesma forma, mas continuam valendo o acesso aos dados e a proibição de discriminar. Responda com o requisito que faltou: “a vaga pedia dois anos com folha de pagamento e o currículo indicava oito meses”. Resposta genérica costuma ser o que leva a pessoa a procurar um advogado.'),
        ('Basta uma pessoa conferir no fim?', 'Depende do que ela confere. Quem só abre os 68 aprovados nunca vê o erro, porque o erro está nos 332 cortados. A conferência que serve olha uma amostra dos recusados, com poder de trazer alguém de volta, e deixa anotado quantos voltaram. Comece com 20 currículos cortados por vaga, sorteados. Se dois ou mais mereciam entrevista, o critério está apertado ou errado, e vale rever tudo. Se nenhum merecia por três vagas seguidas, a amostra pode diminuir. Sem poder de mudar o resultado, a pessoa apenas assina o que o programa decidiu.'),
        ('Posso cobrar do fornecedor o que eu pagar ao candidato?', 'Pode, se ficar demonstrado que o defeito era dele, e o contrato define até onde. Quem repara o dano ligado a dados pessoais tem direito de cobrar dos demais responsáveis a parte de cada um (Brasil, 2018, art. 42, § 4º). Na prática, o valor esbarra no teto de responsabilidade escrito nos termos, que costuma ser baixo. Antes de assinar, peça três coisas: declaração de que o sistema foi testado por sexo, idade e raça, com o resultado; dever de colaborar quando chegar um processo; e teto separado para dano causado por discriminação.'),
    ],
    fontes=[],
    leia=['decisao-automatica-de-credito-e-preco-direito-de-revisao','contrato-de-inteligencia-artificial-clausulas','marco-legal-da-ia-no-brasil-o-que-preparar'],
    casos=[
        ('Uso um site de vagas que recomenda candidatos', 'O filtro existe, ainda que ninguém o tenha ligado. Verificamos o que ele elimina, o que apenas ordena e o que mudar na configuração e no anúncio.', 'Olá! Li o artigo sobre triagem de currículos com IA. Uso site de vagas que recomenda candidatos e quero verificar o filtro.'),
        ('Um candidato reclamou da recusa', 'Reconstruímos o critério aplicado, avaliamos se houve decisão só automática e escrevemos a resposta, com a revisão quando ela for devida.', 'Olá! Li o artigo sobre triagem de currículos com IA. Um candidato reclamou da recusa e preciso responder.'),
        ('Vou contratar um sistema de seleção', 'Lemos a proposta e os termos antes da assinatura e devolvemos as perguntas sobre teste por grupo, revisão e responsabilidade.', 'Olá! Li o artigo sobre triagem de currículos com IA. Vou contratar um sistema e quero revisar o contrato.'),
    ],
    venda={'h':'Razão de 62,5%: o seu filtro passaria nessa conta?','abre':'Quem nunca separou os aprovados por grupo não tem como responder. A conta leva uma tarde, e a primeira pergunta de um processo será justamente essa. Fazemos o teste com a sua última seleção e entregamos:','faz':['a taxa de aprovação por grupo, com a leitura do resultado;','as perguntas ao fornecedor e as cláusulas a incluir no contrato;','o aviso para o anúncio da vaga e o modelo de resposta a quem pedir revisão.'],'manda':'Você manda o nome do sistema, o número de currículos da última vaga e quantos passaram.','prazo':None,'msg':'Olá! Li o artigo sobre IA na triagem de currículos e quero testar o filtro da minha empresa.'},
)
TEMA = 'equipe-e-trabalho'
OUTROS_TEMAS = ['marca-software-e-dados']
SUBTEMA = 'ia-e-tecnologia-no-trabalho'
AREA = 'trabalhista-preventivo'
ANCORA = 'Currículo triado por IA: a conta por grupo'
CONVITE = ('Seu filtro de currículos já foi testado por idade e sexo? Conte qual sistema usa, e fazemos a conta.', None)
CAPA = ("rt", lambda c: f'{c._pessoa(240, 250, 0.9)}{c._pessoa(390, 250, 0.9, "url(#gold)")}{c._pessoa(240, 450, 0.9, "url(#gold)")}{c._pessoa(390, 450, 0.9)}{c.arrow(500, 330, 610, 330)}{c.doc(660, 150, 240, 330, 7)}{c.coin(1000, 330, 92, "80%", fs=56)}')
