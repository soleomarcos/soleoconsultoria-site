# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='biometria-de-funcionario-no-ponto-e-na-portaria-lgpd',
    data='2027-01-25',
    chip=('contratos', 'LGPD'),
    crumb='Biometria de funcionário',
    title='Biometria de funcionário no ponto: o que a LGPD exige',
    h1='Biometria de funcionário no ponto e na portaria: pode exigir digital ou rosto?',
    desc='A lei manda controlar a jornada, mas não manda usar o rosto. Veja quando a biometria se sustenta e o que oferecer a quem recusa.',
    alt='Relógio de ponto, crachá e empregado',
    llms='Biometria de funcionário no ponto e na portaria: dado sensível na LGPD (arts. 5º, II, e 11), CLT art. 74, Portaria MTP 1.486/2022, alínea "g" e posição da fiscalização da ANPD em 2026, casos Serco Leisure (Reino Unido), Galícia (Espanha), Limeira e TRT-4, comparação de cinco meios e conta do ponto de equilíbrio contra fraude.',
    curta='a empresa pode usar digital ou rosto quando demonstra um motivo que cartão e senha não resolvem, avisa os empregados e protege o código gerado. Exigir de todos, sem alternativa e só pela comodidade, é a posição mais frágil. Nenhuma norma trabalhista que lemos obriga a adotar biometria no ponto.',
    corpo='''
## Um empregado disse não
Uma fábrica com 60 empregados trocou o relógio de cartão por um que lê o rosto. Cinquenta e nove cadastraram. Um recusou e perguntou onde ficaria a imagem dele. O supervisor quer aplicar advertência. O fornecedor afirma que "a lei exige".

A lei exige o registro da jornada, e só. Empresa com mais de 20 trabalhadores deve anotar entrada e saída em registro manual, mecânico ou eletrônico (Brasil, 1943, art. 74, § 2º). A portaria que regula o ponto eletrônico pede que o equipamento identifique o trabalhador de forma inequívoca e não menciona biometria (Brasil, 2022). A escolha do rosto foi da fábrica, e é ela que precisa explicá-la.

## Por que o rosto pesa mais do que o crachá
Biometria é a medida de uma característica do corpo, como digital ou rosto. O sistema a transforma em um código, chamado de molde, e compara o código a cada leitura. A Lei Geral de Proteção de Dados (LGPD) classifica esse dado como sensível, categoria com regras mais rígidas (Brasil, 2018, art. 5º, II).

O motivo cabe em uma frase: crachá perdido se cancela, e rosto não se troca. Se o molde vazar, a pessoa carrega o problema para o resto da vida, inclusive depois de sair da empresa.

A classificação muda o fundamento. O legítimo interesse, usado em muitas rotinas comerciais, não vale para dado sensível (ANPD, 2024). Restam o consentimento específico ou as hipóteses do art. 11, e em todas a palavra da lei é a mesma: o uso precisa ser indispensável.

## Os três fundamentos que as empresas invocam
TAB|O que sustenta e o que derruba cada fundamento|elaboração própria, com base em Brasil (1943, 2018) e ANPD (2026b)
| Fundamento | Argumento a favor | Ponto fraco |
| Consentimento do empregado (art. 11, I) | Assinatura em termo próprio | Quem depende do salário dificilmente recusa com liberdade |
| Obrigação legal de controlar a jornada (art. 11, II, a) | O registro é obrigatório | O rosto não é: há outros meios aceitos |
| Prevenção à fraude (art. 11, II, g) | Ponto batido por colega, acesso indevido | Falta mostrar o risco e a alternativa testada |

O terceiro é o preferido dos fornecedores. A própria fiscalização da Agência Nacional de Proteção de Dados (ANPD) apontou que essa hipótese vem sendo usada para coletar biometria sem demonstração de risco concreto de fraude nem oferta de alternativas menos intrusivas (ANPD, 2026b). Os limites dela no reconhecimento facial entraram na agenda, com decisão prevista para o primeiro semestre de 2028 (ANPD, 2026a). Até lá, a prova do risco é o melhor escudo que a empresa pode montar.

## Quanta fraude justifica o relógio novo?
Comece pelo dinheiro. São 60 empregados e 22 dias: 1.320 jornadas por mês. Suponha que cada marcação falsa valha 15 minutos e que a hora custe R$ 25, com encargos. Cada fraude custa R$ 6,25. Se o equipamento facial custa R$ 400 por mês a mais do que o cartão, ele se paga a partir de 64 marcações falsas, ou 4,8% das jornadas.

{grafico}

O Gráfico 1 põe a suspeita em números. Com fraude em 2% das jornadas, a perda é de R$ 165 por mês, menos da metade do custo extra. Com 10%, chega a R$ 825, e o investimento se paga. Quem nunca mediu não sabe de que lado está. Uma auditoria de um mês, comparando ponto, câmera da portaria e escala, dá a resposta e vira a prova do risco.

Em outro lugar a resposta muda. Em um laboratório que guarda substância controlada, o dano de uma entrada indevida não se mede em minutos. Ali a biometria na porta da sala se defende com facilidade, mesmo sem fraude no ponto. O local decide, e por isso a resposta para a portaria principal pode ser diferente da resposta para uma sala.

## Cinco meios de registrar, comparados
TAB|O que cada meio entrega e o que ele cobra|elaboração própria
| Meio | Dado sensível | Risco de um bater pelo outro | Custo de um vazamento |
| Folha assinada | Não | Alto | Baixo |
| Crachá ou cartão | Não | Médio | Cancela e emite outro |
| Senha | Não | Médio | Troca a senha |
| Cartão com câmera ou conferência por amostra | Imagem comum | Baixo | Médio |
| Digital ou rosto | Sim | Baixo, mas existe | Não há como trocar |

A última linha pede atenção. Em 2026, o Tribunal Regional do Trabalho da 4ª Região manteve a justa causa de uma empregada porque colegas marcavam o ponto dela no reconhecimento facial com uma foto enviada por aplicativo (CNI, 2026). O caso mostra duas coisas: a fraude no ponto tem consequência séria, e o rosto, sozinho, não a impediu.

A penúltima linha costuma resolver a indústria média. Cartão para todos e conferência de 5% das marcações pela câmera que já existe na portaria reduzem a fraude sem criar um arquivo de rostos.

AD

## Quem recusou precisa de outra porta
Oferecer cartão ou senha a quem não quer a biometria muda a posição da empresa em qualquer discussão. Foi a falta de alternativa que pesou em decisões recentes.

Em Limeira, no interior de São Paulo, a Justiça decidiu que um morador não era obrigado a cadastrar o rosto para entrar no condomínio, que deveria manter outro meio de acesso; o pedido de dano moral foi negado, e cabia recurso (Condomínio Interativo, 2026). O caso é de moradia, e na relação de trabalho a dependência é maior.

No exterior, a autoridade britânica mandou a rede de academias Serco Leisure parar de usar rosto e digital no ponto de mais de 2.000 empregados em 38 unidades, porque crachá ou chaveiro eletrônico serviriam (Information Commissioner's Office, 2024). Na Galícia, um tribunal espanhol manteve em 2026 indenização de 7.501 euros a uma empregada submetida ao ponto facial sem consentimento, já que havia outros meios de registro (Espanha, 2026). Essas decisões aplicam leis europeias e não obrigam ninguém aqui. A pergunta que elas fizeram, se havia meio menos invasivo, é a mesma que a palavra "indispensável" da LGPD provoca.

No Brasil, não localizamos tese do Tribunal Superior do Trabalho sobre o ponto facial. Enquanto ela não existe, a alternativa oferecida ao empregado é a parte da defesa que depende só da empresa.

## Se a biometria ficar, sete providências
Escreva o motivo e a prova do risco. Compare os meios e registre por que os outros não bastam. Avise os empregados, com finalidade, prazo e quem acessa. Guarde só o molde cifrado, sem a foto. Proíba no contrato que o fornecedor use ou repasse o dado. Apague o molde quando o empregado sair, mantendo os registros de horário, que têm guarda própria. Deixe um segundo meio disponível, sem punição a quem o escolher.

Biometria de muitas pessoas costuma ser tratamento de alto risco. Faça antes o [relatório de impacto](/artigos/relatorio-de-impacto-lgpd-quando-fazer-e-quem-assina/) e confira as cláusulas de [LGPD e fornecedor](/artigos/lgpd-fornecedor-contrato-quem-responde-vazamento/).

## O caso da fábrica, resolvido
A advertência não se sustenta bem, porque a ordem recusada não tem norma que a imponha nem prova de que era indispensável. A saída é liberar o cartão para o empregado que recusou, medir a fraude por um mês e só então decidir se o rosto continua para os demais. O mesmo cuidado de proporção vale para [revista de bolsa e armário](/artigos/revista-de-bolsa-e-armario-de-funcionario/) e para o [monitoramento do e-mail](/artigos/empresa-pode-monitorar-e-mail-do-funcionario/).
''',
    graficos=[{'titulo':'Perda com marcações falsas contra o custo extra do ponto facial','sub':'Em R$ por mês, em uma empresa de 60 empregados','x':'Jornadas com marcação falsa, em %','eixo_x':[0,2,4,6,8,10],'eixo_y':[0,200,400,600,800,1000],'rot':('{}% das jornadas','R$ {}'),'fonte':'elaboração própria. 1.320 jornadas por mês, 15 minutos por fraude, hora de R$ 25.','linhas':[('Custo extra do equipamento','r',[(0,400),(10,400)],[(10,400,(-4,-10,'end'))]),('Perda com a fraude','l',[(0,0),(10,825)],[(2,165,(8,16,'start')),(10,825,(-4,-10,'end'))])]}],
    refs=["ANPD. AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS. **Guia orientativo**: hipóteses legais de tratamento de dados pessoais, legítimo interesse. Versão 1.0. Brasília, DF, fev. 2024. Disponível em: <https://tce.pb.gov.br/wp-content/uploads/2025/03/guia_legitimo_interesse.pdf>. Acesso em: 31 dez. 2026.","ANPD. AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS. **Resolução CD/ANPD nº 37, de 21 de dezembro de 2026**. Agenda Regulatória 2027-2028. Brasília, DF, 2026a. Disponível em: <https://atlaspublico.com.br/regulacao/dou/resolucao-cd-anpd-n-37-de-21-de-dezembro-de-2026-1059801>. Acesso em: 31 dez. 2026.","ANPD. AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS. **Voto nº 14/2026/GABDIR3**: Agenda Regulatória 2027-2028. Brasília, DF, 2026b. Disponível em: <https://www.gov.br/anpd/pt-br/assuntos/deliberacoes-do-conselho-diretor/circuitos-deliberativos-ano-2026/cd-44-2026-votos.pdf/@@display-file/file>. Acesso em: 31 dez. 2026.","BRASIL. **Decreto-lei nº 5.452, de 1º de maio de 1943**. Consolidação das Leis do Trabalho. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452.htm>. Acesso em: 31 dez. 2026.","BRASIL. **Lei nº 13.709, de 14 de agosto de 2018**. Lei Geral de Proteção de Dados Pessoais. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>. Acesso em: 31 dez. 2026.","BRASIL. Ministério do Trabalho e Previdência. **Portaria nº 1.486, de 3 de junho de 2022**. Altera a Portaria nº 671/2021. Disponível em: <https://www.normasbrasil.com.br/norma/portaria-1486-2022_432336.html>. Acesso em: 31 dez. 2026.","CNI. CONFEDERAÇÃO NACIONAL DA INDÚSTRIA. **TRT-4 mantém justa causa de gestante por irregularidades em registros de ponto realizados por reconhecimento facial** (processo nº 0021412-42.2024.5.04.0411). 30 jun. 2026. Disponível em: <https://conexaotrabalho.portaldaindustria.com.br/noticias/detalhe/trabalhista/-geral/trt-4-mantem-justa-causa-de-gestante-por-irregularidades-em-registros-de-ponto-realizados-por-reconhecimento-facial>. Acesso em: 31 dez. 2026.","CONDOMÍNIO INTERATIVO. **Condomínio não pode exigir reconhecimento facial sem alternativa, decide Justiça de Limeira-SP**. 24 fev. 2026. Disponível em: <https://www.condominiointerativo.com.br/noticia/3046/juridico/condominio-nao-pode-exigir-reconhecimento-facial-sem-alternativa-decide-justica-de-limeira-sp.html>. Acesso em: 31 dez. 2026.","ESPANHA. Tribunal Superior de Xustiza de Galicia. **Sentença nº 144/2026** (recurso nº 3564/2025). A Coruña, 2026. Disponível em: <https://www.supercontable.com/informacion/laboral/STSJ_Galicia_144-2026.Fichar_con_reconocimiento_.html>. Acesso em: 31 dez. 2026.","INFORMATION COMMISSIONER'S OFFICE. **ICO orders Serco Leisure to stop using facial recognition technology to monitor attendance of leisure centre employees**. Wilmslow, fev. 2024. Disponível em: <https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2024/02/ico-orders-serco-leisure-to-stop-using-facial-recognition-technology/>. Acesso em: 31 dez. 2026."],
    pitch='No exemplo, o ponto facial só se paga com fraude em 4,8% das jornadas.',
    msg='Olá! Li o artigo sobre biometria no ponto e quero revisar o sistema da minha empresa.',
    chamada='Você informa o número de empregados, o equipamento e o motivo da biometria, e devolvemos a análise e a lista do que falta.',
    faq=[
        ('Posso demitir quem se recusa a cadastrar o rosto?', 'A dispensa sem justa causa segue as regras comuns, mas usar a recusa como justa causa é arriscado. A empresa precisaria mostrar que a ordem era legítima, e o dado é sensível, com exigência de uso indispensável (Brasil, 2018, art. 11). Se havia cartão ou senha disponível, a recusa não impediu o controle da jornada. O caminho mais seguro é oferecer o meio alternativo, registrar a conversa e cobrar o que a lei permite cobrar: marcar o ponto corretamente. Situação diferente é a do empregado que frauda a marcação, por qualquer meio.'),
        ('Já uso digital há anos. Preciso trocar?', 'Não necessariamente. Verifique primeiro se existe um registro escrito do motivo, um aviso aos empregados e um meio alternativo. Se faltam os três, comece por eles, que custam pouco. Depois meça se há fraude que justifique o sistema. Peça ao fornecedor onde ficam os moldes, quem acessa e como são apagados os de quem já saiu. Confira se o sistema ainda guarda a digital de pessoas desligadas há anos. Apague o que não tem mais finalidade e guarde o comprovante da exclusão com data.'),
        ('Visitante e entregador podem ser obrigados a cadastrar o rosto?', 'O motivo é mais difícil de sustentar do que o do empregado, porque a relação dura minutos. Documento conferido e etiqueta com data costumam resolver. Se o local tem risco especial, limite o cadastro facial às áreas críticas e ofereça entrada acompanhada para quem não aceitar. Defina um prazo curto de exclusão, como o fim do dia, para o dado do visitante. Em edifício comercial, a decisão é do condomínio, e a empresa instalada ali deve pedir por escrito as regras de acesso que valem para os seus empregados e clientes.'),
        ('O termo de consentimento assinado resolve?', 'Ajuda pouco sozinho. Para ser válido, o consentimento precisa ser livre, e o empregado depende da empresa que está pedindo. Se ele só pode dizer sim, a assinatura perde valor. O termo ganha força quando existe alternativa real, sem prejuízo a quem recusa, e quando o texto explica finalidade, prazo e acesso. Mesmo assim, a pessoa pode desistir depois, e a empresa precisa ter o segundo meio pronto. Use o documento como aviso claro e prova de informação, e apoie a escolha do sistema na demonstração do risco e na comparação dos meios.'),
        ('A câmera da portaria também é biometria?', 'A câmera comum grava imagem, que é dado pessoal, mas não gera o código que identifica a pessoa pelo rosto. A biometria começa quando o sistema extrai esse código e compara com um cadastro. A diferença importa: um conjunto de câmeras antigas pode virar reconhecimento facial com uma simples atualização do programa. Leia as propostas do fornecedor com atenção a palavras como "analítico" e "identificação automática". Se a função for ativada, o uso muda de categoria e passa a exigir o cuidado do art. 11 da LGPD, além de novo aviso.'),
    ],
    fontes=[],
    leia=['revista-de-bolsa-e-armario-de-funcionario','lgpd-fornecedor-contrato-quem-responde-vazamento','vazamento-de-dados-o-que-fazer-lgpd'],
    casos=[
        ('Um empregado recusou o cadastro', 'Punir antes de oferecer outro meio enfraquece a empresa. Escrevemos a resposta ao empregado, a alternativa e o registro do motivo que sustenta o sistema.', 'Olá! Li o artigo sobre biometria no ponto. Um empregado recusou o cadastro e preciso saber como responder.'),
        ('Vou comprar um relógio facial', 'Fazemos a conta da fraude, comparamos os meios e revisamos o contrato do fornecedor antes da compra. Se o cartão resolver, você economiza o equipamento e o risco.', 'Olá! Li o artigo sobre biometria no ponto. Vou comprar um relógio facial e quero avaliar antes.'),
        ('Uso digital ou rosto há anos', 'O primeiro passo é achar o que falta: motivo escrito, aviso, alternativa e exclusão de quem já saiu. Montamos a lista e a ordem de correção.', 'Olá! Li o artigo sobre biometria no ponto. Uso digital ou rosto há anos e quero regularizar.'),
    ],
    venda={'h':'4,8% dos dias trabalhados: a fraude que faria o ponto facial se pagar','abre':'Sem essa medida, a empresa compra um equipamento mais caro, cria um arquivo de dados que não se troca e ainda fica sem resposta quando alguém recusa. Com ela, a escolha tem motivo escrito. Nós fazemos a conta e deixamos os documentos prontos:','faz':['medimos com você a fraude no ponto e comparamos os meios de registro;','escrevemos o motivo, o aviso aos empregados e a alternativa;','revisamos o contrato do fornecedor, com guarda, acesso e exclusão dos moldes.'],'manda':'Você informa o número de empregados, o equipamento e o motivo da biometria, e devolvemos a análise e a lista do que falta.','prazo':None,'msg':'Olá! Li o artigo sobre biometria no ponto e quero revisar o sistema da minha empresa.'},
)
TEMA = 'marca-software-e-dados'
OUTROS_TEMAS = ['equipe-e-trabalho']
SUBTEMA = 'dados-e-lgpd'
AREA = 'lgpd-e-compliance'
ANCORA = 'Biometria no ponto: o que dá para exigir'
CONVITE = ('Você já mediu a fraude no ponto? Diga quantos empregados tem, e fazemos a conta com você.', None)
CAPA = ("consult", lambda c: f'{c._cal(230, 170, "PONTO", "8h")}{c._pessoa(650, 300, 1.4)}{c.doc(820, 170, 210, 300, 6)}{c._check(1000, 440, 48)}')
