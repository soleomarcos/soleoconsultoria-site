# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='registro-de-software-inpi-quando-compensa',
    data='2027-02-01',
    chip=('consult', 'Software'),
    crumb='Registro de software no INPI',
    title='Registro de software no INPI: custo, prova e quando compensa',
    h1='Registro de software no INPI: quando compensa e o que ele prova',
    desc='O INPI não lê o código do programa. Veja o que o certificado de R$ 210 prova em uma disputa, o que ele não prova e em que momento vale registrar cada versão.',
    alt='Código em documento, seta e certificado conferido',
    llms='Registro de programa de computador no INPI: facultativo (Lei 9.609/1998, arts. 2º e 3º), taxa de R$ 210, resumo hash, guarda do código pelo titular, sem exame de autoria. Tabela do que o certificado prova, conta de três versões sobre um sistema de R$ 180 mil, pedidos de 2021 a 2026 e comparação com os Estados Unidos.',
    curta='não, o INPI não examina o código. O registro custa R$ 210, sai em poucos dias e prova que aquele arquivo existia, em nome daquele titular, naquela data. Compensa para o programa que a empresa vende, licencia ou pretende mostrar a um investidor, desde que o arquivo original fique guardado sem alteração. A autoria, se for contestada, ainda se decide com perícia.',
    corpo='''
## O sócio saiu, e o sistema apareceu em outra empresa
Uma empresa de logística levou dois anos para montar seu sistema de roteiros. Gastou R$ 180 mil. O sócio que cuidava da área técnica foi embora e, sete meses depois, um concorrente ofereceu aos mesmos clientes um programa com as mesmas telas. A reação do dono foi procurar o Instituto Nacional da Propriedade Industrial (INPI). Se tivesse registrado o software, o caso estaria ganho? O INPI teria examinado o código e dito de quem ele é?

A pergunta interessa a quem desenvolve programa para vender, a quem encomendou um sistema sob medida e a quem vai receber investidor. A resposta muda o que a empresa precisa guardar a partir de hoje, com ou sem certificado.

## O programa já nasce protegido
Programa de computador é o conjunto de instruções que faz a máquina funcionar. A lei o trata como obra literária: o que fica protegido é o texto do código, por 50 anos contados de 1º de janeiro do ano seguinte à publicação ou à criação (Brasil, 1998, art. 2º, § 2º). A ideia, a função e a regra de negócio ficam de fora. Outra empresa pode criar um sistema de roteiros com código próprio, e a semelhança que decorre da função não é ofensa (art. 6º, III).

Titular é quem pode explorar o programa e proibir a cópia. Autor é a pessoa que escreveu o código. Podem ser pessoas diferentes, e a proteção de ambos independe de registro (Brasil, 1998, art. 2º, § 3º). O registro é facultativo (art. 3º). Ele serve como prova antecipada: fixa, antes da briga, uma informação que depois ficaria difícil de demonstrar.

## Como o INPI registra sem ler o código
O pedido é declaratório. A empresa preenche o formulário, informa autor e titular, assina com certificado digital da ICP-Brasil e paga R$ 210; a assinatura do gov.br não é aceita (INPI, 2026a). No lugar do código, entra o resumo hash, uma sequência de letras e números calculada a partir do arquivo. Qualquer alteração no arquivo, mesmo de uma vírgula, produz outra sequência.

O código fica com o titular. Se houver processo, o perito pede o arquivo guardado, calcula o hash de novo e compara com o do certificado (INPI, [2020]). Quando os dois coincidem, está provado que o arquivo não mudou desde o registro. Se o arquivo original se perdeu ou foi editado, o certificado perde quase toda a utilidade.

TAB|O que o certificado prova e o que fica para outra prova|elaboração própria, com base em Brasil (1998), INPI (2026a) e INPI ([2020])
| Dúvida em uma disputa | O certificado responde? | O que completa a prova |
| O arquivo existia naquela data? | Sim, pelo hash | Cópia original intacta |
| Quem declarou ser o titular? | Sim | Contratos com quem programou |
| Quem escreveu o código de fato? | Só indica | Histórico de versões e perícia |
| O concorrente copiou? | Não | Comparação dos dois códigos |
| O programa é novo ou original? | Não | Perícia |

A Tabela 1 explica por que o registro pode cair. No caso Bionexo contra GTPLAN, a Justiça Federal da 2ª Região anulou um registro já concedido, depois que a perícia comparou milhões de linhas e descontou as semelhanças que vinham das ferramentas comuns aos dois programas (Andrade; Navegantes, [s. d.]). O relato é dos advogados da vencedora. Ele mostra o limite do certificado: quem copia também consegue registrar.

## A conta de três versões
A empresa de logística lança uma versão grande por ano. Registrar as três primeiras custa 3 × R$ 210 = R$ 630, mais o certificado digital, se ainda não tiver um. Cada versão nova pode ter seu próprio registro (INPI, [2026]). Os R$ 180 mil são hipótese nossa, para demonstração.

Divida um valor pelo outro: 630 ÷ 180.000 = 0,35%. Esse é o ponto de equilíbrio. O registro se paga se reduzir em pelo menos 0,35 ponto percentual a chance de perder o investimento por falta de prova da data. Para um programa que circula fora da empresa, a condição é fácil de cumprir. Para uma planilha automatizada que só o financeiro usa, o ganho é pequeno, porque quase ninguém terá interesse em disputá-la.

Mude a premissa do tempo. Se o sistema recebe alterações toda semana, registrar cada uma custaria 52 × 210 = R$ 10.920 por ano. Aí compensa registrar os marcos, isto é, a versão mostrada a cliente grande, a entregue a investidor e a que ganhou função nova, e deixar o dia a dia para o histórico do repositório.

GRAF|Gráfico 1 – Os pedidos quase dobraram em um ano|Pedidos de registro de programa de computador, de janeiro a novembro de cada ano, em unidades|INPI (2026b)
: 2021 = 2911 | 2.911
: 2022 = 3331 | 3.331
: 2023 = 3713 | 3.713
: 2024 = 4695 | 4.695
: 2025 = 6209 | 6.209
: 2026 = 11747 | 11.747 | *

O Gráfico 1 mostra alta de 89,2% entre 2025 e 2026. Pessoas físicas responderam por 36% dos pedidos de 2026 (INPI, 2026b). O número mede a procura pelo certificado e nada diz sobre quem ganha processo.

AD

## Sem registro também se ganha, com mais trabalho
Em novembro de 2026, o tribunal mineiro noticiou a condenação de um líder de tecnologia que vendeu por fora um sistema de gestão feito para a empregadora. A empresa havia investido cerca de R$ 850 mil e não tinha registro. Ganhou o repasse de metade do lucro líquido das vendas (TJMG, 2026). O que sustentou o caso foi a prova do vínculo e do investimento.

O Superior Tribunal de Justiça (STJ) também tem decidido por comparação técnica. Em março de 2026, um acórdão manteve indenização calculada pelo valor das licenças com acréscimo de 30% (Nascimento, 2026). O autor do texto que reuniu essas decisões aponta o mesmo padrão: a perícia entre códigos pesa mais do que o papel.

A titularidade é o ponto em que as empresas mais tropeçam. Quando o programa é feito por empregado ou prestador contratado para isso, os direitos pertencem à empresa, salvo acordo diferente (Brasil, 1998, art. 4º). Com um freelancer contratado por mensagem, sem descrição do serviço, essa ligação fica discutível. O certificado em nome da empresa não corrige um contrato que falta. Veja o que precisa constar em [contrato de prestação de serviços](/artigos/contrato-de-prestacao-de-servicos-modelo-e-clausulas/) e, para o time interno, em [contrato de trabalho e IA](/artigos/contrato-de-trabalho-e-ia-quem-e-dono-do-resultado/).

## Nos Estados Unidos, o registro abre a porta do processo
Lá a proteção também nasce com a criação, mas quem quer processar precisa antes ter a obra registrada. A Suprema Corte decidiu em 2019, por unanimidade, que protocolar o pedido não basta: o órgão tem de ter concluído o registro (Estados Unidos, 2019). Depois disso, a cobrança alcança o que ocorreu antes e depois.

No Brasil essa exigência não existe. A comparação interessa a quem vende para lá. O certificado do INPI é reconhecido nos países da Convenção de Berna, um grupo de 176 além do Brasil (INPI, [2026]), só que as regras de processo são as de cada lugar. Quem tem cliente americano deve tratar o registro de lá como item do contrato.

## Registre a versão que sai de casa
O registro compensa quando o programa vai a clientes, a sócios ou a investidores, e custa pouco perto do que foi gasto para criá-lo. Ele prova data, conteúdo e declaração de titularidade. Autoria e cópia continuam dependendo de contrato, histórico e perícia.

Antes da próxima entrega, separe o arquivo da versão, calcule o hash, guarde duas cópias em lugares diferentes e confira se todos os que programaram assinaram contrato com objeto claro. Se o código usa componentes de terceiros, leia antes sobre [software livre no produto da empresa](/artigos/software-livre-no-produto-da-empresa-licenca-gpl/). O nome do programa segue outro caminho, o do [registro de marca](/artigos/registro-de-marca-no-inpi-passo-a-passo/).
''',
    refs=["ANDRADE, G. P.; NAVEGANTES, A. M. **Bionexo vence GTPLAN em leading case da área de programas de computador**. Análise, [s. d.]. Texto dos advogados da autora da ação. Disponível em: <https://analise.com/opiniao/22855>. Acesso em: 31 dez. 2026.",
        "BRASIL. **Lei nº 9.609, de 19 de fevereiro de 1998**. Proteção da propriedade intelectual de programa de computador. Texto atualizado. Brasília, DF: Presidência da República, 1998. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l9609.htm>. Acesso em: 31 dez. 2026.",
        "ESTADOS UNIDOS. Supreme Court. **Fourth Estate Public Benefit Corp. v. Wall-Street.com, LLC**, nº 17-571. Washington, DC, 4 mar. 2019. Disponível em: <https://www.law.cornell.edu/supremecourt/text/17-571>. Acesso em: 31 dez. 2026.",
        "INPI. INSTITUTO NACIONAL DA PROPRIEDADE INDUSTRIAL. **Anuário estatístico de propriedade industrial 2025**. Rio de Janeiro, 2026c. Disponível em: <https://www.gov.br/inpi/pt-br/inpi-data/relatorios/anuario-estatistico-pi-2025.pdf>. Acesso em: 31 dez. 2026.",
        "INPI. INSTITUTO NACIONAL DA PROPRIEDADE INDUSTRIAL. **Boletim mensal de propriedade industrial**: resultados de novembro de 2026. Rio de Janeiro, 9 dez. 2026b. Disponível em: <https://www.gov.br/inpi/pt-br/central-de-conteudo/estatisticas/arquivos/publicacoes/boletim-mensal-de-pi_resultados-de-novembro2026.pdf>. Acesso em: 31 dez. 2026.",
        "INPI. INSTITUTO NACIONAL DA PROPRIEDADE INDUSTRIAL. **Programa de computador**: mais informações. Rio de Janeiro, [2020]. Disponível em: <https://www.gov.br/inpi/pt-br/servicos/programas-de-computador/guia-completo-de-programa-de-computador>. Acesso em: 31 dez. 2026.",
        "INPI. INSTITUTO NACIONAL DA PROPRIEDADE INDUSTRIAL. **Programas de computador**: guia básico. Rio de Janeiro, [2026]. Disponível em: <https://www.gov.br/inpi/pt-br/servicos/programas-de-computador/guia-basico>. Acesso em: 31 dez. 2026.",
        "INPI. INSTITUTO NACIONAL DA PROPRIEDADE INDUSTRIAL. **Solicitar o registro de programa de computador**. Brasília, DF, 29 jul. 2026a. Disponível em: <https://www.gov.br/pt-br/servicos/solicitar-o-registro-de-programa-de-computador>. Acesso em: 31 dez. 2026.",
        "NASCIMENTO, M. Á. **Plágio de software**. Migalhas, maio 2026. Disponível em: <https://arq.migalhas.com.br/arquivos/2026/5/df14a8224604ac_plagiodesoftware.pdf>. Acesso em: 31 dez. 2026.",
        "PEQUENO, J. G. **A relação entre inteligência artificial e o registro de software no direito brasileiro**. Rio de Janeiro: INPI, [2025]. Disponível em: <https://www.gov.br/inpi/pt-br/servicos/programas-de-computador/ARelaoentreIntelignciaArtificialeoRegistrodeSoftwarenoDireitoBrasileiro.pdf>. Acesso em: 31 dez. 2026.",
        "TJMG. TRIBUNAL DE JUSTIÇA DO ESTADO DE MINAS GERAIS. **Programador é condenado a indenizar empresa por venda de software**. Belo Horizonte, 25 nov. 2026. Disponível em: <https://tjmg.jus.br/portal-tjmg/noticias/programador-e-condenado-a-indenizar-empresa-por-venda-de-software.htm>. Acesso em: 31 dez. 2026."],
    pitch='No exemplo, três registros custam R$ 630 e protegem a prova de um sistema de R$ 180 mil.',
    msg='Olá! Li o artigo sobre registro de software e quero conferir os contratos e o registro do meu programa.',
    chamada='Você envia o contrato de quem programou e a data das versões, e devolvemos a lista do que registrar e do que falta assinar.',
    faq=[
        ('Quanto custa e quanto demora o registro de software no INPI?', 'O pedido eletrônico custa R$ 210, pelo código 730, e não há anuidade: o custo é único para os 50 anos de validade (INPI, 2026a). O guia do INPI fala em até dez dias para a publicação, contados do pedido (INPI, [2026]). Some o certificado digital da ICP-Brasil, se a empresa ainda não usa um para assinar notas ou documentos. A assinatura do gov.br não é aceita. A taxa não volta se o pedido tiver erro, e por isso a conferência de autor, titular e hash vem antes do envio.'),
        ('Preciso entregar o código-fonte ao INPI?', 'Não. O formulário recebe o resumo hash, e o arquivo fica com a empresa. O INPI deixou de guardar a documentação técnica, que antes ia em papel ou em disco (INPI, [2020]). Isso protege o sigilo, mas transfere a responsabilidade: se o arquivo original for perdido ou editado, ninguém consegue refazer aquele hash. Guarde ao menos duas cópias, em meios diferentes, com a data e o nome da versão. Anote também qual algoritmo gerou o resumo, porque o perito vai precisar repetir o cálculo.'),
        ('Posso registrar um programa feito com ajuda de inteligência artificial?', 'Pode, quando existe uma pessoa que criou, e o formulário pede o CPF do autor. O INPI não aceita a ferramenta como autora (Pequeno, [2025]). O que ainda não tem resposta firme é a força da proteção sobre trechos gerados sem intervenção humana. Por isso, guarde o que mostra o trabalho da equipe: a arquitetura desenhada antes, as correções e os testes. Em 2025, 1.372 pedidos indicaram inteligência artificial como tipo de programa (INPI, 2026c), o que é diferente de programa escrito por IA.'),
        ('O registro protege a ideia do aplicativo?', 'Não. A proteção alcança o código, e a semelhança que decorre da função do programa não é infração (Brasil, 1998, art. 6º, III). Um concorrente pode lançar aplicativo com a mesma finalidade, desde que escreva o próprio código. Para o que não está no código, use outros instrumentos: marca para o nome e o logotipo, contrato de confidencialidade para quem conhece o plano e, em casos específicos, patente para o processo técnico novo. Mostrar a ideia sem contrato assinado é o erro mais comum.'),
        ('Quem deve aparecer como titular: eu ou a empresa?', 'Em regra, a empresa que pagou pelo desenvolvimento e vai explorar o programa. Se quem programou foi empregado ou prestador contratado para isso, a lei já atribui os direitos a ela, salvo acordo diferente (Brasil, 1998, art. 4º). Se um sócio escreveu o código antes de a empresa existir, é preciso um contrato de cessão, porque o direito nasceu com ele. O ponto pesa na entrada de investidor e na saída de sócio. Registrar no nome errado obriga a pedir a transferência depois.'),
    ],
    fontes=[],
    leia=['contrato-de-trabalho-e-ia-quem-e-dono-do-resultado', 'software-livre-no-produto-da-empresa-licenca-gpl', 'registro-de-marca-no-inpi-passo-a-passo'],
    casos=[
        ('Contratei um programador por mensagem', 'O sistema está pronto, e o combinado ficou no aplicativo de conversa. Regularizamos com um contrato de cessão que descreve o programa, as versões e o preço, antes de registrar.', 'Olá! Li o artigo sobre registro de software. Contratei um programador sem contrato e quero regularizar a titularidade.'),
        ('Vou receber um investidor', 'Ele vai pedir prova de que o código é da empresa. Montamos a pasta com contratos, registro da versão atual e lista de componentes de terceiros.', 'Olá! Li o artigo sobre registro de software. Vou receber um investidor e preciso organizar a prova de titularidade.'),
        ('Um concorrente lançou sistema igual ao meu', 'Igual na tela não significa igual no código. Verificamos o que pode ser provado, preservamos os arquivos e avaliamos notificação ou pedido de perícia.', 'Olá! Li o artigo sobre registro de software. Um concorrente lançou um sistema muito parecido com o meu.'),
    ],
    venda={'h': 'R$ 180 mil em sistema pedem prova de quem é o dono', 'abre': 'No exemplo, a empresa gastou R$ 180 mil, e um sócio que saiu levou o conhecimento do código. O certificado custa pouco, mas não resolve sozinho: sem contrato com quem programou, a titularidade continua aberta. Nós cuidamos das duas pontas:', 'faz': ['conferimos os contratos de empregados, sócios e prestadores que escreveram o código;', 'redigimos a cessão que falta e a cláusula para os próximos trabalhos;', 'preparamos o pedido no INPI e a rotina de guarda dos arquivos.'], 'manda': 'Você envia o contrato de quem programou e a data das versões, e devolvemos a lista do que registrar e do que falta assinar.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre registro de software e quero conferir os contratos e o registro do meu programa.'},
)
TEMA = 'marca-software-e-dados'
OUTROS_TEMAS = []
SUBTEMA = 'ia-e-software'
AREA = 'marcas-e-propriedade-intelectual'
ANCORA = 'Registro de software no INPI e o que ele prova'
CONVITE = ('Seu sistema foi feito por terceiros? Envie o contrato, e mostramos se ele é mesmo da empresa.', None)
CAPA = ("contratos", lambda c: f'{c.doc(200, 160, 240, 330, 7)}{c.arrow(480, 330, 600, 330)}{c.doc(650, 160, 240, 330, 4)}{c._check(890, 450, 56)}')
