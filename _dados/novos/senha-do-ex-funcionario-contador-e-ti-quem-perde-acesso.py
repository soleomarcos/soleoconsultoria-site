# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='senha-do-ex-funcionario-contador-e-ti-quem-perde-acesso',
    data='2027-02-10',
    chip=('contratos', 'LGPD'),
    crumb='Quem deve perder o acesso',
    title='Senha do ex-funcionário, contador e TI: quem perde acesso',
    h1='Contador que trocou, técnico de TI e ex-funcionário: quem deve perder a senha hoje',
    desc='A procuração na Receita vale até cinco anos se ninguém cancelar. Veja a lista de acessos que sobrevivem à saída e a ordem certa de cortar cada um.',
    alt='Pessoas, telas de sistema e calendário de saída',
    llms='Quem deve perder acesso quando sai o empregado, o contador ou o técnico de TI: LGPD arts. 46 e 47, guia de segurança da ANPD para pequeno porte, autorização de acesso no e-CAC com validade de até cinco anos, matriz de acessos, conta de dias de exposição, caso Cisco e decisão do TJSP de R$ 17,7 mil.',
    curta='perde a senha hoje quem deixou a função: ex-empregado, contador substituído e técnico que não presta mais o serviço. Quem continua fica só com o que usa. Comece pelo que move dinheiro e assina pela empresa, que são banco, certificado digital e procuração na Receita, e siga para e-mail, sistema de vendas e aplicativos.',
    corpo='''
## Quarenta corridas depois da demissão
Em São Paulo, um empregado dispensado continuou chamando carro pelo aplicativo da empresa. Foram mais de 40 viagens em pouco mais de um mês, algumas para destinos turísticos. O tribunal o condenou a devolver R$ 17,7 mil e recusou o argumento de que a empresa deveria ter bloqueado a conta (São Paulo, 2026).

A empresa ganhou. Antes, porém, pagou a fatura, contratou advogado e esperou duas instâncias. Bastava remover o usuário no dia da saída. Se um aplicativo de transporte ficou aberto, o que mais ficou? A pergunta vale para o vendedor que saiu ontem, o contador trocado no ano passado e o rapaz que instalou a rede.

## A obrigação de fechar a porta é da empresa
Acesso é a permissão para entrar em um sistema. Credencial é o que prova quem entra: senha, código no celular, certificado digital. A Lei Geral de Proteção de Dados (LGPD) manda adotar medidas para proteger os dados de acessos não autorizados, e o dever de segurança continua depois que o tratamento termina (Brasil, 2018, arts. 46 e 47).

O guia da Agência Nacional de Proteção de Dados para pequenos negócios traduz isso em quatro hábitos: cada pessoa com a sua senha, nenhuma conta dividida, permissão só para o que a função usa e poder de administrador para poucos, com segunda etapa de confirmação (ANPD, 2021, p. 11). Conta dividida tem um defeito a mais. Quando um sai, todos precisam da senha nova, e por isso ninguém troca.

## Quem perde, quem fica e com o quê
TAB|Acessos por tipo de saída e o que fazer com cada um|elaboração própria, com base em ANPD (2021), Receita Federal (2026a; 2026b)
| Acesso | Ex-empregado | Contador substituído | Técnico de TI que saiu |
| Banco e cartões | Hoje, antes da conversa | Hoje, inclusive consulta | Não deveria ter |
| Certificado digital da empresa | Revogar se teve o arquivo e a senha | Revogar se guardou cópia | Revogar se instalou e guardou cópia |
| Autorização na Receita | Cancelar | Cancelar quando o novo assumir | Não deveria ter |
| E-mail corporativo | Bloquear e redirecionar | Retirar das listas | Trocar a conta de administrador |
| Sistema de vendas e estoque | Bloquear | Reduzir ou bloquear | Trocar a conta de administrador |
| Domínio, site e redes sociais | Trocar administradores | Não deveria ter | Passar para o nome da empresa |
| Rede, câmeras e cópias de segurança | Trocar senha comum | Não deveria ter | Trocar tudo e testar |
| Aplicativos pagos pela empresa | Remover o usuário | Remover o usuário | Remover o usuário |

Leia a Tabela 1 de cima para baixo: ela está na ordem do estrago. As células “não deveria ter” rendem o melhor teste do mês. Se o técnico entra no banco ou o contador publica na rede social da loja, alguém somou permissões sem retirar as antigas.

## A procuração que dura mais do que o contrato
Ao contratar um escritório contábil, a empresa costuma autorizá-lo a agir em seu nome no portal da Receita. A autorização vale por até cinco anos, ou pelo tempo que a empresa definir (Receita Federal, 2026a). Trocar de contador não a cancela. Quem concedeu pode encerrá-la a qualquer momento, na aba das autorizações concedidas, e também escolher só alguns serviços em vez de todos (Receita Federal, 2026b).

A ordem aqui pede cuidado. Cancelar antes de o novo contador assumir pode deixar uma obrigação sem entrega. Combine a data, confirme que o novo validou a autorização dele, o que precisa ocorrer em até 30 dias, e cancele a antiga no mesmo dia. O certificado digital vai além da procuração, porque assina como se fosse a própria empresa. Se o escritório anterior guardou o arquivo do certificado e a senha, cancelar a procuração não basta: revogue e emita outro.

A diferença entre o que cabe ao contador e o que cabe ao advogado nessa transição está em [contador ou advogado tributarista](/artigos/contador-ou-advogado-tributarista-qual-a-diferenca/).

AD

## Quantos dias a porta fica aberta por ano
Uma empresa de 40 pessoas com saída de 30% ao ano perde 12 empregados. Suponha nove acessos para cada um: e-mail, vendas, pasta na nuvem, mensagens, ponto, banco, aplicativo de transporte, rede social e senha do wi-fi. São 108 acessos a fechar.

TAB|Dias de acesso aberto por ano, conforme a demora em cortar|elaboração própria. 12 saídas × 9 acessos × dias de demora. Números hipotéticos.
| Quando a empresa corta | Dias de acesso aberto por ano |
| No mesmo dia | 0 |
| No dia seguinte | 108 |
| Em três semanas | 2.268 |

Três semanas parecem normais para quem espera o fechamento do mês. Viram 2.268 dias de porta aberta. Na outra ponta, o trabalho de cortar é o mesmo nos três casos, porque os 108 acessos existem de qualquer jeito. A demora não economiza nada. Se a empresa reunisse os nove acessos em um login único, a conta cairia para 12 cortes por ano, e a pessoa que esquece perderia nove chances de esquecer.

## Metade admite que ainda entra
GRAF|Gráfico 1 – A senha antiga continua funcionando|Trabalhadores americanos que saíram de um emprego, em %|Dark Reading (2023)
: Usaram senha do ex-empregador depois de sair = 47 | 47% | *
: Ainda conseguiriam entrar = 58 | 58%

O levantamento ouviu mil pessoas e foi encomendado por um site que avalia gerenciadores de senha, interessado no assunto. Tome o número como indício. A decisão paulista e o caso a seguir mostram que o hábito existe.

Em abril de 2018, um engenheiro deixou a Cisco, na Califórnia. Em setembro, cinco meses depois, entrou na nuvem da empresa e apagou 456 máquinas virtuais. Mais de 16 mil contas de videoconferência ficaram fora do ar por até duas semanas. A companhia gastou perto de 1,4 milhão de dólares em horas de equipe e devolveu mais de 1 milhão a clientes. Ele foi condenado a 24 meses de prisão (Estados Unidos, 2020). A Cisco vende segurança de rede. Uma empresa menor não deve contar com ser mais atenta.

## Cortar cedo demais também custa
Há dois erros de pressa. O primeiro é apagar a conta. Bloqueie a entrada e guarde o conteúdo, porque ali estão conversas com clientes e provas. O segundo é cortar o único administrador antes de ter outro: sem ele, a empresa perde o domínio do site ou a cópia de segurança. Crie o acesso novo, teste e só então encerre o antigo.

Para quem continua, a pergunta é outra: ainda usa? O vendedor promovido a gerente não precisa manter o caixa. Revise a lista a cada três meses, com o nome de quem conferiu.

## O roteiro de uma hora
1. Imprima a Tabela 1 e escreva os nomes. Se um acesso não tem dono, ele é o primeiro problema. Confira a fatura do cartão dos últimos três meses, que revela assinaturas esquecidas.
2. Corte hoje o que é de quem já saiu, começando por banco, certificado e Receita.
3. Passe o domínio, o site e as redes para o nome da empresa.
4. Ponha no contrato do contador e do técnico: devolução de senhas, prazo de 24 horas e declaração de que não ficou cópia.
5. Na próxima demissão, avise quem corta antes da conversa, e corte durante.

Se ao fechar as portas você descobrir que alguém já levou arquivos, pare e preserve os registros: o passo seguinte está em [funcionário copiou dados da empresa](/artigos/funcionario-copiou-dados-da-empresa-na-saida-o-que-fazer/).
''',
    refs=["ANPD. AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS. **Guia orientativo sobre segurança da informação para agentes de tratamento de pequeno porte**. Versão 1.0. Brasília, DF, out. 2021. Disponível em: <https://www.gov.br/anpd/pt-br/documentos-e-publicacoes/guia-vf.pdf>. Acesso em: 31 dez. 2026.","BRASIL. **Lei nº 13.709, de 14 de agosto de 2018**. Lei Geral de Proteção de Dados Pessoais. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>. Acesso em: 31 dez. 2026.","DARK READING. **Almost half of former employees say their passwords still work**. 7 abr. 2023. Disponível em: <https://darkreading.com/threat-intelligence/almost-half-of-former-employees-say-their-passwords-still-work>. Acesso em: 31 dez. 2026.","ESTADOS UNIDOS. Department of Justice. **San Jose man sentenced to two years imprisonment for damaging Cisco’s network**. San José, 9 dez. 2020. Disponível em: <https://www.justice.gov/usao-ndca/pr/san-jose-man-sentenced-two-years-imprisonment-damaging-cisco-s-network>. Acesso em: 31 dez. 2026.","RECEITA FEDERAL. **Cadastrar ou cancelar procuração para acesso ao e-CAC**. Brasília, DF, [2026a]. Disponível em: <https://www.gov.br/pt-br/servicos/cadastrar-ou-cancelar-procuracao-para-acesso-ao-e-cac>. Acesso em: 31 dez. 2026.","RECEITA FEDERAL. **Autorizações de acesso**: guia do usuário. Brasília, DF, [2026b]. Disponível em: <https://www.gov.br/receitafederal/pt-br/centrais-de-conteudo/publicacoes/manuais/autorizacoes-de-acesso-guia-do-usuario>. Acesso em: 31 dez. 2026.","SÃO PAULO. Tribunal de Justiça. **Homem é condenado por uso indevido de conta corporativa em aplicativo de transporte após demissão**. 9ª Câmara de Direito Privado. São Paulo, 20 ago. 2026. Disponível em: <https://www.tjsp.jus.br/Noticias/Noticia?codigoNoticia=115086>. Acesso em: 31 dez. 2026."],
    pitch='Doze saídas por ano, nove acessos cada: três semanas de demora somam 2.268 dias de porta aberta.',
    msg='Olá! Li o artigo sobre senhas de quem saiu e quero montar a lista de acessos da minha empresa.',
    chamada='Você diz quais sistemas usa e quem saiu nos últimos doze meses, sem enviar senha nenhuma, e devolvemos a ordem dos cortes.',
    faq=[
        ('Posso ler o e-mail do funcionário que saiu?', 'A conta é da empresa, criada para o trabalho, e a leitura para continuar atendimentos é defensável quando a regra foi avisada antes. Limite a uma pessoa, a um prazo e aos assuntos do serviço, e deixe de lado mensagem claramente particular. Ative uma resposta automática com o novo contato e encerre a caixa em data definida. Guardar tudo para sempre amplia o estrago de um vazamento e contraria a regra de manter o dado só enquanto for útil (Brasil, 2018, arts. 15 e 46). Escreva essa rotina na política de uso assinada na admissão.'),
        ('O contador antigo não devolve as senhas. O que faço?', 'Troque o que depende só de você: cancele a autorização na Receita, revogue o certificado digital, altere as senhas da prefeitura, do Estado e do banco. A maior parte dos portais permite recuperar o acesso pelo cadastro do responsável legal. Depois notifique o escritório por escrito, pedindo a entrega de documentos, arquivos e senhas, com prazo. Honorário em atraso se cobra pelos meios próprios e não autoriza manter o controle dos sistemas do cliente. Guarde a prova do pedido, porque uma entrega fora do prazo nesse intervalo pode gerar multa a discutir.'),
        ('Grupo de mensagens e celular da empresa entram na lista?', 'Entram, e costumam ser os mais esquecidos. Retire a pessoa dos grupos no dia da saída, transfira a administração antes e recolha o aparelho com a senha de desbloqueio e a conta desvinculada. Se o número de atendimento está no celular particular do vendedor, a carteira vai embora com ele. Use linha e conta em nome da empresa, com segunda etapa de confirmação em aparelho que ela controla. O guia da ANPD recomenda não compartilhar logins e usar mais de uma forma de confirmação (ANPD, 2021). Faça a troca em um dia calmo, avisando os clientes.'),
        ('Empresa familiar com cinco pessoas precisa disso?', 'Precisa de uma versão menor. Uma folha com três colunas resolve: acesso, quem tem, quem retira. Em família, o problema mais comum é a senha única do banco, conhecida por todos, inclusive pelo genro que saiu do negócio. Crie um usuário para cada um, com limite de valor, e deixe a aprovação final com duas pessoas. A LGPD vale para qualquer porte, e a ANPD publicou um guia pensado para o pequeno, com medidas de baixo custo (ANPD, 2021). A primeira lista leva perto de uma hora. As revisões seguintes levam minutos.'),
    ],
    fontes=[],
    leia=['funcionario-copiou-dados-da-empresa-na-saida-o-que-fazer','contador-ou-advogado-tributarista-qual-a-diferenca','vazamento-de-dados-o-que-fazer-lgpd'],
    casos=[
        ('Demiti alguém e não sei o que ele acessa', 'Em um dia dá para reconstruir a lista pelos sistemas e pela fatura do cartão. Indicamos a ordem do corte e o que guardar antes de bloquear.', 'Olá! Li o artigo sobre senhas de quem saiu. Demiti um empregado e preciso saber o que cortar primeiro.'),
        ('Troquei de contador', 'Procuração, certificado e senhas de prefeitura e Estado não caem sozinhos. Montamos a passagem com datas, para nada ficar sem entrega nem com porta aberta.', 'Olá! Li o artigo sobre acessos. Troquei de contador e quero organizar a passagem das senhas e da procuração.'),
        ('O técnico é o único que tem a senha', 'O primeiro passo é criar outro administrador em nome da empresa. Depois vêm o contrato, a entrega documentada e o teste da cópia de segurança.', 'Olá! Li o artigo sobre acessos. Só o técnico de TI tem as senhas da empresa e quero mudar isso com segurança.'),
    ],
    venda={'h':'R$ 17,7 mil em corridas porque a conta ficou aberta','abre':'Demissão, troca de contador e fim de contrato têm dia marcado, e o corte dos acessos não. Nós montamos a lista com você, sem ver senha nenhuma, e deixamos a rotina pronta para a próxima saída:','faz':['a matriz de acessos da empresa, com dono, função e quem retira;','as cláusulas de devolução para contador, técnico e agência;','o roteiro do dia da demissão, com ordem de corte e prova.'],'manda':'Você diz quais sistemas usa e quem saiu nos últimos doze meses, e devolvemos a ordem dos cortes.','prazo':None,'msg':'Olá! Li o artigo sobre senhas de quem saiu e quero a matriz de acessos da minha empresa.'},
)
TEMA = 'marca-software-e-dados'
OUTROS_TEMAS = ['equipe-e-trabalho']
SUBTEMA = 'dados-e-lgpd'
AREA = 'lgpd-e-compliance'
ANCORA = 'Quem deve perder a senha hoje'
CONVITE = ('Quem saiu no último ano ainda entra em algum sistema? Diga quais você usa, e mostramos por onde começar.', None)
CAPA = ("contratos", lambda c: f'{c._pessoa(260, 290, 1.1)}{c._pessoa(430, 290, 1.1)}{c.arrow(560, 330, 660, 330)}{c._cal(730, 180, "HOJE", "0")}')
