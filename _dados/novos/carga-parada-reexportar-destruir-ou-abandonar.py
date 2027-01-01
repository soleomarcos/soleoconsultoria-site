# -*- coding: utf-8 -*-
# contas: mapa_mil/B066/contas.py, bloco 4. Devolver 15.000 + 22.707 + 23.030 = 60.738; destruir 64.384; abandonar 27.000 + 79.475 = 106.475
ARTIGO = dict(slug="carga-parada-reexportar-destruir-ou-abandonar", data="2027-02-19", chip=("contratos", "Importação"), crumb="Carga parada no porto",
 title="Carga parada no porto: devolver, destruir ou abandonar?",
 h1="Carga parada no porto: devolver ao exterior, destruir ou abandonar, e qual saída custa menos",
 desc="A mercadoria chegou e não pode ou não vale a pena entrar. Compare o custo de devolver, destruir e abandonar, com os prazos de 90 dias e a conta em reais.",
 alt="Três caminhos para uma carga parada no porto com valores diferentes",
 llms="carga importada parada: devolução ao exterior antes do registro da declaração, com autorização da Receita e sem imposto (Regulamento Aduaneiro, art. 71, IV); destruição sob controle aduaneiro sem imposto (art. 71, VI); abandono após 90 dias da descarga leva ao perdimento (art. 642); exemplo de contêiner de US$ 40 mil: devolver R$ 60.738, destruir R$ 64.384, abandonar R$ 106.475.",
 curta="abandonar parece de graça e costuma ser a saída mais cara, porque o contêiner continua cheio e a diária dele continua correndo. Devolver ao exterior antes de registrar a declaração, com autorização da Receita, não gera imposto de importação e ainda permite recuperar parte do preço com o fornecedor. Destruir serve quando a carga não pode entrar nem voltar. A decisão deve sair nas primeiras semanas: cada dia de dúvida entra nas três contas.",
 corpo="""
## Dia 20 no terminal, e ninguém decide
Uma distribuidora comprou US$ 40 mil em luminárias. A carga desceu do navio no dia 10 de março, e só então se descobriu que o modelo não tem a certificação exigida para venda no Brasil. O fornecedor não responde. O sócio propõe deixar lá: “a Receita toma, leiloa, e o problema acaba”.

Qual saída custa menos: reexportar, destruir ou abandonar? A dúvida aparece sempre que a mercadoria chega errada, sem licença, com defeito ou depois de o cliente desistir. A resposta depende de uma coisa que o sócio esqueceu de somar, que é a caixa de metal em volta das luminárias.

## Três portas e o nome de cada uma
Devolver é mandar a mercadoria de volta antes de registrar a declaração de importação. No dia a dia também se diz reexportar, embora a palavra, na lei, se use mais para bens que entraram em regime temporário. Destruir é inutilizar a carga sob fiscalização, com custo do importador.

Abandonar é deixar vencer o prazo sem iniciar o despacho. A lei considera abandonada a mercadoria que fica noventa dias no recinto do porto, contados da descarga, sem despacho iniciado (Brasil, 2009, art. 642). Vem então a pena de perdimento, que transfere a propriedade à União. Nos portos secos, a contagem é outra: quarenta e cinco dias depois de esgotado o prazo de permanência.

Perder a propriedade não apaga as dívidas que já nasceram. Armazenagem e diária do contêiner vêm de contratos com empresas privadas, que nada têm a ver com a decisão da Receita.

## O imposto fica de fora em duas delas
Não incide imposto de importação sobre a mercadoria devolvida antes do registro da declaração nem sobre a destruída sob controle aduaneiro antes da liberação (Brasil, 2009, art. 71, IV e VI). A regra dos novos tributos é igual: CBS e IBS também não alcançam as duas situações (Brasil, 2025, art. 66, V e IX).

A devolução pede autorização do chefe da unidade da Receita. O pedido é gratuito, feito pela internet, e só serve se ainda não houver processo de perdimento. Concedida a autorização, há trinta dias para embarcar. Depois do registro da declaração, a porta estreita: a devolução fica para mercadoria com defeito técnico que será trocada por outra igual (Brasil, 2026).

Em alguns casos não há escolha. Produto que um órgão competente considere nocivo à saúde, ao meio ambiente ou à segurança deve ser devolvido ou destruído. A obrigação é do importador. Se ele não for identificado, passa ao transportador, e o depositário assume se os dois não cumprirem em trinta dias (Brasil, 2009, art. 574).

## A soma que o sócio não fez
Para comparar, usamos preços de exemplo: armazenagem de R$ 300 por dia, sobre-estadia de US$ 100 por dia após dez dias livres, frete de volta de US$ 3.000, R$ 6.000 de manuseio e R$ 18.000 para destruir. O dólar é o de 31 de dezembro de 2026, de R$ 5,6768 (Banco Central do Brasil, 2026).

TAB|O custo das três saídas para as luminárias|Cálculo nosso com preços de exemplo. No abandono, contamos armazenagem só até o dia 90 e contêiner devolvido no dia 150.
| Despesa | Devolver, saída no dia 50 | Destruir, no dia 60 | Abandonar |
| Armazenagem | R$ 15.000 | R$ 18.000 | R$ 27.000 |
| Diária do contêiner | R$ 22.707 | R$ 28.384 | R$ 79.475 |
| Frete, manuseio ou destruição | R$ 23.030 | R$ 18.000 | zero |
| Total | R$ 60.738 | R$ 64.384 | R$ 106.475 |

Cada dia parado custa R$ 868, somadas as duas diárias. O abandono perde na Tabela 1 por uma razão só: o contêiner continua cheio enquanto o processo anda.

GRAF|No abandono, o contêiner leva três quartos da conta|Diária do contêiner, em % do custo total de cada saída|Cálculo nosso, com os valores da Tabela 1
: Devolver = 37 | 37%
: Destruir = 44 | 44%
: Abandonar = 75 | 75% | *

O Gráfico 1 mostra onde agir primeiro: esvaziar e devolver o contêiner reduz a maior parcela em qualquer das saídas. A devolução ao exterior tem mais uma vantagem. Se o fornecedor aceitar a mercadoria e creditar metade do preço, entram R$ 113.536, e a distribuidora sai do problema com sobra de R$ 52.798. Destruir e abandonar não devolvem nada.

AD

## Quem continua devendo depois do abandono
A lei prevê que a Receita pague a armazenagem ao depositário quando ele comunica o abandono no prazo (Brasil, 1976, art. 31). Isso não protege o importador do período anterior. Em 2025, o núcleo de direito marítimo da Justiça paulista manteve duas cobranças, de R$ 138 mil e de R$ 467 mil, contra a dona de um lote de pó à base de níquel parado em Santos, que dizia não ter contratado o terminal (Tribunal de Justiça de São Paulo, 2025a). Em outro caso, a falta de providência do importador justificou a retenção das máquinas até o pagamento (Tribunal de Justiça de São Paulo, 2025b).

Com o contêiner ocorre algo parecido. Ele pertence ao armador e não pode ser retido junto com a mercadoria abandonada. Dois tribunais federais já mandaram liberá-lo e disseram que o prejuízo é do importador (Navegando..., 2025). Por isso, quem decide não buscar a carga deve, ao menos, pedir que ela seja retirada da caixa. No exemplo, devolver o contêiner no dia 95 baixaria o abandono de R$ 106.475 para R$ 75.253.

## Quando abandonar vence
A ordem se inverte se o frete de volta for muito caro. Com US$ 11.057 de frete, devolver empata com abandonar. Isso ocorre com carga refrigerada, país sem linha direta ou fornecedor que recusa o recebimento. Também muda se o contêiner for do próprio importador, porque então não há diária.

Resta a quarta porta, que é nacionalizar. Enquanto a pena não for aplicada, o importador pode iniciar o despacho, pagando tributos, juros, multa de mora e as despesas do depósito (Brasil, 2009, art. 643). Para mercadoria boa, que parou por falta de caixa, essa costuma ser a melhor saída. Para as luminárias sem certificação, ela não existe.

O assunto preocupa fora do país. O TT Club, que segura operadores de transporte, atribui o abandono à perda de mercado e à falência do dono, e lembra que a conta sobra para transportadores e terminais (TT Club, 2021). Na Europa, um estudo da Universidade de Antuérpia cita como motivo de disputa o destinatário que desiste quando as diárias superam o valor da carga (Storms et al., 2023). O período livre, segundo os autores, caiu de até trinta dias para algo entre três e sete. Com menos folga, a decisão precisa vir mais cedo.

## Uma semana para decidir
No primeiro dia, peça ao terminal e ao armador a diária e a data em que cada uma começa. No segundo, escreva ao fornecedor com proposta de devolução e crédito. No terceiro, pergunte ao despachante se o registro já foi feito, porque isso define a porta. No quinto, cote o frete de volta e a destruição. No sétimo, escolha.

Não registre a declaração “para ganhar tempo” se há chance de devolver. E não conte com o silêncio, porque o prazo de noventa dias não suspende cobrança nenhuma.

A distribuidora deve pedir a devolução agora, no dia 20. Se esperar até o dia 80, somará R$ 52.080 em diárias. Monte a Tabela 1 com os seus preços ainda hoje. Se a culpa é do vendedor, avalie também [a cobrança da multa do contrato](/artigos/multa-contratual-quanto-pode-cobrar/). Se a parada veio de greve ou de navio que mudou a rota, veja [quem paga a armazenagem adicional](/artigos/greve-e-omissao-de-porto-quem-paga/). Se a carga foi retida por suspeita, o caminho é outro: [a defesa contra a pena de perdimento](/artigos/pena-de-perdimento-interposicao-fraudulenta-defesa/).
""",
 refs=["BANCO CENTRAL DO BRASIL. **Cotações e boletins**: dólar PTAX de 31 dez. 2026. Brasília, DF, 2026. Disponível em: <https://www.bcb.gov.br/estabilidadefinanceira/historicocotacoes>. Acesso em: 1 jan. 2027.","BRASIL. **Decreto-Lei nº 1.455, de 7 de abril de 1976**. Mercadorias estrangeiras apreendidas e pena de perdimento. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/decreto-lei/del1455.htm>. Acesso em: 1 jan. 2027.","BRASIL. **Decreto nº 6.759, de 5 de fevereiro de 2009**. Regulamento Aduaneiro. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2009/decreto/d6759.htm>. Acesso em: 1 jan. 2027.","BRASIL. **Lei Complementar nº 214, de 16 de janeiro de 2025**. Institui o IBS, a CBS e o Imposto Seletivo. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm>. Acesso em: 1 jan. 2027.","BRASIL. Receita Federal. **Devolver mercadoria importada ao exterior**. Brasília, DF: Portal Gov.br, 2026. Disponível em: <https://www.gov.br/pt-br/servicos/devolver-mercadoria-importada-ao-exterior>. Acesso em: 1 jan. 2027.","NAVEGANDO por mares jurisprudenciais, parte XI: contêiner x mercadoria. **Migalhas**, 2025. Disponível em: <https://www.migalhas.com.br/coluna/migalhas-maritimas/433837/navegando-por-mares-jurisprudenciais-parte-xi--conteiner-x-mercadoria>. Acesso em: 1 jan. 2027.","STORMS, K.; SYS, C.; VANELSLANDER, T.; VAN DEUREN, R. Demurrage and detention: from operational challenges towards solutions. **Journal of Shipping and Trade**, v. 8, art. 3, 2023. Disponível em: <https://pmc.ncbi.nlm.nih.gov/articles/PMC10026217/>. Acesso em: 1 jan. 2027.","TRIBUNAL DE JUSTIÇA DE SÃO PAULO. **Empresa cobrada por armazenagem de carga não será restituída**. São Paulo, 23 jun. 2025a. Processo nº 1007848-13.2025.8.26.0562. Disponível em: <https://www.tjsp.jus.br/Noticias/Noticia?codigoNoticia=108465>. Acesso em: 1 jan. 2027.","TRIBUNAL DE JUSTIÇA DE SÃO PAULO. **Negado pedido de liberação de máquinas retidas por falta de pagamento**. São Paulo, 2 set. 2025b. Processo nº 1000236-03.2025.8.26.0375. Disponível em: <https://www.tjsp.jus.br/Noticias/Noticia?codigoNoticia=111088>. Acesso em: 1 jan. 2027.","TT CLUB. **Abandoned cargo**: alert to risk escalation. Londres, 21 set. 2021. Disponível em: <https://www.ttclub.com/news-and-resources/news/article/abandoned-cargo-alert-to-risk-escalation/>. Acesso em: 1 jan. 2027."], pitch="", msg="", chamada="",
 faq=[("Se eu abandonar a carga, fico com o nome sujo ou com dívida?", "Com dívida, é provável. O perdimento tira a mercadoria, mas não cancela a armazenagem nem a diária do contêiner acumuladas até ali. O terminal e o armador podem cobrar na Justiça e protestar o valor, o que afeta o crédito da empresa. Antes de desistir, peça o valor atualizado das duas contas, solicite a retirada da mercadoria de dentro do contêiner e responda por escrito aos avisos. O silêncio enfraquece a sua defesa quando a cobrança chegar, porque os avisos mostram que você sabia da carga."),
      ("Posso devolver a mercadoria depois de registrar a declaração?", "Só em situação restrita. Registrada a declaração, a devolução ao exterior fica para mercadoria com defeito técnico que será reposta por outra idêntica (Brasil, 2026). Se a declaração foi registrada por engano, existe o pedido de cancelamento, que depende de análise da Receita e das razões apresentadas. Por isso, quando houver dúvida sobre licença, certificação ou qualidade, confira antes do registro. Pergunte ao despachante se é possível ver a mercadoria no recinto antes do registro. Uma vistoria de um dia pode evitar o pagamento de tributos sobre um produto que não será vendido."),
      ("Quanto tempo tenho antes de a carga ser considerada abandonada?", "No porto, noventa dias contados da descarga, se o despacho não começar (Brasil, 2009, art. 642). Em porto seco, são quarenta e cinco dias depois de terminado o prazo de permanência. Se o despacho começou e parou por culpa sua, o prazo é de sessenta dias de interrupção. Vencido o prazo, a perda não é imediata: o depositário comunica a Receita, abre-se um processo, e até a pena ser aplicada você ainda pode iniciar o despacho, com tributos, juros, multa e despesas (art. 643). Não use essa folga como plano, porque as diárias seguem correndo."),
      ("Destruir a mercadoria gera imposto?", "Não, se a destruição ocorrer antes da liberação, sob controle da alfândega e sem custo para o governo. O imposto de importação não incide nessa hipótese (Brasil, 2009, art. 71, VI), e a lei da CBS e do IBS traz regra igual (Brasil, 2025, art. 66, IX). A autoridade pode negar o pedido com base em legislação específica. O importador paga o transporte, a empresa que destrói e a licença ambiental, quando for o caso. Peça o certificado de destruição e guarde-o com o processo, porque ele prova que a mercadoria não entrou no país nem foi vendida."),
      ("O fornecedor não aceita a devolução. O que fazer?", "Separe o prejuízo do problema logístico. Primeiro, procure outro comprador fora do Brasil e pergunte à unidade da Receita se a saída pode ser autorizada para aquele destino. Segundo, veja no contrato quem assumiu a licença ou a certificação, porque o erro pode ser do vendedor. Terceiro, compare os custos com a data de cada opção, como na Tabela 1. Se nada servir, peça a destruição ou, no mínimo, a retirada da mercadoria do contêiner. Guarde as mensagens em que o fornecedor recusa, pois elas ajudam a cobrar dele o que você gastou.")],
 fontes=[], leia=["greve-e-omissao-de-porto-quem-paga", "pena-de-perdimento-interposicao-fraudulenta-defesa", "multa-contratual-quanto-pode-cobrar"],
 casos=[("Minha carga chegou e não pode entrar", "Conferimos se a declaração já foi registrada, comparamos as saídas com os seus preços e preparamos o pedido de devolução ou de destruição.", "Olá! Li o artigo sobre carga parada no porto. Minha mercadoria chegou e não pode entrar."),
  ("Já se passaram mais de 60 dias", "Calculamos a data do abandono, o que já se deve ao terminal e ao armador e se ainda compensa iniciar o despacho.", "Olá! Li o artigo sobre carga parada no porto. A carga está parada há mais de 60 dias."),
  ("Estou sendo cobrado por carga que abandonei", "Lemos a cobrança, conferimos os dias e a data em que o contêiner poderia ter sido devolvido, e preparamos a resposta ou o acordo.", "Olá! Li o artigo sobre carga abandonada. Recebi cobrança de armazenagem ou de contêiner.")],
 venda=dict(h="Cada dia de dúvida custou R$ 868 no exemplo. Quanto custa no seu caso?", abre="A distribuidora tinha três saídas, e a que parecia gratuita era a mais cara. A escolha certa sai de quatro informações: as duas diárias, a situação da declaração e a resposta do fornecedor. Reunimos essas informações e fechamos a conta com você:",
  faz=["comparamos devolver, destruir, nacionalizar e abandonar com os seus preços;", "preparamos o pedido à Receita e a proposta de crédito ao fornecedor;", "negociamos com o terminal e o armador as diárias que já correram."],
  manda="Envie o conhecimento de embarque, a fatura e os avisos do terminal. Diga a data da descarga.",
  prazo="O abandono conta noventa dias da descarga, e a autorização de devolução só cabe antes do processo de perdimento.", msg="Olá! Li o artigo sobre carga parada no porto e quero comparar as saídas para a minha mercadoria."))
TEMA = "comercio-exterior"; OUTROS_TEMAS = ["contratos"]; SUBTEMA = "importar"
AREA = "contratos-empresariais"
ANCORA = "Devolver, destruir ou abandonar a carga"
CONVITE = ("Tem carga parada no porto? Diga a data da descarga, e comparamos as saídas.", None)
CAPA = ("contratos", lambda c: f'{c._barras(240, 480, [180, 191, 316], (0,), 96, 30)}{c.arrow(660, 330, 760, 330)}{c.coin(880, 330, 104, "R$", fs=72)}')
