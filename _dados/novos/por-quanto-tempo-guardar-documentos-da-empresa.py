# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='por-quanto-tempo-guardar-documentos-da-empresa',
    data='2027-02-04',
    chip=('consult', 'Gestão'),
    crumb='Guarda de documentos',
    title='Por quanto tempo guardar os documentos da empresa',
    h1='Por quanto tempo guardar os documentos da empresa, e quais podem virar arquivo digital',
    desc='Nota de 2027 fica até o fim de 2032. A da máquina, até 2042. Veja o prazo de cada documento e o que é preciso para jogar o papel fora.',
    alt='Pastas de documentos ao lado de um calendário',
    llms='prazo de guarda de documentos da empresa: notas e livros fiscais (CTN, arts. 173 e 195; Código Civil, art. 1.194), bens depreciados (Lei 9.430/1996, art. 37), FGTS (Lei 8.036, art. 23-A), PPP por 20 anos (IN INSS 128/2022, art. 284), contratos; digitalização pelo Decreto 10.278/2020; livros digitais (IN DREI 82/2021); comparação com a Alemanha.',
    curta='a regra é guardar enquanto alguém ainda puder cobrar ou discutir o que está no papel. Para nota fiscal, conte cinco anos a partir de 1º de janeiro do ano seguinte. Documento de máquina ou obra acompanha a depreciação e pode passar de 15 anos. Papel de empregado dura até cinco anos depois da saída, e o perfil de exposição a riscos, 20. Quase tudo pode ser digital, se a digitalização seguir o decreto de 2020.',
    corpo='''
## Uma gaveta, três prazos
Uma marcenaria guarda na mesma gaveta três papéis de 2027: a nota de um lote de madeira, a nota de uma serra e o recibo de férias de um marceneiro. O primeiro pode ser descartado em 2033. O segundo, só em 2043. O terceiro depende de quando o marceneiro sair.

A serra surpreende mais. Todo ano, uma parte do preço dela entra nas contas como despesa e reduz o imposto, o que se chama **depreciação**. Se a nota for para o lixo depois de cinco anos, a despesa dos anos seguintes fica sem prova.

Qual é, então, o prazo certo? E o que pode sair da garagem e ir para o computador?

## A regra que explica todas as outras
O Código Civil manda guardar livros, correspondência e papéis da atividade enquanto não ocorrer **prescrição** ou **decadência** (Brasil, 2002, art. 1.194). São os nomes dos prazos depois dos quais ninguém mais pode cobrar ou lançar algo contra você. O número de anos, portanto, depende de quem pode usar aquele documento: o fisco, o empregado, o cliente, o sócio.

A frase “guarde por cinco anos” erra por dois motivos: a contagem quase nunca começa na data do documento, e alguns prazos são maiores.

## O prazo de cada documento
TAB|Prazo mínimo de guarda, por tipo de documento|elaboração própria, com base nas normas citadas no texto.
| Documento | Guarde até | Quem pode pedir |
| Notas, livros fiscais, comprovantes de imposto | 5 anos, contados de 1º de janeiro do ano seguinte | Fisco |
| Compra de máquina, imóvel, reforma | 5 anos depois do último ano em que afetou as contas | Fisco |
| Folha, ponto, férias, recibos | 5 anos; depois da saída do empregado, ao menos 2 | Empregado |
| Documentos de FGTS | 5 anos depois do fim de cada contrato | Fiscalização |
| Perfil de exposição a riscos (PPP) | 20 anos | Empregado e INSS |
| Contratos com clientes e fornecedores | 10 anos depois do fim | Parte do contrato |
| Contrato social, atas, livros de sócios | Toda a vida da empresa e 10 anos depois | Sócios, bancos, comprador |

**Impostos.** O fisco tem cinco anos para lançar, contados do primeiro dia do ano seguinte àquele em que já poderia ter lançado (Brasil, 1966, art. 173, I). Uma nota de fevereiro de 2027 entra na conta em 1º de janeiro de 2028 e sai em 31 de dezembro de 2032. São quase seis anos, e não cinco. Se houver cobrança ou processo, guarde até o fim dele (art. 195, parágrafo único). Quem está no Simples segue a mesma lógica e ainda mantém o **livro-caixa** (Brasil, 2006, art. 26).

**Bens que duram.** Quando o papel afeta as contas de anos futuros, a guarda vai até o fim do prazo desses anos (Brasil, 1996, art. 37). A serra comprada em 2027 e depreciada em dez anos aparece pela última vez em 2036. Na conta mais cautelosa, o prazo desse ano começa em 1º de janeiro de 2038, porque o imposto anual só pode ser lançado em 2037, e termina em 31 de dezembro de 2042.

**Empregados.** O trabalhador pode cobrar os últimos cinco anos, em até dois anos depois de sair (Brasil, 1943, art. 11). O FGTS tem regra própria e mais longa: tudo o que se refere a um contrato fica disponível por até cinco anos depois do fim dele (Brasil, 1990, art. 23-A, § 3º). Um empregado que ficou 12 anos gera 17 anos de papel. A folha também prova o que foi recolhido ao INSS, e por isso segue ainda a conta dos impostos. E o **PPP**, documento que descreve a exposição a ruído, calor e produtos químicos, fica por 20 anos, com a prova de que foi entregue (Brasil, 2022, art. 284, § 9º).

**Contratos.** Dívida com valor certo, escrita em contrato, se cobra em cinco anos. Sem prazo menor na lei, vale o geral, de dez (Brasil, 2002, arts. 205 e 206, § 5º, I). Como é difícil saber de antemão qual briga virá, dez anos depois do fim é a escolha segura.

**Papéis da sociedade.** Para contrato social e atas, a lei não dá um número. A recomendação de guardar sempre é nossa: um comprador ou um banco pode perguntar, décadas depois, quem votou e quem vendeu.

GRAF|Gráfico 1 – Documento de 2027 pode ter de ficar até 2047|Anos de guarda para documentos gerados ou encerrados em 2027|contas do texto; nota e máquina arredondadas para cima
: Documentos de FGTS, empregado que saiu = 5 | 5
: Nota fiscal comum = 6 | 6
: Contrato encerrado = 10 | 10
: Nota da máquina, dez anos de depreciação = 16 | 16 | *
: PPP de empregado que saiu = 20 | 20

AD

## O que pode ser só digital
Primeiro, separe dois casos. O documento que **já nasceu digital**, como a nota eletrônica, é o arquivo, e imprimir não o torna mais válido. Guarde o arquivo original, chamado XML, além da imagem.

O documento em papel pode ser digitalizado e descartado, com o mesmo valor do original, se seguir as regras de 2020 (Brasil, 2020, arts. 5º e 9º). Para apresentar ao poder público, são três exigências:

- **Imagem**: no mínimo 300 pontos por polegada, em PDF/A, formato próprio para arquivo de longo prazo. Plantas pedem 600.
- **Assinatura digital** de quem digitalizou, com certificado do padrão ICP-Brasil.
- **Ficha de cada arquivo**: assunto, autor, título, tipo, data e local da digitalização, responsável, um identificador e um código que mostra se o arquivo foi alterado.

Foto de celular em um aplicativo de mensagens não cumpre nenhuma das três. Entre empresas, o rigor é menor: vale o método que as partes combinarem ou que a outra parte aceitar. Sem combinação, aplicam-se as mesmas três exigências (art. 6º).

Há exceções. O decreto não vale para operações do sistema financeiro, documentos de identificação e os de porte obrigatório (art. 2º). Papel de valor histórico também não se descarta. E nós sugerimos manter o original de tudo o que tem assinatura à mão e valor alto, como contratos de imóvel e fianças, porque uma perícia de letra pede o papel.

Os **livros** da empresa, contábeis e de sócios, já são exclusivamente digitais para as Juntas Comerciais. Para quem envia a escrituração contábil digital, esse envio dispensa outra autenticação. A guarda continua sendo da empresa, e não da Junta nem do contador (Brasil, 2021).

## Alemanha: dois anos a menos valem 626 milhões
A Alemanha reduziu, a partir de 2025, o prazo dos comprovantes contábeis, como notas, de dez para oito anos. Livros e balanços continuam em dez, e cartas comerciais em seis (IHK, 2026). Ao analisar o projeto da mudança, a entidade nacional das câmaras de comércio apontou uma economia de cerca de 626 milhões de euros por ano para as empresas (DIHK, 2024). Guardar custa, e o prazo brasileiro de cinco anos, mesmo contado do jeito certo, é menor do que o alemão.

## Arquivo em ordem aparece no resultado?
McKenzie e Woodruff (2017) reuniram dados de mais de 20 mil pequenas empresas de sete países em desenvolvimento. Entre as práticas medidas, o registro de compras, vendas e estoque foi uma das que mais acompanharam vendas e lucro. A associação não prova que organizar papéis gera lucro: quem administra melhor costuma fazer as duas coisas. Mas mostra que o arquivo diz algo sobre a empresa, e é por ele que um comprador começa a olhar.

## Uma rotina de uma tarde por ano
1. Em janeiro, liste o que venceu em 31 de dezembro, por tipo e ano.
2. Tire da lista o que tem processo, fiscalização, parcelamento ou empregado ainda ativo.
3. Digitalize o que resta em papel e ainda não venceu.
4. Descarte o vencido com registro: o que foi, de que período, quem autorizou. Fichas de pessoas pedem destruição, e não lixo comum.
5. Teste a cópia: abra três arquivos ao acaso no computador reserva.

Se algo se perder, por incêndio, enchente ou roubo, a regra do imposto de renda manda publicar aviso em jornal local e informar a Junta em 48 horas, com cópia à Receita (Brasil, 2018, art. 278, § 1º). Fazer isso no prazo é o que separa um acidente de uma suspeita.

A primeira ação de hoje é simples: ache a nota do bem mais caro que a empresa tem e veja em que ano termina a depreciação. Se ela estiver só no papel, comece por ali. Quem está fechando a empresa deve ler também sobre a [baixa do CNPJ](/artigos/como-dar-baixa-no-cnpj-encerrar-empresa/), porque os prazos continuam depois do encerramento. Para os papéis dos sócios, veja a [alteração do contrato social](/artigos/alteracao-do-contrato-social-prazo-e-registro/) e, se você é dono sozinho, os documentos que [provam a separação](/artigos/sociedade-de-um-dono-so-brasil-alemanha-portugal/).
''',
    graficos=[],
    refs=["BRASIL. **Decreto-lei nº 5.452, de 1º de maio de 1943**. Consolidação das Leis do Trabalho. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452.htm>. Acesso em: 31 dez. 2026.","BRASIL. **Lei nº 5.172, de 25 de outubro de 1966**. Código Tributário Nacional. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l5172compilado.htm>. Acesso em: 31 dez. 2026.","BRASIL. **Lei nº 8.036, de 11 de maio de 1990**. Dispõe sobre o Fundo de Garantia do Tempo de Serviço. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l8036consol.htm>. Acesso em: 31 dez. 2026.","BRASIL. **Lei nº 9.430, de 27 de dezembro de 1996**. Dispõe sobre a legislação tributária federal. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l9430.htm>. Acesso em: 31 dez. 2026.","BRASIL. **Lei nº 10.406, de 10 de janeiro de 2002**. Institui o Código Civil. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm>. Acesso em: 31 dez. 2026.","BRASIL. **Lei Complementar nº 123, de 14 de dezembro de 2006**. Institui o Estatuto Nacional da Microempresa e da Empresa de Pequeno Porte. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm>. Acesso em: 31 dez. 2026.","BRASIL. **Decreto nº 9.580, de 22 de novembro de 2018**. Regulamenta o imposto sobre a renda. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/decreto/d9580.htm>. Acesso em: 31 dez. 2026.","BRASIL. **Decreto nº 10.278, de 18 de março de 2020**. Estabelece a técnica e os requisitos para a digitalização de documentos. Publicação original. Brasília, DF: Câmara dos Deputados. Disponível em: <https://www2.camara.leg.br/legin/fed/decret/2020/decreto-10278-18-marco-2020-789857-publicacaooriginal-160146-pe.html>. Acesso em: 31 dez. 2026.","BRASIL. Departamento Nacional de Registro Empresarial e Integração. **Instrução Normativa DREI nº 82, de 19 de fevereiro de 2021**. Dispõe sobre a autenticação dos livros. Reproduzida em LegisWeb. Disponível em: <https://www.legisweb.com.br/legislacao/?id=409611>. Acesso em: 31 dez. 2026.","BRASIL. Instituto Nacional do Seguro Social. **Instrução Normativa INSS/PRES nº 128, de 28 de março de 2022**: artigo 284. Reproduzida em LegJur. Disponível em: <https://www.legjur.com/legislacao/art/in__0803202300001282022-284>. Acesso em: 31 dez. 2026.","DIHK. DEUTSCHE INDUSTRIE- UND HANDELSKAMMER. **Regierungsentwurf eines Vierten Bürokratieentlastungsgesetzes**: Info und erste Bewertung. Berlim, 13 mar. 2024. Disponível em: <https://www.ihk.de/blueprint/servlet/resource/blob/6101830/a7df4824319292ce8339b2fd91330b8c/dihk-info-und-erste-bewertung-rege-begiv-13-03-2024-2--data.pdf>. Acesso em: 31 dez. 2026.","IHK HOCHRHEIN-BODENSEE. **Aufbewahrung von Geschäftsunterlagen**. Konstanz, 2026. Disponível em: <https://www.ihk.de/konstanz/recht-und-steuern/steuer-und-finanzpolitik/finverwal/aufbewahrung-von-geschaeftsunterlagen-1672476>. Acesso em: 31 dez. 2026.","MCKENZIE, D.; WOODRUFF, C. Business practices in small firms in developing countries. **Management Science**, v. 63, n. 9, p. 2967-2981, 2017. Versão de trabalho disponível em: <https://www.nber.org/system/files/working_papers/w21505/w21505.pdf>. Acesso em: 31 dez. 2026."],
    pitch='Um prazo errado custa a prova de uma despesa ou de um pagamento. Nós montamos a tabela da sua empresa.',
    msg='Olá! Li o artigo sobre guarda de documentos e quero a tabela de prazos da minha empresa.',
    chamada='Você conta que documentos tem e onde estão, e recebe a tabela de prazos, a regra de digitalização e o modelo de descarte.',
    faq=[
        ('Posso jogar fora notas com mais de cinco anos?', 'Só depois de conferir três pontos. O primeiro é a contagem: cinco anos a partir de 1º de janeiro do ano seguinte, o que dá quase seis para notas do início do ano. O segundo é o uso: nota de máquina, reforma ou imóvel acompanha a depreciação e fica mais tempo. O terceiro é se existe fiscalização, processo ou parcelamento sobre aquele período, caso em que tudo fica até o fim. Vencidas as três perguntas, descarte com um registro simples do que foi eliminado.'),
        ('O contador é responsável por guardar os documentos?', 'A obrigação perante o fisco e a Junta é da empresa. O contrato com o escritório pode prever que ele guarde parte dos arquivos, e isso ajuda na rotina, mas não transfere a responsabilidade diante da fiscalização. Combine por escrito quais documentos ficam com cada um, em que formato, por quanto tempo e como serão devolvidos se o contrato acabar. Na troca de contador, peça a relação do que está sendo entregue e confira os arquivos antes de assinar o recibo.'),
        ('Documento guardado na nuvem vale na fiscalização?', 'O lugar do armazenamento não muda o valor. O que importa é o arquivo ser íntegro, legível e poder ser apresentado quando pedido. Documento que nasceu digital deve ser mantido no formato original. Papel digitalizado precisa ter seguido os requisitos de resolução, formato, assinatura digital e informações do arquivo. Mantenha duas cópias em serviços ou equipamentos diferentes, controle quem pode apagar e baixe tudo antes de cancelar uma assinatura. Muitas perdas ocorrem na troca de sistema, quando ninguém exporta o histórico.'),
        ('Por quanto tempo guardo currículos e dados de candidatos?', 'A lei trabalhista não traz um prazo para currículos. A lei de proteção de dados pede que a informação pessoal seja mantida só enquanto houver finalidade. Uma regra usual é avisar o candidato e guardar por alguns meses, enquanto a vaga ou o banco de talentos estiver ativo, e então eliminar. Se houve teste, entrevista gravada ou recusa que possa gerar discussão, avalie guardar o necessário por mais tempo, com acesso restrito. O excesso também é risco: cada ficha antiga é um dado a mais para vazar.'),
        ('Empresa encerrada ainda precisa guardar papéis?', 'Precisa. A baixa do CNPJ não apaga dívidas nem encurta prazos, e os sócios podem ser procurados depois. Escolha uma pessoa responsável, registre isso no documento de encerramento e mantenha os arquivos em local acessível a todos os sócios. O mínimo é a escrituração dos últimos anos, os documentos dos empregados até cinco anos depois da saída de cada um, o perfil de exposição a riscos por 20 anos e os contratos por dez. Uma cópia digital completa para cada sócio evita brigas futuras.'),
    ],
    fontes=[],
    leia=['como-dar-baixa-no-cnpj-encerrar-empresa','alteracao-do-contrato-social-prazo-e-registro','sociedade-de-um-dono-so-brasil-alemanha-portugal'],
    casos=[
        ('Tenho salas cheias de papel', 'Separamos por tipo e ano, dizemos o que venceu, o que precisa ficar e o que pode ser digitalizado, com o modelo de registro do descarte.', 'Olá! Li o artigo sobre guarda de documentos. Tenho salas cheias de papel.'),
        ('Recebi uma fiscalização e falta documento', 'Listamos o que foi pedido, buscamos segunda via com fornecedor, banco e portais oficiais e preparamos a resposta com o que pode ser provado de outro modo.', 'Olá! Li o artigo sobre guarda de documentos. Recebi uma fiscalização e falta documento.'),
        ('Vou vender ou encerrar a empresa', 'Montamos o arquivo que o comprador ou os sócios vão precisar, com índice, prazos e responsável definido, antes da assinatura.', 'Olá! Li o artigo sobre guarda de documentos. Vou vender ou encerrar a empresa.'),
    ],
    venda={'h': 'Nota de 2027 que precisa ficar até o fim de 2042', 'abre': 'O prazo muda conforme o bem, o empregado e o contrato, e a conta feita uma vez serve para os próximos anos. Montamos a tabela com os documentos que a sua empresa de fato tem e deixamos a rotina pronta para a equipe:', 'faz': ['levantamos os tipos de documento e onde cada um está;', 'fixamos o prazo de cada um, com a norma e a data do descarte;', 'entregamos o padrão de digitalização e o modelo de registro.'], 'manda': 'Você envia a lista de documentos, ou fotos das pastas, e o regime de imposto da empresa. Devolvemos a tabela e os modelos.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre guarda de documentos e quero a tabela da minha empresa.'},
)
TEMA = 'abrir-e-organizar'
OUTROS_TEMAS = ['contabilidade-e-resultados']
SUBTEMA = 'processos-e-gestao'
AREA = 'societario-e-governanca'
ANCORA = 'Por quanto tempo guardar os documentos da empresa'
CONVITE = ('Não sabe o que já pode descartar? Montamos a tabela de prazos da sua empresa.', None)
CAPA = ("consult", lambda c: f'{c.doc(170, 190, 200, 300, 6)}{c.doc(230, 160, 200, 300, 6)}{c.doc(290, 130, 200, 300, 6)}{c.arrow(560, 330, 690, 330)}{c._cal(740, 180, "DEZ 2042", "31")}')
