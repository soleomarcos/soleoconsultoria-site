# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='software-livre-no-produto-da-empresa-licenca-gpl',
    data='2027-02-01',
    chip=('consult', 'Software'),
    crumb='Software livre no produto',
    title='Software livre no produto: que licença obriga a abrir o código',
    h1='Software livre no produto da empresa: que licença obriga a abrir o código',
    desc='MIT, LGPL, GPL e AGPL pedem coisas diferentes. Veja quando a empresa precisa entregar o código ao cliente e o caso francês que passou de 800 mil euros.',
    alt='Código em documento, engrenagem e cliente',
    llms='Licenças de software livre no produto da empresa: MIT, Apache, LGPL, GPL e AGPL, com o gatilho de cada obrigação. Uso interno, entrega ao cliente e serviço pela internet. Caso Entr\'Ouvert contra Orange (Paris, 2024), Vizio (EUA, 2027), validade no Brasil, conta de três saídas para um módulo e inventário de componentes.',
    curta='a GPL obriga a oferecer o código quando o programa que a contém é entregue a alguém de fora, e a AGPL, também quando o programa modificado é usado pela internet. MIT e Apache pedem pouco mais do que manter os avisos de autoria. Uso só dentro da empresa não abre código na GPL. O que decide é a licença de cada componente e a forma de entrega.',
    corpo='''
## A pergunta apareceu na venda da empresa
Uma empresa de automação vende um programa instalado na máquina do cliente. Na negociação com um comprador, chegou um questionário de quarenta itens. O item doze pedia a lista de componentes de software livre e as licenças. O diretor nunca tinha visto essa lista. O desenvolvedor abriu o projeto e contou: 312 componentes, três deles sob GPL. O comprador parou a conversa. Aquele produto precisaria ter o código aberto?

Quem desenvolve, encomenda ou compra software vai encontrar essa pergunta. Um levantamento feito em 947 bases de código auditadas achou componentes abertos em 98% delas, e conflito de licença em 68% (Black Duck, 2026). A empresa que responde ao levantamento vende ferramenta de verificação, o que pede alguma reserva com os números. O problema, de todo modo, é comum.

## Livre quer dizer com regras, e não sem dono
Software livre, ou de código aberto, é programa que o autor publica com permissão para usar, estudar, mudar e redistribuir. A permissão vem em uma licença, e a licença tem condições. Quem descumpre a condição perde a permissão e passa a usar obra alheia sem autorização.

Componente é a peça pronta que o programador incorpora. Código-fonte é a versão legível por pessoas; o executável é a versão que a máquina roda. Licença permissiva é a que pede pouco. Licença recíproca, chamada de copyleft, exige que o programa derivado siga a mesma licença, com o código à disposição de quem o recebe. A dúvida do comprador era sobre as três peças recíprocas.

## O gatilho muda de licença para licença
TAB|O que cada licença pede, conforme o uso|elaboração própria, com base em GitHub ([2026]), Free Software Foundation (2007, [2026])
| Licença | Uso interno | Programa entregue ao cliente | Programa usado pela internet |
| MIT, Apache | Sem abertura | Manter avisos de autoria e licença | Sem abertura |
| LGPL | Sem abertura | Abrir a biblioteca e suas mudanças; o restante pode ficar fechado, se ligado pela interface dela | Sem abertura |
| GPL | Sem abertura | Oferecer o código do conjunto derivado | Sem abertura |
| AGPL | Sem abertura para uso só da equipe, em regra | Oferecer o código do conjunto derivado | Oferecer o código da versão modificada a quem usa |

A palavra que resolve a Tabela 1 é entrega. A fundação que mantém a GPL explica que a empresa pode modificar um programa e usá-lo internamente sem divulgar nada. Passar a cópia a outra empresa já é distribuição, e isso inclui o prestador que trabalha fora (Free Software Foundation, [2026]). A automação do nosso exemplo instala o produto no cliente, portanto distribui.

A AGPL fecha a porta da internet. Quem modifica o programa e o oferece como serviço precisa dar aos usuários acesso ao código daquela versão (Free Software Foundation, 2007, seção 13). Uma empresa de assinatura que usa GPL no servidor não entrega cópia; a mesma empresa, com AGPL modificada, deve.

E o que é conjunto derivado? A mesma fundação entende que ligar um programa a uma biblioteca GPL põe o todo sob a GPL. É a posição de quem escreveu a licença. No Brasil não localizamos decisão que defina o ponto.

## A licença vale no Brasil?
Vale, com ressalvas de forma. Um parecer feito a pedido da Universidade de Brasília concluiu que as licenças livres são, em princípio, válidas aqui, desde que o autor as indique e que não contrariem a Lei do Software (Pereira, 2015). O parecer registrou que não havia, na época, decisão brasileira sobre a GPL, e lembrou que texto em inglês precisa de tradução juramentada para ser usado em juízo.

A base está na regra geral: programa de computador é protegido como obra, e o uso é objeto de contrato de licença (Brasil, 1998, arts. 2º e 9º). O autor estrangeiro tem a mesma proteção, se o país dele tratar os brasileiros de forma equivalente (art. 2º, § 4º).

## O que a França cobrou da Orange
Em 2005, a operadora Orange ganhou um contrato para montar um portal do governo francês. Usou nele uma biblioteca de identificação da pequena Entr'Ouvert, publicada sob GPL, com opção de licença paga. A Orange modificou, entregou ao Estado e não ofereceu o código. A disputa começou em 2011. A corte de Paris decidiu em fevereiro de 2024 que houve violação de direito autoral, e não só quebra de contrato (DLA Piper, 2024).

GRAF|Gráfico 1 – A licença que não foi comprada pesou mais|Condenação da Orange, em € mil|DLA Piper (2024)
: Perda da autora = 500 | 500 | *
: Dano moral = 150 | 150
: Lucro da infratora = 150 | 150
: Custas do processo = 60 | 60

As parcelas do Gráfico 1 somam € 860 mil. Os 500 mil refletem, em boa parte, o que a Entr'Ouvert teria recebido se a licença comercial tivesse sido comprada. É um dado útil para negociar: quem oferece as duas licenças já deixou o preço da saída à vista. O caso é francês e levou treze anos, com derrotas da autora no caminho.

Nos Estados Unidos, uma entidade processa a fabricante de TVs Vizio em nome de quem comprou o aparelho e quer o código. O julgamento está marcado para começar em 16 de fevereiro de 2027 (Software Freedom Conservancy, 2026). Se o pedido for aceito, a cobrança poderá partir também do cliente, e não só do autor do programa.

AD

## Três saídas para o módulo, com a conta
Volte ao produto com três peças GPL. Suponha que todas estejam em um único módulo de relatórios. O diretor tem três caminhos, com valores hipotéticos:

- **abrir o módulo.** Custa pouco em dinheiro. Vale se o relatório não for o que diferencia o produto e se ele puder ser separado do restante de fato.
- **comprar a licença comercial.** R$ 35 mil por ano, quando o autor oferece essa opção.
- **trocar as peças.** R$ 90 mil de desenvolvimento, uma vez.

Compare as duas últimas. 90.000 ÷ 35.000 = 2,6 anos. Se o produto vai viver mais do que isso, reescrever sai mais barato. Se a empresa está para ser vendida em um ano, a licença anual resolve antes e custa menos.

A conta se inverte quando o programa muda de forma de entrega. Se a empresa passa a oferecer o sistema pela internet, sem instalar nada no cliente, as peças GPL deixam de exigir abertura, e nenhum dos três gastos é necessário. Com AGPL, continuaria sendo.

## Por que ninguém deve parar de usar
Pesquisadores da Harvard Business School estimaram que, sem software livre, as empresas gastariam 3,5 vezes mais em programas (Hoffmann; Nagle; Zhou, 2024). Proibir seria caro e inútil, porque ele já está dentro do produto. O caminho é saber o que entrou.

Peça ao time a lista de componentes com nome, versão, licença e lugar onde é usado. Há programas que a geram em minutos. Separe as recíprocas, confira se o produto é entregue ou só acessado e decida peça por peça. Inclua os avisos das permissivas na tela "sobre" ou no manual. No contrato com quem desenvolve para você, exija a lista em cada entrega e autorização antes de usar GPL ou AGPL, junto com as cláusulas de [contrato de prestação de serviços](/artigos/contrato-de-prestacao-de-servicos-modelo-e-clausulas/).

A resposta ao comprador, no fim, cabe em uma linha por componente. Com ela pronta, faz sentido registrar a versão, como explicamos em [registro de software no INPI](/artigos/registro-de-software-inpi-quando-compensa/), e acertar com a equipe o que pode entrar no código, assunto do [contrato de trabalho e IA](/artigos/contrato-de-trabalho-e-ia-quem-e-dono-do-resultado/).
''',
    refs=["BLACK DUCK. **Open source security and risk analysis report 2026**. Burlington, 2026. Disponível em: <https://www.blackduck.com/resources/analyst-reports/open-source-security-risk-analysis.html>. Acesso em: 31 dez. 2026.",
        "BRASIL. **Lei nº 9.609, de 19 de fevereiro de 1998**. Proteção da propriedade intelectual de programa de computador. Texto atualizado. Brasília, DF: Presidência da República, 1998. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l9609.htm>. Acesso em: 31 dez. 2026.",
        "DLA PIPER. **Wake-up call for open source users**: French court awards damages for GPL violations. Mar. 2024. Disponível em: <https://www.dlapiper.com/en/insights/publications/2024/03/wakeup-call-for-open-source-users-french-court-awards-damages-for-gpl-violations>. Acesso em: 31 dez. 2026.",
        "FREE SOFTWARE FOUNDATION. **Frequently asked questions about the GNU GPL v2.0**. Boston, [2026]. Disponível em: <https://www.gnu.org/licenses/old-licenses/gpl-2.0-faq.html>. Acesso em: 31 dez. 2026.",
        "FREE SOFTWARE FOUNDATION. **GNU Affero General Public License**: versão 3, seção 13. Boston, 2007. Disponível em: <https://choosealicense.com/licenses/agpl-3.0/>. Acesso em: 31 dez. 2026.",
        "GITHUB. **Choose a license**: licenses. San Francisco, [2026]. Disponível em: <https://choosealicense.com/licenses/>. Acesso em: 31 dez. 2026.",
        "HEMEL, A.; COUGHLAN, S. **Practical GPL compliance**. San Francisco: The Linux Foundation, 2017. Disponível em: <https://www.linuxfoundation.org/hubfs/Reports/Practical_GPL_Compliance_Digital.pdf?hsLang=en>. Acesso em: 31 dez. 2026.",
        "HOFFMANN, M.; NAGLE, F.; ZHOU, Y. **The value of open source software**. Boston: Harvard Business School, 2024. Resumo da escola. Disponível em: <https://www.library.hbs.edu/working-knowledge/open-source-software-the-nine-trillion-resource-companies-take-for-granted>. Acesso em: 31 dez. 2026.",
        "PEREIRA, L. L. **Parecer sobre software livre e a Lei do Software**. Elaborado a pedido da Universidade de Brasília. Natal, 19 mar. 2015. Disponível em: <https://softwarepublico.gov.br/social/spb/documentos/estudos/licencas-fase-1/parecerunb-consultoriajuridica.pdf>. Acesso em: 31 dez. 2026.",
        "SOFTWARE FREEDOM CONSERVANCY. **Software Freedom Conservancy v. Vizio**. Nova York, 2026. Disponível em: <https://sfconservancy.org/vizio/>. Acesso em: 31 dez. 2026."],
    pitch='No caso francês, as parcelas da condenação somam € 860 mil por uma biblioteca usada sem cumprir a licença.',
    msg='Olá! Li o artigo sobre software livre e quero conferir as licenças do meu produto.',
    chamada='Você envia a lista de componentes e diz como o produto é entregue, e devolvemos o que manter, comprar ou trocar.',
    faq=[
        ('Uso Linux no servidor. Preciso abrir meu sistema?', 'Não por esse motivo. Rodar o seu programa sobre um sistema livre não faz dele um derivado, e o uso no próprio servidor não é distribuição (Free Software Foundation, [2026]). A atenção começa quando a empresa vende um equipamento com o Linux dentro, como câmera, roteador ou painel. Nesse caso, há entrega de cópia ao cliente, e a licença pede o código das partes livres, com as mudanças feitas. O programa próprio, separado e que só roda por cima, continua fechado. Peça ao técnico um desenho simples do que vai no aparelho.'),
        ('Posso cobrar por um produto que contém GPL?', 'Pode. A GPL permite vender e cobrar o preço que quiser (Free Software Foundation, [2026]). O que ela não permite é impedir o cliente de copiar, mudar ou repassar o programa, nem negar o código a quem recebeu o executável. Por isso, quem vende produto com GPL costuma ganhar com instalação, suporte, treinamento e atualização. Se o modelo de negócio depende de vender cópias fechadas, a GPL não serve para aquela parte, e a empresa precisa de licença comercial, quando houver, ou de outro componente.'),
        ('Como cumpro a GPL quando entrego o produto?', 'Entregue a cópia da licença e o código-fonte completo correspondente àquela versão, com o produto ou por meio de uma oferta escrita. Na versão 2 da licença, a oferta deve valer por ao menos três anos (Hemel; Coughlan, 2017). Guarde o código exato que gerou o executável, porque versão parecida não basta. O manual da Linux Foundation recomenda testar: recompile e compare com o que foi enviado. Deixe um responsável pelo e-mail que recebe os pedidos, já que o silêncio é o que costuma transformar um pedido em processo.'),
        ('Meu programador usou IA. O código pode ter trecho de software livre?', 'Pode acontecer de a ferramenta sugerir trecho igual ao de um projeto público, sem dizer a licença. O programa é protegido como obra literária, e a cópia de parte relevante exige permissão (Brasil, 1998, art. 2º). O risco é menor em trechos curtos e comuns, ditados pela função, porque a semelhança técnica não é infração (art. 6º, III). Use ferramenta que avise a coincidência com código público, passe o verificador de licenças em cada versão e registre quem revisou. O contrato com o desenvolvedor deve tratar disso.'),
        ('Comprei uma empresa de software. Quem paga por problema de licença antigo?', 'Perante o autor, a empresa comprada, que segue com o produto e com as dívidas. Entre comprador e vendedor, vale o que o contrato disser. Por isso o inventário de componentes entra na investigação antes da compra, e a declaração do vendedor deve citar licenças recíprocas. No levantamento de 2026, 68% das bases tinham algum conflito de licença (Black Duck, 2026). Encontrar um problema não impede o negócio: ele vira desconto, parcela retida ou obrigação de trocar a peça antes de fechar. Descobrir depois tira esse poder de negociação.'),
    ],
    fontes=[],
    leia=['registro-de-software-inpi-quando-compensa', 'contrato-de-trabalho-e-ia-quem-e-dono-do-resultado', 'contrato-de-prestacao-de-servicos-modelo-e-clausulas'],
    casos=[
        ('Um comprador ou investidor pediu a lista', 'O prazo costuma ser curto. Organizamos o inventário por licença, apontamos o que exige ação e preparamos a resposta e a declaração do contrato.', 'Olá! Li o artigo sobre software livre. Um comprador pediu a lista de licenças do meu sistema.'),
        ('Encomendei um sistema e não sei o que há dentro', 'Verificamos o contrato, pedimos a lista ao desenvolvedor e definimos quem corrige se houver peça incompatível com o uso que você faz.', 'Olá! Li o artigo sobre software livre. Encomendei um sistema e quero saber que licenças ele usa.'),
        ('Recebi pedido de código ou notificação', 'Primeiro conferimos a versão entregue e a licença. Depois respondemos com a oferta de código, a compra da licença ou a defesa, conforme o caso.', 'Olá! Li o artigo sobre software livre. Recebi um pedido de código-fonte e preciso responder.'),
    ],
    venda={'h': 'R$ 35 mil por ano ou R$ 90 mil de uma vez: a conta do módulo', 'abre': 'No exemplo, três peças entre 312 pararam a venda da empresa. A escolha entre abrir, comprar e trocar é de negócio, mas depende de ler cada licença e o jeito como o produto chega ao cliente. Nós fazemos essa leitura com o seu time técnico:', 'faz': ['classificamos os componentes por licença e por forma de entrega;', 'comparamos o custo de abrir, licenciar ou substituir cada peça recíproca;', 'redigimos as cláusulas para desenvolvedores, clientes e comprador da empresa.'], 'manda': 'Você envia a lista de componentes e diz como o produto é entregue, e devolvemos o que manter, comprar ou trocar.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre software livre e quero conferir as licenças do meu produto.'},
)
TEMA = 'marca-software-e-dados'
OUTROS_TEMAS = []
SUBTEMA = 'ia-e-software'
AREA = 'marcas-e-propriedade-intelectual'
ANCORA = 'Software livre no produto: quando abrir o código'
CONVITE = ('Seu produto usa GPL? Envie a lista de componentes, e mostramos o que cada licença pede.', None)
CAPA = ("contratos", lambda c: f'{c.doc(190, 160, 250, 330, 8)}{c.arrow(480, 330, 580, 330)}{c.coin(720, 330, 112, "GPL", fs=72)}{c._pessoa(980, 410, 1.15)}')
