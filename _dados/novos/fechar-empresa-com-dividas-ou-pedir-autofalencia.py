# -*- coding: utf-8 -*-
# contas: mapa_mil/B042/contas.py, bloco 8. Dívidas: 300 + 350 + 250 = 900 mil; bens 120 mil. Baixa: 350 + 250 = 600 mil no sócio; falência: 350 mil
ARTIGO = dict(slug="fechar-empresa-com-dividas-ou-pedir-autofalencia", data="2027-02-05", chip=("consult", "Dívidas e crédito"), crumb="Fechar com dívidas ou pedir falência",
 title="Fechar empresa com dívidas ou pedir a própria falência?",
 h1="Fechar a empresa com dívidas ou pedir a própria falência: qual caminho libera o sócio mais cedo",
 desc="De R$ 900 mil em dívidas, R$ 600 mil podem ir atrás do sócio depois da baixa e R$ 350 mil depois da falência. Veja a conta por tipo de dívida e o prazo.",
 alt="Porta de empresa fechada com dois caminhos à frente e um calendário de três anos",
 llms="fechar empresa com dívidas ou pedir autofalência: baixa sem quitação e responsabilidade dos sócios (LC 123/2006, art. 9º), autofalência (Lei 11.101/2005, arts. 105, 114-A, 158 e 159), extinção das obrigações em três anos ou no encerramento, tributos e CTN art. 191, aval que continua, Tema 1.210 do STJ, dados da ABJ, Diretiva (UE) 2019/1023 e estudo sobre o Japão de Eberhart, Eesley e Eisenhardt.",
 curta="depende do tipo de dívida. A baixa é rápida para a empresa, mas os tributos passam a ser cobrados também dos sócios. A falência pedida pelo próprio dono extingue dívidas com fornecedores em até três anos, ou antes, se não houver bens. O aval não acaba em nenhuma das duas: para o banco, só o acordo libera.",
 corpo="""
## Dois irmãos, uma confecção e R$ 900 mil
Os irmãos já tinham decidido parar. A confecção de Brusque pagou as rescisões dos últimos empregados, entregou o galpão e ficou com máquinas e tecido que valem R$ 120 mil. Do outro lado, R$ 900 mil em dívidas: R$ 300 mil a fornecedores, R$ 350 mil ao banco, com aval dos dois, e R$ 250 mil em tributos.

O contador sugeriu dar baixa no CNPJ. Um primo advogado falou em pedir a falência, e os dois se assustaram com a palavra. Qual dos caminhos deixa os irmãos livres mais cedo? A resposta muda para cada linha da lista, e é por isso que o conselho genérico falha.

## Encerrar o CNPJ e encerrar as dívidas
**Baixa** é o registro do fim da empresa na Junta Comercial e na Receita. Pode ser feita com débitos em aberto. O pedido, porém, traz uma consequência escrita na lei: sócios e administradores respondem junto com a empresa pelos tributos do período em que atuaram (Brasil, 2006, art. 9º, §§ 4º e 5º). O [passo a passo da baixa](/artigos/como-dar-baixa-no-cnpj-encerrar-empresa/) está em outra página.

**Autofalência** é a falência pedida pela própria empresa. Um administrador judicial reúne os bens, vende, paga na ordem da lei e encerra. O dono perde o controle dos bens, e a empresa falida não pode exercer atividade até a sentença que declara extintas as obrigações (Brasil, 2005, arts. 102 e 105). Em troca, a lei oferece um fim para a dívida, o que a baixa não faz.

Um credor também pode [pedir a falência](/artigos/pedido-de-falencia-por-credor-valor-minimo-e-deposito/), se a dívida protestada passar do limite do ano. Existe ainda a terceira via, a mais comum: fechar a porta e não avisar ninguém. Ela aparece na tabela porque é a que os irmãos escolheriam sem querer, por adiamento.

## O que cada dívida faz em cada caminho
TAB|Quem ainda pode ser cobrado depois do fim|elaboração própria, com base em Brasil (1966; 2002; 2005; 2006) e nas decisões citadas no texto.
| Dívida | Baixa | Falência pedida pelo dono | Porta fechada, sem aviso |
| Fornecedores, R$ 300 mil | Sócio, até o que recebeu na partilha | Extinta em três anos, ou no encerramento | Empresa; o sócio, se houver prova de abuso |
| Banco com aval, R$ 350 mil | Avalistas, por inteiro | Avalistas, por inteiro | Avalistas, por inteiro |
| Tributos, R$ 250 mil | Sócios e administradores do período | A empresa; o administrador, se violou a lei | O administrador, por encerramento irregular |

A soma sai direto da tabela. Na baixa, R$ 600 mil podem chegar aos irmãos: o aval e os tributos. Na falência conduzida com os livros em ordem, R$ 350 mil. Na porta fechada, os mesmos R$ 600 mil, com discussão judicial sobre o resto.

GRAF|Gráfico 1 – Dívida que pode alcançar os sócios em cada caminho|em milhares de reais, de um total de R$ 900 mil|elaboração própria, com base na Tabela 1; supõe sócios sem ato irregular.
: Baixa = 600 | R$ 600 mil
: Falência pedida pelo dono = 350 | R$ 350 mil | *
: Porta fechada, sem aviso = 600 | R$ 600 mil ou mais

AD

Os R$ 250 mil de diferença são os tributos. Na falência, eles continuam devidos pela empresa, e só alcançam quem administrava se houver prova de ato contra a lei ou o contrato (Brasil, 1966, art. 135). Veja [quando o sócio responde na execução fiscal](/artigos/execucao-fiscal-quando-o-socio-responde/).

## Quanto tempo até a liberação
Na baixa, a empresa acaba em semanas, e o sócio continua exposto até que cada dívida seja paga, negociada ou prescreva, o que leva em regra cinco anos para contratos escritos.

Na falência, há dois relógios. O primeiro é de três anos, contados da decretação (Brasil, 2005, art. 158, V). O segundo é o encerramento do processo, que pode vir antes. Quando os bens não cobrem nem as despesas, o administrador avisa o juiz, os interessados têm dez dias para se manifestar, e a venda do que houver ocorre em trinta dias para móveis e sessenta para imóveis (art. 114-A). Encerrada a falência, pede-se a declaração de que as obrigações estão extintas.

Dois cuidados corrigem o otimismo. A decretação não é automática: entre os processos medidos pela ABJ (2023), 72,8% dos pedidos do próprio devedor foram aceitos, e eles eram só 3,8% do total. E a regra dos três anos vale para falências decretadas a partir de 23 de janeiro de 2021, segundo decisões paulistas (Zanchim, 2025).

## Tributo e aval: as duas dívidas que resistem
O Código Tributário Nacional exige a prova de quitação dos tributos para declarar extintas as obrigações do falido (art. 191). O Tribunal de Justiça de São Paulo aplicou a exigência em 2025; um juiz da capital decidiu o contrário em 2022 e extinguiu também a dívida fiscal (Zanchim, 2025; TJSP, 2022). Enquanto a disputa segue, conte com a empresa livre de fornecedores e ainda devedora do fisco.

O mesmo levantamento mostra que a extinção não alcança quem deu garantia. O aval dos irmãos sobrevive à baixa, à falência e à porta fechada. Aqui, a conclusão se inverte: se os R$ 900 mil fossem todos do banco, com [aval](/artigos/aval-e-fianca-o-que-o-socio-poe-em-risco/), a falência não liberaria nada e ainda custaria anos. O dinheiro das máquinas renderia mais em um acordo que soltasse as assinaturas.

E se a dívida fosse só de fornecedores, sem garantia? A baixa bem-feita, com inventário dos bens e pagamento na proporção, deixaria os irmãos expostos ao que receberam na partilha, ou seja, a quase nada. A falência ganha quando há muitos tributos ou muitos processos; perde quando sobra pouco a dividir e há poucos credores.

## O medo de perder a casa
Os irmãos temiam que falir levasse a casa deles. Em maio de 2026, o STJ fixou que falta de bens ou encerramento irregular não bastam para cobrar o sócio: é preciso provar abuso, como uso da empresa para fraudar ou mistura de patrimônios (STJ, 2026). A decisão, por quatro votos a três, trata de dívidas civis. Processos tributários e trabalhistas seguem regras próprias.

A proteção acaba para quem esconde. Vender as máquinas a um cunhado na véspera, sumir com o estoque ou pagar só o parente que emprestou são atos que o administrador judicial procura. Fraude contra credores em falência é crime, com pena de três a seis anos (Brasil, 2005, art. 168). E a extinção das dívidas pode ser desfeita em até dois anos se aparecer bem sonegado (art. 159-A).

## Por que outros países facilitam a segunda chance
A União Europeia mandou os países-membros darem ao empresário insolvente acesso ao perdão das dívidas em até três anos (União Europeia, 2019, art. 21). No Japão, uma reforma que tornou a falência menos punitiva aumentou o número de falências e também a criação de empresas e atraiu fundadores mais preparados (Eberhart; Eesley; Eisenhardt, 2017). A regra brasileira usa o mesmo prazo, com um alcance menor: libera quem faliu, e o dono de limitada costuma dever como avalista, fora da proteção.

## Antes de assinar qualquer pedido
A baixa libera a empresa; a falência libera de fornecedores e barra a transferência automática dos tributos; o acordo libera do aval. Para os irmãos, a combinação faz sentido: negociar o banco primeiro, com desconto para pagamento a partir de recursos deles, e pedir a falência com o restante.

Faça a lista de dívidas com quatro colunas: credor, valor, quem assinou e data. Some o que cai sobre você em cada caminho. Se a diferença pagar o custo do processo, junte os documentos que a autofalência exige: balanços dos três últimos anos, relação de credores, de bens e dos livros (Brasil, 2005, art. 105). Se os tributos forem a maior parte, veja antes a [transação com desconto](/artigos/transacao-pgfn-divida-ativa-desconto/). Não venda nada nem pague parente até escolher.
""",
 refs=["ABJ. ASSOCIAÇÃO BRASILEIRA DE JURIMETRIA. **Observatório da insolvência**: fase falências. São Paulo, 2023. Disponível em: <https://www.conjur.com.br/wp-content/uploads/2023/09/observatorio-insolvencia-fase-falencias.pdf>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei nº 5.172, de 25 de outubro de 1966**. Código Tributário Nacional. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l5172compilado.htm>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei nº 10.406, de 10 de janeiro de 2002**. Institui o Código Civil. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei nº 11.101, de 9 de fevereiro de 2005**. Regula a recuperação judicial, a extrajudicial e a falência. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2005/lei/l11101.htm>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei Complementar nº 123, de 14 de dezembro de 2006**. Institui o Estatuto Nacional da Microempresa e da Empresa de Pequeno Porte. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm>. Acesso em: 31 dez. 2026.", "EBERHART, R. N.; EESLEY, C. E.; EISENHARDT, K. M. Failure is an option: institutional change, entrepreneurial risk, and new firm growth. **Organization Science**, v. 28, n. 1, p. 93-112, 2017. Resumo disponível em: <https://econpapers.repec.org/RePEc:inm:ororsc:v:28:y:2017:i:1:p:93-112>. Acesso em: 31 dez. 2026.", "STJ. SUPERIOR TRIBUNAL DE JUSTIÇA. Tema 1.210: REsp 1.873.187 e 1.873.811. Segunda Seção. Relator: Raul Araújo. 2026. Notícia: **STJ afasta desconsideração automática por falta de bens da empresa**. Migalhas, 7 maio 2026. Disponível em: <https://www.migalhas.com.br/quentes/455465/stj-afasta-desconsideracao-automatica-por-falta-de-bens-da-empresa>. Acesso em: 31 dez. 2026.", "TJSP. TRIBUNAL DE JUSTIÇA DE SÃO PAULO. Processo 1060969-57.2020.8.26.0100. 2ª Vara de Falências e Recuperações Judiciais da Capital. Decisão de 4 fev. 2022. **Notícias do TJSP**, São Paulo, 2022. Disponível em: <https://www.tjsp.jus.br/Noticias/Noticia?codigoNoticia=80486>. Acesso em: 31 dez. 2026.", "UNIÃO EUROPEIA. **Diretiva (UE) 2019/1023, de 20 de junho de 2019**: regimes de reestruturação preventiva e perdão de dívidas. Bruxelas, 2019. Disponível em: <https://lawplayer.com/eu/article/32019L1023/art_21>. Acesso em: 31 dez. 2026.", "ZANCHIM, K. L. **A extinção das obrigações do falido na jurisprudência do TJ/SP**. Migalhas de Peso, 26 nov. 2025. Disponível em: <https://www.migalhas.com.br/depeso/445060>. Acesso em: 31 dez. 2026."], pitch="", msg="", chamada="",
 faq=[("Posso dar baixa no CNPJ com dívida em banco e fornecedor?", "Pode. A Junta Comercial não exige prova de quitação dessas dívidas. O que muda é a responsabilidade: depois da liquidação, o credor que não recebeu pode cobrar de cada sócio até o valor que ele retirou na partilha (Brasil, 2002, art. 1.110). Por isso, o distrato que diz que cada um recebeu R$ 60 mil abre espaço para uma cobrança desse tamanho. Avise os credores, venda os bens com nota, pague na proporção e guarde os recibos. Quem assinou aval ou fiança continua devendo tudo, com ou sem CNPJ. O MEI e o empresário individual respondem com os próprios bens desde o início."),
      ("Quanto custa pedir a própria falência?", "Há honorários do advogado, custas do processo e o trabalho contábil de preparar os balanços e as listas. O administrador judicial é pago com os bens da empresa. Se eles não bastam, o juiz pode pedir que alguém adiante o valor, ou encerrar o processo mais cedo pelo rito de falência sem bens. Peça dois orçamentos e compare com a dívida de que você ficaria livre. No exemplo desta página, a diferença entre os caminhos era de R$ 250 mil. Se fosse de R$ 20 mil, o processo não valeria o custo nem o desgaste."),
      ("Quem pede falência fica impedido de abrir outra empresa?", "Fica impedido de exercer atividade empresarial desde a decretação até a sentença que extingue as obrigações (Brasil, 2005, art. 102). A regra atinge o falido, que na limitada é a sociedade. O sócio que não tenha condenação por crime falimentar pode, em geral, participar de outra empresa, mas bancos e fornecedores vão consultar o histórico. Quem responde a processo por crime ligado à falência enfrenta restrição maior. Se você pretende recomeçar logo, trate disso com o advogado antes do pedido e evite abrir um negócio igual, no mesmo endereço, com as mesmas máquinas, porque isso sugere continuação da empresa antiga."),
      ("Dá para só deixar o CNPJ parado até as dívidas prescreverem?", "Os números costumam piorar. A empresa parada continua obrigada a entregar declarações, e a falta gera multa. O fisco que não encontra a empresa no endereço presume encerramento irregular e cobra de quem administrava. A prescrição, por sua vez, para de correr quando há processo e recomeça com atos de cobrança. Um credor também pode pedir a falência nesse intervalo, e o dono perde a chance de conduzir o processo com os documentos em ordem. Se faltar dinheiro para encerrar agora, ao menos atualize o endereço, entregue as declarações e registre por escrito onde estão os bens e os livros."),
      ("A falência apaga a dívida do sócio que foi avalista?", "Não. A sentença que extingue as obrigações vale para a empresa que faliu, e decisões paulistas deixam de fora quem deu garantia. O banco pode cobrar o avalista antes, durante e depois do processo. O que a falência muda é a negociação: com a empresa encerrada, o avalista passa a ser a única fonte de pagamento, e o banco compara a proposta com o que consegue penhorar. Faça uma relação honesta dos seus bens, separe o que a lei protege, como a casa da família em regra, e apresente uma oferta à vista ou em poucas parcelas, com a liberação escrita da assinatura.")],
 fontes=[], leia=["como-dar-baixa-no-cnpj-encerrar-empresa", "aval-e-fianca-o-que-o-socio-poe-em-risco", "execucao-fiscal-quando-o-socio-responde"],
 casos=[("Quero fechar e a empresa deve mais do que tem", "Separamos as dívidas por quem responde, somamos o que cai sobre você em cada caminho e indicamos qual pedido fazer primeiro.", "Olá! Li o artigo sobre fechar empresa com dívidas. A empresa deve mais do que tem."),
  ("Já dei baixa e estou sendo cobrado", "Conferimos quais cobranças podem alcançar o sócio, o que foi recebido na partilha e o que ainda dá para negociar.", "Olá! Li o artigo sobre fechar empresa com dívidas. Dei baixa no CNPJ e continuo sendo cobrado."),
  ("Assinei aval e a empresa parou", "Listamos os contratos com a sua assinatura e montamos uma proposta ao banco com o que pode ser pago em troca da liberação.", "Olá! Li o artigo sobre fechar empresa com dívidas. Assinei aval e a empresa parou.")],
 venda=dict(h="R$ 600 mil ou R$ 350 mil no seu nome: some antes de fechar", abre="Os irmãos do exemplo quase deram baixa sem saber que assumiriam os tributos. O contador faz o encerramento; o advogado, o processo. A comparação entre os dois, dívida por dívida e com o patrimônio da família incluído, ficou sem ninguém. É essa conta que fazemos com o sócio:",
  faz=["listamos cada dívida, quem assinou e quem pode ser cobrado em cada caminho;", "comparamos custo e tempo da baixa, da falência e do acordo com o banco;", "organizamos balanços, bens e livros para o pedido escolhido, junto com o contador e o advogado."],
  manda="Envie primeiro a relação de dívidas e os contratos em que você assinou como pessoa física. Depois do contato, mostramos a soma de cada caminho.", prazo=None,
  msg="Olá! Li o artigo sobre fechar empresa com dívidas. Quero comparar a baixa com a falência no meu caso."))
TEMA = "caixa-credito-e-dividas"
OUTROS_TEMAS = ["abrir-e-organizar", "socios-e-sucessao"]
SUBTEMA = "recuperacao-e-crise"
AREA = "reestruturacao-e-credito"
ANCORA = "Fechar com dívidas ou pedir falência"
CONVITE = ("Pensa em fechar? Diga as dívidas por tipo e quais têm a sua assinatura, e somamos o que ficaria no seu nome.", None)
CAPA = ("consult", lambda c: f'{c.store(150, 200, 1.5)}{c.arrow(520, 330, 670, 330)}{c._cal(760, 180, "ANOS", "3")}')
