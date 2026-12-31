# -*- coding: utf-8 -*-
ARTIGO = dict(slug="ia-no-escritorio-contabil-o-que-a-equipe-pode-usar", data="2027-01-20", chip=("consult", "Escritórios contábeis"), crumb="IA no escritório contábil",
 title="IA no escritório contábil: o que a equipe pode usar",
 h1="IA no escritório contábil: a política de uma página, comentada regra por regra",
 desc="78% dos profissionais contábeis já usam IA toda semana, e 68% não têm treinamento. Veja uma política de uma página e quanto tempo a conferência toma.",
 alt="Figura de um documento com sinal de conferido e barras de um gráfico",
 llms="política de uso de inteligência artificial em escritório contábil: NBC PG 01, itens 4 e 5; LGPD, arts. 33, 39 e 46; pesquisa CFC/Fenacon/IOB com 393 profissionais (2026); Wood et al. (2023); teste AccountingBench (2025); exemplo de 2.000 lançamentos por mês e conferência por risco.",
 curta="pode usar para rascunhar texto, resumir norma, montar planilha e sugerir classificação, desde que alguém confira antes de o resultado sair do escritório. Não pode colar dado de cliente em ferramenta sem contrato, nem enviar cálculo ou parecer sem conferência na fonte. Quem assina continua respondendo pelo trabalho inteiro. Uma política de uma página, com tarefas permitidas, proibidas e registro, resolve a maior parte dos casos.",
 corpo="""
## A resposta estava bem escrita, e a norma não existia
A assistente perguntou a um programa de IA sobre a retenção em um serviço de limpeza. Veio um texto claro, com número de instrução normativa e tudo. Ela copiou para o cliente. Dois dias depois, o cliente perguntou onde achava aquela norma, porque o contador da matriz não a encontrou.

Que uso liberar, que uso proibir e quanto conferir? Proibir tudo não funciona. Em pesquisa do Conselho Federal, da Fenacon e da IOB com 393 profissionais, 78% disseram usar IA ao menos uma vez por semana (CFC, 2026), e 68% trabalham em lugar que não oferece treinamento (Paraíba Business, 2026). A equipe já usa. Falta a regra.

## O que essas ferramentas fazem
**IA generativa** é o programa que cria texto, imagem ou código a partir de um pedido. Ela calcula a resposta mais provável, o que não é o mesmo que consultar uma base de leis. **Alucinação** é o nome dado à resposta inventada com aparência de verdade. **Automação** é outra coisa: a regra fixa que lança a conta de luz sempre no mesmo lugar, e erra de forma previsível.

A diferença define a conferência. Na automação, você confere a regra uma vez. Na IA generativa, confere cada resultado que tenha consequência.

## Quem assina responde
O Código de Ética proíbe assinar documento elaborado por terceiro sem a sua supervisão, emitir trabalho sem observar as normas e quebrar o sigilo (CFC, 2019, item 5). Não há exceção para trabalho feito com programa. Perante o cliente, vale a regra comum de indenizar o prejuízo causado por culpa.

O segundo limite é o dado. Colar uma folha em um serviço gratuito pode significar enviá-la ao exterior, para uma empresa com quem você não tem contrato. A LGPD só admite transferência internacional em hipóteses definidas (Brasil, 2018, art. 33), manda o operador seguir as instruções do cliente (art. 39) e exige medidas de segurança (art. 46). Sobre [quando o escritório é operador](/artigos/lgpd-escritorio-contabil-controlador-ou-operador/), há um texto próprio.

## A política em uma página
TAB|Política de uso de IA do escritório, com o motivo de cada regra|elaboração própria, com base na NBC PG 01 (CFC, 2019) e na LGPD (Brasil, 2018).
| Regra | Texto de partida | Comentário |
| 1. Ferramentas | "Só usamos as ferramentas da lista, com conta do escritório." | A conta paga costuma permitir desligar o uso dos dados para treino |
| 2. Livre | "Rascunho de e-mail, resumo de norma pública, fórmula de planilha, ata de reunião interna." | Erro aqui custa pouco e se vê logo |
| 3. Com conferência | "Classificação de lançamento, cálculo, resposta técnica a cliente, texto de contrato." | A pessoa que confere põe o nome |
| 4. Proibido | "Dado que identifique cliente ou empregado em ferramenta fora da lista. Transmitir declaração sem revisão humana." | Sigilo e LGPD |
| 5. Fonte | "Toda norma citada é aberta no site oficial antes do envio." | É a regra que evita o caso do início |
| 6. Registro | "Anotar tarefa, ferramenta, quem conferiu e a data." | Uma linha na ficha do cliente basta |
| 7. Erro | "Quem achar erro avisa no mesmo dia. Avisar não gera punição." | Erro escondido é o que cresce |

A regra 7 parece gentileza e é controle. Sem ela, a assistente do primeiro parágrafo teria trocado a resposta em silêncio.

A fronteira entre as regras 2 e 3 está na consequência. Um resumo de norma para uso interno fica livre. O mesmo resumo, copiado para a mensagem do cliente, passa a ser resposta técnica e precisa de conferência com nome. Quando a pessoa tiver dúvida sobre a faixa, vale a mais rígida. E uma tarefa pode mudar de lado: se a classificação de lançamentos passar três meses sem erro relevante em um cliente, reduza a amostra dele e mantenha a dos outros.

## O erro pequeno que cresce
Dois testes ajudam a calibrar a confiança. Em um estudo com 28.085 questões de contabilidade de 14 países, o ChatGPT acertou 47,5%, contra 76,7% dos estudantes (Wood et al., 2023). Foi em janeiro daquele ano, e os modelos melhoraram muito desde então. O dado envelheceu, mas mostra que texto fluente e resposta certa são coisas separadas.

O segundo é mais próximo da rotina. Uma empresa colocou modelos para fechar a contabilidade de um negócio real, mês a mês, durante um ano. No primeiro mês, a diferença ficou em até 1%. No fim, passava de 15%, perto de US$ 500 mil, porque cada erro virava ponto de partida do mês seguinte (Public Accountant, 2025). Quem fez o teste vende tecnologia contábil, o que pede cautela com a conclusão. O mecanismo, porém, qualquer contador reconhece: saldo inicial errado contamina tudo.

## Quanto custa conferir
Imagine 2.000 lançamentos sugeridos por IA em um mês, com 1% de erro. São 20 erros. Sem conferência, viram 240 em um ano, espalhados em vários clientes. Conferir tudo, a 15 segundos cada, toma oito horas e 20 minutos. Conferir só os 300 de maior risco (valor alto, fornecedor novo, conta de imposto) toma uma hora e 15 minutos.

GRAF|Gráfico 1 – Conferir por risco toma 15% do tempo de conferir tudo|Horas de conferência por mês, para 2.000 lançamentos|elaboração própria, com 15 segundos por lançamento
: Conferir tudo = 8.33 | 8h20
: Conferir os 300 de maior risco = 1.25 | 1h15 | *

AD

A escolha depende de quanto os erros se concentram. Se quase todos estão nos 300 separados, a amostra resolve. Para saber, confira tudo no primeiro mês e anote onde estavam os 20. Se metade aparecer fora do grupo de risco, o critério está errado e precisa mudar. Para declaração que será transmitida, confira sempre o total, seja qual for o tempo.

Há quem diga que, com tanta conferência, a IA não compensa. Em tarefa pequena e de consequência alta, não compensa mesmo. O ganho aparece no volume: rascunho, resumo, primeira classificação. O marco legal da IA segue no Congresso, com votação na Câmara adiada para 2027 (Congresso em Foco, 2026), e até lá valem as regras gerais.

## Comece por três listas
A equipe pode usar IA para preparar, e uma pessoa precisa conferir o que sai. Com esse princípio, a política cabe em uma página e pode ser assinada nesta semana.

Pergunte a cada pessoa quais ferramentas usa e em que tarefa, sem tom de investigação. Separe as respostas em livre, com conferência e proibido. Depois, escolha uma ou duas ferramentas com contrato e cancele o resto. Se um cliente trouxer resposta pronta de IA para você confirmar, use o mesmo roteiro de [leitura de parecer de terceiro](/artigos/parecer-de-outro-consultor-como-ler/). Dúvida de norma que a equipe levaria ao programa pode ir para uma [lista de respostas conferidas](/artigos/duvidas-de-clientes-escritorio-contabil-como-organizar/). A política de IA faz parte dos mais de 200 serviços da área [para contadores](/para-contadores/).
""",
 refs=["BRASIL. **Lei nº 13.709, de 14 de agosto de 2018**. Lei Geral de Proteção de Dados Pessoais. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>. Acesso em: 31 dez. 2026.", "CFC. CONSELHO FEDERAL DE CONTABILIDADE. **NBC PG 01, de 7 de fevereiro de 2019**. Código de Ética Profissional do Contador. Disponível em: <https://www.legisweb.com.br/legislacao/?id=374819>. Acesso em: 31 dez. 2026.", "CFC. CONSELHO FEDERAL DE CONTABILIDADE. **Pesquisa mostra avanço da inteligência artificial na rotina dos profissionais da contabilidade**. 2026. Disponível em: <https://cfc.org.br/noticias/pesquisa-mostra-avanco-da-inteligencia-artificial-na-rotina-dos-profissionais-da-contabilidade/>. Acesso em: 31 dez. 2026.", "CONGRESSO EM FOCO. **Sem acordo, Câmara adia votação do marco da IA para 2027**. 21 dez. 2026. Disponível em: <https://www.congressoemfoco.com.br/noticia/132686/sem-acordo-camara-adia-votacao-do-marco-da-ia-para-2027>. Acesso em: 31 dez. 2026.", "PARAÍBA BUSINESS. **IA na contabilidade**: 78% dos contadores a usam toda semana, 68% não têm treinamento. 27 nov. 2026. Disponível em: <https://paraibabusiness.com.br/ia-na-contabilidade-78-dos-contadores-a-usam-toda-semana-68-nao-tem-treinamento/>. Acesso em: 31 dez. 2026.", "PUBLIC ACCOUNTANT. **The experiment that suggests AI accountants won't replace you (yet)**. 9 out. 2025. Disponível em: <https://publicaccountant.com.au/features/ai-accounting-future-accuracy-challenge/>. Acesso em: 31 dez. 2026.", "WOOD, D. A. et al. The ChatGPT artificial intelligence chatbot: how well does it answer accounting assessment questions? **Issues in Accounting Education**, v. 38, n. 4, p. 81-108, 2023. Disponível em: <https://doi.org/10.2308/ISSUES-2023-013>. Acesso em: 31 dez. 2026."],
 casos=[
  ("A equipe usa e eu não sei para quê", "Fazemos o levantamento com um questionário curto e devolvemos a lista de tarefas livres, com conferência e proibidas, pronta para a reunião.", "Olá! A equipe do meu escritório contábil usa IA sem regra. Quero uma política simples."),
  ("Um erro de IA já chegou ao cliente", "Avaliamos o efeito, redigimos a correção para o cliente e mudamos a rotina que deixou passar, com registro de quem confere.", "Olá! Um erro feito com IA chegou a um cliente do meu escritório. Preciso corrigir e evitar outro."),
  ("Vou contratar uma ferramenta paga", "Lemos os termos do fornecedor sobre uso dos dados, local de guarda, segurança e saída, e dizemos o que pedir antes de assinar.", "Olá! Vou contratar uma ferramenta de IA para o escritório contábil e quero revisar os termos."),
 ],
 venda=dict(h="Uma hora e 15 minutos por mês seguram 2.000 lançamentos",
  abre="É o tempo de conferência por risco no exemplo do texto. Ele só funciona se a equipe souber o que separar, o que nunca colar na ferramenta e onde anotar. A escolha do programa é sua. A regra de uso, nós escrevemos com base na rotina que já existe:",
  faz=["política de uma página, com tarefas livres, com conferência e proibidas;", "critério de conferência por risco e modelo de registro;", "conversa de apresentação com a equipe, com exemplos do próprio escritório."],
  manda="Você envia a lista das ferramentas em uso e três exemplos de tarefa feita com elas.",
  prazo=None, msg="Olá! Li o artigo sobre IA no escritório contábil e quero uma política para a minha equipe."),
 pitch="Escrevemos a política de IA do escritório: o que pode, o que se confere e o que se registra.",
 msg="Olá! Li o artigo sobre IA no escritório contábil e quero uma política para a minha equipe.",
 chamada="Conte quais ferramentas a equipe usa hoje e em que tarefas.",
 faq=[
  ("Preciso avisar o cliente de que usei IA?", "Não localizamos norma contábil brasileira que obrigue a avisar em toda tarefa. O aviso é recomendável quando dados dele vão para a ferramenta, porque o operador deve seguir as instruções do controlador (Brasil, 2018, art. 39), e quando o cliente pergunta. Uma frase no contrato costuma bastar: o escritório usa ferramentas de apoio, sob conferência de profissional, com proteção dos dados. Clientes maiores podem proibir o uso ou pedir a lista de fornecedores. Verifique isso no contrato deles antes de escolher a ferramenta."),
  ("Tirar o nome do cliente antes de colar resolve?", "Ajuda, e nem sempre basta. Um extrato sem nome, com CNPJ de fornecedores, valores e datas, ainda permite descobrir de quem é. Para usar com segurança, troque nomes e números por códigos, arredonde valores e mande só o trecho necessário. Se a tarefa exige o documento inteiro, use a ferramenta contratada pelo escritório, com o treino desligado e acesso restrito. Crie um exemplo fictício para as dúvidas de regra: na maioria das vezes, a pergunta não precisa de dado real nenhum."),
  ("Posso demitir por justa causa quem descumprir a política?", "Depende da gravidade e do histórico. Colar uma folha inteira em site desconhecido, depois de treinado e avisado, é mais sério do que usar ferramenta fora da lista para revisar um e-mail. A CLT trata da violação de segredo da empresa e da indisciplina, mas o juiz observa proporção e prova. Por isso, a política precisa ser assinada, explicada e aplicada a todos. Advertência primeiro, salvo caso grave. Sem documento e sem treinamento, a punição costuma cair."),
  ("Existe ferramenta que não erra norma?", "Não que tenhamos encontrado. Ferramentas que buscam em bases oficiais e mostram o link reduzem o problema, porque permitem conferir em segundos. Ainda assim, elas podem citar texto revogado ou aplicar regra de outro regime. O hábito que protege é abrir a fonte, ver a data e procurar a versão atualizada. Se a resposta muda dinheiro ou prazo de um cliente, uma pessoa lê a norma. Se for dúvida que se repete, guarde a resposta conferida e use de novo, com data de validade."),
 ],
 fontes=[], leia=["lgpd-escritorio-contabil-controlador-ou-operador", "parecer-de-outro-consultor-como-ler", "duvidas-de-clientes-escritorio-contabil-como-organizar"])
TEMA = "marca-software-e-dados"
OUTROS_TEMAS = ["contabilidade-e-resultados"]
SUBTEMA = "ia-e-software"
AREA = "lgpd-e-compliance"
ANCORA = "IA no escritório contábil: política de uso comentada"
CONVITE = ("A equipe já usa IA e não há regra escrita? Conte em que tarefas, e montamos a política de uma página.", None)
CAPA = ("consult", lambda c: f'{c.doc(230, 150, 270, 360, 7)}{c._check(470, 440, 50)}{c._barras(640, 510, [300, 60], (1,), 130, 50)}{c.coin(1040, 220, 78, "IA", fs=64)}')
