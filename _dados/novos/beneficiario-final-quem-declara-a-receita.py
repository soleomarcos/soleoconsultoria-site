# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='beneficiario-final-quem-declara-a-receita',
    data='2027-02-17',
    chip=('consult', 'Societário'),
    crumb='Beneficiário final',
    title='Beneficiário final na Receita: quem declara e até quando',
    h1='Beneficiário final: que empresa precisa informar à Receita, quem entra na lista e o que acontece com quem não entrega',
    desc='LTDA com outra empresa como sócia já precisa informar o beneficiário final, com qualquer faturamento. Veja prazos, a conta dos 25% e a sanção.',
    alt='Empresa no centro ligada a pessoas com percentuais diferentes',
    llms='beneficiário final no CNPJ (IN RFB 2.119/2022, alterada pela IN RFB 2.290/2025): formulário e-BEF, quem está obrigado desde 2026, 2027 e 2028, dispensas, critério de mais de 25%, cálculo da participação indireta, prazo de 30 dias e atualização anual, suspensão do CNPJ e multa, comparação com o registro britânico e estudo de Findley, Nielson e Sharman.',
    curta='declara quem tem outra empresa no quadro de sócios, com qualquer faturamento, e, desde 1º de janeiro de 2027, toda limitada que faturou mais de R$ 78 milhões no ano anterior. Em 2028 entram as que passam de R$ 4,8 milhões. Quem não informa pode ter o CNPJ suspenso, sem movimentar conta nem tirar certidão, depois de uma intimação com 30 dias para regularizar.',
    corpo='''
## A pergunta que o CNPJ passou a fazer
O contrato social diz quem são os sócios. Quando um dos sócios é outra empresa, ele não diz quem manda de verdade. A Receita Federal quer esse nome: a pessoa física que, no fim da corrente, é dona ou decide. Ela se chama **beneficiário final**.

Desde 2026, a informação é prestada em um formulário próprio, o e-BEF, dentro do portal de serviços da Receita (Brasil, 2025). Muita empresa pequena com uma [holding familiar](/artigos/holding-familiar-o-que-e-como-funciona/) como sócia não sabe que já está na lista. Três perguntas resolvem quase todos os casos: a minha empresa declara? Quem entra? Em que prazo?

## Quem declara, e desde quando
TAB|Obrigação de informar o beneficiário final, por tipo de empresa|elaboração própria, com base no Manual do e-BEF, versão 2.0 (Receita Federal, 2026).
| Empresa | Situação |
| Limitada com outra empresa no quadro de sócios, qualquer faturamento | Obrigada desde 2026 |
| S.A. fechada | Obrigada desde 2026 |
| Limitada só com pessoas físicas, acima de R$ 78 milhões no ano anterior | Obrigada desde 1º de janeiro de 2027 |
| Limitada só com pessoas físicas, acima de R$ 4,8 milhões e até R$ 78 milhões | A partir de 1º de janeiro de 2028 |
| Limitada só com pessoas físicas, até R$ 4,8 milhões | Dispensada |
| MEI, empresário individual e limitada de um só sócio | Dispensados |
| Associação e fundação que recebem dinheiro público | Obrigadas desde 1º de janeiro de 2027 |

A primeira linha é a armadilha. Uma padaria que fatura R$ 600 mil por ano, com um casal de sócios, está dispensada. A mesma padaria, com a holding da família no lugar do casal, está obrigada. O faturamento não importa nesse caso.

Dispensada também precisa guardar documento: a empresa deve ter em arquivo a prova de que se encaixa na dispensa.

## A conta dos 25%
É beneficiário final a pessoa física que tem **mais de 25%** do capital ou dos votos, direta ou indiretamente. Também é quem manda nas decisões e pode eleger a maioria dos administradores, mesmo com menos (Receita Federal, 2026). Se ninguém se encaixar, informam-se os administradores.

Direta é fácil de ver. A indireta pede multiplicação. Vamos a uma transportadora com três sócios no papel:

- a Holding Serra, com 70%;
- João, com 10%;
- Davi, com 20%.

E a Holding Serra pertence a Marina (40%), João (30%) e Carla (30%). Multiplique a parte de cada um na holding pelos 70% que ela tem na transportadora:

- **Marina:** 40% × 70% = 28%.
- **João:** 30% × 70% = 21%, mais os 10% diretos = 31%.
- **Carla:** 30% × 70% = 21%.
- **Davi:** 20% diretos.

GRAF|Gráfico 1 – Dois dos quatro passam do limite de 25%|Participação total na transportadora, direta e indireta, em %|cálculo próprio, com o critério do Manual do e-BEF (Receita Federal, 2026)
: João = 31 | 31% (declara) | *
: Marina = 28 | 28% (declara) | *
: Carla = 21 | 21% (fica fora)
: Davi = 20 | 20% (fica fora)

João e Carla têm a mesma fatia da holding. Só ele entra na lista, por causa dos 10% que tem por fora. É o tipo de detalhe que escapa a quem olha apenas um contrato social de cada vez.

A conta muda se houver acordo entre sócios. Se Carla e Davi votam sempre juntos, por contrato, e com isso elegem os administradores, podem entrar pelo critério do controle. Leia o [acordo de sócios](/artigos/acordo-de-socios-o-que-incluir/) antes de preencher. E 25% exatos não bastam: a norma diz “mais de”.

AD

## O prazo que quase ninguém conta
O formulário tem três relógios (Receita Federal, 2026):

- **30 dias** da inscrição no CNPJ, para empresa nova;
- **30 dias** de qualquer mudança nos beneficiários ou da data em que a empresa dispensada passou a ser obrigada;
- **31 de dezembro** de cada ano, para confirmar os dados quando nada mudou.

O segundo relógio é o que pega. Vendeu quotas, entrou um herdeiro, a holding comprou a parte de alguém: começam 30 dias, mesmo que a [alteração do contrato](/artigos/alteracao-do-contrato-social-prazo-e-registro/) ainda esteja na Junta. E a limitada que fechou 2026 acima de R$ 78 milhões passou à condição de obrigada na virada do ano. Se ainda não entregou, trate como atraso e regularize antes da intimação.

## Como preencher sem travar no meio
Separe antes os contratos sociais de todas as empresas da corrente, o CPF e os dados de cada pessoa e a conta das participações. Depois, três pontos práticos:

- o acesso é pela conta gov.br da pessoa que representa a empresa, de nível prata ou superior. O certificado digital do CNPJ não abre o formulário;
- cada beneficiário brasileiro recebe uma indicação e confirma por código enviado ao celular. Sem a última confirmação, a entrega não se completa;
- os documentos que sustentam a declaração ficam guardados por cinco anos, pelo menos.

O segundo ponto atrasa mais do que parece. Um sócio que mora fora, trocou de número ou não tem conta prata segura a entrega de todos. Resolva isso antes de abrir o formulário.

## O que acontece com quem não entrega
A Receita intima e dá 30 dias. Sem resposta, **suspende o CNPJ**. A empresa fica sem movimentar conta, aplicar, tomar empréstimo e emitir certidão de regularidade (Receita Federal, 2026). Para quem vende a prefeitura ou depende de capital de giro, equivale a parar.

Há ainda multa por atraso: R$ 500 por mês para empresas do Simples ou do lucro presumido e R$ 1,5 mil para as demais, pela metade se a entrega vier antes de qualquer cobrança (Brasil, 2001, art. 57). Informar nome falso pode configurar crime de falsidade ideológica. Trocar o dono real por um parente no formulário sai bem mais caro do que o imposto que alguém imaginava evitar.

## Por que os países pedem esse nome
Três pesquisadores criaram consultores fictícios e pediram, por e-mail, a abertura de empresas sem dono aparente. Foram 7.456 mensagens a 3.771 firmas em 180 países. Entre as que responderam, 48% não exigiram identificação adequada, e 22% não pediram documento algum (Findley; Nielson; Sharman, [2014]). As regras já existiam. Faltava quem conferisse.

O Reino Unido criou um registro parecido em 2016, com o mesmo corte de 25%. Três anos depois, o governo perguntou a 500 empresas quanto custou cumprir: metade gastou até £125, e a média foi de £287, puxada por grupos com estrutura complicada (Reino Unido, 2019). O padrão se repete aqui. Empresa simples resolve em uma tarde. Corrente com holding, fundo e sócio no exterior precisa de tempo.

Uma diferença importa a quem se preocupa com exposição: o registro britânico pode ser consultado por qualquer pessoa. O formulário brasileiro é uma declaração à Receita, e não localizamos consulta pública aos nomes.

## Três passos para esta semana
Abra o cartão do CNPJ e o quadro de sócios. Há alguma empresa na lista? Se houver, a sua declara, e a primeira entrega provavelmente já venceu. Não há? Compare o faturamento de 2026 com os R$ 78 milhões e os R$ 4,8 milhões da tabela.

Depois desenhe a corrente até chegar em pessoas e faça a multiplicação. Por fim, confira se todos têm conta gov.br de nível prata. Uma análise de junho de 2026 traz o mesmo cronograma (Teixeira Fortes Advogados, 2026), e até o fim de dezembro não encontramos adiamento. Como a Receita já mudou essas regras em 2025, vale abrir o manual mais recente no dia de preencher.
''',
    graficos=[],
    refs=["BRASIL. **Medida Provisória nº 2.158-35, de 24 de agosto de 2001**. Altera a legislação tributária federal. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/mpv/2158-35.htm>. Acesso em: 1 jan. 2027.","BRASIL. Receita Federal. **Instrução Normativa RFB nº 2.290, de 30 de outubro de 2025**. Altera a Instrução Normativa RFB nº 2.119/2022 e institui o formulário digital de beneficiários finais. Reproduzida em LegisWeb. Disponível em: <https://www.legisweb.com.br/legislacao/?id=485699>. Acesso em: 1 jan. 2027.","FINDLEY, M.; NIELSON, D.; SHARMAN, J. C. **The truth behind anonymous shell companies**. EGAP Policy Brief 14. Berkeley: Evidence in Governance and Politics, [2014]. Disponível em: <https://egap.org/resource/brief-14-the-truth-behind-anonymous-shell-companies/>. Acesso em: 1 jan. 2027.","RECEITA FEDERAL. **Manual do Formulário Digital de Beneficiários Finais (e-BEF)**: versão 2.0. Brasília, DF, 6 abr. 2026. Disponível em: <https://www.gov.br/receitafederal/pt-br/assuntos/orientacao-tributaria/cadastros/cnpj/Manual_eBEF_V02_rev060426.pdf>. Acesso em: 1 jan. 2027.","REINO UNIDO. Department for Business, Energy and Industrial Strategy. **Review of the implementation of the PSC register**. Londres, mar. 2019. Disponível em: <https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/822823/review-implementation-psc-register.pdf>. Acesso em: 1 jan. 2027.","TEIXEIRA FORTES ADVOGADOS. **Empresas devem informar beneficiário final**. São Paulo, 19 jun. 2026. Disponível em: <https://www.fortes.adv.br/2026/06/19/empresas-devem-informar-beneficiario-final/>. Acesso em: 1 jan. 2027."],
    pitch='CNPJ suspenso para conta, crédito e certidão. Nós fazemos a conta das participações e conferimos a entrega.',
    msg='Olá! Li o artigo sobre beneficiário final e quero saber se a minha empresa precisa declarar.',
    chamada='Você envia os contratos sociais das empresas da corrente, e recebe a lista de quem entra, a conta e o prazo.',
    faq=[
        ('Empresa do Simples Nacional precisa declarar beneficiário final?', 'Na maioria dos casos, não. A limitada que faturou até R$ 4,8 milhões no ano anterior e só tem pessoas físicas como sócias está dispensada. Como a empresa do Simples não pode ter outra empresa como sócia, ela costuma ficar fora. O cuidado é com a mudança: se uma holding entrar no quadro, a empresa sai do Simples e passa a ser obrigada a declarar, com prazo de 30 dias. A dispensada não envia nada, mas deve guardar os documentos que provam a dispensa, como o contrato social e o faturamento.'),
        ('Limitada de um sócio só precisa informar?', 'Não, quando o sócio único é uma pessoa física: a Receita presume que ele já é o beneficiário final. A situação muda se o sócio único for outra empresa, porque aí o dono de verdade está um degrau acima e não aparece no cadastro. Nesse caso, vale a regra de quem tem pessoa jurídica no quadro de sócios, com qualquer faturamento. Se a sua empresa passou de dois sócios para um, ou o contrário, confira de novo, porque a mudança pode criar ou encerrar a obrigação, e as duas coisas têm prazo de 30 dias.'),
        ('E se nenhum sócio tiver mais de 25%?', 'Primeiro, veja se alguém manda na prática: quem decide nas reuniões e pode eleger a maioria dos administradores entra na lista mesmo com participação menor. Isso inclui grupo que vota junto por acordo escrito. Se ainda assim ninguém se encaixar, a empresa informa como beneficiários finais os administradores. Cinco sócios com 20% cada um, sem acordo de voto, são o exemplo típico. Guarde um registro curto de como vocês chegaram à conclusão, com a data, porque a Receita pode pedir os documentos que sustentam a resposta.'),
        ('O contador pode entregar a declaração pela empresa?', 'O envio é feito por quem representa a empresa na Receita, com a conta gov.br dessa pessoa, de nível prata ou ouro. Há serviços em que o representante autoriza o contador a agir por meio de procuração eletrônica, e convém conferir no portal se a autorização dada alcança esse formulário. O contador pode, em qualquer caso, montar a corrente de participações, fazer a conta e preparar os dados. O que ninguém faz pelos outros é a confirmação: cada beneficiário brasileiro valida a própria indicação com o código recebido no celular.'),
        ('Os nomes informados ficam públicos?', 'A declaração é feita à Receita Federal, e não encontramos página de consulta pública aos beneficiários finais. O quadro de sócios do CNPJ, esse sim, qualquer pessoa consulta. Os dados podem ser usados pela Receita e compartilhados com outros órgãos nas hipóteses previstas em lei, como investigações. Em outros países a regra é diferente: no Reino Unido, o registro é aberto. Para quem tem receio de exposição por motivo de segurança, o caminho é tratar da estrutura societária com planejamento, e nunca omitir ou trocar nomes no formulário.'),
    ],
    fontes=[],
    leia=['holding-familiar-o-que-e-como-funciona','alteracao-do-contrato-social-prazo-e-registro','quorum-na-limitada-quantos-votos-cada-decisao'],
    casos=[
        ('A holding da família é sócia da empresa', 'Desenhamos a corrente de sócios, multiplicamos as participações e conferimos se o prazo já correu, para entregar antes que a Receita intime.', 'Olá! Li o artigo sobre beneficiário final. A holding da família é sócia da empresa.'),
        ('Recebi intimação da Receita', 'Lemos a intimação, contamos os 30 dias, reunimos os contratos e organizamos a entrega com as confirmações de cada pessoa.', 'Olá! Li o artigo sobre beneficiário final. Recebi intimação da Receita.'),
        ('Há sócio no exterior ou fundo na corrente', 'Identificamos quem está no fim da corrente, listamos os documentos que o exterior precisa mandar e montamos a prova para guardar.', 'Olá! Li o artigo sobre beneficiário final. Há sócio no exterior ou fundo na corrente.'),
    ],
    venda={'h': 'Mesmos 30% da holding: João declara, Carla não', 'abre': 'No exemplo, a diferença entre os dois está nos 10% que João tem fora da holding. Quem preenche olhando só um contrato erra a lista e descobre quando a Receita intima. Fazemos a conta da corrente inteira e deixamos a prova guardada:', 'faz': ['verificamos se a sua empresa está obrigada e desde que dia;', 'calculamos a participação direta e indireta de cada pessoa;', 'organizamos os dados, os acessos e os documentos para a entrega.'], 'manda': 'Você envia os contratos sociais de todas as empresas da corrente e o faturamento do ano passado. Devolvemos a lista e o calendário.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre beneficiário final e quero a conta das participações da minha empresa.'},
)
TEMA = 'socios-e-sucessao'
OUTROS_TEMAS = ['abrir-e-organizar']
SUBTEMA = 'contrato-social-e-administracao'
AREA = 'societario-e-governanca'
ANCORA = 'Beneficiário final: quem declara à Receita'
CONVITE = ('Há uma empresa entre os seus sócios? Conferimos se você precisa declarar.', None)
CAPA = ("consult", lambda c: f'{c._pessoa(230, 290, 1.2, "url(#gold)")}{c.arrow(360, 340, 470, 340)}{c.doc(520, 170, 190, 320, 6)}{c.arrow(750, 340, 850, 340)}{c.store(880, 230, 1.1)}{c.coin(620, 500, 58, "25%", fs=38)}')
