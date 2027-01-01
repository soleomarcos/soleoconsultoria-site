# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='chargeback-o-que-e-quem-paga-e-que-prova-guardar',
    data='2027-02-18',
    chip=('credito', 'Cartões'),
    crumb='Chargeback',
    title='Chargeback: quem paga a venda contestada no cartão?',
    h1='Chargeback: o cliente contestou a compra no cartão. Quem paga, e que prova a loja precisa ter?',
    desc='Cada venda de R$ 1.200 contestada pode exigir outras duas para cobrir a perda. Veja quando a loja responde, o que o STJ decidiu e que prova guardar.',
    alt='Loja, seta de retorno e moeda com sinal de interrogação ao lado de documento conferido',
    llms='chargeback o que é: contestação de compra no cartão e quem paga. STJ: cláusula que põe todo chargeback na conta da loja é abusiva (REsp 2.151.735, 2024, e AREsp 2.455.757, 2026); loja responde quando vende sem cautela (REsp 2.180.780, 2025); janela de 180 dias da Resolução BCB 522/2025; provas por motivo da contestação; conta do prejuízo por margem; regra de 60 dias dos Estados Unidos.',
    curta='depende de quem falhou. O STJ não aceita a cláusula que põe toda contestação na conta da loja, e cobra dela quando vendeu sem cuidado, como entregar a mercadoria a quem não era o dono do cartão. O que decide é a prova reunida no dia da venda: quem comprou, o que foi prometido, quem recebeu e quando.',
    corpo='''
## Uma entrega certa que virou prejuízo
Uma loja de ferramentas vendeu uma furadeira de R$ 1.200 pela internet. O pagamento foi aprovado, o produto saiu no mesmo dia, e o rastreio diz "entregue". Quarenta dias depois, o valor some da agenda do cartão. O motivo ocupa uma linha: "titular não reconhece".

A loja ficou sem a furadeira e sem o dinheiro. O primeiro impulso é dizer que a culpa é do banco que aprovou. O segundo, desistir, porque "chargeback sempre perde". Os dois podem estar errados. Em que situações a loja paga, e o que ela precisa mostrar para não pagar?

## Quem está na mesa
**Chargeback** é a devolução do valor ao titular do cartão depois que ele contesta a compra. Quatro participantes se envolvem. O **emissor** é o banco do cliente e recebe a reclamação. A **bandeira** faz as regras. A **credenciadora** é a empresa da maquininha ou do pagamento online. E há a loja.

O dinheiro volta pelo mesmo caminho da venda: do emissor à credenciadora, e dela à loja, que vê o desconto na agenda. Nem toda contestação é fraude. Ela pode nascer de cartão clonado, de produto que não chegou, de defeito, de arrependimento ou de um nome estranho na fatura. Cada motivo pede uma prova diferente, e é aí que a maioria das defesas falha.

## O que o STJ decidiu desde 2024
Muitos contratos dizem que qualquer contestação é paga pela loja. Em outubro de 2024, a Terceira Turma considerou abusiva a cláusula que obriga o lojista a devolver o valor pela simples contestação (Superior Tribunal de Justiça, 2024).

Quatro meses depois, a mesma turma cobrou a loja. Uma madeireira vendeu R$ 14.287,68 com nota fiscal em nome de uma pessoa que não era a dona do cartão, e entregou a mercadoria a ela. Faltou o cuidado básico, e a perda ficou com quem vendeu (Superior Tribunal de Justiça, 2025a).

Em abril de 2026, a Quarta Turma juntou as duas pontas: o lojista responde quando descumpre os seus deveres e contribui de modo decisivo para a fraude (Superior Tribunal de Justiça, 2026). Por isso, o processo hoje examina o que a loja fez em cada venda, e a cláusula do contrato sozinha já não resolve.

Há um prazo por trás. Desde a regra do Banco Central de novembro de 2025, os participantes do arranjo respondem pelos pedidos abertos em até 180 dias da autorização da compra. Depois disso, a responsabilidade passa à bandeira (Okai, 2025). Guarde as provas por mais tempo do que isso, porque a discussão com a credenciadora pode continuar na Justiça.

## Quantas vendas pagam uma contestação
A furadeira custou R$ 720 à loja. O frete foi de R$ 48 e a taxa do cartão, de R$ 25. Sobravam R$ 407. Com a contestação, a loja perde a mercadoria e o frete: R$ 768. São quase duas vendas iguais só para voltar ao zero.

TAB|Vendas de R$ 1.200 necessárias para cobrir uma contestação|elaboração própria, com frete de R$ 48 e taxa de cartão de 2,09%. Sem tarifa de contestação, que varia por contrato.
| Custo do produto | Lucro por venda | Perda na contestação | Vendas para cobrir |
| 50% do preço | R$ 527 | R$ 648 | 1,2 |
| 60% do preço | R$ 407 | R$ 768 | 1,9 |
| 70% do preço | R$ 287 | R$ 888 | 3,1 |
| 80% do preço | R$ 167 | R$ 1.008 | 6,0 |

GRAF|Gráfico 1 – Peso de uma contestação conforme o custo do produto|número de vendas iguais para cobrir a perda|elaboração própria, com os dados da Tabela 1.
: Custo de 50% = 20 | 1,2
: Custo de 60% = 32 | 1,9
: Custo de 70% = 52 | 3,1 | *
: Custo de 80% = 100 | 6,0 | *

Quem vende com 20% de margem bruta precisa de seis vendas para recuperar uma. Para esse lojista, recusar uma venda suspeita pode dar mais lucro do que aceitá-la.

AD

## A prova certa para cada motivo
**"Não reconheço a compra."** Mostre quem comprou: nome e CPF iguais aos do cartão, autenticação do banco no momento do pagamento, endereço já usado em outras compras, conversas. Nota fiscal e entrega em nome de outra pessoa derrubam a defesa, como no caso da madeireira.

**"Não recebi."** Serve o comprovante com nome, documento e assinatura de quem recebeu. O rastreio que diz apenas "entregue" é fraco.

**"Veio com defeito" ou "diferente do anúncio".** Guarde a página do produto como estava no dia, fotos da embalagem e a resposta dada à reclamação.

**"Cancelei e não devolveram."** Em compra fora da loja, o cliente pode desistir em sete dias e receber tudo de volta (Brasil, 1990, art. 49). Se ele pediu dentro do prazo, devolva logo. Esperar o chargeback custa o valor e a tarifa.

**"Não sei o que é essa loja."** Muitas contestações vêm do nome que aparece na fatura. Troque a razão social pelo nome que o cliente conhece.

## Limites da defesa e a comparação com os Estados Unidos
Uma boa prova não assegura a vitória na credenciadora, que decide pelas regras da bandeira. Ela pesa mais quando a loja leva o caso à Justiça. Também não convém contar com o Código de Defesa do Consumidor contra a credenciadora: em 2025, o STJ afastou o Código entre empresas que integram o arranjo de cartões (Superior Tribunal de Justiça, 2025b). A discussão corre pela boa-fé e pelo contrato.

Martins e Colquhoun (2026) propõem um critério útil. A perda deveria ficar com quem controlava a causa: o banco, na senha; a credenciadora, na análise de risco que vendeu; a loja, na entrega. É uma proposta acadêmica, e as decisões recentes caminham perto dela.

Nos Estados Unidos, o cliente tem 60 dias da fatura para contestar por escrito, e o banco resolve em até 90 dias (Federal Trade Commission, 1999). Lá, a lei dá ao comprador um prazo escrito. Aqui, o Código proíbe cobrar o valor contestado enquanto a dúvida não for resolvida, desde que o aviso à administradora seja feito dez dias antes do vencimento (Brasil, 1990, art. 54-G, I). O restante vem das regras das bandeiras, que a loja raramente recebe.

## O que mudar na próxima venda
Abra a contestação no dia em que ela aparecer e veja o motivo e o prazo de resposta. Monte um arquivo por venda, com pedido, nota, comprovante de pagamento, entrega e conversas.

Depois, três mudanças de rotina. Nota e entrega sempre no nome do titular do cartão. Autenticação do banco ligada nas compras acima do valor que a sua margem suporta perder. E uma pessoa encarregada de responder reclamação em um dia, porque cliente atendido raramente contesta.

Por fim, releia o contrato da credenciadora. Se ele diz que toda contestação é sua, você tem argumento para negociar, e para pedir de volta o que foi descontado sem análise. Com a agenda menor, também muda o valor que se consegue [antecipar em outro banco](/artigos/antecipacao-de-recebiveis-do-cartao-em-mais-de-um-banco/). Se o desconto veio sem explicação, trate como [débito não autorizado](/artigos/debito-automatico-nao-autorizado-prazo-para-estorno/) e peça o documento. E se o cliente recebeu e não pagou, a conversa é de [cobrança](/artigos/cliente-nao-pagou-como-cobrar-notificacao-extrajudicial/).
''',
    refs=["BRASIL. **Lei nº 8.078, de 11 de setembro de 1990**. Dispõe sobre a proteção do consumidor. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm>. Acesso em: 1 jan. 2027.", "FEDERAL TRADE COMMISSION. **Fair credit billing**: FTC facts for consumers. Washington, DC, 1999. Disponível em: <https://www.govinfo.gov/content/pkg/GOVPUB-FT-PURL-LPS104618/pdf/GOVPUB-FT-PURL-LPS104618.pdf>. Acesso em: 1 jan. 2027.", "MARTINS, J. C. C.; COLQUHOUN, L. B. C. Chargeback nos arranjos de pagamento: risco, controle e responsabilidade. **Revista Jurídica Profissional**, v. 5, n. 2, e2645, 2026. Disponível em: <https://periodicos.fgv.br/rjp/article/view/99664>. Acesso em: 1 jan. 2027.", "OKAI. **Novas regras dos arranjos de pagamento**: alterações nas regras do chargeback (Resolução BCB nº 522/2025). 2025. Disponível em: <https://okai.com.br/artigo/novas-regras-dos-arranjos-de-pagamento-alteracoes-nas-regras-do-chargeback>. Acesso em: 1 jan. 2027.", "SUPERIOR TRIBUNAL DE JUSTIÇA. **REsp 2.151.735-SP**. Terceira Turma. Julgado em 15 out. 2024. Informativo 831. Disponível em: <https://juris.damasio.com.br/jurisprudencia/julgado/831/abusividade-de-clausula-que-obriga-lojista-a-ressarcir-credenciadora-por-chargeback-de-cartao-de-credito>. Acesso em: 1 jan. 2027.", "SUPERIOR TRIBUNAL DE JUSTIÇA. **REsp 2.180.780-SP**. Terceira Turma. Relator: Min. Ricardo Villas Bôas Cueva. Julgado em 11 fev. 2025a. Notícia da Lex. Disponível em: <https://www.lex.com.br/lojista-e-responsavel-por-contestacao-de-compra-se-realizar-transacoes-sem-cautela/>. Acesso em: 1 jan. 2027.", "SUPERIOR TRIBUNAL DE JUSTIÇA. **REsp 2.212.357-RS**. Terceira Turma. Relatora: Min. Nancy Andrighi. Julgado em 16 set. 2025b. Informativo 865. Disponível em: <https://juris.damasio.com.br/jurisprudencia/julgado/865/inaplicabilidade-do-cdc-aos-contratos-interempresariais-em-arranjos-de-pagamento-com-cartoes>. Acesso em: 1 jan. 2027.", "SUPERIOR TRIBUNAL DE JUSTIÇA. **AREsp 2.455.757-SP**. Quarta Turma. Relator: Min. Raul Araújo. Julgado em 14 abr. 2026. Informativo 885. Disponível em: <https://juris.damasio.com.br/jurisprudencia/julgado/885/chargeback-e-responsabilidade-do-lojista-impossibilidade-de-imputacao-exclusiva-em-toda-e-qualquer-circunstancia>. Acesso em: 1 jan. 2027."],
    pitch='Montamos a defesa com a prova certa, revemos o contrato da credenciadora e pedimos de volta o que foi descontado sem análise.',
    msg='Olá! Li o artigo sobre chargeback e tenho uma venda contestada para responder.',
    chamada='Você envia o aviso da contestação e os documentos da venda, e recebe a resposta pronta e a avaliação do caso.',
    faq=[
        ('O que é chargeback?', 'É a devolução ao cliente do valor de uma compra no cartão que ele contestou. Ele fala com o banco emissor, que abre o pedido. A credenciadora avisa a loja, desconta o valor da agenda e abre prazo para defesa. Se a defesa for aceita, o dinheiro volta à loja. O termo vem do inglês e significa cobrança de volta. Ele difere do cancelamento, que a própria loja faz quando concorda com a devolução. Cancelar costuma sair mais barato, porque evita a tarifa e não entra na conta de contestações que a credenciadora acompanha.'),
        ('A loja é obrigada a pagar todo chargeback?', 'Não. O STJ considerou abusiva a cláusula que transfere à loja o prejuízo por qualquer contestação (Superior Tribunal de Justiça, 2024). A loja paga quando deixou de tomar os cuidados que lhe cabiam e isso contribuiu para a fraude, como entregar a mercadoria a alguém que não era o titular. Por isso, o caso se decide pelos documentos da venda. Se o desconto foi feito sem explicação, peça à credenciadora o motivo, as provas apresentadas pelo emissor e a análise da sua defesa. A resposta mostra se houve exame do caso ou apenas repasse automático.'),
        ('Quanto tempo o cliente tem para contestar?', 'O prazo para o cliente está nas regras de cada bandeira e no contrato do cartão, e varia conforme o motivo. Para quem vende, o marco mais útil é o do Banco Central: os participantes do arranjo respondem pelos pedidos iniciados em até 180 dias da autorização da compra, e depois disso a responsabilidade passa à bandeira (Okai, 2025). Na prática, guarde os documentos de cada venda por bem mais do que seis meses. Processos entre loja e credenciadora começam depois da contestação, e a prova que faltar naquele momento dificilmente será refeita.'),
        ('Como evitar chargeback por fraude?', 'Com filtros proporcionais ao valor. Acima do que a sua margem suporta perder, exija a autenticação do banco no pagamento, compare o nome do comprador com o do cartão e desconfie de pressa, endereço novo e várias tentativas com cartões diferentes. Nas vendas por mensagem, evite digitar os dados do cartão na máquina em nome do cliente, e prefira um link de pagamento com autenticação. Nota fiscal e entrega devem sair no nome do titular. Se ele pedir outro endereço, confirme por um contato já conhecido e guarde a resposta junto do pedido.'),
        ('A credenciadora pode reter minhas vendas por causa de chargeback?', 'O contrato pode prever reserva quando as contestações sobem, e é preciso que ele diga quanto, por quanto tempo e em quais condições. Uma retenção de tudo, sem prazo e sem motivo, é discutível. Peça por escrito o valor retido, as vendas ligadas a ele e a data de liberação. Compare com o total contestado. Se a retenção for muito maior, proponha um limite. Cuide também do caixa: avise o banco que usa a agenda como garantia, porque o valor disponível diminui e isso pode gerar pedido de reforço.'),
    ],
    fontes=[],
    leia=['antecipacao-de-recebiveis-do-cartao-em-mais-de-um-banco', 'debito-automatico-nao-autorizado-prazo-para-estorno', 'cliente-nao-pagou-como-cobrar-notificacao-extrajudicial'],
    casos=[
        ('Tenho uma contestação com prazo correndo', 'Identificamos o motivo, escolhemos os documentos que respondem a ele e escrevemos a defesa para a credenciadora dentro do prazo.', 'Olá! Li o artigo sobre chargeback. Tenho uma contestação para responder e o prazo está correndo.'),
        ('Descontaram vendas que entreguei direito', 'Reunimos as vendas descontadas, conferimos a análise feita e pedimos a devolução à credenciadora, com ação se ela se negar.', 'Olá! Li o artigo sobre chargeback. Descontaram vendas que foram entregues corretamente.'),
        ('As contestações estão aumentando', 'Separamos os casos por motivo, calculamos a perda por produto e ajustamos entrega, nota, nome na fatura e filtro de fraude.', 'Olá! Li o artigo sobre chargeback. Minhas contestações aumentaram e quero reduzir.'),
    ],
    venda={'h': 'Uma contestação de R$ 1.200 pode custar R$ 768', 'abre': 'A defesa se ganha com o documento certo para o motivo certo, e o contrato da credenciadora pode estar cobrando o que não deveria. Nós cuidamos do caso aberto e da rotina que evita o próximo:', 'faz': ['respondemos à contestação com as provas que o motivo pede;', 'revemos o contrato e pedimos de volta descontos feitos sem análise;', 'organizamos nota, entrega, atendimento e arquivo das vendas.'], 'manda': 'Envie primeiro o aviso da contestação, a nota e o comprovante de entrega. Devolvemos a avaliação do caso.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre chargeback e quero rever o contrato da minha credenciadora.'},
)
TEMA = 'contratos'
OUTROS_TEMAS = ['caixa-credito-e-dividas']
SUBTEMA = 'comercio-eletronico'
AREA = 'contratos-empresariais'
ANCORA = 'Chargeback: quem paga a venda contestada'
CONVITE = ('Recebeu um aviso de contestação? Envie o motivo e os documentos da venda, e dizemos se a defesa tem chance.', None)
CAPA = ("credito", lambda c: f'{c.store(160, 200, 1.35)}{c.arrow(660, 330, 510, 330)}{c.coin(780, 330, 112, "R$", fs=84)}{c.doc(930, 160, 200, 320, 6)}')
