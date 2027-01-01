# -*- coding: utf-8 -*-
# contas: contas.py, bloco 4. Compra 200 MWh/mês a R$ 250, faixa de 10%, consumo 140: paga 180; sobra 40 ao PLD
ARTIGO = dict(slug="contrato-mercado-livre-de-energia-consumir-menos-que-comprou", data="2027-02-16", chip=("contratos", "Energia"), crumb="Sobra no mercado livre de energia",
 title="Mercado livre de energia: e se a empresa consumir menos?",
 h1="Contrato no mercado livre de energia: o que acontece se a empresa consumir menos do que comprou",
 desc="Quem compra 200 MWh e usa 140 paga por 180 e revende a sobra ao preço do dia. Veja a conta com quatro preços e as cláusulas que dividem o risco.",
 alt="Contrato de energia ao lado de barras de consumo desigual",
 llms="Sobra de energia no mercado livre: flexibilidade de volume, take or pay no STJ (REsp 1.984.655 e 2.048.957), liquidação ao PLD (Decreto 5.163/2004, art. 57), limites do PLD em 2027, obrigação de cobrir 100% da carga, conta com compra de 200 MWh e consumo de 140 MWh, comparação com contrato britânico de tolerância de volume.",
 curta="a empresa paga o mínimo combinado, mesmo sem usar. Se o contrato permitir, a energia que sobrou é liquidada ao preço de curto prazo, que pode estar acima ou abaixo do que ela pagou. Com preço baixo, a sobra vira prejuízo. A faixa de flexibilidade e a regra de quem fica com a sobra decidem o tamanho dele.",
 corpo="""
## O turno acabou, o contrato continua
Uma fábrica de móveis entrou no mercado livre contando com dois turnos. Comprou 200 MWh por mês, por três anos, a R$ 250 cada. No segundo ano, perdeu um cliente grande e cortou o turno da noite. O consumo caiu para 140 MWh. A fatura da comercializadora veio quase igual.

No mercado regulado, a empresa paga a energia que usa. No livre, compra antes um volume e assume que vai usá-lo. O que acontece se ela consumir menos do que comprou? A resposta interessa a quem já migrou e vê a produção oscilar e, mais ainda, a quem está com a proposta na mesa e vai escolher o volume.

## Volume, faixa e preço de curto prazo
O volume contratado é a energia que a empresa se compromete a comprar em cada mês. A flexibilidade é a faixa em que o consumo pode variar sem acerto fora do contrato; 10% para mais e para menos é um número comum em estudos e propostas (Oliveira, 2024). Dentro da faixa, paga-se pelo que foi medido. Abaixo dela, paga-se o piso.

Essa obrigação de pagar o mínimo se chama take or pay, pegue ou pague. PLD é o preço de liquidação das diferenças, o valor que a Câmara de Comercialização usa para acertar a energia que alguém comprou e não usou, ou usou e não comprou. Ele muda a cada hora, entre um piso e um teto fixados pela Aneel.

As três peças se encaixam nesta ordem: o consumo sai da faixa, a empresa paga o piso e a diferença vai para o curto prazo, pelo preço que estiver valendo.

## O que a lei resolve e o que fica para o contrato
A contabilização das diferenças no curto prazo usa o PLD (Brasil, 2004a, art. 57). Até aí, é regra. Quem recebe o dinheiro da sobra depende do contrato. Se a empresa é representada por um varejista, é ele quem liquida na Câmara, e só repassa o crédito se assim foi combinado.

O Superior Tribunal de Justiça já examinou o take or pay em contratos de gás e concluiu duas coisas que servem de aviso. A cláusula fixa o preço de ter um volume mínimo à disposição, e por isso não é tratada como multa, que o juiz poderia reduzir, salvo se o caso mostrar que as partes a usaram como punição (Lex Editora, 2023). E quem pagou o mínimo sem retirar o produto não pode exigir a entrega depois do fim do contrato, porque o preço mais baixo já remunerava esse risco (Consultor Jurídico, 2023). Para a energia, que nem se guarda em depósito, o argumento tende a valer com mais força. Essa extensão é leitura nossa, e os casos julgados tratavam de gás.

Há ainda um desequilíbrio que poucos percebem. O consumidor livre precisa cobrir com contratos toda a sua carga, aferida sobre doze meses, e quem compra de menos fica sujeito a penalidade (Brasil, 2004a, arts. 2º e 3º). Comprar de mais não gera penalidade e expõe a empresa ao preço do dia.

TAB|Três contratos para a mesma queda de consumo|elaboração própria; a faixa de 10% é a do estudo de Oliveira (2024).
| Cláusula | Paga quando usa 140 de 200 | Quem corre o risco do preço |
| Volume fixo | 200 MWh | Empresa, sobre 60 MWh de sobra |
| Flexibilidade de 10% | 180 MWh | Empresa, sobre 40 MWh de sobra |
| Conforme a carga | O que mediu: 140 MWh | Fornecedor, que cobra por isso no preço |

A Tabela 1 traz o motivo de duas propostas com o mesmo preço por MWh não serem iguais. A que acompanha o consumo custa mais porque embute um seguro. A de volume fixo é barata para quem tem carga firme e cara para quem depende de um cliente só.

## Quanto custou consumir menos
A fábrica tem flexibilidade de 10%. Paga o piso de 180 MWh: R$ 45 mil. Usa 140 e liquida a sobra de 40. O resultado depende do preço do mês.

Para 2027, o piso do PLD é de R$ 46,32 por MWh, e o teto em uma hora chega a R$ 1.688,63 (Cenário Energia, 2026). Em 2026, a média informada pela associação das comercializadoras foi de R$ 236 (Eixos, 2026). Usamos o piso, essa média e dois valores intermediários do exemplo.

GRAF|Gráfico 1 – Custo de cada MWh usado, conforme o preço da sobra, em R$|Compra de 200 MWh a R$ 250; consumo de 140 MWh|elaboração própria, com os limites do PLD em Cenário Energia (2026) e a média em Eixos (2026).
: Sobra a R$ 46,32 = 308 | 308 | *
: Sobra a R$ 150 = 279 | 279
: Sobra a R$ 236 = 254 | 254
: Sobra a R$ 300 = 236 | 236

Com a sobra vendida no piso, a empresa recebe R$ 1.853 por 40 MWh que custaram R$ 10 mil. Perde R$ 8.147 no mês, e cada MWh usado sai por R$ 308 em vez de R$ 250. No preço médio de 2026, a perda é de R$ 560. Com o curto prazo a R$ 300, há ganho de R$ 2 mil. O Gráfico 1 tem um ponto de virada fácil de guardar: quando o PLD iguala o preço do contrato, a sobra sai de graça. Abaixo dele, custa a diferença vezes o volume.

E se o contrato não repassa o crédito? Aí a fábrica paga R$ 45 mil por 140 MWh, ou R$ 321 cada, seja qual for o preço do dia.

AD

## Por que a média engana
O preço de curto prazo varia conforme a hora e a chuva. Uma empresa que para à noite devolve energia quando há menos procura, e uma que para no meio do dia devolve quando o sol derruba o preço. A média do mês pode ser R$ 236, e a sobra dela, valer bem menos. Por isso o modo de distribuir o volume pelas horas, chamado modulação, também é cláusula de preço. No estudo da PUC do Rio Grande do Sul, o mesmo consumidor teve resultados diferentes no curto prazo só por trocar o regime de modulação (Oliveira, 2024).

O risco de quem vende também entra. Ao menos seis comercializadoras pediram recuperação judicial em poucos meses (Eixos, 2026). Se a sua deixa de entregar, a empresa pode ter de recomprar energia pelo preço do dia, justamente quando ele está alto. E, se a representação pelo varejista termina e ninguém assume, a lei prevê a suspensão do fornecimento (Brasil, 2004b, art. 4º-A). Consumir menos é o problema mais comum. Perder o fornecedor é o mais caro.

A conclusão muda por completo quando a queda já é conhecida. Quem sabe em outubro que vai fechar um turno em janeiro pode renegociar o volume, vender o contrato ou redistribuir os meses do ano, a chamada sazonalização. Quem descobre em fevereiro só tem o preço do dia.

## Na Inglaterra, a faixa também é cobrada
Uma fornecedora britânica publicou, nos termos para pequenas empresas, uma faixa mensal de tolerância em torno do consumo estimado. O que fica abaixo do limite inferior paga um acréscimo sobre o preço unitário, e o que passa do superior também (Good Energy, 2022). O percentual vem na proposta de cada cliente. A diferença para o modelo brasileiro está no endereço do risco: lá, o cliente pequeno paga uma tarifa conhecida pelo desvio; aqui, a empresa fica exposta a um preço que só conhece no fim do mês. Pedir um valor fixo para a sobra, portanto, é uma cláusula possível de negociar.

## Escolha o volume pelo pior trimestre
A empresa que consome menos paga o piso e fica com a diferença entre o preço do contrato e o do dia. O tamanho da perda se decide na assinatura, com três escolhas: volume, faixa e destino da sobra.

Separe o consumo dos últimos 24 meses e veja o pior trimestre. Contrate um volume que ele suporte e deixe o excedente para compras menores. Exija por escrito quem recebe o crédito da sobra, em que prazo e com qual desconto. Confira, na mesma leitura, o que o contrato diz sobre [multa por encerramento](/artigos/multa-contratual-quanto-pode-cobrar/), porque sair costuma custar mais do que sobrar, e ajuste junto a [demanda da distribuidora](/artigos/demanda-contratada-ultrapassagem-conta-de-luz-empresa/). E se ainda está decidindo entrar, comece pela conta de [quem ganha com a migração](/artigos/migrar-para-o-mercado-livre-de-energia-consumo-minimo-e-prazo/).
""",
 graficos=[],
 refs=["BRASIL. **Decreto nº 5.163, de 30 de julho de 2004**. Regulamenta a comercialização de energia elétrica. Texto atualizado. Brasília, DF: Presidência da República, 2004a. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2004/decreto/d5163.htm>. Acesso em: 1 jan. 2027.","BRASIL. **Lei nº 10.848, de 15 de março de 2004**. Dispõe sobre a comercialização de energia elétrica. Texto atualizado. Brasília, DF: Presidência da República, 2004b. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2004/lei/l10.848.htm>. Acesso em: 1 jan. 2027.","CENÁRIO ENERGIA. **Aneel reduz piso do PLD para 2027 e fixa teto horário em R$ 1.688,63/MWh**. 16 dez. 2026. Disponível em: <https://cenarioenergia.com.br/2026/12/16/aneel-reduz-piso-do-pld-em-192-para-2027-e-fixa-teto-horario-em-r-1-68863-mwh/>. Acesso em: 1 jan. 2027.","CONSULTOR JURÍDICO. **Cláusula take or pay não dá direito a produto após período contratual**. São Paulo, 21 set. 2023. Disponível em: <https://www.conjur.com.br/2023-set-21/clausula-take-or-pay-nao-direito-produto-perido-contratual/>. Acesso em: 1 jan. 2027.","EIXOS. **Quais serão as consequências da crise das comercializadoras de energia?** Rio de Janeiro, 2026. Disponível em: <https://eixos.com.br/energia-eletrica/quais-serao-as-consequencias-da-crise-das-comercializadoras-de-energia-entenda/>. Acesso em: 1 jan. 2027.","GOOD ENERGY. **Small business general terms and conditions**: volume tolerance and pass through charges. Chippenham, 1 set. 2022. Disponível em: <https://www.goodenergy.co.uk/business/wp-content/uploads/sites/2/2022/12/Small-Business-General-TsCs-1-September-2022-Volume-Tolerance-and-Pass-through-charges.pdf>. Acesso em: 1 jan. 2027.","LEX EDITORA. **É possível emitir duplicata com valor calculado na cláusula take or pay, decide Terceira Turma**. 17 fev. 2023. Disponível em: <https://www.lex.com.br/e-possivel-emitir-duplicata-com-valor-calculado-na-clausula-take-or-pay-decide-terceira-turma>. Acesso em: 1 jan. 2027.","OLIVEIRA, M. L. de. **Análise da modulação contratual no mercado livre de energia perante PLD**. 2024. Trabalho de conclusão de curso (Engenharia Elétrica) – Pontifícia Universidade Católica do Rio Grande do Sul, Porto Alegre, 2024. Disponível em: <https://repositorio.pucrs.br/dspace/bitstream/10923/27067/1/2024_2_MAURICIO_LIMA_DE_OLIVEIRA_TCC.pdf>. Acesso em: 1 jan. 2027."], pitch="", msg="", chamada="",
 faq=[("Posso vender a energia que sobrou para outra empresa?", "Em regra, a sobra vai para o acerto no curto prazo, e a venda direta a terceiros depende do contrato e das regras da Câmara. Quem é representado por um varejista não negocia sozinho: pede a ele que recompre, reduza o volume ou transfira a energia para outro cliente. Algumas comercializadoras aceitam recomprar com desconto sobre o preço do dia. Peça essa opção antes de assinar, com a fórmula escrita. Quando a queda é duradoura, ceder parte do contrato a uma empresa do mesmo grupo costuma render mais do que liquidar mês a mês, desde que o fornecedor concorde com a cessão."),
      ("A multa por consumir menos pode ser reduzida na Justiça?", "Depende de como a cláusula funciona. O Superior Tribunal de Justiça entende que o take or pay define o preço por ter um volume à disposição, e por isso não se aplica a redução prevista para multas. A ressalva é importante: se, no caso concreto, a cláusula foi usada para punir, o nome dado a ela não impede a revisão (Lex Editora, 2023). Contratos que cobram o mínimo e ainda uma penalidade sobre a mesma sobra, ou que não repassam o crédito obtido com a venda da energia, dão mais espaço à discussão. A prova está nas faturas e nos relatórios da Câmara."),
      ("E se a empresa consumir mais do que comprou?", "Dentro da faixa, paga o preço do contrato. Acima dela, compra a diferença pelo preço de curto prazo, que em 2027 pode chegar a R$ 1.688,63 por MWh em uma hora (Cenário Energia, 2026). Além do preço, existe a obrigação de cobrir toda a carga com contratos, medida sobre doze meses, com penalidade para quem fica descoberto (Brasil, 2004a). O risco de comprar de menos, portanto, é maior do que o de comprar de mais quando o curto prazo está caro. Empresas em crescimento costumam contratar a base e acrescentar volumes menores conforme os pedidos se confirmam."),
      ("Continuo pagando a distribuidora no mercado livre?", "Sim. São dois contratos. A energia vem da comercializadora, e o uso dos fios continua com a distribuidora, com a demanda contratada e os encargos. Se a produção cai, as duas contas precisam de ajuste, e cada uma tem prazo próprio. A demanda em média tensão pode ser reduzida com aviso de 90 dias, uma vez a cada doze meses. O volume de energia depende da negociação com o fornecedor. Muita empresa reduz um e esquece o outro. Quando fechar um turno, escreva para os dois no mesmo dia e guarde os protocolos, porque o prazo conta a partir do pedido."),
      ("O que acontece se a comercializadora quebrar?", "O contrato de energia deixa de ser cumprido, e a empresa precisa de outro fornecedor. Até contratar, a energia consumida pode ser cobrada pelo preço do dia. Na representação por varejista, o desligamento dele abre um prazo para o cliente escolher outro, e quem não escolhe fica sujeito à suspensão do fornecimento (Brasil, 2004b, art. 4º-A). Antes de assinar, peça balanço, tempo de mercado, cauções oferecidas e a situação na Câmara. Coloque no contrato o direito de rescindir sem custo se o fornecedor entrar em recuperação judicial ou atrasar o registro da energia. Preço muito abaixo dos concorrentes merece uma pergunta a mais.")],
 fontes=[], leia=["migrar-para-o-mercado-livre-de-energia-consumo-minimo-e-prazo", "demanda-contratada-ultrapassagem-conta-de-luz-empresa", "multa-contratual-quanto-pode-cobrar"],
 casos=[("Minha produção caiu e continuo pagando o volume cheio", "Lemos o contrato e as faturas, calculamos o crédito da sobra e preparamos a proposta de redução ou cessão do volume.", "Olá! Li o artigo sobre sobra no mercado livre de energia. Meu consumo caiu e a fatura continua alta."),
  ("Tenho propostas de comercializadoras para comparar", "Simulamos cada uma com o seu pior trimestre e mostramos quanto custa, em cada proposta, a flexibilidade, a modulação e a saída.", "Olá! Li o artigo sobre sobra no mercado livre de energia. Quero comparar propostas."),
  ("Meu fornecedor de energia está em dificuldade", "Verificamos prazos, cauções e direito de rescisão e organizamos a troca de representante antes que o fornecimento seja de fato suspenso.", "Olá! Li o artigo sobre sobra no mercado livre de energia. Meu fornecedor está com problemas.")],
 venda=dict(h="R$ 8.147 por mês: a sobra de 40 MWh vendida no piso", abre="O preço por MWh aparece em destaque na proposta. O destino da energia que sobra aparece, quando aparece, em uma cláusula no fim. A fábrica do exemplo perde mais com essa cláusula do que economizou no preço. Nós lemos o contrato na ordem do risco:",
  faz=["simulamos o contrato com o seu consumo de 24 meses e quatro preços de curto prazo;", "negociamos faixa, sazonalização, destino da sobra e saída por queda de produção;", "revisamos as faturas e pedimos o crédito que deixou de ser repassado."],
  manda="Mande a proposta ou o contrato e as últimas doze faturas. Se já houve sobra, mande também o relatório que a comercializadora enviou.", prazo=None,
  msg="Olá! Li o artigo sobre sobra no mercado livre de energia. Quero revisar um contrato."))
TEMA = "contratos"
OUTROS_TEMAS = ["setores-regulados"]
SUBTEMA = "fornecimento-e-representacao"
AREA = "contratos-empresariais"
ANCORA = "contrato no mercado livre de energia"
CONVITE = ("Seu consumo caiu e a fatura não? Envie o contrato de energia, e calculamos o que é piso e o que é crédito seu.", None)
CAPA = ("contratos", lambda c: f'{c.doc(190, 150, 250, 350, 8)}{c.arrow(500, 330, 610, 330)}{c._barras(660, 490, [300, 210], (1,), 100, 34)}{c.coin(1030, 320, 92, "R$")}')
