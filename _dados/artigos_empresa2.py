# -*- coding: utf-8 -*-
"""Continuação de artigos_empresa.py (mesmo formato)."""
P = "https://www.planalto.gov.br/ccivil_03/"
CC = (P + "leis/2002/l10406compilada.htm", "Código Civil")
CPC = (P + "_ato2015-2018/2015/lei/l13105.htm", "Código de Processo Civil")
CDC = (P + "leis/l8078compilado.htm", "Código de Defesa do Consumidor")

ARTIGOS = [
dict(slug="saida-de-socio-como-calcular-haveres", chip=("contratos", "Societário"), crumb="Saída de sócio",
 title="Saída de sócio: como calcular quanto ele recebe",
 h1="Saída de sócio: como calcular o valor da parte dele e pagar sem quebrar a empresa",
 desc="Como funciona a retirada de sócio: aviso de 60 dias, balanço de determinação, exemplo de cálculo dos haveres, prazo de 90 dias e cláusulas que evitam a briga.",
 alt="Quebra-cabeça de quatro peças com uma peça se afastando", llms="aviso, critério legal de cálculo, exemplo numérico, prazo de pagamento e cláusulas para o contrato social.",
 curta="o sócio avisa com 60 dias de antecedência e recebe o valor real da sua parte, apurado em balanço especial na data da saída, e não o valor escrito no contrato social. Se nada estiver combinado, a empresa paga em dinheiro, em 90 dias.",
 corpo="""
Sociedade quase nunca termina por causa de dinheiro, mas quase sempre emperra nele. Um sócio acha que a empresa vale o que ele sonhou; o outro, o que está no contrato social. Os dois erram. A lei tem um método, e ele só se aplica quando os sócios não combinaram outro.

## Três formas de sair
| Forma | Quem paga | Efeito no caixa da empresa |
| Venda das quotas a outro sócio ou a terceiro | O comprador | Nenhum |
| Retirada: o sócio exerce o direito de sair | A empresa | Alto: ela paga os haveres |
| Exclusão por falta grave | A empresa | Alto, e com risco de processo |

A venda é a saída mais barata para todos. A retirada é um direito: na sociedade por prazo indeterminado, basta avisar os demais com 60 dias. Na sociedade com prazo certo, é preciso provar justa causa na Justiça.

## Como se calcula o valor
Se o contrato social tem um critério, vale o critério. Se não tem, o Código de Processo Civil manda fazer um **balanço de determinação**: tudo o que a empresa tem e deve, a preço de saída, na data em que o sócio saiu. Entram imóveis pelo valor de mercado, estoque conferido, contas a receber que se espera receber e intangíveis, como a marca. Entram também as dívidas que ainda não apareceram, como processos trabalhistas.

Em setembro de 2025, a Terceira Turma do STJ decidiu que, se o contrato é omisso, não se soma a esse balanço a projeção de lucros futuros pelo fluxo de caixa descontado (REsp 2.223.719). Quem quer que o futuro conte precisa escrever isso no contrato.

### Exemplo: sócio com 25%
| Item | No balanço comum | No balanço de determinação |
| Caixa e contas a receber | R$ 400 mil | R$ 360 mil |
| Estoque | R$ 300 mil | R$ 270 mil |
| Imóvel | R$ 500 mil | R$ 900 mil |
| Marca | R$ 0 | R$ 150 mil |
| Dívidas | -R$ 600 mil | -R$ 600 mil |
| Processos em andamento | R$ 0 | -R$ 80 mil |
| **Patrimônio** | **R$ 600 mil** | **R$ 1 milhão** |
| **Parte de 25%** | **R$ 150 mil** | **R$ 250 mil** |

A diferença de R$ 100 mil é o tamanho da discussão. E o imóvel, que ninguém queria vender, é o que mais pesa.

AD

## Quando e como se paga
Sem acordo, o pagamento é em dinheiro, em 90 dias depois de apurado o valor. No exemplo, são R$ 250 mil de uma vez, de uma empresa com R$ 360 mil entre caixa e contas a receber. É por isso que a cláusula de parcelamento vale tanto quanto a de cálculo. Até a data da saída, o sócio participa dos lucros; depois dela, recebe só correção e juros sobre o que falta pagar.

## O roteiro da saída
1. **Leia o contrato social e o acordo de sócios** Critério, prazo, preferência dos demais e regra de não concorrência.
2. **Formalize a data** O aviso por escrito fixa o dia em que se tira a fotografia da empresa.
3. **Separe o que é urgente** Assinatura no banco, certificado digital, senhas, avais e procurações.
4. **Faça o balanço especial** Com contador e, se houver imóvel ou marca relevante, avaliador escolhido pelos dois lados.
5. **Negocie valor e parcelas no mesmo documento** Com garantia, correção e quitação.
6. **Registre a alteração na Junta** O sócio responde pelas obrigações anteriores por até dois anos depois do registro. Sem registro, o prazo não começa.
7. **Trate dos avais** Sair da sociedade não tira o nome do contrato do banco. A troca da garantia precisa do aceite do credor.

## Quatro cláusulas que evitam o processo
- **Critério de avaliação:** múltiplo do resultado, balanço especial ou média dos dois, com exemplo numérico no anexo.
- **Parcelamento:** número de parcelas, correção e limite mensal em relação ao faturamento.
- **Preferência:** prazo para os sócios cobrirem uma oferta de fora.
- **Não concorrência:** atividade, região e tempo definidos.

Se a saída for por falecimento, o cálculo é o mesmo, mas quem recebe são os herdeiros. A [holding familiar](/artigos/holding-familiar-o-que-e-como-funciona/) é uma das formas de preparar essa passagem.
""",
 pitch="A saída de um sócio é contrato, balanço, imposto e caixa ao mesmo tempo. O parecer mostra o valor pelos critérios possíveis, o imposto de cada caminho e uma proposta de parcelas que a empresa aguenta.",
 msg="Olá! Li o artigo sobre saída de sócio e quero organizar a minha sociedade.", chamada="Há um sócio saindo ou querendo sair? Mande o número de sócios, os percentuais e o que o contrato social diz.",
 faq=[("O sócio pode sair sem a concordância dos outros?", "Pode, na sociedade por prazo indeterminado, com aviso de 60 dias. A concordância só é necessária para vender as quotas a alguém de fora, se o contrato exigir."),
  ("O sócio que sai paga imposto?", "Paga imposto de renda sobre o ganho de capital, de 15% a 22,5%, calculado entre o que recebe e o custo das quotas na declaração."),
  ("Sócio que não colocou dinheiro recebe algo?", "Recebe, se tem quotas integralizadas. O que conta é o percentual no contrato social, salvo prova de que o capital prometido não foi pago."),
  ("A empresa pode descontar prejuízos causados pelo sócio?", "Pode discutir isso, com prova. O desconto automático, sem acordo ou decisão, costuma virar processo.")],
 fontes=[CC, CPC, ("https://conjur.com.br/2026-jul-16/apuracao-de-haveres-entre-o-balanco-de-determinacao-os-ativos-intangiveis-e-a-preservacao-da-empresa-2/", "Apuração de haveres nas decisões do STJ (Conjur, 16/7/2026)")],
 leia=["holding-familiar-o-que-e-como-funciona", "pro-labore-o-que-e-como-calcular", "como-dar-baixa-no-cnpj-encerrar-empresa"]),

dict(slug="cliente-nao-pagou-como-cobrar-notificacao-extrajudicial", chip=("credito", "Cobrança"), crumb="Como cobrar cliente",
 title="Cliente não pagou: como cobrar, com modelo de carta",
 h1="Cliente não pagou: como cobrar, da primeira mensagem ao protesto, com modelo de notificação",
 desc="Como cobrar cliente que não paga: calendário de cobrança, modelo de notificação extrajudicial em Word, cálculo de multa e juros, protesto e prazos para cobrar.",
 alt="Fatura vencida com carimbo e um calendário de cobrança", llms="calendário de cobrança, modelo de notificação em Word, cálculo de encargos, protesto e prazos de prescrição.",
 curta="cobre em até três dias, notifique por escrito em 15 e proteste em 30. Quanto mais velho o débito, menor a chance de receber. Baixe o modelo de notificação, preencha valor, origem e prazo, e envie com prova de recebimento.",
 corpo="""
A maior parte dos calotes não começa como calote. Começa como um atraso que ninguém cobrou. O cliente que deve a três fornecedores paga primeiro quem pergunta, e a empresa que espera noventa dias para "não ficar chata" entra na fila atrás de todo mundo.

BAIXAR|/baixar/modelo-notificacao-extrajudicial-cobranca.docx|Modelo de notificação extrajudicial de cobrança (Word)|Uma página, com valor, origem da dívida, prazo e consequência.

## Um calendário de cobrança que cabe na rotina
| Dia | O que fazer | Tom |
| 3 dias antes | Lembrete com boleto ou Pix | Serviço |
| 1 a 3 dias de atraso | Mensagem curta: houve algum problema? | Gentil |
| 7 dias | Ligação e proposta de data | Direto |
| 15 dias | Notificação por escrito, com prazo de cinco dias úteis | Formal |
| 30 dias | Protesto e suspensão de novas vendas a prazo | Firme |
| 45 a 60 dias | Acordo assinado ou cobrança judicial | Definitivo |

Escreva o calendário, dê a alguém a tarefa e siga. A régua funciona porque trata todos do mesmo jeito.

## Quanto cobrar de multa e juros
Vale o que está no contrato. Entre empresas, multa de até 10% e juros de 1% ao mês são comuns. Em venda a consumidor com crédito ou financiamento, a multa é limitada a 2%. Sem nada combinado, a lei manda corrigir pelo IPCA e somar juros pela taxa legal, que é a Selic menos o IPCA.

### Exemplo: R$ 10 mil com 60 dias de atraso
| Item | Conta | Valor |
| Principal | | R$ 10.000,00 |
| Multa de 10% | 10.000 × 10% | R$ 1.000,00 |
| Juros de 1% ao mês | 10.000 × 2% | R$ 200,00 |
| **Total, antes da correção** | | **R$ 11.200,00** |

Mostre a conta aberta. O devedor que entende o número negocia; o que recebe só o total discute.

AD

## O que a notificação precisa ter
1. **Quem cobra e quem deve** Nome, CNPJ ou CPF e endereço.
2. **De onde vem a dívida** Contrato, pedido, nota fiscal e data da entrega.
3. **Quanto é hoje** Principal, multa, juros e correção, linha por linha.
4. **Prazo e forma de pagar** Data limite e chave Pix ou boleto.
5. **O que acontece depois** Protesto, negativação e cobrança judicial, sem ameaça e sem exagero.
6. **Prova do envio** Carta com aviso de recebimento, cartório de títulos ou e-mail e WhatsApp indicados no contrato.

Não exponha o devedor. Mensagem em grupo, ligação para parente e aviso no local de trabalho podem gerar indenização e transformar quem cobra em quem paga.

## Protesto: por que funciona
O cartório avisa o devedor, que tem três dias úteis para pagar. Se não paga, o protesto aparece nas consultas de crédito e trava financiamento. Contrato, duplicata, cheque e nota promissória podem ser protestados, e em muitos estados o credor não adianta as custas: quem paga é o devedor, no cancelamento. O protesto também reinicia a contagem do prazo para cobrar, uma única vez.

## Até quando dá para cobrar
| Documento | Prazo |
| Contrato ou dívida líquida por escrito | 5 anos |
| Duplicata contra o comprador | 3 anos |
| Cheque, por execução | 6 meses depois do prazo de apresentação |
| Aluguel | 3 anos |

Contrato assinado pelo devedor e por duas testemunhas pode ser cobrado direto por execução. No contrato eletrônico, as testemunhas são dispensadas quando a plataforma de assinatura garante a integridade. Micro e pequenas empresas podem usar o Juizado Especial para valores de até 40 salários mínimos.

## Para não repetir
Venda a prazo pede três coisas antes da entrega: consulta de crédito, limite por cliente e um documento que valha na cobrança. O [prazo de recebimento custa dinheiro](/artigos/financiamento-ou-capital-de-giro-custo-total/) mesmo quando todos pagam em dia. Quando atrasam, custa a sua margem.
""",
 pitch="A cobrança que funciona junta contrato que vale na Justiça, régua de cobrança e limite de crédito. O trabalho começa pela carteira vencida e termina com a rotina que evita a próxima.",
 msg="Olá! Li o artigo sobre cobrança e tenho clientes em atraso na minha empresa.", chamada="Tem valores vencidos há mais de 30 dias? Mande o total, a quantidade de clientes e o documento que você tem de cada um.",
 faq=[("Notificação extrajudicial tem valor legal?", "Tem. Ela prova que o devedor foi avisado, fixa a data da cobrança e, em alguns contratos, é condição para rescindir. Mas não obriga a pagar: se ele não responder, siga para o protesto ou a cobrança judicial."),
  ("Posso mandar a notificação por WhatsApp?", "Pode, e é melhor quando o contrato indica o número como canal oficial. Guarde a conversa com a confirmação de leitura."),
  ("Posso parar de prestar o serviço por falta de pagamento?", "Em regra, sim, se o contrato prevê ou se o pagamento era a obrigação do cliente naquele momento. Avise por escrito, com prazo."),
  ("A empresa pode negativar o cliente?", "Pode, com aviso prévio enviado pelo cadastro de crédito e dívida comprovada. A negativação dura até cinco anos.")],
 fontes=[CC, CPC, CDC, (P + "leis/l9492.htm", "Lei 9.492/1997 (protesto)"), (P + "_ato2023-2026/2024/lei/l14905.htm", "Lei 14.905/2024 (juros e correção)")],
 leia=["financiamento-ou-capital-de-giro-custo-total", "recuperacao-judicial-o-que-e-como-funciona", "contratos-longo-prazo-reforma-tributaria-clausulas"]),

dict(slug="produto-com-defeito-quem-responde-loja-ou-fabricante", chip=("contratos", "Responsabilidade"), crumb="Produto com defeito",
 title="Produto com defeito: responde a loja ou o fabricante?",
 h1="Produto com defeito: quem responde, a loja ou o fabricante?",
 desc="Produto com defeito: quando a loja responde, quando é só o fabricante, prazos de 30 e 90 dias, o que fazer em acidente de consumo e como cobrar de volta.",
 alt="Caixa aberta com um produto rachado entre uma loja e uma fábrica", llms="diferença entre vício e acidente, prazos do CDC, recall, defesa da empresa e cobrança do fabricante.",
 curta="se o produto não funciona, loja e fabricante respondem juntos, e o cliente escolhe de quem cobrar. Se o defeito causou acidente, responde primeiro o fabricante; a loja só entra quando não identifica o fabricante ou conservou mal o produto. Quem paga pode cobrar do culpado.",
 corpo="""
O cliente volta com a caixa na mão e a loja responde "tem que ver com a fábrica". A frase é comum e, na maioria das vezes, está errada. Para o Código de Defesa do Consumidor, o que importa é o tipo de problema.

## Vício ou acidente: a diferença que decide tudo
| | Vício | Acidente de consumo |
| O que é | O produto não funciona, veio com falha ou vale menos | O defeito machuca alguém ou destrói outra coisa |
| Exemplo | Geladeira que não gela | Geladeira que pega fogo |
| Quem responde | Loja, distribuidor e fabricante, juntos | Fabricante, produtor, construtor ou importador |
| A loja responde? | Sempre | Se não houver fabricante identificado ou se ela conservou mal |
| Prazo do cliente | 30 dias (não durável) ou 90 dias (durável) | 5 anos para pedir indenização |

No defeito oculto, o prazo de 30 ou 90 dias só começa quando o problema aparece. No serviço, a lógica é parecida: a empresa responde pelo que prestou, mesmo sem intenção. O profissional liberal é a exceção, porque a culpa dele precisa ser provada.

## Os 30 dias para resolver
Diante de um vício, o fornecedor tem 30 dias para consertar. O prazo é para consertar, e não livra a empresa de pagar o prejuízo que o cliente teve enquanto esperava, segundo a Quarta Turma do STJ (REsp 1.935.157). Passados os 30 dias, o cliente escolhe entre três saídas: outro produto igual, o dinheiro de volta corrigido ou um desconto no preço. A empresa não escolhe por ele. Se o conserto comprometer a qualidade ou se o produto for essencial, a escolha é imediata.

AD

## O que fazer quando a reclamação chega
1. **Dê um protocolo** Data, produto, nota e descrição. O prazo de 30 dias começa aqui.
2. **Classifique** É falha do produto, mau uso, desgaste ou acidente? Fotografe antes de mexer.
3. **Responda em 48 horas** Mesmo que a resposta seja "estamos avaliando até tal dia". Silêncio vira reclamação pública.
4. **Acione o fabricante por escrito** Com o protocolo do cliente. Isso prepara a cobrança de volta.
5. **Resolva dentro do prazo** E guarde a prova: recibo de troca, ordem de serviço, comprovante de estorno.
6. **Registre a causa** Três casos iguais no mesmo lote pedem conversa com o fornecedor, e não mais três trocas.

## Quando houve acidente
Atenda a pessoa, preserve o produto e avise a seguradora antes de reconhecer qualquer valor. A empresa se livra da responsabilidade se provar uma de três coisas: que não colocou o produto no mercado, que o defeito não existe ou que a culpa foi só do consumidor ou de terceiro. Sem o produto guardado, a prova desaparece.

Se a empresa descobre depois da venda que o produto oferece perigo, precisa avisar as autoridades e os consumidores. É o recall. Ele vale também para o importador pequeno, que perante a lei ocupa o lugar do fabricante.

## Como a loja cobra do fabricante
Quem pagou ao consumidor pode cobrar de quem causou o defeito, em processo próprio ou no mesmo depois de paga a indenização. Na prática, a cobrança depende do contrato de fornecimento. Três cláusulas resolvem quase tudo:

- **Garantia e prazo de resposta** do fornecedor para casos de defeito.
- **Reembolso** de troca, frete e indenização, com lista de documentos.
- **Seguro** de responsabilidade civil do fabricante, com cópia da apólice.

Nas vendas entre empresas, dá para limitar a indenização em contrato. Com o consumidor, não. A diferença está na área de [responsabilidade civil](/areas-de-atuacao/responsabilidade-civil/).

## Quem vende pela internet
Além das regras acima, o cliente tem sete dias para desistir da compra sem dar motivo, com devolução total, inclusive do frete. Desistência não é defeito: controle os dois números separados, porque um fala da descrição do produto e o outro, da qualidade.
""",
 pitch="Reclamação de produto passa por atendimento, contrato com o fornecedor, seguro e provisão no caixa. O trabalho organiza o protocolo e acerta com o fornecedor quem paga a conta.",
 msg="Olá! Li o artigo sobre produto com defeito e quero organizar a política de trocas e garantias da empresa.", chamada="Quantas trocas a empresa fez no último trimestre, e quem pagou? Mande os números e o tipo de produto.",
 faq=[("A loja é obrigada a trocar o produto na hora?", "Em regra, não. Ela tem 30 dias para resolver o defeito. A troca imediata vale para produto essencial, quando o conserto compromete a qualidade ou quando a própria loja prometeu."),
  ("Quem paga o frete da devolução por defeito?", "O fornecedor. O consumidor não pode ter custo para exercer a garantia legal."),
  ("Produto de mostruário ou com desconto tem garantia?", "Tem garantia legal. O que não se pode reclamar depois é do defeito que foi informado por escrito antes da venda."),
  ("Empresa que compra de outra empresa tem os mesmos direitos?", "Depende. Quem compra para revender ou como insumo segue o Código Civil e o contrato. A empresa pequena, em desvantagem clara, pode conseguir a proteção do consumidor.")],
 fontes=[CDC, CC, ("https://www.migalhas.com.br/quentes/431184/stj-fornecedor-responde-por-danos-materiais-mesmo-no-prazo-de-reparo", "STJ: fornecedor responde por danos mesmo no prazo de reparo (Migalhas)")],
 leia=["cliente-nao-pagou-como-cobrar-notificacao-extrajudicial", "contratos-longo-prazo-reforma-tributaria-clausulas", "vazamento-de-dados-o-que-fazer-lgpd"]),

dict(slug="nr-1-riscos-psicossociais-o-que-a-empresa-precisa-fazer", chip=("consult", "Trabalhista"), crumb="NR-1 e riscos psicossociais",
 title="NR-1 e riscos psicossociais: o que a empresa deve fazer",
 h1="NR-1 e riscos psicossociais: o que a empresa precisa fazer antes de março de 2027",
 desc="NR-1 e riscos psicossociais: o que está valendo com as multas suspensas até março de 2027, quem precisa de PGR, documentos exigidos e plano de 60 dias.",
 alt="Prancheta com lista de riscos ao lado de um calendário de março de 2027", llms="situação no STF, quem precisa de PGR e AEP, documentos, exemplos de medidas e plano de 60 dias.",
 curta="a obrigação de avaliar riscos como assédio, sobrecarga e metas abusivas está em vigor. O que está suspenso, até março de 2027, são as multas. Toda empresa com empregado precisa da avaliação ergonômica preliminar; o PGR é dispensado para parte das pequenas.",
 corpo="""
A norma mudou, as multas começaram e pararam duas vezes, e muita empresa concluiu que não precisa fazer nada. É a leitura mais cara. A suspensão alcança a punição administrativa. A indenização por assédio, a doença reconhecida como do trabalho e o afastamento continuam chegando pela Justiça e pelo INSS.

## O que está valendo hoje
Em 17 de dezembro de 2026, o ministro André Mendonça, do STF, prorrogou por mais 90 dias a suspensão das penalidades ligadas aos riscos psicossociais, contados de 23 de dezembro. O prazo vai até março de 2027 e pode ser renovado. Enquanto isso, os auditores orientam, mas não multam por esses itens. A NR-1 e as demais normas continuam em vigor.

## O que são riscos psicossociais
São fatores da organização do trabalho que podem adoecer as pessoas. Não se trata de avaliar a vida pessoal nem a saúde mental de ninguém, e sim o trabalho.

| Fator | Como aparece na empresa pequena |
| Sobrecarga | Uma pessoa faz o trabalho de duas desde a última demissão |
| Metas e pressão | Ranking exposto no grupo, cobrança à noite |
| Assédio | Gritos, apelidos, isolamento, investida sexual |
| Falta de clareza | Três chefes, ordens que se contradizem |
| Jornada | Hora extra toda semana, folga cancelada |
| Violência de terceiros | Cliente que ameaça quem está no balcão |

## Quem precisa de quê
| Empresa | PGR com inventário de riscos | Avaliação ergonômica preliminar (AEP) |
| MEI sem empregado | Não | Não |
| Micro e pequena, grau de risco 1 ou 2, sem exposição a agentes físicos, químicos e biológicos | Dispensada, com declaração | Sim |
| Demais empresas com empregados | Sim | Sim |

Segundo o Ministério do Trabalho, a AEP passa a ser a prova da gestão de riscos nas pequenas dispensadas do PGR. O próprio ministério esclareceu outros dois pontos: não é obrigatório contratar psicólogo, e aplicar questionário, sozinho, não cumpre a norma.

AD

## Um plano de 60 dias
1. **Dias 1 a 10: junte o que já existe** Afastamentos, faltas, demissões, horas extras e reclamações dos últimos doze meses, por setor.
2. **Dias 11 a 25: ouça a equipe** Conversa em grupo pequeno ou pesquisa anônima com poucas perguntas. Com menos de dez pessoas, prefira alguém de fora para ouvir.
3. **Dias 26 a 35: registre os riscos** Para cada setor, o fator, quem está exposto, a gravidade e a chance de acontecer. Vai para o inventário ou para a AEP.
4. **Dias 36 a 45: escolha poucas medidas** Duas por setor, com responsável e data. Plano de ação com trinta itens não sai do papel.
5. **Dias 46 a 60: comece e comprove** Faça, registre, date e assine. Marque a revisão, que deve ocorrer no máximo a cada dois anos ou quando algo mudar.

### Medidas que custam pouco
- Horário limite para mensagem de trabalho, inclusive da diretoria.
- Meta com critério escrito e conversa individual, sem exposição no grupo.
- Canal para relatar assédio, com quem recebe e em quanto tempo responde. Empresa obrigada a ter CIPA já precisa desse canal, pela Lei 14.457/2022.
- Substituto definido para férias e afastamento.
- Protocolo para cliente agressivo: quem assume e quando chamar a polícia.

## Os documentos que provam
Inventário de riscos, plano de ação e critérios usados, datados e assinados, mais a AEP. Guarde também as listas de presença dos treinamentos e o registro das denúncias apuradas, com sigilo. Numa ação trabalhista, a pergunta é o que a empresa sabia e o que fez.

## Quanto custa não fazer
Um afastamento por transtorno mental reconhecido como do trabalho traz estabilidade de doze meses na volta, depósito de FGTS durante a licença e risco de indenização. Some o substituto e o tempo da chefia. Para uma empresa de vinte pessoas, um caso por ano costuma custar mais do que o programa inteiro.
""",
 pitch="A NR-1 é gestão, não só papel. O trabalho junta a regra trabalhista, os números de afastamento e hora extra e a rotina de cada setor, em conjunto com o técnico de segurança da empresa.",
 msg="Olá! Li o artigo sobre a NR-1 e quero preparar a minha empresa antes de março.", chamada="Quantos empregados a empresa tem e quantos se afastaram neste ano? Mande os números e a atividade.",
 faq=[("As multas da NR-1 estão valendo?", "As ligadas aos riscos psicossociais estão suspensas pelo STF até março de 2027. As demais exigências da norma continuam sujeitas a autuação."),
  ("Empresa pequena precisa cumprir a NR-1?", "Precisa, se tem empregado. Parte das micro e pequenas é dispensada do PGR, mas não da avaliação ergonômica preliminar nem da prevenção."),
  ("É obrigatório contratar psicólogo?", "Não. A empresa define um responsável com conhecimento técnico adequado. Um psicólogo do trabalho pode ajudar, mas a norma não exige."),
  ("Pesquisa de clima serve?", "Serve como apoio. Os resultados precisam entrar na AEP ou no inventário de riscos e gerar medidas.")],
 fontes=[("https://noticias.stf.jus.br/postsnoticias/riscos-psicossociais-no-trabalho-stf-prorroga-ate-marco-suspensao-de-penalidades-previstas-na-nr-1/", "STF, suspensão das penalidades até março"), ("https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/inspecao-do-trabalho/manuais-e-publicacoes/2026/perguntas-e-respostas-gro-pgr-maio-2026", "Ministério do Trabalho, perguntas e respostas sobre GRO e PGR (maio/2026)"), (P + "_ato2019-2022/2022/lei/l14457.htm", "Lei 14.457/2022 (prevenção ao assédio)")],
 leia=["pro-labore-o-que-e-como-calcular", "vazamento-de-dados-o-que-fazer-lgpd", "consultoria-reforma-tributaria-para-empresas"]),

dict(slug="vazamento-de-dados-o-que-fazer-lgpd", chip=("tool", "LGPD"), crumb="Vazamento de dados",
 title="Vazamento de dados: o que a empresa faz em 3 dias",
 h1="Vazamento de dados na empresa: o que fazer nas primeiras 72 horas",
 desc="Vazamento de dados: roteiro das primeiras 72 horas, quando avisar a ANPD e os clientes, prazo em dobro para a pequena empresa, multas e o que registrar.",
 alt="Cadeado aberto com dados saindo e um relógio marcando três dias", llms="roteiro por hora, critérios para comunicar, prazos da ANPD, multas e registro do incidente.",
 curta="contenha o acesso, descubra o que vazou e decida se há risco relevante para as pessoas. Se houver, avise a ANPD e os titulares em três dias úteis, prazo que é contado em dobro para a pequena empresa. Avisar ou não, registre o incidente e guarde por cinco anos.",
 corpo="""
Na pequena empresa, o vazamento raramente parece filme de hacker. É a planilha de clientes enviada ao e-mail errado, o WhatsApp da loja clonado, o ex-funcionário que ainda tem a senha, o notebook furtado. As primeiras horas decidem se aquilo será um susto ou um processo.

## O que conta como incidente
Qualquer acesso, perda, alteração ou divulgação não autorizada de dado pessoal. Não precisa ter má-fé nem dano provado. Papel também conta: a pasta de currículos no lixo é um incidente.

## O roteiro das primeiras 72 horas
1. **Primeira hora: contenha** Troque senhas, derrube sessões abertas, desligue da rede a máquina afetada sem formatar. Se for WhatsApp, avise os contatos por outro canal.
2. **Até 6 horas: preserve a prova** Capturas de tela, registros do sistema, cabeçalho dos e-mails, nome de quem percebeu e a hora.
3. **Até 24 horas: dimensione** Quais dados, de quantas pessoas, desde quando e quem teve acesso. Se o sistema é de fornecedor, exija as respostas por escrito.
4. **Até 48 horas: avalie o risco** Use o quadro abaixo e anote o motivo da decisão.
5. **Até 72 horas: comunique e corrija** Avisos prontos, falha fechada, responsável definido para responder às pessoas.

## Precisa avisar? O quadro da decisão
| Situação | Risco | Avisar? |
| Lista com nome e e-mail enviada a um parceiro, que apagou e confirmou | Baixo | Em geral não; registre |
| CPF, endereço e telefone de muitos clientes | Médio a alto | Em geral sim |
| Senha, cartão ou dado bancário | Alto | Sim |
| Dado de saúde, biometria ou de criança | Alto | Sim |
| Notebook furtado com disco criptografado | Baixo | Em geral não; registre |

A regra é avisar quando o incidente possa causar risco ou dano relevante, como fraude, discriminação ou exposição.

AD

## Prazos e conteúdo do aviso
O prazo é de **três dias úteis** a partir do momento em que a empresa sabe que dados pessoais foram afetados. Para agentes de pequeno porte, a contagem é em dobro. Se faltar informação, comunique o que há e complete em até 20 dias úteis.

O aviso às pessoas diz, em linguagem simples, o que aconteceu, quais dados, quais os riscos, o que a empresa fez e o que cada um pode fazer para se proteger. Um texto curto e direto evita metade das perguntas:

- "No dia 10, um e-mail com o seu nome, CPF e telefone foi enviado por engano a outra empresa."
- "Pedimos a exclusão e recebemos a confirmação no mesmo dia."
- "Desconfie de ligações que peçam senha ou pagamento em nosso nome."

## Multa e indenização
A ANPD pode advertir, multar em até 2% do faturamento, com teto de R$ 50 milhões por infração, e mandar bloquear ou eliminar os dados. Ela considera a boa-fé, a rapidez e as medidas adotadas. Empresa que avisou, corrigiu e tem registro fica em posição muito melhor do que a que foi descoberta.

Na Justiça, as turmas do STJ ainda divergem. Em 2025, a Terceira Turma decidiu que divulgar dados pessoais sem consentimento já presume o dano moral, e a Quarta Turma exigiu prova do prejuízo (REsp 2.221.650). Enquanto a divergência não se resolve, trate todo incidente como possível processo.

## O que deixar pronto antes
- Lista de quem tem acesso a quê, revista a cada saída de empregado.
- Verificação em duas etapas no e-mail, no WhatsApp e no banco.
- Contrato com fornecedor de sistema prevendo aviso em 24 horas.
- Um responsável e um canal de privacidade que alguém realmente lê.
- Modelo de registro de incidente: data, dados, pessoas, risco, decisão e medidas.

A dispensa de nomear encarregado, que vale para boa parte das pequenas, não dispensa nada dessa lista. O restante da preparação está na área de [LGPD e compliance](/areas-de-atuacao/lgpd-e-compliance/).
""",
 pitch="Um incidente envolve direito, tecnologia, atendimento e contrato com fornecedor. A preparação cabe em poucas semanas: mapa de dados, acessos, contratos e um plano de resposta testado.",
 msg="Olá! Li o artigo sobre vazamento de dados e quero preparar a minha empresa.", chamada="Aconteceu um incidente ou quer se preparar? Mande o tipo de dado que a empresa guarda e quantas pessoas há na base.",
 faq=[("Qual é o prazo para avisar a ANPD?", "Três dias úteis a partir do conhecimento de que dados pessoais foram afetados, contados em dobro para agentes de pequeno porte."),
  ("Preciso avisar os clientes ou só a ANPD?", "Os dois, quando há risco ou dano relevante. O aviso às pessoas deve ser individual sempre que possível."),
  ("Se o vazamento foi no sistema do fornecedor, quem responde?", "A empresa que coleta os dados responde perante os clientes e depois pode cobrar do fornecedor. Por isso o contrato deve prever prazo de aviso e responsabilidade."),
  ("Empresa pequena é multada pela LGPD?", "Pode ser. As regras são mais simples, mas a primeira multa da ANPD, em 2023, foi aplicada a uma microempresa.")],
 fontes=[(P + "_ato2015-2018/2018/lei/l13709.htm", "LGPD (Lei 13.709/2018)"), ("https://www.gov.br/anpd/pt-br/canais_atendimento/agente-de-tratamento/comunicado-de-incidente-de-seguranca-cis", "ANPD, comunicação de incidente de segurança"), ("https://www.migalhas.com.br/quentes/440345/stj-fortalece-protecao-de-dados-ao-reconhecer-dano-moral-presumido", "STJ, Terceira Turma: dano moral presumido (Migalhas, 17/9/2025)"), ("https://www.migalhas.com.br/quentes/445198/stj-indenizacao-por-compartilhamento-de-dados-exige-prova-de-dano", "STJ, Quarta Turma: prova do dano (Migalhas, 26/11/2025)")],
 leia=["registro-de-marca-no-inpi-passo-a-passo", "produto-com-defeito-quem-responde-loja-ou-fabricante", "nr-1-riscos-psicossociais-o-que-a-empresa-precisa-fazer"]),

dict(slug="distrato-imovel-na-planta-quanto-devolver", chip=("preco", "Imobiliário"), crumb="Distrato de imóvel na planta",
 title="Distrato de imóvel na planta: quanto devolver",
 h1="Distrato de imóvel na planta: quanto a construtora devolve e em que prazo",
 desc="Distrato de imóvel na planta: multa de 25% ou 50%, corretagem, prazo de 180 dias, exemplo com números, atraso de obra e regras próprias dos loteamentos.",
 alt="Prédio em construção com um contrato rasgado e moedas voltando", llms="percentuais da Lei 13.786/2018, exemplo de cálculo, prazos de devolução, atraso de obra e loteamento.",
 curta="se o comprador desiste, a construtora desconta a corretagem e uma multa de até 25% do que foi pago, ou de até 50% com patrimônio de afetação. O saldo é devolvido em 180 dias depois do distrato ou em 30 dias depois do habite-se, conforme o caso.",
 corpo="""
A desistência chega por três motivos: o comprador perdeu renda, o banco negou o financiamento ou a obra atrasou. Os dois primeiros seguem uma conta. O terceiro segue outra, em que quem paga é a construtora. Misturar os casos é o que leva a maioria dos distratos para a Justiça.

## A conta quando o comprador desiste
| Item | Sem patrimônio de afetação | Com patrimônio de afetação |
| Corretagem | Descontada por inteiro | Descontada por inteiro |
| Multa máxima | 25% do valor pago | 50% do valor pago |
| Prazo para devolver | 180 dias depois do distrato | 30 dias depois do habite-se |
| Se a unidade for revendida antes | 30 dias depois da revenda | 30 dias depois da revenda |

Se o comprador já recebeu as chaves, descontam-se também condomínio, impostos e uma taxa de uso de 0,5% ao mês sobre o valor do contrato.

### Exemplo: R$ 80 mil pagos à construtora
O comprador pagou ainda R$ 16 mil de corretagem, à parte, que não voltam.

| | Sem afetação (25%) | Com afetação (50%) |
| Pago à construtora | R$ 80.000 | R$ 80.000 |
| Multa | R$ 20.000 | R$ 40.000 |
| **A devolver, com correção** | **R$ 60.000** | **R$ 40.000** |

Os percentuais são teto. O contrato pode prever menos, e a Justiça pode reduzir a multa que considerar excessiva.

AD

## Duas saídas em que não há multa
- **Arrependimento em sete dias:** em contrato assinado no estande ou fora da sede da empresa, o comprador pode desistir em sete dias e recebe tudo, inclusive a corretagem.
- **Comprador substituto:** se quem desiste apresenta outra pessoa para assumir o contrato, com aprovação da construtora e do cadastro, a multa não se aplica.

## Quando a obra atrasa
A lei aceita 180 dias de tolerância, se estiverem no contrato de forma clara e destacada. Depois disso, o comprador em dia escolhe:

| Escolha | O que recebe |
| Desfazer o contrato | Tudo o que pagou, com correção, mais a multa do contrato, em até 60 dias |
| Esperar o imóvel | Indenização de 1% ao mês sobre o que pagou |

As duas penalidades não se somam. Para a construtora com 100 unidades e R$ 80 mil recebidos de cada comprador, cada mês além da tolerância custa R$ 80 mil. É um número para colocar no cronograma antes de prometer a data.

## Lote tem regra própria
No loteamento, a multa e as despesas ficam limitadas a 10% do valor atualizado do contrato, e a taxa de uso vai até 0,75% ao mês. A devolução pode ser feita em até 12 parcelas, com carência de 180 dias se a obra não terminou, ou de 12 meses se já terminou.

## O roteiro do distrato
1. **Identifique o motivo** Desistência, financiamento negado ou atraso. Cada um leva a uma conta.
2. **Confira o quadro-resumo** A lei exige que o contrato comece com ele, com as consequências da desistência em destaque. Sem isso, a cláusula fica fraca.
3. **Veja a matrícula** Ela mostra se há patrimônio de afetação.
4. **Apresente a conta por escrito** Pago, correção, descontos, saldo e data.
5. **Assine e libere a unidade** O distrato assinado permite revender, e a revenda antecipa o pagamento.
6. **Ajuste os tributos** A venda desfeita muda a base do que foi recolhido. Combine o tratamento com a contabilidade no mesmo mês.

## Antes do distrato, tente estas três
Alongar as parcelas, trocar por unidade menor ou suspender a cobrança por alguns meses costuma custar menos do que devolver dinheiro e revender. A construtora evita a saída de caixa e o comprador não perde a multa. Para os contratos novos, vale rever a minuta junto com a [mudança de imposto na venda de imóveis](/artigos/reforma-tributaria-aluguel-venda-imoveis/).
""",
 pitch="Distrato é contrato, caixa e imposto. O trabalho calcula o que é devido, compara com a renegociação e ajusta a minuta para que o próximo caso já venha com a conta pronta.",
 msg="Olá! Li o artigo sobre distrato de imóvel na planta e quero revisar os contratos da minha empresa.", chamada="Tem distratos em aberto ou contratos antigos em uso? Mande a quantidade de unidades e a data da minuta.",
 faq=[("A construtora pode ficar com 50% do valor pago?", "Só quando o empreendimento tem patrimônio de afetação, e a multa precisa estar no contrato. Fora disso, o teto é de 25%."),
  ("O financiamento foi negado. Há multa?", "Em regra, sim, porque o risco do crédito costuma ser do comprador. O contrato pode prever saída diferente, e a prova de promessa do vendedor muda o resultado."),
  ("A corretagem é devolvida?", "Na desistência do comprador, não, se o valor foi informado de forma clara. No arrependimento em sete dias e no atraso da construtora, ela entra na devolução."),
  ("A regra vale para contratos antigos?", "A Lei 13.786 é de 27 de dezembro de 2018. Contratos anteriores seguem o entendimento dos tribunais da época, que costuma admitir retenção de 10% a 25%.")],
 fontes=[(P + "_ato2015-2018/2018/lei/l13786.htm", "Lei 13.786/2018 (distrato)"), (P + "leis/l4591.htm", "Lei 4.591/1964 (incorporações)"), ("https://www.stj.jus.br/sites/portalp/Paginas/Comunicacao/Noticias/2025/26082025-Prazo-para-pedir-restituicao-de-corretagem-por-atraso-na-entrega-do-imovel-e-de-dez-anos--define-Segunda-Secao.aspx", "STJ, corretagem e atraso na entrega (26/8/2025)")],
 leia=["reforma-tributaria-aluguel-venda-imoveis", "contrato-de-arrendamento-rural-modelo-e-regras", "contratos-longo-prazo-reforma-tributaria-clausulas"]),

dict(slug="contador-ou-advogado-tributarista-qual-a-diferenca", chip=("consult", "Gestão"), crumb="Contador ou advogado",
 title="Contador ou advogado tributarista: qual a diferença?",
 h1="Contador ou advogado tributarista: quem chamar primeiro?",
 desc="Chegou uma cobrança ou uma dúvida de imposto e você não sabe quem chamar? Veja o que cada um resolve, com exemplos e o prazo atual para se defender.",
 alt="Balança com uma calculadora de um lado e um documento do outro", llms="o que cada um resolve, tabela por situação, exemplo do Simples em março de 2027 e prazo de defesa de 20 dias úteis.",
 curta="o contador calcula, registra e declara os impostos. O advogado tributarista interpreta a lei e defende a empresa. Se a dúvida é quanto pagar, comece pelo contador. Se você acha que a cobrança está errada, chame os dois.",
 corpo="""
Quando aparece um problema de imposto, quase todo dono de empresa liga para o contador. É natural: em uma pesquisa do Sebrae divulgada pelo conselho de contabilidade de São Paulo em 2023, 53% dos empresários disseram usar informações dele para decidir, e imposto era o assunto mais procurado.

Muitas vezes, essa ligação resolve. Em outras, a resposta depende de um contrato que o contador nunca viu ou de uma discussão que já virou processo. Aí ele precisa de companhia.

## Quem chamar em cada situação
| O que aconteceu | Comece por | Chame também |
| Uma guia, declaração ou nota saiu errada | Contador | Advogado, se já houver cobrança |
| Preciso escolher entre Simples e regime regular | Contador | Consultor ou advogado, para ler os contratos |
| Tenho um contrato longo que não fala de imposto | Consultor ou advogado | Contador, para calcular o efeito no preço |
| Recebi um auto de infração | Advogado | Contador, que tem os documentos |
| Um sócio vai entrar ou sair | Consultor ou advogado | Contador, para o balanço |
| Vou comprar ou vender um imóvel da empresa | Contador e advogado | Corretor, para o preço e a negociação |
| A obra ficou mais cara que o combinado | Engenheiro, para medir | Advogado, para o contrato |

AD

## Um exemplo para março de 2027
Imagine uma empresa de manutenção no Simples que atende indústrias. Entre 1º e 31 de março de 2027, ela precisa decidir se vai recolher IBS e CBS pelo [regime regular](/artigos/reforma-tributaria-simples-nacional-o-que-muda/) no segundo semestre.

O contador sabe quanto ela fatura, o que compra e quanto vende para outras empresas. Com isso, faz a conta. Só que a conta parte de um preço, e o preço está preso em contratos. Se eles não permitem reajuste quando o imposto muda, a opção que parecia melhor na planilha pode sair cara.

Pegue um contrato de R$ 10 mil por mês, só como exemplo. Se o imposto sobre ele subir R$ 500 e o preço não puder mudar, são R$ 3 mil a menos na margem em seis meses.

Por isso vale colocar os dois para conversar antes do prazo. Melhor descobrir em fevereiro que o [contrato não deixa reajustar](/artigos/contratos-longo-prazo-reforma-tributaria-clausulas/) do que em julho, com a opção já feita.

## Recebi um auto de infração. Quanto tempo tenho?
Na Receita Federal, o prazo é de **20 dias úteis** para intimações feitas desde 14 de janeiro de 2026. Se você leu em algum lugar que são 30 dias, o texto é da regra antiga. A contagem para entre 20 de dezembro e 20 de janeiro. Estados e municípios têm regras próprias, então confira o prazo na notificação.

Anote o dia em que a empresa recebeu o auto e mande o documento inteiro, com anexos, para o contador e para o advogado. Peça ao contador as declarações e notas daquele período. E, antes de pagar ou parcelar, pergunte aos dois se vale a pena contestar.

## Os dois podem trabalhar juntos?
Podem, e para a empresa costuma ser mais simples. Você deixa de levar recado de um para o outro, e todo mundo olha para os mesmos números. Na Soléo Consultoria Empresarial, [é assim que trabalhamos](/parceiros/): o contador da empresa recebe o parecer e pode participar da reunião de entrega.

## Três perguntas para a próxima conversa com o seu contador
- Você já fez a conta de como a minha empresa fica com CBS e IBS?
- Tem algum contrato meu que preocupa você?
- O que eu preciso mandar para fecharmos isso antes de março?
""",
 pitch="Você fica com o seu contador, e nós trabalhamos com ele.",
 msg="Olá! Li o artigo sobre contador e advogado tributarista e quero falar sobre a minha empresa.", chamada="Alguma resposta do seu contador deixou dúvida? Traga para a primeira reunião.",
 faq=[("Preciso trocar de contador para contratar uma consultoria?", "Não. A consultoria trabalha com o contador que já atende a empresa, e a contabilidade continua com ele."),
  ("Quem escolhe entre o Simples e o regime regular?", "Quem decide é o dono da empresa. O contador faz a conta, e o consultor ou o advogado lê os contratos para ver se o preço pode mudar."),
  ("Recebi uma cobrança. Pago ou contesto?", "Antes de pagar ou parcelar, mostre o documento ao contador e ao advogado. Na Receita Federal, o prazo de defesa de um auto de infração é de 20 dias úteis.")],
 fontes=[("https://www.gov.br/receitafederal/pt-br/centrais-de-conteudo/publicacoes/perguntas-e-respostas/piloto-da-reforma-tributaria/perguntas-e-respostas-prazos-processuais-v1.pdf", "Receita Federal, perguntas e respostas sobre prazos processuais"),
  ("https://jornalcontabil.com.br/noticia/53-dos-empresarios-utilizam-informacoes-dos-contadores-para-tomar-decisoes-em-seus-negocios/", "Jornal Contábil, com dados do Sebrae e do CRCSP")],
 leia=["planejamento-tributario-2027-empresas", "contratos-longo-prazo-reforma-tributaria-clausulas", "consultoria-reforma-tributaria-para-empresas"]),
]
