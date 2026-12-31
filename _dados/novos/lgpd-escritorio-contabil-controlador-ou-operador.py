# -*- coding: utf-8 -*-
ARTIGO = dict(slug="lgpd-escritorio-contabil-controlador-ou-operador", data="2027-01-20", chip=("consult", "Escritórios contábeis"), crumb="LGPD do escritório contábil",
 title="LGPD no escritório contábil: controlador ou operador?",
 h1="LGPD no escritório contábil: em que tarefas ele é controlador e em quais é operador",
 desc="Na folha, o escritório costuma ser operador; no próprio cadastro, controlador. Veja a tabela por tarefa, o prazo de vazamento e o acesso que sobra.",
 alt="Figura de duas pessoas com um documento entre elas",
 llms="papel do escritório contábil na LGPD: Lei 13.709/2018, arts. 5º, 16, 37, 39, 42, 46 e 48; Guia da ANPD (2022), itens 32 a 35 e 55; Resoluções CD/ANPD 2/2022 e 15/2024; posição do ICO e do ICAEW; exemplo com 900 empregados e oito pessoas no escritório.",
 curta="ele é os dois, conforme a tarefa. Quando processa a folha seguindo ordens do cliente, atua como operador. Quando decide por conta própria, como no cadastro de clientes, na guarda dos seus registros e na gestão da equipe, é controlador. O papel é definido pelo que acontece de fato, e o contrato deve descrevê-lo tarefa por tarefa. Nos dois casos, o escritório responde pela segurança dos dados.",
 corpo="""
## A pergunta que o cliente grande já faz
Uma rede de clínicas mandou um questionário antes de renovar o contrato. A primeira linha pedia: "Sua empresa é controladora ou operadora dos dados pessoais?". O escritório respondeu "operadora", porque era o que o modelo sugeria. Na terceira página, perguntavam quem decide por quanto tempo a ficha do sócio fica guardada, e a resposta certa era outra.

Como saber qual papel vale em cada tarefa, e o que muda na responsabilidade? O assunto toca qualquer escritório com folha de pagamento, que reúne salário, dependentes, atestado médico e conta bancária de gente que nunca ouviu falar dele.

## Quem decide e quem executa
**Dado pessoal** é a informação ligada a uma pessoa identificada ou identificável. **Controlador** é quem toma as decisões sobre o tratamento desses dados. **Operador** é quem trata os dados em nome do controlador (Brasil, 2018, art. 5º). Há ainda o **suboperador**, que a lei não menciona e o guia da autoridade reconhece: é o fornecedor contratado pelo operador, como o sistema de folha na nuvem.

O que conta é a decisão sobre os pontos centrais: para que tratar, quais dados, por quanto tempo. Escolher o programa ou a senha é detalhe de execução, e o operador pode fazer isso sem mudar de papel.

O guia da ANPD traz uma frase que confunde muita gente. Ele cita os profissionais liberais, "como advogados, contadores e médicos", entre as pessoas que podem ser controladoras, quando agem em nome próprio e são responsáveis pelas principais decisões (ANPD, 2022a, itens 32 e 33). Isso não transforma toda tarefa contábil em atividade de controlador. O teste é feito por tarefa.

## O papel, tarefa por tarefa
TAB|Controlador ou operador nas rotinas do escritório|elaboração própria, com base na LGPD (Brasil, 2018) e no guia da autoridade (ANPD, 2022a). Leitura nossa, sujeita ao que ocorre de fato.
| Tarefa | Papel provável | Motivo |
| Folha dos empregados do cliente | Operador | O cliente define quem são, quanto ganham e o que descontar |
| Declarações ao governo com dados dos empregados | Operador | A obrigação é do cliente, e o conteúdo está na lei |
| Cadastro dos sócios dos clientes e cobrança | Controlador | O escritório decide para gerir o próprio negócio |
| Registros contra lavagem de dinheiro | Controlador | O dever recai sobre o próprio contador |
| Papéis de trabalho e prova de que avisou | Controlador | Guarda para defesa própria |
| Folha e currículos da sua equipe | Controlador | É o empregador |
| Envio de boletins e convites a contatos | Controlador | O escritório escolhe o público e a finalidade |
| Imposto de renda da pessoa física | Depende | Se só preenche, tende a operador; se orienta e decide o que pedir, aproxima-se de controlador |

A última linha é a zona cinzenta. Ela aparece também fora do Brasil. A autoridade britânica usa justamente o contador como exemplo: quem faz a contabilidade seguindo deveres profissionais próprios é controlador (ICO, 2026). O instituto inglês dos contadores recomenda olhar caso a caso e lembra que não dá para ser as duas coisas na mesma atividade (ICAEW, 2025). A ANPD ainda não publicou exemplo específico sobre folha terceirizada a um escritório contábil, e um contrato bem descrito é o que se tem para sustentar a posição.

## O que muda no bolso
O operador que segue instrução lícita e cumpre a lei fica em posição melhor. Ele responde junto com o cliente se descumprir a lei ou as instruções recebidas (Brasil, 2018, art. 42, § 1º, I). Quem pagar além da sua parte pode cobrar do outro (§ 4º). O controlador responde pela decisão inteira e fala com o titular e com a autoridade.

Em caso de incidente com risco relevante, o controlador tem três dias úteis para comunicar à ANPD e às pessoas (ANPD, 2024). Agentes de pequeno porte têm prazo em dobro, salvo exceções (ANPD, 2022b). O operador precisa avisar o cliente a tempo de ele cumprir. Por isso, o contrato deve trazer um número: 24 horas é uma escolha razoável.

E o regime mais leve serve para o seu escritório? Ele alcança microempresas e empresas de pequeno porte, dispensa o encarregado e exige um canal de contato, mas não vale para tratamento de alto risco. Uma carteira com muitos empregados e atestados médicos pode chegar perto disso. É um ponto a examinar com os números na mão.

## A medida mais barata é cortar acesso
Imagine um escritório com oito pessoas, 60 clientes e 900 empregados nas folhas. Se todos têm a mesma senha, cada um vê 900 pessoas: são 7.200 acessos possíveis. Se só as duas do departamento pessoal entram na folha, são 1.800.

GRAF|Gráfico 1 – Separar por função corta 75% dos acessos possíveis|Pessoas do escritório multiplicadas pelos empregados que cada uma pode ver|elaboração própria, com oito pessoas e 900 empregados
: Todos veem tudo = 7200 | 7.200
: Só o departamento pessoal = 1800 | 1.800 | *

AD

O número não mede vazamento, e sim oportunidade de vazar. Se um computador for invadido ou uma pessoa sair com arquivos, a parte exposta depende de quanto ela enxergava. Em um escritório de duas pessoas, separar não muda quase nada, e o ganho vem de outra medida: senha própria, segundo fator e cópia de segurança.

Há um segundo efeito. Quando cada pessoa entra com o próprio usuário, o sistema registra quem abriu qual ficha, e uma apuração que levaria dias passa a levar uma hora. Senha dividida apaga essa resposta justamente quando ela é necessária.

A objeção de sempre é que o cliente nunca perguntou. O questionário da rede de clínicas mostra que a pergunta chega junto com a renovação do contrato grande, sem tempo de arrumar a casa.

## Quatro documentos resolvem o começo
O papel do escritório varia com a tarefa, e o que o protege é ter isso escrito antes do incidente. Em 30 dias dá para montar o básico:

- **registro das operações:** uma planilha com tarefa, dados, finalidade, prazo e quem acessa (Brasil, 2018, art. 37);
- **anexo ao contrato com o cliente:** papéis, instruções, uso de suboperador, aviso em 24 horas e destino dos dados no fim;
- **contrato com o fornecedor do sistema:** segurança, localização dos dados e exportação na saída, assunto do texto sobre [troca de sistema contábil](/artigos/trocar-sistema-contabil-sem-perder-historico/);
- **regra interna de acesso e de uso de IA:** quem vê o quê e o que não pode ser colado em [ferramenta de inteligência artificial](/artigos/ia-no-escritorio-contabil-o-que-a-equipe-pode-usar/).

Comece pelo registro, porque ele mostra o que falta nos outros três. Se já houve vazamento, siga primeiro [o que fazer nas primeiras horas](/artigos/vazamento-de-dados-o-que-fazer-lgpd/) e veja [quem responde entre empresa e fornecedor](/artigos/lgpd-fornecedor-contrato-quem-responde-vazamento/). O diagnóstico de dados do escritório está nos mais de 200 serviços da área [para contadores](/para-contadores/).
""",
 refs=["ANPD. AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS. **Guia orientativo para definições dos agentes de tratamento de dados pessoais e do encarregado**. 2. versão. Brasília, DF, abr. 2022a. Disponível em: <https://www.gov.br/anpd/pt-br/documentos-e-publicacoes/Segunda_Versao_do_Guia_de_Agentes_de_Tratamento_retificada.pdf/>. Acesso em: 31 dez. 2026.", "ANPD. AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS. **Resolução CD/ANPD nº 2, de 27 de janeiro de 2022**. Agentes de tratamento de pequeno porte. 2022b. Disponível em: <https://www.gov.br/palmares/pt-br/midias/arquivos-menu-acesso-a-informacao/legislacao/resolucao-cd-anpd-n2-2022.pdf>. Acesso em: 31 dez. 2026.", "ANPD. AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS. **Resolução CD/ANPD nº 15, de 24 de abril de 2024**. Comunicação de incidente de segurança. Disponível em: <https://sintse.tse.jus.br/documentos/2024/Abr/26/diario-oficial-da-uniao-secao-1/autoridade-nacional-de-protecao-de-dados-resolucao-no-15-de-24-de-abril-de-2024-aprova-o-regulamento>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei nº 13.709, de 14 de agosto de 2018**. Lei Geral de Proteção de Dados Pessoais. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>. Acesso em: 31 dez. 2026.", "ICAEW. INSTITUTE OF CHARTERED ACCOUNTANTS IN ENGLAND AND WALES. **GDPR**: data processor or data controller. Londres, rev. 15 ago. 2025. Disponível em: <https://www.icaew.com/technical/tas%20helpsheets/practice/gdpr%20data%20processor%20or%20data%20controller>. Acesso em: 31 dez. 2026.", "ICO. INFORMATION COMMISSIONER'S OFFICE. **Controllers and processors**. Wilmslow, [2026]. Disponível em: <https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/controllers-and-processors/controllers-and-processors/>. Acesso em: 31 dez. 2026."],
 casos=[
  ("Um cliente mandou questionário de LGPD", "Respondemos com você, tarefa por tarefa, e apontamos o que precisa ser ajustado antes do envio, para a resposta corresponder ao que o escritório faz.", "Olá! Um cliente enviou um questionário de LGPD ao meu escritório contábil e preciso responder."),
  ("Não temos nada escrito sobre dados", "Fazemos o inventário por rotina, o anexo para os contratos e a regra de acesso por função, em um plano com ordem e datas.", "Olá! Meu escritório contábil não tem documentos de LGPD. Quero começar pelo diagnóstico."),
  ("Mandamos uma folha para o cliente errado", "Avaliamos se há dever de comunicar, a quem e até quando, e redigimos o aviso ao cliente afetado e o pedido de exclusão a quem recebeu.", "Olá! Enviamos dados de folha para a pessoa errada e preciso de orientação sobre LGPD."),
 ],
 venda=dict(h="Quem vê a folha de 900 pessoas no seu escritório?",
  abre="No exemplo, trocar a senha única por acesso separado reduziu de 7.200 para 1.800 as combinações de gente e dado. É o tipo de medida que custa pouco e responde à primeira pergunta de um cliente exigente. O diagnóstico mostra onde estão as outras. Entregamos:",
  faz=["inventário de dados por rotina, com o papel do escritório em cada uma;", "anexo para o contrato com clientes e revisão do contrato com o sistema;", "plano de acesso por função e roteiro para o caso de vazamento."],
  manda="Você envia a lista de serviços, os sistemas usados e quantas pessoas têm acesso a cada um.",
  prazo="Incidente com risco relevante se comunica à ANPD em três dias úteis; agente de pequeno porte tem o dobro.", msg="Olá! Li o artigo sobre LGPD no escritório contábil e quero um diagnóstico."),
 pitch="Fazemos o diagnóstico de dados do escritório, com contratos e acesso por função.",
 msg="Olá! Li o artigo sobre LGPD no escritório contábil e quero um diagnóstico.",
 chamada="Informe quantos empregados há nas folhas que o escritório processa.",
 faq=[
  ("Preciso de consentimento dos empregados do cliente para fazer a folha?", "Em geral, não. A folha existe para cumprir obrigação legal e o contrato de trabalho, e essas bases dispensam o consentimento. Quem escolhe a base é o controlador, que na folha costuma ser o cliente. O que o escritório precisa é de instrução, de contrato e de segurança. Peça só o necessário: foto de documento inteiro quando basta o número, ou diagnóstico no atestado quando basta o período de afastamento, são excessos comuns e aumentam o seu risco sem ajudar no trabalho."),
  ("Por quanto tempo posso guardar os documentos do cliente?", "Pelo tempo que a lei ou a sua defesa exigirem. A LGPD permite conservar dados para cumprir obrigação legal, mesmo depois do fim do tratamento (Brasil, 2018, art. 16, I). Livros e comprovantes fiscais ficam até a prescrição dos créditos tributários, e registros trabalhistas têm prazos próprios. Monte uma tabela com prazo por tipo de documento e apague o que passou. Quando o cliente sair, devolva os originais com recibo e guarde apenas o que prova o serviço que você prestou."),
  ("O escritório precisa nomear um encarregado de dados?", "Se for agente de pequeno porte e não fizer tratamento de alto risco, pode deixar de nomear, mas deve oferecer um canal para as pessoas pedirem informação sobre os seus dados (ANPD, 2022b). Um e-mail próprio, lido por alguém definido, já cumpre a função. Escritórios maiores, ou com grande volume de dados de saúde e de dependentes, devem avaliar a nomeação. Mesmo sem obrigação, indicar um responsável interno ajuda, porque o cliente grande costuma pedir um nome no questionário."),
  ("Mandar holerite por WhatsApp é proibido?", "A lei não proíbe o aplicativo. Ela exige medidas de segurança compatíveis com o risco (Brasil, 2018, art. 46). Mandar para o número errado é o acidente mais comum, e grupo de clientes é o pior lugar para isso. Se o canal for esse, envie ao número cadastrado, em arquivo com senha, e apague da conversa do escritório depois. Um portal com usuário e senha é melhor, porque registra quem baixou. Combine o canal por escrito com o cliente: isso vira instrução dele para o operador."),
 ],
 fontes=[], leia=["lgpd-fornecedor-contrato-quem-responde-vazamento", "ia-no-escritorio-contabil-o-que-a-equipe-pode-usar", "trocar-sistema-contabil-sem-perder-historico"])
TEMA = "marca-software-e-dados"
OUTROS_TEMAS = ["contabilidade-e-resultados"]
SUBTEMA = "dados-e-lgpd"
AREA = "lgpd-e-compliance"
ANCORA = "LGPD no escritório contábil: controlador ou operador"
CONVITE = ("Recebeu um questionário de LGPD de um cliente? Envie o arquivo, e respondemos com você tarefa por tarefa.", None)
CAPA = ("consult", lambda c: f'{c._pessoa(250, 380, 1.3)}{c.doc(460, 150, 280, 370, 8)}{c._pessoa(950, 380, 1.3, "url(#gold)")}')
