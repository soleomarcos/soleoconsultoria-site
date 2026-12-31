# -*- coding: utf-8 -*-
ARTIGO = dict(slug="plano-de-contas-credito-cbs-conta-por-conta", data="2027-01-11", chip=("consult", "Escritórios contábeis"), crumb="Plano de contas e crédito",
 title="Plano de contas e crédito de CBS: conta por conta",
 h1="Plano de contas e crédito de CBS: quais despesas do balancete geram crédito e como separá-las",
 desc="Aplicar 10,5% sobre toda despesa que não é folha errou o crédito em R$ 4.221 no exemplo. Veja a tabela conta por conta e as subcontas a criar.",
 alt="Pilha de documentos ao lado de barras de alturas diferentes",
 llms="crédito de CBS e IBS por conta do balancete: aluguel de contribuinte 3,15%, serviço de profissão regulamentada 7,35%, energia e software 10,5%, folha zero, uso pessoal vedado (LC 214, arts. 47, 48, 49 e 57; Decreto 12.955, arts. 62 a 64); Orientações Técnicas CFC 1 e 4/2026; subcontas por origem do crédito; exemplo com crédito de R$ 33.894.",
 curta="gera crédito a despesa com nota eletrônica, imposto destacado e uso na atividade. Não gera a folha, o que se destina a uso pessoal e a compra sem imposto. Como contas do mesmo grupo têm percentuais diferentes, o plano precisa de subcontas por tipo de crédito, e o valor vem sempre da nota, nunca de um percentual aplicado ao saldo.",
 corpo="""
## O balancete não foi feito para responder isso
Abra o balancete de um cliente e procure a conta "Serviços de terceiros". Nela moram o advogado, a limpeza, o programador e o fotógrafo da festa. Para o resultado, tudo é despesa. Para a CBS, são quatro respostas: uma com 7,35% de crédito, uma com o que vier na nota do Simples, uma com 10,5% e uma com zero.

Quais contas geram crédito, quais não geram e como separá-las sem refazer o plano inteiro? A resposta interessa ao escritório que atende empresas do presumido, onde ninguém controlava crédito de PIS e Cofins, e que agora precisa explicar ao cliente por que o crédito dele não é 10,5% de tudo.

## Crédito é um ativo, e tem três portas de entrada
Quando o cliente compra e recupera o imposto, esse valor fica fora do custo e vira um direito a descontar, registrado no ativo. A orientação do Conselho Federal de Contabilidade segue essa linha: IBS e CBS recuperáveis ficam fora do custo de aquisição e entram como ativo no período da compra (CFC, 2026a, itens 9 a 12). Embora não seja obrigatória, ela indica como o contador deve ler a norma.

Três condições abrem a porta. A primeira é o **documento**: nota eletrônica idônea. A segunda é o **imposto**: valor destacado corretamente e, quando houver recolhimento automático ou pelo comprador, extinto. A terceira é o **uso**: o bem ou serviço serve à empresa, e não à vida pessoal de alguém (Brasil, 2025, arts. 47, 48 e 57). Falhou uma, o valor volta a ser custo ou despesa.

## O que a lei tira da lista
A folha não gera crédito, porque salário não é operação tributada. Compra isenta, imune, com alíquota zero ou com imposto adiado também não gera (Brasil, 2025, art. 49). Compra do optante pelo Simples gera só o que foi devido no documento único (Brasil, 2025, art. 47, § 9º).

A lista do **uso pessoal** é a mais mal compreendida. Bebida alcoólica, joias, obras de arte e serviços recreativos, esportivos e estéticos entram nela por natureza, com exceções para quem os revende. Já o que a empresa entrega de graça ou abaixo do preço a sócios, empregados e parentes entra pelo destino (Brasil, 2025, art. 57). Carro e imóvel residencial de sócio estão nesse segundo grupo.

A mesma lei devolve o crédito em itens ligados ao trabalho: uniforme, equipamento de proteção, refeição servida no local, vale-transporte e vale-alimentação, e plano de saúde previsto em acordo ou convenção coletiva (Brasil, 2025, art. 57, § 3º). O decreto acrescentou veículo, computador e telefone usados na função, em quantidade compatível (Brasil, 2026, art. 63, § 2º). O motivo parece ser separar benefício pessoal de meio de trabalho.

## Um balancete aberto conta por conta
O cliente é uma loja no regime regular, com R$ 453.000 de gastos no mês, já sem os tributos.

TAB|Crédito de CBS e IBS por conta, em R$|elaboração própria, com base em Brasil (2025; 2026); alíquota somada de 10,5%.
| Conta | Gasto | Percentual | Crédito | O que conferir |
| Mercadoria para revenda | 300.000 | 10,5% | 31.500 | Destaque na nota |
| Aluguel da loja, locador contribuinte | 20.000 | 3,15% | 630 | Nota do locador; se ele não for contribuinte, zero |
| Energia elétrica | 8.000 | 10,5% | 840 | Conta em nome da empresa |
| Sistema e telefonia | 6.000 | 10,5% | 630 | Linha usada no trabalho |
| Contabilidade e advocacia | 4.000 | 7,35% | 294 | Se for do Simples, vale o valor da nota |
| Limpeza, optante pelo Simples | 5.000 | valor da nota | à parte | Não aplicar 10,5% |
| Combustível da entrega | 10.000 | valor da nota | à parte | Regra própria, com valor informado em documento |
| Plano de saúde sem previsão coletiva | 7.000 | zero | 0 | Ler a convenção |
| Festa de fim de ano | 3.000 | zero | 0 | Serviço recreativo |
| Folha e encargos | 90.000 | zero | 0 | Fora do campo do imposto |
= Total | 453.000 |  | 33.894 | Sem limpeza e combustível |

Compare com o atalho comum. Tirando a folha, sobram R$ 363.000, e 10,5% deles dariam R$ 38.115. A diferença para a conta aberta é de R$ 4.221 em um mês. Parte volta com o valor das notas da limpeza e do combustível. O restante nunca existiu. Repetida por doze meses, a diferença chega a R$ 50.652, e é na projeção de caixa que ela engana, porque no fechamento a apuração da Receita mostra o número certo.

GRAF|Gráfico 1 – A mesma despesa de R$ 10.000 rende créditos diferentes|Crédito de CBS e IBS, em R$, por R$ 10.000 de gasto|elaboração própria, com base em Brasil (2025)
: Mercadoria, energia, sistema = 1050 | R$ 1.050 | *
: Advocacia no regime regular = 735 | R$ 735
: Aluguel de contribuinte = 315 | R$ 315
: Folha ou uso pessoal = 0 | R$ 0

AD

O gráfico explica por que a subconta precisa seguir o percentual e não só a natureza do gasto. Aluguel e energia ficam no mesmo grupo de "Ocupação" em muitos planos. Um rende três vezes mais crédito do que o outro.

## As subcontas que resolvem
Não é preciso dobrar o plano. Basta abrir, em cada grupo de despesa, até três filhas: "com crédito", "Simples, crédito da nota" e "sem crédito". No ativo, crie uma conta para CBS e outra para IBS, porque os dois não se compensam entre si (Brasil, 2025, art. 47, § 1º). O CFC sugere, para as entidades pequenas, IBS a Recuperar e CBS a Recuperar no ativo circulante, com IBS e CBS a Recolher no passivo (CFC, 2026b, anexo).

Acrescente uma conta de espera, "Crédito a apropriar". Ela recebe o valor de nota com problema, até a correção do fornecedor. Assim o crédito duvidoso não se perde e também não reduz o imposto antes da hora. A orientação do CFC admite esse controle separado (CFC, 2026a, item 11).

## Onde a resposta muda
O percentual do aluguel cai a zero se o locador for pessoa física fora do limite da lei. O plano de saúde muda de coluna se a convenção coletiva o exigir, e nesse caso o crédito é o que a operadora recolheu, em regra menor do que 10,5%. A conta inteira perde sentido para o cliente que vende com isenção, porque essas vendas podem anular créditos. No [Simples](/artigos/cbs-e-ibs-fora-do-das-simples-nacional/), ela só interessa a quem apura por fora.

A festa mostra uma escolha brasileira. No Reino Unido, o imposto de uma confraternização de empregados, em regra, pode ser recuperado, e o do jantar com clientes não pode (Reino Unido, [2026b]). Aqui, serviço recreativo está na lista de uso pessoal, seja o convidado empregado ou cliente. Quem importa planos de contas de matriz estrangeira precisa refazer essa linha.

## Comece pelas dez maiores contas
O crédito sai da nota, e o plano de contas serve para mostrar por que ele existe ou não. Para cada cliente do regime regular, ordene as despesas por valor, classifique as dez maiores com a tabela acima e abra só as subcontas necessárias. Faça isso em fevereiro, para que os lançamentos de março já nasçam separados. Na hora de fechar, a mesma divisão acelera a [conferência da primeira apuração](/artigos/primeira-apuracao-cbs-o-que-conferir/). Para brindes e bonificações, que têm regra própria, veja [o texto sobre brindes](/artigos/brinde-bonificacao-amostra-gratis-cbs-ibs/).
""",
 refs=["BRASIL. **Lei Complementar nº 214, de 16 de janeiro de 2025**. Institui o IBS, a CBS e o Imposto Seletivo. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm>. Acesso em: 31 dez. 2026.", "BRASIL. **Decreto nº 12.955, de 29 de abril de 2026**. Regulamenta a CBS. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/D12955.htm>. Acesso em: 31 dez. 2026.", "CFC. CONSELHO FEDERAL DE CONTABILIDADE. **Orientação Técnica CFC nº 1/2026**: aspectos contábeis do IBS e da CBS. Jul. 2026a. Disponível em: <https://cfc.org.br/wp-content/uploads/2026/07/CFC_Orientacao_Tecnica.pdf>. Acesso em: 31 dez. 2026.", "CFC. CONSELHO FEDERAL DE CONTABILIDADE. **Orientação Técnica CFC nº 4/2026**: micro e pequenas entidades. Dez. 2026b. Disponível em: <https://cfc.org.br/wp-content/uploads/2026/12/OT_04-2026_micro_e_pequenas_entidades.pdf>. Acesso em: 31 dez. 2026.", "REINO UNIDO. HM Revenue and Customs. **Business entertainment and VAT (Notice 700/65)**. [2026b]. Disponível em: <https://www.gov.uk/guidance/business-entertainment-and-vat-notice-70065>. Acesso em: 31 dez. 2026."],
 casos=[
  ("O plano de contas é o mesmo para todos os clientes", "Partimos do seu plano padrão, marcamos as contas que misturam percentuais e entregamos a versão com subcontas, pronta para a equipe replicar.", "Olá! Quero adaptar o plano de contas padrão do meu escritório ao crédito de CBS."),
  ("O cliente quer saber quanto vai recuperar", "Abrimos as despesas dele conta por conta, dizemos o que gera crédito, com qual documento, e onde um fornecedor diferente mudaria a conta.", "Olá! Um cliente quer saber o crédito de CBS das despesas dele. Podem abrir a conta?"),
  ("Há despesa de sócio misturada na empresa", "Identificamos o que a lei trata como uso pessoal, calculamos o crédito a retirar e indicamos o documento do estorno.", "Olá! Preciso separar despesas pessoais de sócio que podem afetar o crédito de CBS."),
 ],
 venda=dict(h="R$ 4.221 de crédito que não existe, em um só mês",
  abre="É o erro do exemplo quando se aplica um percentual único às despesas. No cliente real, o número pode ser maior ou menor, e aparece na apuração. Fazemos o mapa de créditos por conta e deixamos o critério escrito para a equipe:",
  faz=["lista das despesas com direito a crédito e do documento de cada uma;", "plano de contas com as subcontas necessárias, sem criar o que não será usado;", "relação do que é uso pessoal e do que muda com a convenção coletiva."],
  manda="Você envia o balancete analítico de um mês e a convenção coletiva do cliente.",
  prazo=None, msg="Olá! Li o artigo sobre plano de contas e crédito de CBS e quero o mapa de créditos de um cliente."),
 pitch="Montamos o mapa de créditos por conta e adaptamos o plano do seu escritório.",
 msg="Olá! Li o artigo sobre plano de contas e crédito de CBS e quero o mapa de créditos de um cliente.",
 chamada="Diga o ramo do cliente e quais são as cinco maiores despesas dele fora a folha.",
 faq=[
  ("A compra de computador ou máquina gera crédito de uma vez?", "Em regra, sim: o crédito nasce com a compra, pelo valor da nota, e não acompanha a depreciação mês a mês. Isso muda a rotina de quem controlava PIS e Cofins em parcelas. Na contabilidade, o bem entra no imobilizado pelo valor sem o imposto recuperável, e a depreciação parte desse valor. Se o bem for roubado ou perder a serventia antes da hora, a lei pede estorno, proporcional no caso do ativo imobilizado furtado. Por isso mantenha a data e o crédito de cada bem em controle próprio."),
  ("Preciso lançar o crédito antes de pagar o fornecedor?", "Pode, desde que a nota traga o destaque correto e não esteja em vigor o recolhimento automático na liquidação ou o pagamento pelo comprador. Enquanto essas formas não funcionam, a lei dispensa a prova de que o fornecedor recolheu (Brasil, 2025, art. 48). Quando uma delas passar a valer para a operação, o crédito dependerá da extinção do débito. Esse é o motivo para já deixar pronta a conta de crédito a apropriar, que separa o que está certo do que espera confirmação."),
  ("O que faço com nota de despesa em nome do sócio?", "Não registre crédito. A nota precisa identificar a empresa como compradora, e o gasto precisa servir à atividade. Se o sócio pagou algo da empresa com o próprio cartão, peça ao fornecedor que emita a nota para o CNPJ e registre o reembolso. Se o gasto for pessoal, ele nem deveria estar na despesa. Quando a empresa já tomou o crédito e descobre o uso pessoal, precisa estornar por documento fiscal, com o valor e a pessoa beneficiada (Brasil, 2026, art. 64)."),
  ("O cliente do Simples precisa dessas subcontas?", "Se ele recolhe tudo no documento único, não aproveita crédito, e o imposto das compras continua no custo. O CFC recomenda apenas separar a parcela de IBS e CBS dentro do Simples, para informação (CFC, 2026b, item 9). Se ele optar por apurar CBS e IBS por fora, passa a precisar das contas de recuperar e recolher antes do primeiro lançamento no novo modelo. Espere a escolha de março antes de alterar o plano dele."),
 ],
 fontes=[], leia=["primeira-apuracao-cbs-o-que-conferir", "credito-de-cbs-e-ibs-como-funciona", "brinde-bonificacao-amostra-gratis-cbs-ibs"])
TEMA = "credito-e-nota-fiscal"
OUTROS_TEMAS = ["contabilidade-e-resultados"]
SUBTEMA = "credito-de-imposto"
AREA = "consultoria-tributaria"
ANCORA = "Plano de contas e crédito de CBS: conta por conta"
CONVITE = ("Tem dúvida sobre uma despesa? Envie o balancete de um cliente, e marcamos com você o que gera crédito.", None)
CAPA = ("consult", lambda c: f'{c.doc(220, 140, 290, 390, 9)}{c._barras(640, 510, [320, 220, 120, 40], (0,), 90, 26)}')
