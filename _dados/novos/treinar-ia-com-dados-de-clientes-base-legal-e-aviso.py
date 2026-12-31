# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='treinar-ia-com-dados-de-clientes-base-legal-e-aviso',
    data='2027-02-11',
    chip=('consult', 'LGPD e IA'),
    crumb='Treinar IA com dados',
    title='Treinar IA com dados de clientes: base legal e aviso na LGPD',
    h1='Treinar IA com dados de clientes: que base legal usar e o que avisar antes',
    desc='A empresa quer ensinar um robô com o histórico de atendimento. Veja o teste de três fases, o aviso de 30 dias e quantas conversas sobram no fim.',
    alt='Figura de um documento, uma seta e barras que diminuem de tamanho',
    llms='treinar inteligência artificial com dados de clientes na LGPD: legítimo interesse (arts. 7º, IX, e 10), mudança de finalidade (art. 9º, § 2º), dados sensíveis (art. 11), direito de oposição (art. 18, § 2º); caso ANPD x Meta (2024); guia de legítimo interesse; decisão da FTC contra Everalbum; Nasr et al. (2023); exemplo com 12.000 conversas.',
    curta='o legítimo interesse pode servir, se o uso for esperado pelo cliente, se os dados forem reduzidos ao necessário e se ele puder dizer não antes de começar. Contrato antigo que não falava em treino não resolve sozinho, e dado de saúde, religião ou biometria fica fora desse caminho. Avise com linguagem clara e cerca de 30 dias de antecedência, que foi a medida adotada no caso Meta. Retirar um dado depois de treinado é muito mais difícil do que não incluí-lo.',
    corpo='''
## Doze mil conversas em uma pasta
Uma administradora de condomínios guarda 12.000 conversas de atendimento. Tem de tudo: segunda via de boleto, briga por vaga de garagem, morador explicando que atrasou porque estava em tratamento. O fornecedor do robô propõe usar a pasta para ensinar o sistema a responder como a casa responde. Diz que é simples, e na parte técnica tem razão.

Falta saber se o morador que escreveu para pedir boleto autorizou virar material de aula. E, se não autorizou, existe caminho sem mandar 12.000 formulários? A situação se repete em clínica, escola, loja virtual e escritório, em qualquer lugar com arquivo de mensagens e um fornecedor animado.

## Consultar não é treinar
Quatro usos recebem o mesmo nome no discurso de venda, e a diferença muda o risco.

TAB|O que o fornecedor chama de “usar seus dados na IA”|elaboração própria
| Uso | O que acontece com a conversa | Dá para retirar depois? |
| Consulta | O robô busca o registro na hora e responde ao próprio cliente | Sim, basta apagar do arquivo |
| Ajuste | Exemplos seus alteram o comportamento do modelo da empresa | Difícil; em geral, só refazendo |
| Treino geral | Os dados entram no modelo que o fornecedor vende a todos | Na prática, não |
| Teste | Uma amostra serve para medir acerto, e o modelo não muda | Sim |

Pergunte em que linha a proposta está. Muitas empresas pedem treino e precisam de consulta, que resolve “qual o valor do meu boleto” sem ensinar nada ao modelo. Na terceira linha da Tabela 1, a sua base passa a ajudar o concorrente que contratar o mesmo robô.

**Base legal** é o motivo, entre os que a lei lista, que autoriza usar o dado de alguém. **Finalidade** é o para quê informado à pessoa.

## Por que o contrato antigo não basta
O morador deu os dados para ser atendido. A execução do contrato cobre isso (Brasil, 2018, art. 7º, V). Ensinar um robô é outro objetivo, e a lei aceita nova finalidade quando ela é compatível com a original e quando a pessoa é informada (arts. 6º, I, e 9º).

Sobram dois caminhos realistas. O consentimento dá segurança na prova, mas exige resposta de cada um, e quem não responde fica fora. O **legítimo interesse** dispensa a resposta e cobra em troca uma análise escrita, dado mínimo e porta de saída para quem se opõe (arts. 7º, IX, 10 e 18, § 2º). Ele não vale para dado sensível, como saúde, religião e biometria (art. 11). A conversa do morador em tratamento sai da pilha.

A Agência Nacional de Proteção de Dados (ANPD) ainda não deu posição definitiva. Em abril de 2026, um de seus diretores, Iagê Miola, disse que o legítimo interesse pode ser usado para treino, com transparência de verdade (Mobile Time, 2026). A norma sobre IA generativa só deve ter decisão final no segundo semestre de 2028 (ANPD, 2026).

## O teste de três fases aplicado ao condomínio
O guia da ANPD organiza a análise em finalidade, necessidade e equilíbrio com os direitos da pessoa (ANPD, 2024a).

**Finalidade.** “Melhorar a experiência” não passa. “Reduzir o tempo de resposta sobre boleto, reserva e obra” passa, porque dá para medir.

**Necessidade.** O robô precisa do texto das perguntas. Não precisa de nome, apartamento, CPF nem do telefone. Se o objetivo é atendido com o texto limpo, levar o resto é excesso.

**Equilíbrio.** O guia manda olhar a relação prévia, a origem do dado, o contexto e a compatibilidade entre os usos. O morador espera que a administradora use a mensagem para atender melhor. Não espera que ela vá para o produto de um terceiro. Por isso o ajuste do robô próprio tem defesa razoável, e o treino geral do fornecedor, quase nenhuma.

Anote as três respostas em uma folha, com data e nome de quem decidiu. É o documento que a ANPD pede primeiro.

## Quantas conversas sobram
Quanto da base sobra depois da limpeza? O Gráfico 1 faz a conta com percentuais nossos, para ilustrar.

GRAF|Gráfico 1 – Das 12.000 conversas, 6.635 chegam ao treino|Conversas que restam depois de cada filtro|elaboração própria, com percentuais do exemplo
: Arquivo inteiro = 12000 | 12.000
: Só os últimos 24 meses = 7200 | 7.200
: Sem saúde, crianças e banco = 6840 | 6.840
: Sem quem se opôs = 6635 | 6.635 | *

Os últimos 24 meses são 60% do arquivo. Tirar assuntos sensíveis corta mais 5%, ou 360 conversas. Se 3% das restantes tiverem um morador que disse não, saem 205. Fica pouco mais da metade, toda recente, que é a parte mais útil: regra de reserva de 2019 ensina errado.

Se a oposição chegar a 30%, sobram cerca de 4.800, ainda bastante para o robô de um condomínio. Oposição alta assim indica outra coisa: o aviso assustou ou a proposta não é bem-vista. Antes de seguir, pergunte aos moradores o motivo.

AD

## O aviso, pronto para adaptar
Em julho de 2024, a ANPD suspendeu o uso de publicações de brasileiros para treinar a IA da Meta. Apontou falta de informação clara, caminho de oposição com oito passos e uso de dados de crianças (Future of Privacy Forum, 2024). A liberação veio em 30 de agosto, exceto para menores, com três condições que servem de modelo: aviso por aplicativo e e-mail cerca de 30 dias antes, formulário simples de oposição e indicação da base legal (ANPD, 2024b; Future of Privacy Forum, 2024).

O texto da administradora poderia ser este:

“Vamos ensinar nosso assistente virtual com perguntas feitas ao atendimento desde março de 2025. Antes, retiramos nomes, telefones, unidades e conversas sobre saúde. O modelo é usado só por nós. Fazemos isso com base no legítimo interesse de responder mais rápido. Se você não quer que suas mensagens entrem, responda NÃO até 31 de março ou depois, a qualquer momento. Nada muda no seu atendimento.”

Enviado em 1º de março de 2027, ele abre 30 dias e permite começar em 1º de abril. Quem disser não em maio fica fora da próxima rodada, e a empresa conta isso a ele. A promessa de apagar do modelo já treinado não aparece, porque provavelmente não seria cumprida.

## O que o modelo guarda de cabeça
Pesquisadores fizeram um modelo comercial devolver trechos do material com que aprendeu. Em 15 mil respostas, 16,9% traziam dado pessoal memorizado, e 85,8% dos candidatos a dado pessoal verificados eram reais (Nasr et al., 2023). O experimento usou um ataque específico, comunicado à empresa antes da publicação, e não mede o robô do condomínio. Mostra, porém, que “o modelo só aprende padrões” é meia verdade.

Quando a origem é ruim, a conta chega ao modelo inteiro. Nos Estados Unidos, a Everalbum, dona de um aplicativo de fotos, teve de apagar as imagens e também os modelos e algoritmos feitos com elas (Federal Trade Commission, 2021). Na Europa, o comitê das autoridades de proteção de dados admite ordem de apagar ou de treinar de novo (CMS, 2025). O investimento perdido, nesses casos, é o projeto todo.

## Quando dizer não ao projeto
Desista do treino se a base vem de menores, de prontuário ou de lista comprada. Desista também se o fornecedor não aceitar escrever que os dados ficam no modelo da sua empresa. Prefira a consulta quando o objetivo é responder sobre a situação de cada cliente.

Se decidir seguir, a ordem é esta: folha das três fases, limpeza, aviso, 30 dias, treino e teste com perguntas que tentem arrancar nomes. Se algum nome aparecer no teste, volte à limpeza. O contrato com o fornecedor vem antes de tudo, com as [cláusulas de dados e saída](/artigos/contrato-de-inteligencia-artificial-clausulas/), e a [política de privacidade](/politica-de-privacidade/) do site precisa contar a mesma história do aviso.
''',
    refs=["ANPD. AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS. **Guia orientativo**: hipóteses legais de tratamento de dados pessoais, legítimo interesse. Brasília, DF, fev. 2024a. Disponível em: <https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia_legitimo_interesse.pdf/@@display-file/file>. Acesso em: 31 dez. 2026.","ANPD. AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS. **Nota Técnica nº 39/2024**: tratamento de dados pessoais pela Meta para treinamento de inteligência artificial. Brasília, DF, 2024b. Disponível em: <https://www.gov.br/anpd/pt-br/centrais-de-conteudo/documentos-tecnicos-orientativos/sei_anpd-0140555-nota-tecnica.pdf/@@display-file/file>. Acesso em: 31 dez. 2026.","ANPD. AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS. **Resolução CD/ANPD nº 37, de 21 de dezembro de 2026**. Agenda regulatória 2027-2028. Disponível em: <https://atlaspublico.com.br/regulacao/dou/resolucao-cd-anpd-n-37-de-21-de-dezembro-de-2026-1059801>. Acesso em: 31 dez. 2026.","BRASIL. **Lei nº 13.709, de 14 de agosto de 2018**. Lei Geral de Proteção de Dados Pessoais. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>. Acesso em: 31 dez. 2026.","CMS. **EDPB Opinion 28/2024**: key takeaways on processing personal data in the context of AI models. [S. l.], 2025. Disponível em: <https://cms.law/en/int/legal-updates/edpb-opinion-28-2024-key-takeaways-on-processing-personal-data-in-the-context-of-ai-models>. Acesso em: 31 dez. 2026.","FEDERAL TRADE COMMISSION. **FTC finalizes settlement with photo app developer related to misuse of facial recognition technology**. Washington, DC, 7 maio 2021. Disponível em: <https://www.ftc.gov/news-events/press-releases/2021/05/ftc-finalizes-settlement-photo-app-developer-related-misuse>. Acesso em: 31 dez. 2026.","FUTURE OF PRIVACY FORUM. **Processing of personal data for AI training in Brazil**: takeaways from ANPD’s preliminary decisions in the Meta case. Washington, DC, 2024. Disponível em: <https://fpf.org/blog/processing-of-personal-data-for-ai-training-in-brazil-takeaways-from-anpds-preliminary-decisions-in-the-meta-case/>. Acesso em: 31 dez. 2026.","MOBILE TIME. **ANPD**: treinamento de IA com dados pessoais. 29 abr. 2026. Disponível em: <https://www.mobiletime.com.br/noticias/29/04/2026/anpd-treinamento-ia/>. Acesso em: 31 dez. 2026.","NASR, M. et al. **Scalable extraction of training data from (production) language models**. arXiv:2311.17035, 2023. Disponível em: <https://arxiv.org/abs/2311.17035>. Acesso em: 31 dez. 2026."],
    pitch='O aviso de 30 dias custa um e-mail. Refazer um modelo treinado com dado errado custa o projeto.',
    msg='Olá! Li o artigo sobre treinar IA com dados de clientes e quero avaliar um projeto.',
    chamada='Você descreve a base e o que o robô vai fazer, e devolvemos a análise das três fases e o texto do aviso.',
    faq=[
        ('Se eu tirar o nome, os dados ficam livres?', 'Só quando não dá mais para chegar à pessoa com esforço razoável (Brasil, 2018, art. 12). Tirar nome e CPF é um bom começo. Uma conversa que diz “sou a síndica do bloco B que operou o joelho em maio” identifica alguém sem citar nome. Faça a limpeza em duas etapas: o programa remove números, e-mails e nomes, e uma pessoa lê uma amostra procurando histórias únicas. Leia 200 conversas. Se aparecer mais de uma ou duas identificáveis, a limpeza não terminou. Enquanto houver dúvida, trate a base como dado pessoal, com base legal, aviso e direito de oposição.'),
        ('Preciso do consentimento de cada cliente?', 'Nem sempre. Consentimento é uma das bases legais, ao lado do legítimo interesse, que dispensa a resposta individual e exige análise escrita, dado mínimo, aviso e oposição fácil (Brasil, 2018, arts. 7º e 10). Prefira o consentimento quando o uso surpreende o cliente ou beneficia outra empresa. Para dado sensível, o legítimo interesse não serve, e o consentimento precisa ser específico e destacado (art. 11). Na dúvida entre os dois, pergunte-se se o cliente ficaria incomodado ao ler a notícia no jornal. Se ficaria, peça autorização ou mude o projeto.'),
        ('O fornecedor pode usar minha base para melhorar o produto dele?', 'Pode, se o seu contrato permitir e houver base legal para isso, o que é difícil de sustentar perante o cliente final. Nesse caso, o fornecedor deixa de seguir apenas as suas ordens e passa a decidir uso próprio, com responsabilidade própria (Brasil, 2018, arts. 39 e 42). Você continua respondendo por ter entregue os dados. Procure nos termos expressões como “melhorar nossos serviços” ou “dados agregados”. Peça a troca por texto fechado: os dados do cliente são usados só para prestar o serviço contratado e não treinam modelo oferecido a terceiros.'),
        ('E se um cliente pedir para sair depois do treino?', 'Pare de usar os dados dele dali em diante, apague o que está no arquivo de treino e explique o que não é possível fazer. Retirar a influência de uma conversa sobre um modelo pronto é difícil, e a pessoa merece ouvir isso com clareza. Na liberação do caso Meta, a oposição continuou possível depois do início (Future of Privacy Forum, 2024). Guarde a lista de quem saiu para excluir na rodada seguinte. Se o robô repetir um dado identificável daquela pessoa, o problema muda de tamanho: trate como incidente, corrija a saída e avalie refazer o treino.'),
    ],
    fontes=[],
    leia=['contrato-de-inteligencia-artificial-clausulas','vazamento-de-dados-o-que-fazer-lgpd','decisao-automatica-de-credito-e-preco-direito-de-revisao'],
    casos=[
        ('O fornecedor pediu meu histórico', 'Antes de enviar a pasta, verificamos se o uso é consulta, ajuste ou treino geral, e escrevemos no contrato onde os dados ficam.', 'Olá! Li o artigo sobre treinar IA com dados de clientes. O fornecedor pediu o histórico de atendimento.'),
        ('Já treinei e não avisei ninguém', 'Levantamos o que entrou, avaliamos o risco e definimos se cabe aviso agora, exclusão do arquivo ou refazer o treino com a base limpa.', 'Olá! Li o artigo sobre treinar IA com dados de clientes. Já treinei um robô e não fiz aviso.'),
        ('Trabalho com saúde, escola ou finanças', 'Nessas áreas, boa parte do arquivo fica fora do treino. Separamos o que pode entrar e indicamos quando a consulta resolve melhor.', 'Olá! Li o artigo sobre treinar IA com dados de clientes. Minha área é saúde, educação ou finanças.'),
    ],
    venda={'h':'De 12.000 conversas, quantas podem ensinar o robô?','abre':'Mandar a pasta inteira parece mais rápido, até o dia em que o robô repete o telefone de um cliente. A resposta depende do que há no arquivo e do que o cliente espera de você. Nós analisamos os dois e entregamos:','faz':['a folha das três fases, com data e responsável;','o aviso ao cliente e o caminho de oposição em um passo;','a lista do que retirar da base e a cláusula para o fornecedor.'],'manda':'Você descreve a base, sem enviar os dados, e conta o que o robô vai responder.','prazo':None,'msg':'Olá! Li o artigo sobre treinar IA com dados de clientes e quero saber o que pode entrar no treino.'},
)
TEMA = 'marca-software-e-dados'
OUTROS_TEMAS = ['clientes-e-responsabilidade']
SUBTEMA = 'dados-e-lgpd'
AREA = 'lgpd-e-compliance'
ANCORA = 'Ensinar o robô com conversas de clientes'
CONVITE = ('Vai ensinar um robô com o histórico de clientes? Descreva a base, e dizemos o que retirar antes.', None)
CAPA = ("consult", lambda c: f'{c.doc(210, 140, 250, 360, 9)}{c.arrow(500, 325, 610, 325)}{c._barras(660, 490, [320, 192, 182, 176], (3,), 74, 24)}')
