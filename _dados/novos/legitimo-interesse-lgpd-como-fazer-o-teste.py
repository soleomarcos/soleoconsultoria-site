# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='legitimo-interesse-lgpd-como-fazer-o-teste',
    data='2027-02-22',
    chip=('contratos', 'LGPD'),
    crumb='Teste do legítimo interesse',
    title='Legítimo interesse na LGPD: como fazer e guardar o teste',
    h1='Legítimo interesse na LGPD: o teste de uma página, com um exemplo que passa e dois que falham',
    desc='Uma imobiliária perdeu na Justiça porque só alegou legítimo interesse. Veja o teste preenchido, os casos em que ele falha e o que guardar como prova.',
    alt='Documento, lupa e marca de conferido',
    llms='Como fazer o teste do legítimo interesse (LGPD art. 10): finalidade, necessidade, balanceamento e salvaguardas, segundo o guia da ANPD de 2024. Três usos testados lado a lado, decisão do TJSC de agosto de 2026, caso KNLTB (C-621/22), ANPD x Meta e pesquisa de Kyi et al. (2023) com 399 pessoas.',
    curta='escreva quatro respostas antes de usar o dado: para quê, quais dados bastam, o que a pessoa espera de você e como ela sai da lista. Guarde a página com data e assinatura. O teste falha quando há dado sensível, quando a pessoa não imaginaria aquele uso ou quando existe caminho menos invasivo.',
    corpo='''
## “Seu número estava no nosso sistema”
Foi mais ou menos isso que um corretor respondeu a consumidores do litoral de Santa Catarina que queriam saber como ele conseguira nome, endereço e telefone. A empresa por trás do sistema se defendeu com uma expressão da Lei Geral de Proteção de Dados (LGPD): **legítimo interesse**.

Perdeu. Em agosto de 2026, a Turma Recursal decidiu que invocar o legítimo interesse não basta. Era preciso provar de onde vieram os dados, por que aquele uso era necessário e como ele respeitava os direitos das pessoas. Os documentos apresentados eram genéricos, e apagar o cadastro depois da ação não consertou o que já tinha sido feito (Santa Catarina, 2026).

O que essa empresa deveria ter na gaveta? É o que interessa a quem manda oferta, lembrete ou pesquisa a clientes sem pedir autorização a cada um.

## Uma autorização que a empresa dá a si mesma
A LGPD lista os motivos que permitem usar dado pessoal. Um deles é o interesse legítimo da própria empresa, desde que os direitos da pessoa não pesem mais (Brasil, 2018, art. 7º, IX). Como ninguém de fora autoriza, a lei impôs limites: situação concreta, só os dados estritamente necessários e transparência (art. 10).

O **teste de balanceamento** é a forma de mostrar que esses limites foram respeitados antes do uso. A Agência Nacional de Proteção de Dados divide o teste em três fases: finalidade, necessidade, e balanceamento com salvaguardas. O guia recomenda o documento, com modelo de uso livre. Quando há dados de crianças, pede que ele seja feito e registrado (ANPD, 2024). Já o registro das operações é obrigação da lei, com atenção especial a esse fundamento (Brasil, 2018, art. 37).

## O mesmo teste em três empresas
TAB|Três usos de dados passados pelas mesmas perguntas|elaboração própria, com base em Brasil (2018), ANPD (2024) e Santa Catarina (2026)
| Pergunta | Oficina avisa o cliente da revisão | Imobiliária liga para quem achou num sistema | Empresa filma a tela e a câmera de quem trabalha em casa |
| Para quê? | Lembrar revisão já vencida | Oferecer imóvel | Medir produtividade |
| Quais dados bastam? | Nome, telefone, placa e data | Não sabe dizer a origem | Resultado entregue bastaria |
| A pessoa espera isso? | Sim, ela deixou o carro lá | Não conhece a empresa | Não dentro de casa |
| Como ela sai? | Responde “parar” | Só reclamando | Não tem saída |
| Resultado | Passa | Falha | Falha |

Na oficina da Tabela 1, o cadastro tinha 9 campos, entre eles CPF, endereço e aniversário. O lembrete usa 4. Os outros 5 podem até servir à nota fiscal, mas ficam fora da mensagem e da lista entregue a quem dispara. Esse corte é a parte mais esquecida do teste, e a que mais ajuda na defesa.

Para responder à terceira pergunta, imagine o cliente ligando para saber por que recebeu o contato. A atendente da oficina diria “sua revisão venceu em janeiro”, e a conversa acabaria ali. Na imobiliária, a resposta verdadeira seria “achamos seu telefone em um sistema”, e ninguém gosta de dizê-la. Quando a explicação sincera constrange quem a dá, a expectativa da pessoa não está do lado da empresa.

A última coluna vem de um exemplo do próprio guia, que considera inadequado o uso de webcam e registro de teclas para controlar empregado (ANPD, 2024, p. 25-26). Existem meios menos invasivos, e quem depende do salário quase não consegue recusar.

## Mude um detalhe da oficina e o resultado vira
Suponha que a oficina entregue a mesma lista a uma seguradora parceira. Nome, telefone e placa são iguais. O cliente, porém, deixou o carro para trocar óleo e não contava com ligação de corretor. A expectativa se quebra, e a conta volta ao começo.

Foi a discussão de uma associação holandesa de tênis, multada em 525 mil euros por vender dados de sócios a dois patrocinadores. Em 2024, o Tribunal de Justiça da União Europeia aceitou que interesse comercial pode ser legítimo, com três condições somadas: interesse lícito, uso indispensável e direitos da pessoa em segundo plano. E observou que a associação poderia ter perguntado antes aos sócios (Simmons & Simmons, 2024). Quando perguntar é fácil, fica difícil provar que usar sem perguntar era necessário.

AD

## O cliente entende menos do que o aviso supõe
Pesquisadores mostraram a 399 pessoas avisos de site com duas chaves, uma de consentimento e outra de legítimo interesse, e perguntaram se os dados seriam coletados.

GRAF|Gráfico 1 – Com as duas chaves desligadas, 14% ainda esperam coleta|Pessoas que acreditavam haver coleta de dados, em % de 399|Kyi et al. (2023), percentuais calculados sobre os números absolutos
: As duas chaves desligadas = 14.0 | 14,0%
: Só consentimento ligado = 62.4 | 62,4%
: Só legítimo interesse ligado = 70.2 | 70,2% | *

O Gráfico 1 mostra que a maioria reconhece que o legítimo interesse também leva à coleta, e que cerca de um terço não percebe. O estudo tratou de sites europeus, e o hábito do consumidor brasileiro pode ser diferente. A lição prática se mantém: escreva o motivo em palavras comuns. “Avisamos quando sua revisão vence; responda parar e não escrevemos mais” informa melhor do que citar o artigo da lei.

## Quando o teste falha
- **Dado sensível.** Saúde, biometria e religião têm lista própria de motivos, e o legítimo interesse não está nela (Brasil, 2018, art. 11).
- **Origem sem explicação.** Se a empresa não sabe de onde veio o contato, para na primeira pergunta.
- **Oposição difícil.** Em julho de 2024, a agência suspendeu o uso de publicações de brasileiros para treinar a inteligência artificial da Meta e apontou, entre outros pontos, obstáculos para recusar e dados de crianças (Agência Gov, 2024). A liberação veio em agosto, com plano que incluiu aviso e recusa mais simples e deixou menores de fora (Mobile Time, 2024).
- **Finalidade aberta.** “Melhorar a experiência” não permite conferir se o dado era necessário.

Há zona cinzenta. Oferta a cliente parado há anos pode passar ou falhar conforme o produto e o último contato, e a orientação da agência ainda é guia, sem força de norma. Nesses casos, a data do teste mostra que a empresa pensou antes.

## A página que fica na gaveta
1. Operação, data e quem decidiu. Exemplo: lembrete de revisão, 22/02/2027, gerente.
2. Finalidade em uma frase, sem “etc.”.
3. Dados usados e dados deixados de fora.
4. Por que a pessoa espera esse contato.
5. Saída oferecida e prazo para cumprir o pedido. Sugerimos dois dias úteis.
6. Resultado e data da próxima revisão, em doze meses ou quando algo mudar.

Faça uma página por uso, antes do primeiro envio. Se a resposta 4 exigir mais de duas linhas, peça autorização. Para escolher entre os fundamentos, veja [quando o consentimento é dispensável](/artigos/bases-legais-lgpd-quando-nao-precisa-de-consentimento/). Para listas antigas, [o cadastro que pode ou não receber oferta](/artigos/cadastro-antigo-de-clientes-pode-receber-oferta-lgpd/). Para contato comprado, [o risco da lista de terceiros](/artigos/comprar-lista-de-contatos-lgpd-risco/).
''',
    refs=["AGÊNCIA GOV. **ANPD determina suspensão cautelar do tratamento de dados pessoais para treinamento da IA da Meta**. Brasília, DF, 2 jul. 2024. Disponível em: <https://agenciagov.ebc.com.br/noticias/202407/anpd-determina-suspensao-cautelar-do-tratamento-de-dados-pessoais-para-treinamento-da-ia-da-meta>. Acesso em: 1 jan. 2027.","ANPD. AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS. **Guia orientativo**: hipóteses legais de tratamento de dados pessoais, legítimo interesse. Versão 1.0. Brasília, DF, fev. 2024. Disponível em: <https://tce.pb.gov.br/wp-content/uploads/2025/03/guia_legitimo_interesse.pdf>. Acesso em: 31 dez. 2026.","BRASIL. **Lei nº 13.709, de 14 de agosto de 2018**. Lei Geral de Proteção de Dados Pessoais. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>. Acesso em: 31 dez. 2026.","KYI, L. et al. Investigating deceptive design in GDPR's legitimate interest. *In*: CHI CONFERENCE ON HUMAN FACTORS IN COMPUTING SYSTEMS, 2023, Hamburgo. Apresentação na CNIL. Disponível em: <https://linc.cnil.fr/sites/linc/files/2023-07/panel_3_pres._1_kyi.pdf>. Acesso em: 1 jan. 2027.","MOBILE TIME. **ANPD suspende medida preventiva contra Meta**. 30 ago. 2024. Disponível em: <https://www.mobiletime.com.br/noticias/30/08/2024/meta-anpd-suspende/>. Acesso em: 1 jan. 2027.","SANTA CATARINA. Tribunal de Justiça. **Turma Recursal considera ilegal tratamento de dados usados para prospecção imobiliária** (processo nº 5004261-56.2025.8.24.0048). Florianópolis, 28 ago. 2026. Disponível em: <https://www.tjsc.jus.br/web/imprensa/-/turma-recursal-considera-ilegal-tratamento-de-dados-usados-para-prospeccao-imobiliaria>. Acesso em: 1 jan. 2027.","SIMMONS & SIMMONS. **ECJ rules on commercial interests as legitimate interest** (C-621/22). Londres, out. 2024. Disponível em: <https://www.simmons-simmons.com/en/publications/cm24w8v4x00uiuc6c21tsbdel/ecj-rules-on-commercial-interests-as-legitimate-interest>. Acesso em: 1 jan. 2027."],
    pitch='Com as duas opções desligadas, 14% das pessoas ainda acreditavam que o site coletava dados.',
    msg='Olá! Li o artigo sobre legítimo interesse e quero fazer o teste para os usos de dados da minha empresa.',
    chamada='Você descreve um uso de dados em duas linhas, e devolvemos o teste preenchido, com o resultado e o que ajustar.',
    faq=[
        ('O teste do legítimo interesse é obrigatório?', 'A lei não usa a palavra teste. Ela exige finalidade concreta, só os dados necessários, transparência e registro das operações, com atenção especial quando o fundamento é o legítimo interesse (Brasil, 2018, arts. 10 e 37). O guia da agência recomenda o teste como boa prática e pede que ele seja feito e registrado quando envolver crianças e adolescentes (ANPD, 2024). Na prática, a página preenchida é a prova mais barata de que as exigências foram cumpridas. Na decisão catarinense de 2026, faltou justamente prova concreta, e a defesa genérica não convenceu os juízes.'),
        ('Posso usar legítimo interesse para mandar oferta pelo celular?', 'Pode passar no teste quando a pessoa é cliente, a oferta tem relação com o que ela comprou e a saída é simples. Mostre quem é você, por que está escrevendo e como parar. Contato obtido em lista comprada, em grupo ou em site de terceiros costuma falhar, porque a pessoa não espera a mensagem e a empresa não prova a origem. Regras do próprio aplicativo também valem e podem ser mais duras do que a lei. Registre a data do teste antes do primeiro disparo e cumpra o pedido de parar no prazo que anunciou.'),
        ('Quem assina o teste em uma empresa pequena?', 'Quem decide usar os dados, normalmente o sócio ou o gerente da área. O encarregado de dados, quando existe, opina e guarda a cópia. Evite deixar a tarefa só com a agência de marketing ou com o fornecedor do sistema, porque a escolha da finalidade é da empresa e é ela que responde perante o cliente. Uma página por uso já atende. Guarde em pasta única, com nome e data no arquivo, e avise a equipe de que campanha nova pede página nova antes de sair do papel.'),
        ('O que faço se o teste der resultado ruim?', 'Há três saídas. A primeira é reduzir: menos dados, menos gente, menos mensagens, e refazer as perguntas. A segunda é trocar o fundamento, pedindo autorização clara para aquele uso. A terceira é desistir, o que às vezes custa menos do que a campanha renderia. Guarde também o teste que deu errado, com a decisão tomada, porque ele mostra critério. Só não refaça as respostas até que o resultado agrade: se os fatos são os mesmos, a conclusão deve ser a mesma, e a diferença entre as versões ficará registrada.'),
    ],
    fontes=[],
    leia=['bases-legais-lgpd-quando-nao-precisa-de-consentimento','cadastro-antigo-de-clientes-pode-receber-oferta-lgpd','comprar-lista-de-contatos-lgpd-risco'],
    casos=[
        ('Mando mensagem a clientes sem autorização', 'Lembrete e oferta parecida podem passar no teste. Olhamos a lista, o texto e a forma de sair, preenchemos a página e dizemos o que precisa mudar antes do próximo envio.', 'Olá! Li o artigo sobre legítimo interesse. Mando mensagens a clientes e quero fazer o teste.'),
        ('Um cliente perguntou de onde veio o contato dele', 'A resposta precisa indicar origem, motivo e saída. Levantamos o caminho do dado, redigimos a resposta e corrigimos o cadastro para a pergunta seguinte.', 'Olá! Li o artigo sobre legítimo interesse. Um cliente questionou a origem do contato dele e preciso responder.'),
        ('Quero dividir a lista com uma empresa parceira', 'O uso muda de finalidade e costuma pedir autorização. Comparamos os caminhos e escrevemos o pedido ao cliente e a cláusula do contrato entre as empresas.', 'Olá! Li o artigo sobre legítimo interesse. Quero compartilhar clientes com um parceiro e entender o caminho.'),
    ],
    venda={'h':'Quatro dos 9 campos bastavam para o lembrete da oficina','abre':'O teste feito antes do envio cabe em uma página. Feito depois da reclamação, ele vira defesa de processo. Nós preenchemos o primeiro com a sua equipe, usando uma campanha real, para que os próximos saiam sem ajuda. Ficam com você:','faz':['o teste preenchido de cada uso de dados que sustenta vendas ou cobrança;','o texto do aviso ao cliente e da opção de sair;','o registro das operações, pronto para mostrar à agência ou ao juiz.'],'manda':'Descreva em duas linhas o que a empresa envia hoje e para quem.','prazo':None,'msg':'Olá! Li o artigo sobre legítimo interesse e quero preencher o primeiro teste da minha empresa.'},
)
TEMA = 'marca-software-e-dados'
OUTROS_TEMAS = ['clientes-e-responsabilidade']
SUBTEMA = 'dados-e-lgpd'
AREA = 'lgpd-e-compliance'
ANCORA = 'Legítimo interesse: como fazer o teste'
CONVITE = ('Qual mensagem a sua empresa manda sem pedir autorização? Cole o texto, e fazemos as quatro perguntas com você.', None)
CAPA = ("contratos", lambda c: f'{c.doc(430, 150, 250, 330, 6)}{c._check(760, 300, 64)}')
