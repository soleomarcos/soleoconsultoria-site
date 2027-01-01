# -*- coding: utf-8 -*-
# contas: B101/contas.py, bloco 3
ARTIGO = dict(slug="multa-da-anpd-como-e-calculada-e-quem-ja-foi-punido", data="2027-03-09", chip=("contratos", "LGPD"), crumb="Multa da ANPD",
 title="Multa da ANPD: como é calculada e quem já foi punido",
 h1="Multa da ANPD: como o valor é calculado, o que mais reduz e quem já foi punido?",
 desc="Corrigir a falha antes de qualquer investigação corta 75% da multa. Veja a conta linha por linha, o piso que anula os descontos e quem já pagou.",
 alt="Quatro barras que crescem da esquerda para a direita e a marca de desconto de 75%",
 llms="Cálculo da multa da LGPD pela Resolução CD/ANPD 4/2023: alíquota por gravidade (leve 0,08% a 0,15%; média 0,13% a 0,50%; grave 0,45% a 1,50%), grau do dano, agravantes e atenuantes (cessação 75%, 50% ou 30%; governança 20%; mitigação 20% ou 10%; cooperação 5%), pisos de R$ 1 mil a R$ 12 mil, teto de 2% ou R$ 50 milhões, renúncia ao recurso 25%. Exemplo com faturamento de R$ 10 milhões. Punidos: Telekall, TikTok (com recurso) e Feira de Santana.",
 curta="a multa é um percentual do faturamento sem tributos, de 0,08% a 1,50% conforme a gravidade e o dano, com acréscimos e descontos. O que mais reduz é parar a infração antes que a Agência comece a investigar: 75%. Há um piso de até R$ 12 mil por infração, e empresa pequena chega nele rápido.",
 corpo="""
## De R$ 14,4 mil a R$ 153,8 milhões
Encontramos duas empresas privadas com multa publicada pela Agência Nacional de Proteção de Dados (ANPD). A Telekall, microempresa de telemarketing, recebeu multa de R$ 14.400 em 2023 (ANPD publica, 2023). A dona do TikTok foi condenada a R$ 153.769.671,33 em agosto de 2026 (ANPD, 2026b), valor que ainda depende de recurso. A lei é a mesma, e a fórmula também. O que separa os dois números cabe em quatro linhas de conta.

A Lei Geral de Proteção de Dados (LGPD) fixa o teto: 2% do faturamento no Brasil, sem tributos, até R$ 50 milhões por infração (Brasil, 2018, art. 52). Quem lê só essa linha conclui que qualquer erro custa 2%. O caminho até o valor está em outro lugar, a norma de **dosimetria**, nome dado às regras que medem a pena (ANPD, 2023).

## A conta de uma distribuidora, linha por linha
Veja o caso de uma distribuidora de autopeças de Joinville, criado para este texto. Ela faturou R$ 10 milhões no ano anterior, já sem os tributos. Vendeu a lista de clientes a uma financeira sem ter motivo legal para isso. A Agência considera a infração grave.

**Linha 1, o percentual.** Cada gravidade tem uma faixa: leve, de 0,08% a 0,15%; média, de 0,13% a 0,50%; grave, de 0,45% a 1,50%. A posição dentro da faixa depende do dano, em nota de 0 a 3. Com nota 1, a conta é 0,45% mais um terço da distância até 1,50%. Dá 0,80%.

**Linha 2, o valor-base.** São 0,80% de R$ 10 milhões, ou R$ 80 mil.

**Linha 3, acréscimos e descontos.** Eles são somados entre si e aplicados uma só vez sobre a base. Repetir a mesma infração acrescenta 10% por vez. Descumprir uma medida que a Agência já havia determinado acrescenta 20%.

**Linha 4, os limites.** O resultado não passa do teto nem fica abaixo de um piso. Para empresa com faturamento, o piso é de R$ 3 mil na infração leve, R$ 6 mil na média e R$ 12 mil na grave.

TAB|O que aumenta e o que diminui a multa|elaboração própria, com base em ANPD (2023, arts. 12 e 13)
| Fator | Efeito sobre a base | Condição |
| Parar a infração | −75%, −50% ou −30% | Antes da investigação, antes do processo ou antes da decisão |
| Boas práticas e governança | −20% | Até a decisão |
| Reduzir o dano às pessoas | −20% ou −10% | Antes ou depois do início da investigação |
| Cooperar e agir de boa-fé | −5% | Durante o processo |
| Repetir a mesma infração | +10% por caso, até 40% | Casos anteriores com decisão |
| Descumprir medida preventiva | +20% por medida, até 80% | Ordem anterior da Agência |

Cabe à empresa provar o desconto. E parar por ordem da Agência não conta como parar por vontade própria.

AD

## O desconto encolhe a cada etapa
A tabela tem um número muito maior do que os outros. Parar cedo vale mais do que governança, redução do dano e cooperação somadas, que chegam a 45%. Aplicado à distribuidora:

GRAF|A mesma multa, conforme o momento em que a empresa para|Em reais, para valor-base de R$ 80 mil|elaboração própria, com base em ANPD (2023)
: Antes de qualquer investigação = 20000 | R$ 20 mil | *
: Com investigação aberta = 40000 | R$ 40 mil
: Com processo aberto = 56000 | R$ 56 mil
: Não parou = 80000 | R$ 80 mil

Da primeira barra à última, a empresa é a mesma e a falha também. O que muda é a data de um e-mail: aquele em que o dono manda suspender a entrega da lista. Os R$ 60 mil de diferença são o preço da demora.

Prometer não basta. O TikTok apresentou plano de conformidade e pediu o desconto. A Agência negou, porque o plano precisa estar cumprido e conferido para provar que a infração acabou (ANPD, 2026a). Se você está corrigindo, guarde a prova da execução: a tela do sistema, o comunicado ao parceiro, a confirmação de que os dados foram apagados.

Há ainda um desconto fora da fórmula. Quem desiste de recorrer e paga em dia reduz 25% do total (ANPD, 2023, art. 18). Sobre R$ 56 mil, seriam R$ 14 mil. No caso do TikTok, a opção baixaria a conta para R$ 115,3 milhões, e a empresa preferiu recorrer.

## Quando os descontos deixam de valer
Some agora 75% por parar cedo e 20% por governança. Restam 5% da base, R$ 4 mil. Só que o piso da infração grave é de R$ 12 mil. O segundo desconto, que na tabela vale R$ 16 mil, rende R$ 8 mil. O terceiro não renderia nada.

Com faturamento de R$ 1,5 milhão, a distribuidora teria valor-base de R$ 12 mil, igual ao piso. Nenhum atenuante mudaria um centavo. Abaixo disso, o piso manda sozinho, e a conclusão do texto se inverte: para a empresa muito pequena, o valor da multa não é o motivo para corrigir depressa.

O motivo passa a ser outro. Na infração leve ou média, sem repetição, a Agência pode ficar só na **advertência**, que não custa dinheiro (ANPD, 2023, art. 9º). E a lista de penas da lei inclui publicar a infração, bloquear e mandar apagar os dados (Brasil, 2018, art. 52). Para quem vive da base de clientes, perder o cadastro pesa mais do que R$ 12 mil. A indenização pedida pelos próprios clientes corre à parte e pode ser maior, como mostra o texto sobre o [custo de um vazamento no Brasil](/artigos/custo-de-vazamento-de-dados-brasil-2026/).

## Quem já foi punido
Órgãos públicos não pagam multa, mas recebem as outras penas, e por isso a lista mistura os dois grupos. Estes três casos mostram a variedade:

TAB|Três punições e o que as provocou|elaboração própria, com base em ANPD publica (2023) e ANPD (2026a; 2026b; 2026c)
| Quem | Quando | Pena | Motivo |
| Telekall | Julho de 2023 | R$ 14.400 e advertência | Uso sem motivo legal, falta de resposta e falta de encarregado |
| TikTok (ByteDance) | Agosto de 2026 | R$ 153,8 milhões, em recurso | Dados de crianças e adolescentes |
| Prefeitura de Feira de Santana | Outubro de 2026 | Seis advertências e publicação | Lista com dados de saúde exposta |

Na Europa, dois pesquisadores tentaram prever o valor das multas a partir das decisões. O país e outros dados do processo explicavam melhor a quantia do que o artigo violado (Ruohonen; Hjerppe, 2021). Aqui a fórmula é única e pública, o que torna o valor mais previsível. Até certo ponto.

Esse ponto é a contagem. A norma não diz quantas infrações existem quando um mesmo fato fere dois artigos. No TikTok, prevenção e prestação de contas foram contadas à parte. Dois meses depois, em Feira de Santana, foram absorvidas por outra infração (Prado, 2026). Como cada uma tem teto e piso próprios, a dúvida pode multiplicar a conta. A Agência prepara uma revisão da norma, com mudança nos marcos do desconto maior. Confira a versão em vigor antes de usar esta tabela em 2027.

Para a distribuidora, a decisão é simples e tem ordem. Primeiro, suspender a entrega da lista hoje, por escrito. Depois, pedir à financeira que apague o que recebeu e confirme. Em seguida, ver se havia [motivo legal para compartilhar o cadastro](/artigos/compartilhar-cadastro-de-clientes-com-grupo-e-parceiros-lgpd/). Se um ofício já chegou, o roteiro está em [como responder à notificação](/artigos/notificacao-da-anpd-documentos-e-prazos-para-responder/).
""",
 refs=["AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS (ANPD). **Resolução CD/ANPD nº 4, de 24 de fevereiro de 2023**. Regulamento de dosimetria e aplicação de sanções administrativas. Brasília, DF, 2023. Disponível em: <https://www.gov.br/anpd/pt-br/assuntos/noticias/anpd-publica-agenda-de-avaliacao-de-resultados-regulatorios/RESOLUOCD_ANPDN4.pdf>. Acesso em: 1 jan. 2027.","AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS (ANPD). **Relatório de instrução nº 2/2026**: ByteDance Brasil. Brasília, DF, 2026a. Disponível em: <https://www.gov.br/anpd/pt-br/centrais-de-conteudo/decisoes-em-processos-sancionadores/relatorio-de-instrucao-pub-no-2-2026-cgs-sfi-1.pdf>. Acesso em: 1 jan. 2027.","AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS (ANPD). **Despacho decisório nº 27/2026**: ByteDance Brasil. Brasília, DF, 24 ago. 2026b. Disponível em: <https://www.gov.br/anpd/pt-br/centrais-de-conteudo/decisoes-em-processos-sancionadores/despacho-decisorio-no-27-2026-cgs-sfi.pdf>. Acesso em: 1 jan. 2027.","AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS (ANPD). **Relatório de instrução nº 3/2026**: Prefeitura de Feira de Santana. Brasília, DF, 2026c. Disponível em: <https://www.gov.br/anpd/pt-br/centrais-de-conteudo/decisoes-em-processos-sancionadores/relatorio-de-instrucao-pub-no-3_2026_cgs_sfi.pdf>. Acesso em: 1 jan. 2027.","ANPD publica primeira sanção ao setor privado por descumprimento da LGPD. **Teletime**, 6 jul. 2023. Disponível em: <https://teletime.com.br/06/07/2023/anpd-publica-primeira-sancao-ao-setor-privado-por-descumprimento-da-lgpd/>. Acesso em: 1 jan. 2027.","BRASIL. **Lei nº 13.709, de 14 de agosto de 2018**. Lei Geral de Proteção de Dados Pessoais (LGPD). Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>. Acesso em: 1 jan. 2027.","PRADO, L. F. Multa “por infração”: o critério que falta à ANPD. **Teletime**, 4 dez. 2026. Disponível em: <https://teletime.com.br/04/12/2026/anpd-multas-infracao/>. Acesso em: 1 jan. 2027.","RUOHONEN, J.; HJERPPE, K. The GDPR enforcement fines at glance. **Information Systems**, 2021. Versão aberta. Disponível em: <https://arxiv.org/abs/2011.00946>. Acesso em: 1 jan. 2027."], pitch="Calculamos a faixa da sua multa, dizemos que descontos ainda cabem e reunimos a prova de cada um.",
 msg="Olá! Li o artigo sobre multa da ANPD e quero calcular o risco da minha empresa.",
 chamada="Você informa o faturamento sem tributos e o que aconteceu. Devolvemos a conta com e sem os descontos.",
 faq=[("A multa é sobre o faturamento da filial ou do grupo?", "A lei fala em faturamento da pessoa jurídica, do grupo ou do conglomerado no Brasil, no último exercício, sem os tributos. O teto de 2% usa essa referência ampla. Para o valor-base, a norma manda considerar o faturamento no ramo em que ocorreu a infração, quando a informação existe e está completa. Por isso convém ter a receita separada por atividade e documentada. Quem não entrega os números no prazo perde o controle da conta: a Agência define o valor e pode usar o limite máximo da categoria no Simples Nacional, mesmo que a receita real seja menor (ANPD, 2023, art. 11). Se a falha ocorreu em um ramo que responde por um quinto da receita, a diferença entre provar e não provar é de cinco vezes no valor-base."),
      ("Pagar a multa encerra o assunto?", "Encerra a multa. Ficam as medidas que a Agência tiver determinado, como corrigir o sistema, publicar a infração ou apagar os dados, e para algumas pode haver multa diária até o cumprimento. Também não impede ação dos clientes, do Procon ou do Ministério Público, que discutem outras coisas. Na decisão sobre o TikTok, por exemplo, havia multa diária de R$ 137 mil ligada à eliminação de dados. Antes de pagar com o desconto de 25%, confira se a empresa consegue cumprir o restante no prazo, porque a desistência do recurso vale para a decisão inteira."),
      ("Ter política de privacidade já conta como governança?", "Sozinha, dificilmente. O desconto de 20% pede regras de boas práticas e de governança ou medidas técnicas que funcionem, com prova. Uma política copiada, que ninguém na empresa conhece, mostra pouco. Conta a favor o conjunto em uso: registro das operações atualizado, treinamento com lista de presença, contrato com fornecedores, resposta a pedidos de clientes e correções feitas depois de um problema. A pequena empresa que nomeia um encarregado sem ser obrigada também ganha ponto de boa prática. O desconto pode ser obtido até a decisão, então vale começar mesmo com processo aberto."),
      ("Em quanto tempo a multa precisa ser paga?", "O prazo é de 20 dias úteis, contados da ciência da decisão, e dobra para empresa de pequeno porte (ANPD, 2023, art. 17). O recurso tem prazo próprio, de dez dias úteis, e suspende a parte contestada. Os dois correm juntos, e o mais curto vence primeiro. A decisão de recorrer ou aceitar o desconto de 25% precisa estar tomada em duas semanas. Pagar não impede recorrer, mas quem quer o desconto tem de desistir do recurso de forma expressa. Se a multa não for paga, segue para cobrança como dívida com o poder público.")],
 fontes=[], leia=["notificacao-da-anpd-documentos-e-prazos-para-responder","custo-de-vazamento-de-dados-brasil-2026","lgpd-fornecedor-contrato-quem-responde-vazamento"],
 casos=[("Descobri um uso de dados sem motivo legal", "Dizemos o que suspender hoje, redigimos o aviso aos parceiros e guardamos a prova, enquanto o desconto de 75% ainda é possível.", "Olá! Li o artigo sobre multa da ANPD. Descobri um uso de dados que pode estar errado."),
        ("Já tenho processo aberto na Agência", "Refazemos a conta, conferimos gravidade e número de infrações e apontamos que descontos ainda cabem antes que saia a decisão.", "Olá! Li o artigo sobre multa da ANPD. Tenho um processo aberto."),
        ("Quero saber o tamanho do meu risco", "Listamos os usos mais frágeis, calculamos a faixa da multa de cada um e dizemos qual corrigir primeiro com o dinheiro disponível.", "Olá! Li o artigo sobre multa da ANPD. Quero medir o risco da minha empresa.")],
 venda=dict(h="A mesma falha custa R$ 20 mil ou R$ 80 mil, conforme a data da correção", abre="Na distribuidora do exemplo, quatro datas dão quatro multas. Para aproveitar a menor, é preciso achar a falha antes da Agência e provar que ela acabou. Trabalhamos nessas duas pontas:", faz=["levantamos os usos de dados sem motivo legal claro;","calculamos a faixa de multa com o seu faturamento, com piso e teto;","organizamos a prova de cada correção, com data."], manda="Você envia o faturamento sem tributos e uma descrição do que a empresa faz com dados de clientes. Recebe a conta e a ordem do que corrigir.", prazo=None, msg="Olá! Li o artigo sobre multa da ANPD e quero a conta do meu caso."),
)
TEMA = "marca-software-e-dados"
OUTROS_TEMAS = []
SUBTEMA = "dados-e-lgpd"
AREA = "lgpd-e-compliance"
ANCORA = "Multa da ANPD: a conta, o piso e quem já foi punido"
CONVITE = ("Há um uso de dados que preocupa você? Calculamos a multa possível e o desconto que ainda cabe.", None)
CAPA = ("consult", lambda c: f'<g filter="url(#sh)"><g transform="translate(150 500)"><rect x="0" y="-80" width="70" height="80" rx="6" fill="url(#gold)"/><rect x="92" y="-160" width="70" height="160" rx="6" fill="url(#cream)"/><rect x="184" y="-224" width="70" height="224" rx="6" fill="url(#cream)"/><rect x="276" y="-320" width="70" height="320" rx="6" fill="url(#cream)"/></g></g>{c.coin(740, 310, 130, "75%", fs=84)}{c.arrow(1000, 210, 1000, 420)}')
