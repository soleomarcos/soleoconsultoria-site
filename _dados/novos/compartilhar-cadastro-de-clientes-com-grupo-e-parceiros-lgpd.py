# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='compartilhar-cadastro-de-clientes-com-grupo-e-parceiros-lgpd',
    data='2027-01-25',
    chip=('contratos', 'LGPD'),
    crumb='Compartilhar cadastro',
    title='Compartilhar cadastro de clientes: aviso e contrato na LGPD',
    h1='Compartilhar cadastro de clientes com o grupo e com parceiros: que aviso e que contrato',
    desc='Ser do mesmo grupo não libera a lista de clientes. Veja quando basta avisar, quando é preciso autorização, a cláusula comentada e o que o STJ ainda vai decidir.',
    alt='Duas empresas ligadas por uma seta e um contrato',
    llms='Compartilhamento de cadastro entre empresas do grupo e parceiros na LGPD (arts. 7º, § 5º, 9º, V, 11, 18 e 39): controlador, operador e controladoria conjunta, cláusula comentada, divergência no STJ (REsp 2.201.694 e 2.221.650, Tema 1.404) e conta de 4.000 contatos vendidos por R$ 60 mil contra 12 ações.',
    curta='o parentesco entre as empresas não autoriza nada sozinho. Se a outra empresa só presta serviço para a sua, basta contrato com instruções e aviso ao cliente. Se ela vai usar a lista para vender o que é dela, cada empresa precisa de um fundamento próprio, e o cliente deve saber quem recebeu o dado e para quê.',
    corpo='''
## Três CNPJs, os mesmos donos, uma lista
Dois irmãos têm uma revenda de carros, uma oficina e uma corretora de seguros. A revenda acumulou 4.000 contatos. A corretora quer ligar para todos, e uma financeira de fora oferece R$ 15 por nome. Para os irmãos, é tudo da mesma casa. Para o comprador do carro, são três empresas, e ele só falou com uma.

A pergunta que decide o caso é o que a outra empresa fará com o contato. Dela saem o fundamento, o aviso e o contrato.

## Quem recebe trabalha para você ou para si?
Controlador é quem decide por que e como usar os dados. Operador é quem os usa em nome do controlador, seguindo as instruções dele (Brasil, 2018, arts. 5º e 39). O mesmo CNPJ pode ser uma coisa em um contrato e outra no seguinte.

O guia da Agência Nacional de Proteção de Dados (ANPD) trata empresas do mesmo grupo como pessoas distintas, com papel definido caso a caso. Ele descreve ainda a controladoria conjunta, quando duas empresas decidem juntas a finalidade e os meios, como no lançamento de um produto comum. Se cada uma faz a sua campanha, com decisões separadas, as duas são controladoras independentes (ANPD, 2022).

TAB|Três formas de compartilhar e o que cada uma pede|elaboração própria, com base em Brasil (2018) e ANPD (2022)
| Situação | Exemplo | Papel de quem recebe | Aviso e contrato |
| Serviço interno | A oficina usa o financeiro da revenda | Operador | Instruções por escrito; aviso geral |
| Produto comum | Carro vendido com seguro em um só pacote | Controladoria conjunta | Divisão de tarefas; aviso com os dois nomes |
| Lista para venda própria | Corretora ou financeira liga por conta dela | Controlador independente | Fundamento para cada lado; aviso com destinatário e finalidade |

A Tabela 1 mostra o ponto em que o cuidado cresce. Na primeira linha, o cliente continua lidando com a mesma decisão. Na terceira, alguém novo passa a decidir sobre o dado dele.

## O que a lei pede antes da entrega
O cliente tem direito de saber do uso compartilhado e da finalidade, de forma clara (Brasil, 2018, art. 9º, V). Também pode perguntar com quais empresas o dado foi dividido (art. 18, VII). Se pedir correção ou eliminação, quem compartilhou deve avisar quem recebeu (art. 18, § 6º). Sem uma lista de destinatários, nenhum desses direitos se cumpre.

Quando o dado foi coletado com consentimento, passar adiante para outro controlador exige consentimento específico, salvo se houver outra hipótese legal (art. 7º, § 5º). Quando a coleta veio do contrato ou do legítimo interesse, não há dispensa automática: a empresa precisa mostrar por que o cliente esperaria aquele contato. O comprador do carro pode esperar uma ligação sobre a revisão. A venda do nome dele a uma financeira fica longe dessa expectativa.

Dado de saúde tem regra mais dura. A lei proíbe a troca entre controladores para obter vantagem econômica, com exceções ligadas à própria assistência (art. 11, § 4º).

## A cláusula, com o motivo de cada parte
"A Corretora receberá da Revenda somente nome, telefone e modelo do veículo dos clientes que concordaram com o contato (1), para oferecer seguro de automóvel uma única vez, em até 30 dias (2). É proibido repassar os dados a terceiros (3). A Revenda informará em até dois dias úteis os clientes que pedirem para sair, e a Corretora os excluirá (4). Terminado o prazo, a Corretora apagará a lista e confirmará por escrito (5). Cada parte responde pelo uso que fizer fora destas regras (6)."

O item 1 corta CPF, renda e endereço, que a oferta não usa. O 2 transforma uma autorização vaga em algo conferível. O 3 evita que a lista siga viagem. O 4 faz funcionar o direito de saída. O 5 impede a cópia esquecida. O 6 distribui a conta entre as empresas, mas não vale contra o cliente: controladores envolvidos no mesmo tratamento respondem juntos pelo dano, e quem paga cobra do outro a parte dele (Brasil, 2018, art. 42, §§ 1º e 4º). Os prazos de 30 dias e dois dias úteis são sugestão nossa.

AD

## Doze ações consomem a venda da lista
A financeira pagaria R$ 60 mil: 4.000 contatos a R$ 15. Suponha que cada ação perdida custe R$ 5.000, entre indenização e despesas. Doze ações zeram o negócio, e doze pessoas são 0,3% da lista.

{grafico}

O Gráfico 1 compara dois rumos possíveis. Se o dano for presumido, ou seja, reconhecido sem prova de prejuízo, cada ação custa os R$ 5.000 do exemplo e o limite é de 12. Se o cliente tiver de provar o prejuízo e não conseguir, sobra a despesa de defesa, aqui estimada em R$ 1.500, e o limite sobe para 40 ações, 1% da lista. Os valores são hipóteses.

Essa diferença está em discussão agora. A Terceira Turma do Superior Tribunal de Justiça (STJ) reconheceu, por maioria, dano presumido no caso de um gestor de banco de dados que entregou informações cadastrais sem avisar nem pedir autorização (Superior Tribunal de Justiça, 2025). A Quarta Turma decidiu, por unanimidade, que a falta de consentimento para dado não sensível exige prova do dano (IDS, 2025). A Segunda Seção, que reúne as duas, vai fixar a regra no Tema 1.404. O julgamento foi adiado em outubro de 2026, sem nova data (Brasil em Folhas, 2026).

Os casos nasceram de birôs de crédito, sujeitos a lei própria. Falta saber até onde a tese alcançará uma revenda comum. Enquanto ela não sai, a conta prudente usa os R$ 5.000.

## Quando compartilhar fica simples
A conclusão se inverte quando a outra empresa não ganha a lista, só executa uma tarefa. Um departamento financeiro único, que emite boletos das três empresas, pode operar com contrato de instruções e aviso, sem nova autorização. O regulamento europeu chega a reconhecer o interesse legítimo do grupo em transmitir dados de clientes e empregados para fins administrativos internos (União Europeia, 2016). A LGPD não tem frase igual, e o argumento serve de apoio, sem força de regra aqui.

Outra saída é inverter o fluxo. A revenda manda a mensagem à própria base, com a oferta da corretora, e só passa adiante o nome de quem responder. O cadastro fica onde estava, e a prova da concordância nasce junto com o interesse.

Há também o caminho técnico. Schneider e outros (2017) estudaram formas de proteger os dados antes de entregá-los a um parceiro de marketing e trataram a decisão como troca entre risco e retorno. Para uma empresa pequena, a versão simples é tirar nome e telefone e entregar só contagens, como quantos clientes têm carro com mais de cinco anos.

## O que aconteceu com quem comprou a lista pronta
Em maio de 2025, a autoridade francesa multou a Solocal Marketing Services em 900 mil euros. A empresa usava contatos comprados de corretores de dados, colhidos em formulários enganosos, não provou o consentimento e repassou os nomes a parceiros sem fundamento (CNIL, 2025). O argumento de que a falha vinha do fornecedor não a livrou. Quem compra a lista responde pelo que faz com ela.

No Brasil, a receita é parecida: antes de receber, peça a origem do contato, o texto mostrado ao cliente e a data. Sem os três, a lista não vale o preço.

## Antes de mandar a planilha
Escreva quem recebe, quais campos, para qual uso e por quanto tempo. Classifique a relação em uma das três linhas da Tabela 1. Atualize o aviso de privacidade com o nome dos destinatários e assine a cláusula antes do envio. Se o parceiro cuida do seu sistema, o contrato segue a lógica de [LGPD e fornecedor](/artigos/lgpd-fornecedor-contrato-quem-responde-vazamento/). Para escolher o fundamento de cada lado, use o quadro de [bases legais da LGPD](/artigos/bases-legais-lgpd-quando-nao-precisa-de-consentimento/). Se a opção for pedir autorização, veja [o formulário comentado](/artigos/consentimento-lgpd-modelo-de-formulario/).
''',
    graficos=[{'titulo':'Quantas ações consomem os R$ 60 mil da venda da lista','sub':'Custo acumulado, em milhares de R$, conforme o número de ações','x':'Número de ações','eixo_x':[0,10,20,30,40],'eixo_y':[0,50,100,150,200],'rot':('{} ações','R$ {} mil'),'fonte':'elaboração própria. Custo por ação: R$ 5.000 com dano presumido e R$ 1.500 só com a defesa.','linhas':[('Dano presumido, R$ 5.000 por ação','r',[(0,0),(40,200)],[(12,60,(-6,-12,'end')),(40,200,(-14,0,'end'))]),('Só a defesa, R$ 1.500 por ação','l',[(0,0),(40,60)],[(40,60,(-4,-12,'end'))])]}],
    refs=["ANPD. AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS. **Guia orientativo para definições dos agentes de tratamento de dados pessoais e do encarregado**. Versão 2.0. Brasília, DF, abr. 2022. Disponível em: <https://www.gov.br/anpd/pt-br/documentos-e-publicacoes/Segunda_Versao_do_Guia_de_Agentes_de_Tratamento_retificada.pdf/@@download/file>. Acesso em: 31 dez. 2026.","BRASIL. **Lei nº 13.709, de 14 de agosto de 2018**. Lei Geral de Proteção de Dados Pessoais. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>. Acesso em: 31 dez. 2026.","BRASIL EM FOLHAS. **STJ adia julgamento sobre venda de dados de consumidores** (Tema 1.404). Out. 2026. Disponível em: <https://www.brasilemfolhas.com.br/2026/10/stj-adia-julgamento-sobre-venda-de-dados-de-consumidores/>. Acesso em: 31 dez. 2026.","CNIL. **Data brokers**: Solocal Marketing Services fined €900,000. Paris, maio 2025. Disponível em: <https://cnil.fr/en/data-brokers-solocal-marketing-services-fined-eu900000>. Acesso em: 31 dez. 2026.","IDS. **A Quarta Turma do STJ entende que a ausência de consentimento para compartilhamento de dados pessoais não sensíveis não gera dano moral presumido** (REsp nº 2.221.650/SP). 2 dez. 2025. Disponível em: <https://ids.org.br/noticia/a-quarta-turma-do-stj-entende-que-a-ausencia-de-consentimento-para-compartilhamento-de-dados-pessoais-nao-sensiveis-nao-gera-dano-moral-presumido/>. Acesso em: 31 dez. 2026.","SCHNEIDER, M. J.; JAGPAL, S.; GUPTA, S.; LI, S.; YU, Y. Protecting customer privacy when marketing with second-party data. **International Journal of Research in Marketing**, v. 34, n. 3, p. 593-603, 2017. Resumo. Disponível em: <https://econpapers.repec.org/RePEc:eee:ijrema:v:34:y:2017:i:3:p:593-603>. Acesso em: 31 dez. 2026.","SUPERIOR TRIBUNAL DE JUSTIÇA. **Disponibilização indevida de informações pessoais em banco de dados gera dano moral presumido** (REsp nº 2.201.694). Brasília, DF, 5 set. 2025. Disponível em: <https://www.stj.jus.br/sites/portalp/Paginas/Comunicacao/Noticias/2025/05092025-Disponibilizacao-indevida-de-informacoes-pessoais-em-banco-de-dados-gera-dano-moral-presumido.aspx>. Acesso em: 31 dez. 2026.","UNIÃO EUROPEIA. **Regulamento (UE) 2016/679 (GDPR)**: considerando 48. 2016. Disponível em: <https://www.activemind.legal/legislation/gdpr/recital-48>. Acesso em: 31 dez. 2026."],
    pitch='Doze ações em uma lista de 4.000 nomes consomem os R$ 60 mil da venda.',
    msg='Olá! Li o artigo sobre compartilhar cadastro e quero revisar o que a minha empresa passa para o grupo ou para parceiros.',
    chamada='Você diz quem recebe os dados e para quê, e devolvemos o papel de cada empresa, o aviso e a cláusula.',
    faq=[
        ('Matriz e filial podem usar o mesmo cadastro?', 'Podem quando a filial faz parte da mesma empresa e o uso é o mesmo que foi informado ao cliente. O cuidado cresce quando há CNPJs de empresas diferentes, ainda que os sócios sejam iguais. O guia da ANPD manda olhar o caso concreto, porque o papel de cada uma depende de quem decide sobre o dado (ANPD, 2022). Uma rede de lojas com o mesmo nome e o mesmo sistema tem um argumento forte. Uma loja de roupas que passa a lista à academia dos mesmos donos já trata o dado para outra finalidade e precisa de fundamento e aviso próprios.'),
        ('Basta escrever "podemos compartilhar com parceiros" na política?', 'Não basta. A lei pede informação clara sobre o uso compartilhado e a finalidade (Brasil, 2018, art. 9º, V), e autorização genérica é nula (art. 8º, § 4º). Escreva o nome da empresa que recebe ou, se forem muitas, a categoria e um lugar em que a lista atualizada possa ser consultada. Diga quais dados vão e para quê. O cliente pode perguntar com quem o dado foi dividido, e a empresa precisa saber responder. Uma tabela de três colunas, com destinatário, dado e finalidade, resolve melhor do que dois parágrafos de texto jurídico.'),
        ('A indicação de cliente para um parceiro segue a mesma regra?', 'Segue. Passar o telefone de uma pessoa a um corretor ou a uma imobiliária é compartilhamento, mesmo que seja um contato só e por aplicativo de mensagens. A forma mais simples é perguntar antes: "posso passar o seu número à corretora que trabalha conosco?". Guarde a resposta. Outra opção é entregar ao cliente o contato do parceiro e deixar que ele procure, o que dispensa a troca de dados. Se houver comissão pela indicação, informe também, porque isso muda a avaliação que a pessoa faz do conselho recebido.'),
        ('Quem responde se o parceiro usar mal a lista?', 'Perante o cliente, os dois podem ser cobrados quando participam do mesmo tratamento que causou o dano (Brasil, 2018, art. 42, § 1º, II). Quem pagar pode cobrar do outro a parte dele (§ 4º). Por isso o contrato deve descrever o uso permitido, o prazo e a proibição de repasse, já que é com ele que se demonstra o desvio. Guarde também a planilha enviada, com data e campos. Se ela tinha mais dados do que a oferta exigia, a sua empresa também errou, ainda que o abuso tenha vindo do outro lado.'),
        ('Vou vender a empresa. Posso mostrar o cadastro ao comprador?', 'Mostre primeiro números, sem nomes: quantidade de clientes, tempo de relação, faturamento por faixa, recompra. Isso costuma bastar para a análise do negócio. Se o comprador precisar conferir uma amostra, faça isso sob contrato de sigilo, com dados reduzidos e sem cópia. A lista completa segue apenas no fechamento e somente para continuar a mesma atividade. O contrato de venda deve dizer de onde vieram os contatos e quais clientes pediram para sair. Depois da venda, o novo dono informa a mudança aos clientes na primeira mensagem.'),
    ],
    fontes=[],
    leia=['lgpd-fornecedor-contrato-quem-responde-vazamento','comprar-empresa-dividas-trabalhistas-de-quem-sao','contrato-de-prestacao-de-servicos-modelo-e-clausulas'],
    casos=[
        ('Tenho mais de uma empresa com os mesmos sócios', 'Cada CNPJ tem o seu papel, que muda conforme o serviço. Mapeamos o que uma empresa envia à outra e escrevemos o contrato interno e o aviso ao cliente.', 'Olá! Li o artigo sobre compartilhar cadastro. Tenho mais de uma empresa e quero acertar o uso da lista entre elas.'),
        ('Um parceiro quer comprar a minha lista', 'Antes do preço vem a origem dos contatos. Conferimos se há fundamento para a venda e, se não houver, montamos a campanha em que só segue o nome de quem aceitar.', 'Olá! Li o artigo sobre compartilhar cadastro. Um parceiro quer comprar a minha lista e preciso saber se posso vender.'),
        ('Recebi uma lista de contatos de terceiros', 'Usar lista sem origem conhecida transfere o problema para você. Pedimos ao fornecedor o texto mostrado ao cliente e a data e dizemos quais nomes podem ser usados.', 'Olá! Li o artigo sobre compartilhar cadastro. Recebi uma lista de terceiros e quero conferir se posso usar.'),
    ],
    venda={'h':'12 ações em 4.000 nomes: o que apaga o ganho com a venda da lista','abre':'Os R$ 60 mil do exemplo entram em um dia, e a exposição fica enquanto a lista circular. O STJ ainda vai dizer se o cliente precisa provar o prejuízo, e quem compartilha antes da decisão deve estar com o papel pronto. Nós preparamos esse papel:','faz':['classificamos cada troca de dados entre empresas e parceiros;','escrevemos a cláusula com campos, prazo, saída e destruição da lista;','ajustamos o aviso de privacidade com destinatário e finalidade.'],'manda':'Você diz quem recebe os dados e para quê, e devolvemos o papel de cada empresa, o aviso e a cláusula.','prazo':None,'msg':'Olá! Li o artigo sobre compartilhar cadastro e quero revisar o que a minha empresa passa para o grupo ou para parceiros.'},
)
TEMA = 'marca-software-e-dados'
OUTROS_TEMAS = ['contratos']
SUBTEMA = 'dados-e-lgpd'
AREA = 'lgpd-e-compliance'
ANCORA = 'Compartilhar cadastro com grupo e parceiros'
CONVITE = ('Quem recebe os dados dos seus clientes hoje? Mande a lista de parceiros, e apontamos onde falta contrato.', None)
CAPA = ("contratos", lambda c: f'{c.store(170, 210, 1.2)}{c.doc(520, 170, 190, 280, 6)}{c.arrow(440, 330, 510, 330)}{c.arrow(720, 330, 790, 330)}{c.store(800, 210, 1.2)}')
