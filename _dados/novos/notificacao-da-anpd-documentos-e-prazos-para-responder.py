# -*- coding: utf-8 -*-
# contas: B101/contas.py, bloco 2
ARTIGO = dict(slug="notificacao-da-anpd-documentos-e-prazos-para-responder", data="2027-03-09", chip=("contratos", "LGPD"), crumb="Notificação da ANPD",
 title="Notificação da ANPD: documentos pedidos e prazo de resposta",
 h1="Chegou notificação da ANPD: que documentos ela costuma pedir e em quanto tempo responder?",
 desc="A mensagem não lida vale como recebida em dez dias úteis. Veja, dia a dia, o que a Agência pede, quem entrega cada documento e o que não responder custa.",
 alt="Ofício ligado por uma seta a um calendário de dez dias úteis, com uma pessoa ao lado",
 llms="Notificação da ANPD passo a passo: ciência eletrônica na consulta ou dez dias úteis após o envio (Resolução CD/ANPD 1/2021, art. 12), contagem em dias úteis, seis documentos mais pedidos (encarregado ou canal, registro das operações, base legal, aviso de privacidade, relatório de impacto, segurança e incidentes), prazo dobrado e prova de porte em 15 dias para pequenas empresas, obstrução como infração grave. Casos: 56 fiscalizados em 2026, Telekall, TikTok e balanço 2025 da CNIL.",
 curta="a Agência costuma pedir seis coisas: quem cuida dos dados, o registro das operações, o motivo legal de cada uso, o aviso de privacidade, o relatório de impacto e as medidas de segurança. O prazo vem na própria notificação e corre em dias úteis, mesmo que ninguém abra a mensagem. Não responder é infração separada.",
 corpo="""
## Segunda, 5 de abril: a mensagem chega e ninguém abre
Uma loja de móveis planejados de Uberlândia, com 12 empregados, ignorou dois pedidos de um cliente para apagar o cadastro. Ele reclamou à Agência Nacional de Proteção de Dados (ANPD), que fiscaliza a Lei Geral de Proteção de Dados (LGPD). Em 5 de abril de 2027, a Agência envia um ofício eletrônico. Ele cai no endereço de um funcionário que saiu em janeiro.

A história é inventada, com datas calculadas pelas regras de hoje. A falha é real e frequente. Em 2026, a Agência acompanhou 56 empresas e órgãos públicos para saber se tinham responsável pelos dados e canal de atendimento:

GRAF|Mais de um terço dos fiscalizados não respondeu|Número de agentes acompanhados pela ANPD em 2026, de um total de 56|Butcher (2026)
: Atenderam a tudo = 27 | 27
: Não responderam = 21 | 21 | *
: Ficaram com pendência = 8 | 8

Os 21 que silenciaram foram encaminhados à área de sanções. Os oito com pendência ganharam dez dias úteis para corrigir (Butcher, 2026). Quem respondeu mal ficou em situação melhor do que quem não respondeu.

## Segunda, 19 de abril: o prazo começa sem ninguém saber
Na via eletrônica, a empresa é considerada avisada no dia em que abre o documento. Se não abrir, o regulamento presume a leitura dez dias úteis depois do envio (ANPD, 2021, art. 12). No exemplo, isso ocorre em 19 de abril. Daí em diante o prazo corre, em dias úteis, sem contar o primeiro dia (art. 8º).

Suponha que o ofício dê dez dias úteis para responder. Com o feriado de 21 de abril no meio, o último dia é 4 de maio. Se o dono tivesse aberto a mensagem no dia 5, o prazo terminaria em 19 de abril. Deixar fechada deu duas semanas a mais, mas elas passaram sem que alguém trabalhasse.

Há um alívio para **agentes de pequeno porte**, grupo que reúne microempresa, empresa de pequeno porte, microempreendedor individual e startup, desde que não façam uso de alto risco. Os prazos que as normas fixam para entregar documentos dobram para eles (ANPD, 2022, art. 14). Quando o número de dias está escrito só no ofício, a regra é menos clara. Peça a dobra por escrito, antes do vencimento, e esteja pronto para provar o porte em até quinze dias (art. 5º).

AD

## De 20 a 23 de abril: juntar o que costumam pedir
Nenhuma norma traz a lista. Montamos esta com o que aparece em decisões e relatórios publicados. Na primeira empresa privada punida, a Telekall, a investigação tratava de motivo legal, registro das operações, relatório de impacto, encarregado e falta de resposta (ANPD publica, 2023). São os mesmos itens que voltam em casos maiores.

TAB|Os seis documentos mais pedidos e onde achá-los|elaboração própria, com base em ANPD (2021; 2026a; 2026b) e Brasil (2018)
| Documento | O que ele responde | Quem tem na loja |
| Nome e contato do encarregado, ou canal | Quem atende o cliente e a Agência | Dono ou administrativo |
| Registro das operações | Que dados existem, de quem e para quê | Cada setor preenche a sua parte |
| Tabela de motivos legais | Por que cada uso é permitido | Jurídico ou consultoria |
| Aviso de privacidade | O que foi dito ao cliente | Site e contrato |
| Relatório de impacto | Que riscos um uso sensível traz | Só se houver uso de risco |
| Segurança e plano de incidentes | Como se evita e se trata vazamento | Informática ou fornecedor |

**Encarregado** é a pessoa indicada para atender titulares e Agência. Empresa de pequeno porte não precisa nomear um, mas tem de manter canal (ANPD, 2022, art. 11). O **registro das operações** tem [modelo simplificado para pequenas](/artigos/registro-das-operacoes-de-dados-pequena-empresa-modelo-da-anpd/), de uma página. E nem todo negócio precisa do [relatório de impacto](/artigos/relatorio-de-impacto-lgpd-quando-fazer-e-quem-assina/).

O caso concreto acrescenta um sétimo item, que costuma ser o mais importante: a prova do que aconteceu. Para a loja, são os dois pedidos do cliente, com data, e o que foi feito. Ela deveria ter respondido no [prazo do pedido do titular](/artigos/pedido-do-titular-lgpd-como-responder-em-15-dias/), e é melhor apagar o cadastro agora do que discutir por quê.

## Até 4 de maio: responder o que foi perguntado
Uma resposta boa cabe em poucas páginas: número do processo, cada pergunta copiada e respondida abaixo, documentos numerados e o que foi corrigido, com data. Três cuidados evitam problema novo.

**Data verdadeira.** Se o registro não existia, faça e date de hoje. Documento com data antiga é desmentido pelo próprio arquivo e transforma uma falha comum em má-fé.

**Segredo do negócio.** A regra permite pedir sigilo de informação técnica, financeira ou comercial, e cabe à empresa pedir (ANPD, 2021, art. 5º, § 2º). Sem o pedido, o documento pode ficar acessível a terceiros.

**Correção antes da resposta.** Parar o erro antes que se abra investigação formal reduz uma multa futura em 75%. Mais tarde, a redução cai para 50% e depois 30%. A [conta completa está no texto sobre multas](/artigos/multa-da-anpd-como-e-calculada-e-quem-ja-foi-punido/). O primeiro ofício costuma ser a última chance do desconto maior, e isso muda a ordem do trabalho: primeiro corrigir, depois escrever.

O silêncio sai mais caro em qualquer hipótese. Não entregar o que foi pedido pode ser tratado como obstrução, classificada como infração grave (ANPD, 2021, art. 6º; 2023, art. 8º). A Telekall foi multada em R$ 7.200 pela falta de motivo legal e outros R$ 7.200 por descumprir o dever de atender à fiscalização. Metade da conta veio do segundo item. Na França, 14 organizações foram punidas em 2025 por não responder à autoridade, tantas quanto por falha de segurança (CNIL, 2026).

## Depois de maio: três caminhos
Com a resposta, a Agência pode encerrar, orientar e pedir regularização, ou abrir processo que termina em sanção. No processo, a defesa tem dez dias úteis, e depois cabe recurso em outros dez (ANPD, 2021, arts. 47 e 58). Um estudo da Universidade de Brasília sobre WhatsApp e Telegram concluiu que a fiscalização tem traços de modelo que tenta primeiro o acordo e guarda a punição para quem resiste, embora com falhas (Hamaoka, 2023).

O caso mais longo mostra o ritmo. A denúncia contra o TikTok é de março de 2021. O primeiro ofício saiu em maio de 2022, e a empresa respondeu em 27 dias. O auto de infração veio em novembro de 2024 e a multa, em agosto de 2026, cinco anos e cinco meses depois da denúncia (ANPD, 2026a). Ela ainda depende de recurso. Nesse tempo houve ofícios, reunião e plano de ajuste, e as respostas de 2022 foram lidas de novo em 2026. Guarde cópia de tudo o que enviar.

Quando a resposta rápida não é a melhor? Se a pergunta revela um vazamento que a empresa desconhecia, pare. Há prazo próprio, de dias, para [comunicar o incidente](/artigos/vazamento-de-dados-o-que-fazer-lgpd/), e ele não espera o ofício.

A loja de Uberlândia precisa de pouco para não repetir abril: um endereço de e-mail que não seja de uma pessoa, conferido por duas, e uma pasta com os seis documentos. Monte a sua antes de receber qualquer ofício. A tabela acima serve de índice. Antes de clicar em mensagem que se diz da Agência, confirme o número do processo pelos canais oficiais dela.
""",
 refs=["AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS (ANPD). **Resolução CD/ANPD nº 1, de 28 de outubro de 2021**. Regulamento do processo de fiscalização e do processo administrativo sancionador. Brasília, DF, 2021. Disponível em: <https://www.gov.br/anpd/pt-br/documentos-e-publicacoes/resolucao-cd-anpd-no1-2021>. Acesso em: 1 jan. 2027.","AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS (ANPD). **Resolução CD/ANPD nº 2, de 27 de janeiro de 2022**. Regulamento para agentes de tratamento de pequeno porte. Brasília, DF, 2022. Disponível em: <https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd/resolucao-cd-anpd-no-2-de-27-de-janeiro-de-2022>. Acesso em: 1 jan. 2027.","AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS (ANPD). **Resolução CD/ANPD nº 4, de 24 de fevereiro de 2023**. Regulamento de dosimetria e aplicação de sanções administrativas. Brasília, DF, 2023. Disponível em: <https://www.gov.br/anpd/pt-br/assuntos/noticias/anpd-publica-agenda-de-avaliacao-de-resultados-regulatorios/RESOLUOCD_ANPDN4.pdf>. Acesso em: 1 jan. 2027.","AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS (ANPD). **Relatório de instrução nº 2/2026**: ByteDance Brasil. Brasília, DF, 2026a. Disponível em: <https://www.gov.br/anpd/pt-br/centrais-de-conteudo/decisoes-em-processos-sancionadores/relatorio-de-instrucao-pub-no-2-2026-cgs-sfi-1.pdf>. Acesso em: 1 jan. 2027.","AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS (ANPD). **Relatório de instrução nº 3/2026**: Prefeitura de Feira de Santana. Brasília, DF, 2026b. Disponível em: <https://www.gov.br/anpd/pt-br/centrais-de-conteudo/decisoes-em-processos-sancionadores/relatorio-de-instrucao-pub-no-3_2026_cgs_sfi.pdf>. Acesso em: 1 jan. 2027.","ANPD publica primeira sanção ao setor privado por descumprimento da LGPD. **Teletime**, 6 jul. 2023. Disponível em: <https://teletime.com.br/06/07/2023/anpd-publica-primeira-sancao-ao-setor-privado-por-descumprimento-da-lgpd/>. Acesso em: 1 jan. 2027.","BRASIL. **Lei nº 13.709, de 14 de agosto de 2018**. Lei Geral de Proteção de Dados Pessoais (LGPD). Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>. Acesso em: 1 jan. 2027.","BUTCHER, I. ANPD: 48% das empresas e entidades avaliadas atendem exigências sobre proteção de dados. **Mobile Time**, 25 jun. 2026. Disponível em: <https://www.mobiletime.com.br/noticias/25/06/2026/anpd-investigacao-dados/>. Acesso em: 1 jan. 2027.","COMMISSION NATIONALE DE L’INFORMATIQUE ET DES LIBERTÉS (CNIL). **Sanctions et mesures correctrices**: bilan 2025. Paris, 9 fev. 2026. Disponível em: <https://cnil.fr/fr/bilan-sanctions-2025>. Acesso em: 1 jan. 2027.","HAMAOKA, S. P. **A aplicação da regulação responsiva no âmbito de fiscalização da Autoridade Nacional de Proteção de Dados (ANPD)**. 2023. Trabalho de conclusão de curso (Graduação em Direito) – Universidade de Brasília, Brasília, DF, 2023. Disponível em: <https://bdm.unb.br/handle/10483/37512>. Acesso em: 1 jan. 2027."], pitch="Recebeu um ofício ou uma reclamação? Contamos o prazo, montamos a pasta e escrevemos a resposta com as provas.",
 msg="Olá! Li o artigo sobre notificação da ANPD e preciso de ajuda para responder.",
 chamada="Você envia o ofício e a data em que ele chegou. Devolvemos o último dia do prazo e a lista do que juntar.",
 faq=[("Posso pedir mais prazo?", "Pode, e o pedido deve chegar antes do vencimento, com motivo concreto. Na solicitação de regularização, a norma admite uma prorrogação por igual período, se a empresa justificar por que não conseguiu cumprir (ANPD, 2021, art. 35, § 3º). Para outros pedidos de informação, o regulamento não traz número, e a decisão é da fiscalização. Ajuda mandar junto o que já está pronto e dizer o que falta, com data para cada item. Um pedido genérico, sem nenhum documento, passa a impressão de que o trabalho nem começou. Guarde o protocolo: ele prova que a empresa não ficou em silêncio enquanto esperava a resposta."),
      ("Preciso de advogado para responder?", "A norma não exige advogado para prestar informações. A empresa pode responder por um representante que conheça o assunto e tenha autonomia para falar. Ainda assim, cada frase vira prova. Admitir um uso sem motivo legal, ou descrever errado um compartilhamento, volta a aparecer no processo anos depois, como no caso do TikTok. Uma divisão que funciona é esta: quem opera o sistema descreve os fatos, e quem conhece a lei confere o texto antes do envio. Se já houver auto de infração, com prazo de defesa de dez dias úteis, procure apoio jurídico no primeiro dia."),
      ("A reclamação veio de um cliente. Posso falar com ele?", "Pode, e costuma ser bom. Atender o pedido que ele fez resolve a origem da reclamação e vira documento para a resposta. Escreva de forma curta: o que foi corrigido, em que data e como ele confirma. Não condicione a correção à retirada da queixa, porque o direito dele não depende disso e a proposta pode ser lida como pressão. Também não peça documentos além do necessário para confirmar a identidade. Depois, anexe a conversa ao processo. A Agência pode continuar a apuração mesmo com o cliente satisfeito, se entender que a falha atinge outras pessoas."),
      ("Somos pequenos. A Agência fiscaliza empresa do nosso tamanho?", "Sim. A primeira empresa privada punida foi a Telekall, com multa de R$ 14,4 mil. O porte muda o tratamento: registro simplificado, dispensa de encarregado, prazos dobrados em normas da Agência e multa calculada sobre faturamento menor. Ele não afasta o dever de responder. Também há exceção: empresa pequena que trata dados sensíveis em grande quantidade, ou de crianças com risco alto, perde as facilidades (ANPD, 2022, arts. 3º e 4º). Se for esse o seu caso, prepare os documentos na versão completa. A prova do enquadramento pode ser pedida, com prazo de até quinze dias.")],
 fontes=[], leia=["multa-da-anpd-como-e-calculada-e-quem-ja-foi-punido","registro-das-operacoes-de-dados-pequena-empresa-modelo-da-anpd","pedido-do-titular-lgpd-como-responder-em-15-dias"],
 casos=[("Recebi um ofício e não sei o prazo", "Conferimos a data em que a mensagem vale como lida, contamos os dias úteis com feriados e pedimos prorrogação ou prazo dobrado, se couber.", "Olá! Li o artigo sobre notificação da ANPD. Recebi um ofício e quero saber o prazo."),
        ("Não tenho os documentos pedidos", "Montamos o registro, a tabela de motivos legais e o aviso com a data de hoje, e escrevemos uma resposta que mostra o que foi corrigido.", "Olá! Li o artigo sobre notificação da ANPD. Faltam documentos para eu responder."),
        ("Um cliente ameaçou reclamar na Agência", "Lemos o pedido dele, dizemos o que precisa ser atendido e em que prazo, e deixamos a prova guardada caso a reclamação siga adiante.", "Olá! Li o artigo sobre notificação da ANPD. Um cliente disse que vai reclamar.")],
 venda=dict(h="Metade da primeira multa a empresa privada foi por falta de resposta", abre="A Telekall recebeu multa de R$ 7.200 pelo uso sem motivo legal e mais R$ 7.200 por não atender à fiscalização. A segunda parte depende só de ler, contar o prazo e enviar. Cuidamos disso com você:", faz=["contamos o prazo e pedimos dobra ou prorrogação antes que ele vença;","reunimos os seis documentos e a prova do caso;","escrevemos a resposta, com pedido de sigilo para o que for segredo do negócio."], manda="Você envia o ofício, a data de chegada e o que já existe de política e contrato. Recebe a lista do que falta e a resposta redigida.", prazo=None, msg="Olá! Li o artigo sobre notificação da ANPD e quero ajuda para responder no prazo."),
)
TEMA = "marca-software-e-dados"
OUTROS_TEMAS = []
SUBTEMA = "dados-e-lgpd"
AREA = "lgpd-e-compliance"
ANCORA = "Notificação da ANPD: os seis documentos e a contagem do prazo"
CONVITE = ("Chegou um ofício da ANPD? Contamos o prazo e montamos a resposta com você.", None)
CAPA = ("consult", lambda c: f'{c.doc(170, 130, 270, 380, 8)}{c.arrow(500, 320, 600, 320)}{c._cal(640, 175, "DIAS ÚTEIS", "10")}<g filter="url(#sh)"><g transform="translate(1040 360) scale(1.1)"><circle cy="-70" r="46" fill="url(#cream)"/><path d="M-84 90 q0 -100 84 -100 q84 0 84 100 z" fill="url(#cream)"/></g></g>')
