# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='dados-de-socios-e-cnpj-sao-protegidos-pela-lgpd',
    data='2027-02-08',
    chip=('contratos', 'LGPD'),
    crumb='Dados de sócios e CNPJ',
    title='Dados de sócios e CNPJ são protegidos pela LGPD?',
    h1='Dados de sócios e de empresas: onde termina o CNPJ e começa a pessoa protegida pela LGPD',
    desc='CNPJ e razão social ficam fora da LGPD. Nome, CPF e celular do sócio ficam dentro, mesmo publicados. Veja o limite em cada campo do seu cadastro.',
    alt='Prédio de empresa, pessoa e linha que separa os dois',
    llms='Dados de sócios e CNPJ na LGPD (arts. 5º e 7º): o que é dado da empresa e o que é dado da pessoa, quadro por campo, MEI e nome empresarial, conta da máscara do CPF (1.000 candidatos), REsp 2.115.461 do STJ, casos europeus C-710/23 e Manni, uso de dado público em prospecção entre empresas.',
    curta='CNPJ, razão social, endereço da sede e capital são dados da empresa, e a LGPD não os protege. Nome, CPF, celular, e-mail nominal e assinatura do sócio são dados da pessoa, inclusive quando estão na junta comercial ou no site da Receita. O uso é permitido quando combina com a finalidade que tornou o dado público ou tem propósito legítimo próprio.',
    corpo='''
## A planilha tinha 3.000 empresas e 3.000 pessoas
Uma distribuidora comprou de um site de consulta uma planilha com 3.000 clientes em potencial. As colunas pareciam empresariais: CNPJ, razão social, atividade, endereço, sócio-administrador, CPF com asteriscos, celular e e-mail. O comercial entendeu que era tudo “dado de empresa”. No segundo dia, um dentista reclamou: o celular é o dele, usado para falar com os filhos.

Quem tem razão? Os dois, cada um em uma parte da mesma linha. Saber onde passa a divisa interessa a quem vende para empresas, cadastra fornecedor, faz contrato ou publica quadro de sócios.

## A lei protege gente
A Lei Geral de Proteção de Dados (LGPD) define dado pessoal como informação sobre pessoa natural identificada ou identificável, e titular como a pessoa natural a quem ele se refere (Brasil, 2018, art. 5º). Pessoa jurídica fica fora. O faturamento da distribuidora pode ser segredo comercial, protegido por contrato e por outras leis, sem ser dado pessoal.

A sociedade, porém, sempre tem alguém dentro. O sócio não perde a condição de pessoa quando assina o contrato social. A própria Receita Federal trata nome, CPF e participação no quadro societário como dados pessoais, usados por obrigação legal (Receita Federal, 2026).

TAB|Cada campo do cadastro, de que lado fica|elaboração própria, com base em Brasil (2018, art. 5º) e Receita Federal (2026)
| Campo | De quem é | A LGPD se aplica? |
| CNPJ, razão social, atividade, capital | Empresa | Não |
| contato@empresa e telefone da central | Empresa | Não |
| Razão social com nome de pessoa, de empresário individual ou MEI | Os dois | Sim, na parte que revela a pessoa |
| Nome, CPF e assinatura do sócio | Pessoa | Sim |
| joao.silva@empresa e celular do comprador | Pessoa | Sim |
| Sede que é a casa do sócio | Os dois | Sim, na dúvida |
| Nota de crédito da empresa | Empresa | Não, salvo se misturar o sócio |

## O caso de 13,8 milhões de empresas com um só rosto
A linha do meio da Tabela 1 é a maior do país.

GRAF|Gráfico 1 – Na maioria dos pequenos negócios, empresa e pessoa se confundem|Pequenos negócios com CNPJ ativo no 3º trimestre de 2026, em %|Sebrae (2026)
: MEI = 56 | 56% | *
: Demais pequenos negócios = 44 | 44%

São 24,6 milhões de pequenos negócios ativos, e 56% deles são MEI, o microempreendedor individual (Sebrae, 2026). A conta dá perto de 13,8 milhões de CNPJs que correspondem a uma única pessoa. Até dezembro de 2022, o nome empresarial do MEI trazia o CPF inteiro. O governo passou a usar os oito primeiros dígitos do CNPJ, e um dos motivos foi a LGPD (Jornal Contábil, 2023). Quem ainda guarda cadastro antigo de MEI pode ter o CPF escondido dentro da razão social.

## O asterisco esconde menos do que parece
Os dados abertos do CNPJ mostram o CPF do sócio sem os três primeiros dígitos e sem os dois últimos (CNPJá, 2026). A máscara vem de uma prática antiga da administração federal (Controladoria-Geral da União, 2019). Restam seis algarismos no meio. Quantos CPFs cabem ali?

Os dois últimos dígitos são calculados a partir dos nove anteriores. Sobram três desconhecidos, de 000 a 999: mil candidatos. Com o nome ao lado, a lista encolhe mais. Suponha 2.000 pessoas com o mesmo nome no país e números espalhados por igual entre um milhão de combinações visíveis. A expectativa de haver outro homônimo com os mesmos seis algarismos é de 2.000 ÷ 1.000.000, ou 0,002.

TAB|O que a máscara protege|elaboração própria. Cálculo sobre CPF com seis dígitos visíveis e nome completo, com 2.000 homônimos por hipótese.
| Pergunta | Resultado |
| Quantos CPFs combinam com os seis dígitos | 1.000 |
| Outros homônimos esperados com os mesmos dígitos | 0,002 |
| A máscara impede ler o número inteiro? | Sim |
| A máscara impede saber quem é? | Não |

A Tabela 2 responde ao vendedor que diz “o CPF está mascarado, então não é dado pessoal”. Nome e máscara, juntos, apontam para uma pessoa quase com certeza. Se a planilha tirasse o nome e deixasse só a razão social, o quadro mudaria.

## Estar publicado autoriza parte do uso
Qualquer pessoa pode consultar os atos da junta comercial, sem explicar o motivo (Brasil, 1994, art. 29). A LGPD convive com isso e impõe três condições ao dado acessível ao público: respeitar a finalidade, a boa-fé e o interesse público que justificaram a divulgação. O uso para outro fim exige propósito legítimo e específico e respeito aos direitos do titular (Brasil, 2018, art. 7º, §§ 3º e 7º).

Conferir na junta quem assina pela empresa antes de fechar o contrato está no centro dessa finalidade. Oferecer produto da distribuidora pelo telefone comercial da empresa costuma ser defensável, com identificação e saída fácil. Mandar oferta de plano funerário ao celular do dentista, porque ele é sócio de clínica, foge de tudo o que levou aquele nome ao registro.

O Superior Tribunal de Justiça já cobrou caro pelo atalho. Em 2024, a Terceira Turma condenou a Serasa a pagar R$ 11 mil a uma consumidora por disponibilizar a terceiros, sem autorização, dados cadastrais e de pagamento dela (Superior Tribunal de Justiça, 2024). O caso é de consumidor, com lei própria do cadastro positivo. A discussão sobre dado não sensível continua no Tema 1.404, com julgamento adiado em outubro de 2026 (Brasil em Folhas, 2026).

AD

## Na Europa, a assinatura do diretor também conta
Em abril de 2025, o Tribunal de Justiça da União Europeia decidiu que nome, assinatura e contato de quem representa uma empresa são dados pessoais. O contexto profissional não muda isso (MTR Legal, 2025). Em 2017, o mesmo tribunal tinha negado a um administrador italiano, Salvatore Manni, o direito de sair do registro de empresas por causa de uma falência antiga: a publicidade protege quem contrata, e só em situação excepcional, depois de muito tempo, cabe limitar o acesso (Columbia Global Freedom of Expression, 2017).

As duas decisões se completam. O dado do sócio é pessoal e continua público. No Brasil, o caminho é parecido no texto da lei, mas falta decisão que trate da prospecção entre empresas com a mesma clareza. Quem trabalha nessa faixa deve registrar por que o contato faz sentido.

## Separe as colunas antes da próxima ligação
1. Parta a planilha em duas: dados da empresa e dados de pessoas.
2. Na segunda, apague o que a venda não usa. CPF do sócio serve para contrato, e não para abordagem.
3. Prefira o canal da empresa. Celular só quando for divulgado como contato comercial.
4. Diga na primeira frase quem é, de onde tirou o contato e como sair da lista.
5. Nos MEIs antigos, procure os onze números dentro da razão social e retire.
6. No contrato, peça do representante só o necessário para identificá-lo e provar o poder de assinar.

Se a planilha veio de terceiros, a origem é o próximo ponto a verificar: veja as perguntas em [comprar lista de contatos](/artigos/comprar-lista-de-contatos-lgpd-risco/). E se um sócio pedir para saber o que a sua empresa guarda sobre ele, o prazo está em [como responder em 15 dias](/artigos/pedido-do-titular-lgpd-como-responder-em-15-dias/).
''',
    refs=["BRASIL. **Lei nº 8.934, de 18 de novembro de 1994**. Registro público de empresas mercantis. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l8934.htm>. Acesso em: 31 dez. 2026.","BRASIL. **Lei nº 13.709, de 14 de agosto de 2018**. Lei Geral de Proteção de Dados Pessoais. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>. Acesso em: 31 dez. 2026.","BRASIL EM FOLHAS. **STJ adia julgamento sobre venda de dados de consumidores** (Tema 1.404). Out. 2026. Disponível em: <https://www.brasilemfolhas.com.br/2026/10/stj-adia-julgamento-sobre-venda-de-dados-de-consumidores/>. Acesso em: 31 dez. 2026.","CNPJÁ. **Glossário**: CPF mascarado e quadro de sócios. [S. l.], 2026. Disponível em: <https://cnpja.com/docs/glossary>. Acesso em: 31 dez. 2026.","COLUMBIA GLOBAL FREEDOM OF EXPRESSION. **Camera di Commercio di Lecce v. Salvatore Manni** (C-398/15, 9 mar. 2017). Nova York, [2017]. Disponível em: <https://globalfreedomofexpression.columbia.edu/cases/camera-di-commercio-industria-artigianato-e-agricoltura-di-lecce-v-salvatore-manni/>. Acesso em: 31 dez. 2026.","CONTROLADORIA-GERAL DA UNIÃO. **Nota Técnica nº 1.778/2019**: divulgação de CPF em cadastros de sanções. Brasília, DF, 2019. Disponível em: <https://repositorio.cgu.gov.br/bitstream/1/44436/11/Nota_Tecnica_1778_2019.pdf>. Acesso em: 31 dez. 2026.","JORNAL CONTÁBIL. **CNPJ MEI não conterá mais o número do CPF**. 11 jan. 2023. Disponível em: <https://jornalcontabil.com.br/noticia/cnpj-mei-nao-contera-mais-o-numero-do-cpf/>. Acesso em: 31 dez. 2026.","MTR LEGAL. **Personal data also protected in the professional context** (C-710/23, 3 abr. 2025). Colônia, 2025. Disponível em: <https://www.mtrlegal.com/en/cjeu-strengthens-data-protection-in-the-professional-context>. Acesso em: 31 dez. 2026.","RECEITA FEDERAL. **Cadastro Nacional da Pessoa Jurídica (CNPJ)**: tratamento de dados pessoais. Brasília, DF, [2026]. Disponível em: <https://www.gov.br/pt-br/lgpd/cadastro-de-pessoas-juricias-cnpj>. Acesso em: 31 dez. 2026.","SEBRAE. **Número de pequenos negócios em atividade no Brasil cresce e alcança 24,6 milhões**. Agência Sebrae, 18 dez. 2026. Disponível em: <https://agenciasebrae.com.br/dados/numero-de-pequenos-negocios-em-atividade-no-brasil-cresce-e-alcanca-246-milhoes/>. Acesso em: 31 dez. 2026.","SUPERIOR TRIBUNAL DE JUSTIÇA. **Recurso Especial nº 2.115.461/SP**. Terceira Turma. Relatora: Ministra Nancy Andrighi. Brasília, DF, 8 out. 2024. Disponível em: <https://www.conjur.com.br/wp-content/uploads/2024/10/STJ_202304537984_tipo_integra_275287318.pdf>. Acesso em: 31 dez. 2026."],
    pitch='O CPF com asteriscos deixa mil números possíveis. Com o nome ao lado, sobra uma pessoa.',
    msg='Olá! Li o artigo sobre dados de sócios e CNPJ e quero revisar o cadastro de clientes e fornecedores da minha empresa.',
    chamada='Você envia só os títulos das colunas do seu cadastro, e devolvemos o que é da empresa, o que é da pessoa e o que apagar.',
    faq=[
        ('Posso publicar a lista de sócios de um cliente?', 'O quadro societário é público na junta e nos dados abertos da Receita, o que não libera qualquer publicação. O uso precisa respeitar a finalidade que justificou a divulgação ou ter propósito legítimo e específico (Brasil, 2018, art. 7º, §§ 3º e 7º). Citar o administrador em um contrato, em uma ata ou em uma diligência faz sentido. Montar página com nome, patrimônio estimado e celular de sócios para atrair visitas é outra coisa. Antes de publicar, pergunte o que o leitor ganha com o nome da pessoa e se a informação da empresa bastaria.'),
        ('O e-mail corporativo do comprador é dado pessoal?', 'Quando traz o nome da pessoa, como joao.silva@empresa, sim, porque identifica alguém. O endereço geral, como compras@empresa, em regra não. A diferença muda o cuidado, e não a possibilidade de vender. A oferta profissional ao comprador, ligada à função dele, pode se apoiar no legítimo interesse, com identificação, assunto coerente e saída em cada mensagem (Brasil, 2018, arts. 7º, IX, e 10). Se ele deixar o cargo, o contato perde a razão de estar na lista. Prefira o endereço geral no primeiro contato e peça a indicação da pessoa certa.'),
        ('Preciso de consentimento do sócio para fazer um contrato?', 'Não. A execução do contrato e os atos que o preparam são fundamento próprio (Brasil, 2018, art. 7º, V), e conferir quem tem poder para assinar faz parte disso. Peça o contrato social, o documento de quem assina e, se houver fiança ou aval, os dados que ela exigir. Evite coletar estado civil, endereço residencial e filiação quando não houver uso, como em fornecimento simples sem fiador. O aviso de privacidade deve dizer que a empresa trata dados de representantes, por quanto tempo guarda e a quem o sócio pode pedir informação.'),
        ('A dívida da empresa pode aparecer ligada ao nome do sócio?', 'A dívida é da pessoa jurídica, e o sócio responde nos casos previstos em lei ou quando assinou como fiador. Um cadastro que apresenta o sócio como devedor de obrigação que é só da empresa passa a tratar um dado pessoal, e errado. A LGPD exige qualidade: exatidão, clareza e atualização (Brasil, 2018, art. 6º, V). Se o seu nome aparece assim, peça a correção por escrito ao responsável pelo cadastro e guarde a data. Se é a sua empresa que cobra, mantenha separados o CNPJ devedor, o fiador e o simples contato.'),
    ],
    fontes=[],
    leia=['comprar-lista-de-contatos-lgpd-risco','pedido-do-titular-lgpd-como-responder-em-15-dias','lgpd-fornecedor-contrato-quem-responde-vazamento'],
    casos=[
        ('Vendo para empresas e uso lista de sócios', 'O CNPJ é livre, e o celular do sócio não. Separamos as colunas, escolhemos o canal da abordagem e escrevemos a primeira frase com origem e saída.', 'Olá! Li o artigo sobre dados de sócios. Vendo para empresas e quero ajustar a lista e a abordagem comercial.'),
        ('Meu celular aparece em sites de consulta', 'O registro é público, e o uso tem limite. Identificamos quem publicou, qual foi a origem e que pedido cabe: correção, retirada do contato ou informação.', 'Olá! Li o artigo sobre dados de sócios. Meus contatos aparecem em sites de consulta e quero pedir a retirada.'),
        ('Tenho cadastro grande de fornecedores', 'O arquivo mistura empresa, representante e MEI com CPF na razão social. Definimos o que fica em cada campo e por quanto tempo.', 'Olá! Li o artigo sobre dados de sócios e CNPJ. Quero limpar o cadastro de fornecedores da minha empresa.'),
    ],
    venda={'h':'13,8 milhões de CNPJs têm uma pessoa atrás de cada número','abre':'Tratar tudo como dado de empresa expõe quem vende, e tratar tudo como dado pessoal trava a venda. A divisa passa por dentro de cada linha do cadastro, e nós a traçamos com você, coluna por coluna:','faz':['o quadro de campos do seu sistema, com o dono de cada dado e o prazo;','o roteiro de abordagem entre empresas, com origem do contato e saída;','as cláusulas de dados de representantes nos seus contratos.'],'manda':'Você envia só os títulos das colunas do cadastro, e devolvemos o que é da empresa, o que é da pessoa e o que apagar.','prazo':None,'msg':'Olá! Li o artigo sobre dados de sócios e CNPJ e quero separar o cadastro da minha empresa.'},
)
TEMA = 'marca-software-e-dados'
OUTROS_TEMAS = ['clientes-e-responsabilidade']
SUBTEMA = 'dados-e-lgpd'
AREA = 'lgpd-e-compliance'
ANCORA = 'CNPJ ou pessoa: o limite em cada campo'
CONVITE = ('Seu cadastro mistura CNPJ, CPF e celular de sócio? Envie só os títulos das colunas, e separamos.', None)
CAPA = ("contratos", lambda c: f'{c.store(180, 200, 1.3)}{c.doc(560, 150, 240, 330, 6)}{c._pessoa(960, 290, 1.2)}')
