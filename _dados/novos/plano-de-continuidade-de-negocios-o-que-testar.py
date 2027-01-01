# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='plano-de-continuidade-de-negocios-o-que-testar',
    data='2027-02-16',
    chip=('consult', 'Gestão'),
    crumb='Plano de continuidade',
    title='Plano de continuidade de negócios: o que testar todo ano',
    h1='Plano de continuidade de negócios: o que testar uma vez por ano para a empresa voltar a vender depois de um incêndio, uma doença ou uma pane',
    desc='Três testes em uma manhã: restaurar o backup, operar sem o dono e vender fora do endereço. Veja a conta que mostra quando o teste se paga e um modelo.',
    alt='Loja, seta e documento com lista de conferência',
    llms='plano de continuidade de negócios para pequena e média empresa: três testes anuais (restaurar cópia dos dados, operar sem o administrador, atender fora do endereço), critério de aprovação de cada um, conta do ponto em que o teste se paga, origem incerta da estatística dos 40%, estudo do furacão Katrina com 10 mil estabelecimentos, auditoria do TCU sobre backup em 410 organizações federais, Código Civil arts. 682, 1.013 e 1.018, ISO 22301.',
    curta='teste três coisas, em uma manhã por ano: recuperar os dados em um computador que nunca os viu, passar um dia sem o dono e emitir um pedido longe do endereço. Cada teste tem um prazo combinado antes, e só passa se cumprir. No exemplo desta página, a manhã custa R$ 2.400 e se paga se evitar uma parada longa a cada onze anos.',
    corpo='''
## Terça-feira, 9h: desligue o servidor de propósito
Imagine uma distribuidora de material de limpeza que vende R$ 400 mil por mês. Às nove da manhã de um dia fraco, o sócio desliga o computador onde fica o sistema e pede à equipe que continue trabalhando.

Às 9h20, descobrem que a senha da cópia de segurança está no e-mail de quem saiu da empresa. Às 10h, a cópia abre, e os últimos quatro dias de pedidos não estão lá. Às 11h, alguém lembra que só o sócio libera pagamento no banco.

Nada disso custou uma venda, porque era um teste. Um **plano de continuidade de negócios** é a lista do que a empresa faz para voltar a atender depois de uma interrupção. O teste mostra se a lista funciona.

Dois prazos organizam o plano. O **tempo de volta** diz em quantas horas cada atividade precisa estar de pé. O **ponto de volta** diz quantas horas de dados a empresa aceita perder. No caso da distribuidora, quatro dias de pedidos é um ponto de volta que ninguém escolheu.

## Os três testes e a nota de corte
A norma internacional de continuidade, a ISO 22301, pede testes em intervalos planejados, sem fixar número. A prática citada por quem a implanta é de uma vez por ano, e de novo depois de mudança grande (Kosutic, 2015). Para uma empresa pequena, três testes cobrem as três causas do título.

TAB|Uma manhã de testes: o que fazer e quando considerar aprovado|elaboração própria. Os prazos são de exemplo; cada empresa define os seus.
| Teste | O que simula | Como se faz | Só passa se |
| Restaurar os dados | Pane, ataque ou roubo do computador | Abrir a cópia em outra máquina, com alguém que não cuida do sistema | O pedido de ontem aparece em até 4 horas |
| Um dia sem o dono | Doença ou acidente | O sócio fica sem celular; a equipe paga uma conta e assina um pedido | Banco, certificado e fornecedor respondem a outra pessoa |
| Vender de outro lugar | Incêndio, enchente ou interdição | Emitir nota e separar uma entrega de outro endereço | Um pedido sai no mesmo dia, com os contatos em papel |

Combine a nota de corte antes. Se o resultado for julgado depois, todo teste passa. E escolha uma pessoa de fora da rotina para cronometrar, porque quem executa tende a ajudar o próprio resultado.

## Por que o primeiro teste é o da cópia
Porque ter cópia e conseguir usá-la são coisas diferentes, e quase todo mundo só confere a primeira. O Tribunal de Contas da União examinou 410 organizações federais, com equipe de informática e orçamento próprios (Brasil, 2021).

GRAF|Gráfico 1 – Falhas de backup em organizações públicas federais|% das organizações avaliadas em cada pergunta|Tribunal de Contas da União, TC 036.620/2020-3, §§ 38, 82, 97 e 137.
: Sem plano próprio para os sistemas = 71 | 71,2%
: Sem cópia fora do alcance da rede = 60 | 60,2%
: Não testam a restauração = 53 | 52,7% | *
: Sem política de backup = 51 | 50,7%

Mais da metade não testava a volta dos dados. Se isso ocorre onde há auditoria, a empresa que nunca abriu a própria cópia deve supor que ela falha. A cartilha do CERT.br (2023) recomenda ao menos duas cópias em lugares diferentes, com a mídia desconectada depois de usada. Uma cópia ligada à rede pode ser perdida junto com o original.

## O teste do dono pede uma procuração
Aqui a dificuldade é jurídica. O administrador não pode pôr outra pessoa no seu lugar. Pode, dentro dos próprios poderes, nomear procuradores da sociedade, com os atos descritos no documento (Brasil, 2002, art. 1.018).

O detalhe que derruba o plano é quem assina a procuração. Se for a pessoal do sócio, ela termina com a morte ou a interdição dele (art. 682, II). A que serve é a da empresa, com lista curta: pagar fornecedores até certo valor, assinar a folha, usar o certificado digital. Quando há dois ou mais sócios e o contrato nada diz sobre administração, cada um pode administrar sozinho (art. 1.013), o que ajuda no hospital e atrapalha na briga. Vale [conferir o que o contrato social prevê](/artigos/contrato-social-clausulas-que-o-modelo-nao-traz/) antes do teste.

AD

Na distribuidora, a manhã deixa três tarefas: guardar as senhas em um cofre com dois acessos, passar a cópia de semanal para diária e assinar a procuração. A ordem segue o estrago. Primeiro a cópia, porque sem pedidos e contas a receber não há o que cobrar. Depois o banco. Por fim o endereço alternativo, que pode ser o depósito de um parceiro, combinado por escrito.

## Quanto vale uma manhã parada de propósito
A distribuidora trabalha 22 dias por mês e fica com 30% da venda depois de mercadoria e impostos. Cada dia parado custa R$ 5.455 em margem.

O teste consome 16 horas de equipe a R$ 60, mais R$ 1.440 do técnico: R$ 2.400. Suponha que ele reduza uma parada de seis dias para um. A diferença é de cinco dias, ou R$ 27.273. Divida o custo do teste por esse valor e chega-se a 8,8%. Se a chance anual de uma parada assim for maior do que isso, **uma em cada onze anos**, o teste se paga.

TAB|A partir de que chance anual o teste de R$ 2.400 compensa|elaboração própria, com valores de exemplo.
| Situação | Dias evitados | Margem preservada | Chance anual mínima |
| Seis dias caem para um | 5 | R$ 27.273 | 8,8% |
| O mesmo, com metade das vendas recuperada depois | 5 | R$ 13.636 | 17,6% |
| Dois dias caem para um | 1 | R$ 5.455 | 44,0% |

A última linha inverte a conclusão. Quem já volta em dois dias ganha pouco com um teste completo todo ano. Nesse caso, teste só a cópia, em uma hora, e deixe os outros dois para anos alternados.

## O que se sabe sobre quem não reabre
Muitos planos abrem com a frase de que 40% das empresas nunca reabrem depois de um desastre. Sikich (2020) procurou o estudo original, atribuído a uma agência dos Estados Unidos, e relatou que ninguém o encontra. Não use esse número para convencer sócio nem banco.

Há dado melhor. Basker e Miranda (2018) acompanharam cerca de 10 mil estabelecimentos do Mississippi atingidos ou não pelo furacão Katrina. O dano grave aumentou em cerca de 23 pontos percentuais a chance de fechar até 2006. O dano limitado, em cerca de 3 pontos. Empresas de uma só unidade, longe de um banco, sofreram mais.

A leitura para o plano é que a gravidade e o acesso a dinheiro contam tanto quanto a vontade de reabrir. Por isso o terceiro teste inclui uma pergunta financeira: quantas semanas o caixa paga salários sem venda? O estudo é de um furacão, em outro país, e mede estabelecimentos. Ele indica a direção, e o seu percentual continua desconhecido.

## O plano cabe em duas páginas
Na primeira, os prazos de volta, os telefones de doze pessoas e onde estão as senhas. Na segunda, o resultado do último teste: data, o que falhou, quem corrige e até quando. Guarde uma cópia impressa fora da empresa.

Marque a manhã no calendário de março, longe de fechamento e de data forte de venda. Se você vai [trocar de sistema](/artigos/implantacao-de-erp-o-que-testar-antes-de-migrar/) neste ano, faça o teste antes e repita depois. E confira no contrato do fornecedor de tecnologia [quem responde se os dados sumirem](/artigos/lgpd-fornecedor-contrato-quem-responde-vazamento/).
''',
    refs=["BASKER, E.; MIRANDA, J. Taken by storm: business financing and survival in the aftermath of Hurricane Katrina. **Journal of Economic Geography**, v. 18, n. 6, p. 1285-1313, 2018. Versão de conferência. Disponível em: <https://www.ftc.gov/sites/default/files/documents/public_events/fifth-annual-microeconomics-conference/basker.pdf>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei nº 10.406, de 10 de janeiro de 2002**. Institui o Código Civil. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm>. Acesso em: 31 dez. 2026.", "BRASIL. Tribunal de Contas da União. **Relatório de auditoria**: procedimentos de backup das organizações públicas federais (TC 036.620/2020-3). Brasília, DF, 2021. Disponível em: <https://www.trf1.jus.br/trf1/conteudo/files/TCURelatorioAuditoriaBackup.pdf>. Acesso em: 31 dez. 2026.", "CERT.BR. **Backup**: fascículo da Cartilha de Segurança para Internet. São Paulo: NIC.br, maio 2023. Disponível em: <https://cartilha.cert.br/guardiao/fasciculo-backup-egc.pdf>. Acesso em: 31 dez. 2026.", "KOSUTIC, D. **Como realizar exercícios e testes de continuidade de negócio de acordo com a ISO 22301**. Advisera, 3 fev. 2015. Disponível em: <https://advisera.com/27001academy/pt-br/blog/2015/02/03/como-realizar-exercicios-e-testes-de-continuidade-de-negocio-de-acordo-com-iso-22301/>. Acesso em: 31 dez. 2026.", "SIKICH, G. **The 40% myth**: business continuity and disaster recovery. CERM Academy, n. 264, 17 fev. 2020. Disponível em: <https://insights.cermacademy.com/?p=13147>. Acesso em: 31 dez. 2026."],
    pitch='Preparamos o plano em duas páginas, a procuração da empresa e o roteiro da manhã de testes, com nota de corte para cada um.',
    msg='Olá! Li o artigo sobre plano de continuidade e quero preparar os testes da minha empresa.',
    chamada='Você conta quem faz o quê hoje, e recebe o plano em duas páginas, a minuta da procuração e o roteiro dos três testes.',
    faq=[
        ('O que é um plano de continuidade de negócios?', 'É o documento que diz como a empresa volta a atender depois de uma interrupção, por quem e em quanto tempo. Ele parte de três causas comuns: perda do sistema, ausência de uma pessoa que decide e perda do endereço. Para cada uma, registra o que precisa voltar primeiro, o prazo aceito, o responsável e o caminho alternativo. Em empresa pequena cabe em duas páginas. O plano fica incompleto sem o resultado do último teste, porque é ele que mostra se as senhas, os contatos e as cópias citadas ainda funcionam.'),
        ('Backup na nuvem dispensa o teste?', 'A nuvem reduz o risco de perder tudo no mesmo incêndio, mas deixa três dúvidas de pé. A primeira é se a cópia inclui o que importa, como certificado digital, planilhas locais e anexos. A segunda é quanto tempo leva para baixar e pôr no ar. A terceira é quem tem a senha quando o responsável está ausente. Um teste de uma hora responde às três: peça a alguém que não cuida do sistema para recuperar o arquivo de ontem em outro computador. Anote a hora de início e a de fim. Se passar do prazo combinado, o problema está identificado.'),
        ('A lei obriga a empresa a ter esse plano?', 'Não há regra geral para toda empresa. Alguns setores regulados têm exigências próprias, e contratos com clientes grandes costumam pedir plano e prova de teste. Mesmo sem obrigação, o documento tem uso jurídico: mostra que a administração cuidou do negócio com a diligência pedida pelo Código Civil e ajuda a responder ao cliente que sofreu atraso. Se a sua empresa fornece para banco, hospital ou indústria, leia o contrato antes de montar o plano. O prazo de volta que o cliente exige passa a ser o mínimo do seu teste.'),
        ('E se o dono ficar doente e ninguém puder assinar?', 'Se houver outro administrador no contrato social, ele assume os atos do dia a dia. Se houver só um, a empresa depende de procuração já assinada, com poderes descritos. Sem ela, a saída passa a ser uma alteração do contrato social assinada pelos sócios, e em sociedade de uma pessoa só a situação pode ir parar no juiz. Por isso o documento precisa existir antes. Peça ao banco o modelo que ele aceita, porque muitos recusam texto genérico, e teste um pagamento pequeno feito pelo procurador enquanto o titular ainda está bem.'),
        ('Com que frequência o teste deve ser refeito?', 'Uma vez por ano, e de novo depois de três mudanças: sistema novo, troca da pessoa que cuida dos dados e mudança de endereço. A norma técnica fala em intervalos planejados e deixa a escolha para a empresa. Um calendário razoável divide o esforço: a restauração da cópia a cada três meses, em uma hora, e a manhã completa uma vez por ano. Se um teste falhar, não espere doze meses para repetir. Marque nova data em até trinta dias, só com o item que não passou, e registre o resultado na mesma folha.'),
    ],
    fontes=[],
    leia=['implantacao-de-erp-o-que-testar-antes-de-migrar', 'lgpd-fornecedor-contrato-quem-responde-vazamento', 'contrato-social-clausulas-que-o-modelo-nao-traz'],
    casos=[
        ('Só eu assino pelo banco e pelo certificado', 'Redigimos a procuração da empresa com atos e limites de valor, conferimos o que o banco aceita e testamos um pagamento feito pela pessoa escolhida.', 'Olá! Li o artigo sobre plano de continuidade. Só eu assino pela empresa e quero preparar a procuração.'),
        ('Um cliente grande exige o plano no contrato', 'Lemos a exigência, escrevemos o plano com os prazos que o cliente pede e montamos a prova do teste para anexar ao cadastro de fornecedor.', 'Olá! Li o artigo sobre plano de continuidade. Um cliente exige o plano e preciso montar.'),
        ('Já perdemos dados e não quero repetir', 'Reconstruímos o que falhou naquele dia, definimos quanto dado a empresa aceita perder e ajustamos cópia, responsável e contrato com o fornecedor.', 'Olá! Li o artigo sobre plano de continuidade. Já perdemos dados e quero corrigir.'),
    ],
    venda={'h': 'Uma manhã de R$ 2.400 contra seis dias sem vender', 'abre': 'A cópia que ninguém abriu, a senha de quem saiu e o banco que só atende o dono costumam aparecer no pior dia. Um teste combinado mostra os três em poucas horas. Nós preparamos o plano, a procuração e o roteiro, e acompanhamos a primeira manhã com a sua equipe:', 'faz': ['definimos com você em quantas horas cada atividade precisa voltar;', 'redigimos a procuração da empresa e conferimos os poderes no contrato social;', 'conduzimos os três testes e entregamos a lista do que corrigir, com prazo e responsável.'], 'manda': 'Envie primeiro o contrato social e a lista dos sistemas que a empresa usa. Devolvemos o roteiro dos três testes.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre plano de continuidade e quero marcar a manhã de testes.'},
)
TEMA = 'abrir-e-organizar'
OUTROS_TEMAS = []
SUBTEMA = 'processos-e-gestao'
AREA = 'gestao-administrativa-e-processos'
ANCORA = 'O que testar no plano de continuidade'
CONVITE = ('Se o dono ficar fora por um mês, a empresa paga as contas? Conte quem assina hoje, e mostramos o que falta.', None)
CAPA = ("consult", lambda c: f'{c.store(170, 210, 1.35)}{c.arrow(520, 340, 690, 340)}{c.doc(740, 170, 250, 330, 6)}{c.coin(985, 450, 70, "4h", fs=54)}')
