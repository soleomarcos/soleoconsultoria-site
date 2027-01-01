# -*- coding: utf-8 -*-
# contas: B095/contas.py, bloco 6
ARTIGO = dict(slug="impugnar-edital-prazo-e-efeito", data="2027-03-05", chip=("contratos", "Licitações"), crumb="Impugnar o edital",
 title="Impugnar o edital: prazo, efeito e o que escrever no pedido",
 h1="Impugnar o edital: até quando dá, e a licitação para enquanto o órgão responde?",
 desc="O pedido vai até três dias úteis antes da abertura e, em regra, não suspende a disputa. Veja a conta do prazo e quando perguntar em vez de impugnar.",
 alt="Edital com caneta ao lado, ligado por uma seta a um calendário de 3 dias úteis",
 llms="Impugnação de edital na Lei 14.133, art. 164, e na IN Seges 73/2022, art. 16: até três dias úteis antes da abertura, resposta em três dias úteis, sem efeito suspensivo automático, reabertura do prazo se a mudança afetar a proposta (art. 55, § 1º). Levantamento próprio com 1.848 pregões do PNCP: em 30% deles sobram no máximo sete dias úteis para impugnar. Comparação entre esclarecimento, impugnação e representação ao TCU, com modelo de pedido.",
 curta="qualquer pessoa pode impugnar o edital até três dias úteis antes da abertura, sem custo e mesmo sem participar. O órgão responde em três dias úteis. A disputa segue marcada, salvo decisão motivada em contrário. Se o pedido for aceito e a mudança afetar as propostas, o edital é publicado de novo e o prazo recomeça.",
 corpo="""
## Uma linha que tira metade do mercado
Uma confecção de Apucarana encontra um pregão de uniformes escolares. Na especificação técnica há uma linha curta: “tecido com laudo emitido há menos de 30 dias pelo laboratório X”. A confecção tem laudo de outro laboratório credenciado. Com essa linha, está fora antes de começar.

Ela tem duas saídas. Pode perguntar se o laudo de outro laboratório serve, o que se chama **pedido de esclarecimento**. Ou pode dizer que a exigência é ilegal e pedir que saia do texto, o que se chama **impugnação**. Até quando pode agir, e o que acontece com a disputa enquanto isso?

Quem lê isto com um edital aberto deve ir direto à conta do prazo. O resto do texto explica como usar os dias que sobraram.

## A conta se faz de trás para a frente
A lei permite impugnar até três dias úteis antes da data de abertura (Brasil, 2021, art. 164). Conte a partir da abertura, sem incluir esse dia. Para uma sessão na quinta-feira, 15 de abril de 2027, volte para quarta (um), terça (dois) e segunda (três). O limite é segunda-feira, 12 de abril. Feriado e dia sem expediente ficam de fora da conta (art. 183).

Vale até o fim do dia. O Tribunal de Contas da União (TCU) já considerou formalismo excessivo encerrar o prazo no horário de funcionamento do órgão quando a licitação é eletrônica: o pedido deve ser aceito até 23h59 (TCU, 2026). Convém enviar cedo mesmo assim, porque o portal pode cair.

Repare no que sobra para ler e decidir. O edital daquele exemplo saiu em 5 de abril, com o prazo mínimo de oito dias úteis para a compra de bens. Descontados os três do final, restam cinco dias úteis. Aplicamos a mesma conta a 1.848 pregões eletrônicos publicados de 28 a 30 de dezembro de 2026 (Portal Nacional de Contratações Públicas, 2026):

GRAF|Em três de cada dez pregões, há no máximo sete dias úteis para impugnar|Parte dos 1.848 pregões, por dias úteis entre a publicação e o limite para impugnar, em %|elaboração própria, com dados do PNCP (2026)
: Até 4 dias úteis = 2.1 | 2,1%
: De 5 a 7 = 28.2 | 28,2% | *
: De 8 a 9 = 31.9 | 31,9%
: De 10 a 12 = 23.1 | 23,1%
: 13 ou mais = 14.6 | 14,6%

O Gráfico 1 mostra que o caso da confecção é comum. A contagem usa só feriados nacionais, portanto a cidade com feriado local tem ainda menos dias. Em períodos sem festas de fim de ano, a distribuição pode mudar. O calendário inteiro, da publicação ao contrato, está em [cada fase do pregão](/artigos/pregao-eletronico-como-funciona-cada-fase/).

AD

## A disputa para?
Em regra, não. Na esfera federal, a impugnação não tem efeito suspensivo, isto é, não interrompe o calendário. Só o agente de contratação pode suspender, com motivo escrito no processo (Brasil, 2022, art. 16, § 2º). Entre 212 editais que sorteamos daquele grupo, 151 repetem essa regra, inclusive os de prefeituras.

O órgão deve responder em até três dias úteis, limitados ao último dia útil antes da abertura. Assim, o pedido enviado no último dia costuma ser respondido na véspera. A consequência prática é dupla. Prepare a proposta como se a resposta fosse “não”. E, se ela for “sim”, leia a nova versão inteira: quando a mudança afeta o preço ou a documentação, o edital precisa ser publicado de novo, com prazo cheio (Brasil, 2021, art. 55, § 1º). Para a confecção, isso significaria mais oito dias úteis, no mínimo.

O TCU exige essa republicação até quando o órgão apenas retira uma exigência, porque empresas que tinham desistido podem querer voltar (TCU, 2026). Se o edital mudou e a data continuou a mesma, esse é um novo defeito a apontar.

## Perguntar, impugnar ou ir ao Tribunal de Contas
TAB|Qual caminho usar em cada situação|elaboração própria, com base em Brasil (2021; 2022), TCU (2026) e Bolognesi e Valloto (2026)
| Situação | Caminho | Prazo | O que você consegue |
| A regra tem duas leituras | Esclarecimento | 3 dias úteis antes da abertura | Resposta que obriga o órgão e os concorrentes |
| A regra é clara e restringe sem motivo | Impugnação | 3 dias úteis antes da abertura | Retirada da regra e, em regra, prazo novo |
| O órgão negou ou não respondeu | Representação ao Tribunal de Contas | Sem prazo fixo, antes do contrato de preferência | Possível suspensão por decisão do tribunal |
| A regra foi aplicada contra você na sessão | Recurso | Intenção na hora, razões em 3 dias úteis | Revisão da decisão do pregoeiro |

A pergunta parece mais fraca e muitas vezes resolve. A resposta passa a valer para todos (Brasil, 2022, art. 16, § 4º). Se o pregoeiro escrever que aceita laudo de qualquer laboratório credenciado, a confecção está dentro e ninguém precisou brigar. Use a impugnação quando a própria regra, sem ambiguidade, exclui você.

O tribunal é o degrau seguinte. Em abril de 2026, o TCU decidiu que o licitante pode representar sem antes ter recorrido ao órgão, e mesmo assim devolveu o caso para análise local (Bolognesi; Valloto, 2026). Quem chega lá com a resposta negativa na mão tem um caso mais fácil de examinar.

## E se você percebeu depois do prazo?
Nos Estados Unidos, a resposta é dura. O defeito visível no edital precisa ser contestado antes da entrega das propostas, e quem se cala perde o direito de reclamar depois (Fuentes *et al.*, 2025). Aqui a lei não diz isso com todas as letras. Ela fixa o prazo para impugnar, e o recurso posterior existe para discutir o julgamento e a habilitação.

Na prática, a empresa que aceitou o edital em silêncio e só reclamou ao perder encontra pouca simpatia. A exceção é a ilegalidade grave, que a Administração tem o dever de corrigir a qualquer tempo e que o Tribunal de Contas examina até sem pedido. Um prazo de amostra impossível de cumprir pode entrar nessa conta. Uma preferência discutível de especificação, dificilmente.

## O pedido em quatro parágrafos
1. **A regra.** “O item 4.2 do Termo de Referência exige laudo do laboratório X, com menos de 30 dias.”
2. **O efeito.** “Empresas com laudo válido de outro laboratório credenciado ficam impedidas, sem ganho para a qualidade do tecido.”
3. **A norma.** “A exigência limita a competição sem justificativa nos autos, contra os arts. 5º e 9º da Lei nº 14.133, de 2021.”
4. **O pedido.** “Requer a nova redação: laudo de laboratório credenciado, com a norma técnica Y, e a republicação do edital com devolução do prazo.”

O quarto parágrafo merece mais cuidado. Sem redação alternativa, fica fácil para o órgão responder que a exigência atende ao interesse público. Anexe o laudo que você tem e, se possível, dois editais de outras cidades que pediram diferente.

A confecção de Apucarana enviou a pergunta na quarta-feira, 7 de abril, e guardou a impugnação pronta. Tinha até segunda para usá-la. É a ordem que recomendamos: a pergunta cedo, o pedido formal em reserva. A regra perigosa aparece com mais frequência na experiência exigida, e para ela escrevemos o texto sobre [atestado de capacidade técnica](/artigos/atestado-de-capacidade-tecnica-o-que-o-edital-pode-exigir/). Se a disputa já aconteceu, o caminho é o [recurso](/artigos/recurso-na-licitacao-prazo-intencao-o-que-alegar/).
""",
 refs=["BOLOGNESI, J. A. L.; VALLOTO, M. N. A admissibilidade de representação perante o TCU sem prévia interposição de recurso administrativo na licitação: análise do Acórdão 1.063/2026-Plenário. **Informativo Justen, Pereira, Oliveira & Talamini**, Curitiba, n. 235, set. 2026. Disponível em: <https://justen.com.br/?p=26515>. Acesso em: 1 jan. 2027.","BRASIL. **Lei nº 14.133, de 1º de abril de 2021**. Lei de Licitações e Contratos Administrativos. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14133.htm>. Acesso em: 1 jan. 2027.","BRASIL. Ministério da Economia. **Instrução Normativa SEGES/ME nº 73, de 30 de setembro de 2022**. Dispõe sobre a licitação por menor preço ou maior desconto, na forma eletrônica. Brasília, DF, 2022. Disponível em: <https://www.gov.br/compras/pt-br/acesso-a-informacao/legislacao/instrucoes-normativas/instrucao-normativa-seges-me-no-73-de-30-de-setembro-de-2022>. Acesso em: 1 jan. 2027.","FUENTES, A. L. *et al.* **Understanding bid protest deadlines**: a practical guide for government contractors. Holland & Knight, 15 out. 2025. Disponível em: <https://www.hklaw.com/en/insights/publications/2025/10/understanding-bid-protest-deadlines-a-practical-guide>. Acesso em: 1 jan. 2027.","PORTAL NACIONAL DE CONTRATAÇÕES PÚBLICAS (PNCP). **Editais de pregão eletrônico publicados de 28 a 30 de dezembro de 2026**. Brasília, DF, 2026. Disponível em: <https://pncp.gov.br/app/editais?pagina=1&modalidades=6>. Acesso em: 1 jan. 2027.","TRIBUNAL DE CONTAS DA UNIÃO (TCU). **Licitações e contratos: orientações e jurisprudência do TCU**. Impugnação e pedidos de esclarecimento. Brasília, DF, 2026. Disponível em: <https://licitacoesecontratos.tcu.gov.br/5-1-1-impugnacao-e-pedidos-de-esclarecimento/>. Acesso em: 1 jan. 2027."], pitch="O edital tem uma exigência que deixa a sua empresa de fora? Dizemos se cabe pergunta ou impugnação e redigimos o pedido com a nova redação.",
 msg="Olá! Li o artigo sobre impugnação de edital e quero contestar uma exigência.",
 chamada="Você envia o edital e aponta a linha que incomoda. Recebe o prazo exato, o caminho indicado e o texto pronto para protocolar.",
 faq=[("Quem não vai participar pode impugnar o edital?", "Pode. A lei diz que qualquer pessoa é parte legítima (Brasil, 2021, art. 164). Não é preciso ter cadastro, contrato social compatível nem intenção de disputar. Uma associação de empresas do setor pode apresentar o pedido, o que ajuda o fornecedor que não quer expor o próprio nome antes da sessão. O pedido é gratuito e não depende de advogado. Identifique-se, indique o número da licitação e envie pelo canal que o edital informa. Guarde o protocolo com data e hora. Se o canal falhar, envie também por e-mail ao setor de licitações no mesmo dia, para provar que o prazo foi respeitado."),
      ("O órgão pode deixar de responder?", "Não deveria. A resposta precisa ser publicada em site oficial em até três dias úteis, antes da abertura (Brasil, 2021, art. 164, parágrafo único). O Tribunal de Contas da União já apontou falha de órgãos que publicaram a resposta sem publicar o pedido, ou que responderam só uma parte (TCU, 2026). Se o silêncio chegar à véspera, registre por escrito a falta de resposta e peça o adiamento. Participe mesmo assim, se puder cumprir as demais regras. O registro serve de base para representar ao Tribunal de Contas, que pode suspender a licitação quando vê risco de prejuízo."),
      ("Impugnar atrapalha a minha relação com o órgão?", "Esse receio é comum e deve ser pesado, mas o pedido técnico faz parte do dia a dia do setor de licitações. O servidor responde pela legalidade do edital, e uma correção antes da sessão evita anulação depois. Escreva em tom neutro, sem acusar ninguém de favorecer concorrente, a menos que tenha prova. Comece pelo esclarecimento quando houver dúvida honesta sobre o texto. Se preferir não aparecer, a associação do setor pode assinar. O que prejudica a empresa é o pedido vazio, feito só para atrasar. Ele gasta a atenção do pregoeiro e enfraquece a impugnação séria que vier depois."),
      ("A impugnação aceita sempre reabre o prazo?", "Sempre que a mudança afetar a formulação das propostas (Brasil, 2021, art. 55, § 1º). Trocar a especificação do produto, a experiência exigida ou o local de entrega altera preço ou documentação, e o prazo recomeça inteiro. Corrigir um erro de digitação no endereço do órgão não altera. A dúvida aparece quando a exigência é apenas retirada. O Tribunal de Contas da União entende que também nesse caso é preciso republicar, porque surgem novos interessados (TCU, 2026). Se o órgão mudou o texto e manteve a data, peça por escrito a reabertura. Esse segundo pedido costuma ser mais simples de vencer do que o primeiro."),
      ("Vale a pena impugnar se eu já consigo cumprir o edital?", "Às vezes. Se a exigência afasta concorrentes e você a cumpre, a retirada aumenta a disputa e tende a baixar o preço final. Se a regra traz risco para quem vencer, como prazo de entrega impossível ou multa fora da lei, a correção protege justamente você. Faça a pergunta em termos de contrato: esta cláusula vai me custar dinheiro depois da assinatura? Se a resposta for sim, o momento de mudar é agora. Depois de vencer, a empresa assina o texto que foi publicado. A alteração posterior depende de acordo e de motivo que não existia na época da proposta.")],
 fontes=[], leia=["recurso-na-licitacao-prazo-intencao-o-que-alegar","atestado-de-capacidade-tecnica-o-que-o-edital-pode-exigir","pregao-eletronico-como-funciona-cada-fase"],
 casos=[("A exigência do edital me deixa de fora", "Conferimos se a regra tem apoio na lei e na jurisprudência, e escrevemos a impugnação com a redação que permite a sua participação.", "Olá! Li o artigo sobre impugnação. Uma exigência do edital me deixa de fora."),
        ("O texto do edital tem duas leituras", "Redigimos a pergunta de modo que a resposta sirva de regra na sessão, e guardamos a impugnação pronta para o caso de a resposta vir contra você.", "Olá! Li o artigo sobre impugnação. O edital tem um trecho que permite duas leituras."),
        ("O órgão negou ou ficou em silêncio", "Avaliamos se o defeito justifica levar o caso ao Tribunal de Contas, montamos a representação e cuidamos da sua participação em paralelo.", "Olá! Li o artigo sobre impugnação. O órgão negou o meu pedido e quero saber o próximo passo.")],
 venda=dict(h="Com edital de oito dias úteis, sobram 5 para ler e contestar", abre="A confecção do exemplo descobriu a linha que a excluía no segundo dia, e por isso teve escolha. Nós lemos o edital com essa pressa e cuidamos do pedido:", faz=["marcamos as exigências que a sua empresa não cumpre e o limite para contestar;","escrevemos o esclarecimento ou a impugnação, com a nova redação proposta;","conferimos a resposta e pedimos a reabertura do prazo quando o edital mudar."], manda="Você envia o edital completo, com anexos. Devolvemos a data-limite e os pontos que valem um pedido.", prazo=None, msg="Olá! Li o artigo sobre impugnação de edital e quero que vocês revisem um edital aberto."),
)
TEMA = "licitacoes"
OUTROS_TEMAS = []
SUBTEMA = "participar-e-vencer"
AREA = "licitacoes-e-contratos-publicos"
ANCORA = "Impugnar o edital: a conta do prazo e o modelo do pedido"
CONVITE = ("Uma linha do edital deixou você de fora? Dizemos se cabe pergunta ou impugnação.", None)
CAPA = ("consult", lambda c: f'{c.doc(170, 130, 290, 390, 9)}<g filter="url(#sh)"><g transform="translate(520 470) rotate(40) scale(0.95)"><path d="M-22 -300 h44 v230 L0 0 L-22 -70 z" fill="url(#gold)"/><path d="M-10 -30 L0 0 L10 -30 z" fill="#0d1f45"/><rect x="-22" y="-240" width="44" height="16" fill="#0d1f45"/></g></g>{c.arrow(730, 330, 830, 330)}{c._cal(860, 185, "DIAS ÚTEIS", "3")}')
