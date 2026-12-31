# -*- coding: utf-8 -*-
# contas: mapa_mil/B035/contas.py, bloco 4. RBT12 480 mil: Anexo I (480.000 x 9,5% - 13.860)/480.000 = 6,6125%; Anexo III (480.000 x 13,5% - 17.640)/480.000 = 9,825%. 15.000 x 3,2125% = 481,88; x 12 = 5.782,50
ARTIGO = dict(slug="inscricao-estadual-e-municipal-quem-precisa", data="2027-02-03", chip=("consult", "Cadastros"), crumb="Inscrição estadual e municipal",
 title="Inscrição estadual e municipal: quem precisa das duas",
 h1="Inscrição estadual e municipal: que atividade fica travada sem uma delas?",
 desc="Quem vende mercadoria precisa da estadual; quem presta serviço, da municipal; oficina e assistência, das duas. Veja a tabela e o custo do erro.",
 alt="Dois documentos ligados a uma loja",
 llms="inscrição estadual e inscrição municipal em 2027: quem precisa de cada uma (LC 87/1996, LC 116/2003), tabela por atividade, oficina e assistência técnica com peças, custo de lançar tudo como serviço no Simples (Anexos I e III), cadastro único do CNPJ na CBS e no IBS (LC 214/2025, art. 59; Decreto 12.955/2026, art. 105), cancelamentos no Paraná, estudo brasileiro sobre informalidade.",
 curta="fica travada a empresa que vende mercadoria sem inscrição estadual, porque não emite nota de produto, e a que presta serviço sem o cadastro municipal, onde a prefeitura o exige para a nota ou o alvará. Precisa das duas quem faz as duas coisas, como oficina que aplica peças. Para a CBS e o IBS basta o CNPJ, mas ICMS e ISS continuam, e as inscrições antigas também.",
 corpo="""
## A peça que não podia ser vendida
Uma assistência técnica conserta máquinas de café. Fatura R$ 40 mil por mês: R$ 25 mil de mão de obra e R$ 15 mil de peças. Abriu só com o cadastro da prefeitura e emite nota de serviço para tudo. Um hotel pediu a nota das peças em separado, para lançar no controle de equipamentos. O sistema recusou, porque a empresa não existia para o estado.

Que atividade fica travada sem uma das inscrições? A pergunta serve a quem vai abrir, a quem acrescentou produto ao serviço, ou serviço ao produto, e a quem leu que o CNPJ passou a ser cadastro único e concluiu que as outras acabaram.

## Dois impostos, dois cadastros
**Inscrição estadual (IE)** é o cadastro na Secretaria da Fazenda de quem deve **ICMS**, o imposto sobre a circulação de mercadorias e sobre transporte entre cidades e comunicação. **Inscrição municipal (IM)** é o cadastro na prefeitura, usado para o **ISS**, o imposto sobre serviços, e em muitas cidades também para o alvará. O **CNPJ** é o cadastro federal, comum a todos.

A relação entre eles vem do imposto. O CNPJ diz que a empresa existe. A IE e a IM dizem a quem ela presta contas. Uma loja, por isso, pode ter inscrição municipal sem dever ISS, só para a licença de funcionamento.

## Quem é contribuinte de cada um
Deve ICMS quem faz operações com mercadoria com habitualidade ou em volume que mostre intenção comercial (Brasil, 1996, art. 4º). Inclui bares, restaurantes, transporte entre municípios e comunicação (art. 2º). Quem importa um bem também é contribuinte, mesmo sem ser comerciante.

Deve ISS quem presta serviço que esteja na lista da lei (Brasil, 2003). Essa lista resolve a maioria dos casos mistos. Em regra, o serviço listado paga só ISS, ainda que envolva mercadoria (art. 1º, § 2º). As exceções estão escritas no próprio item. No conserto de máquinas e veículos, as peças empregadas ficam sujeitas ao ICMS (item 14.01). No bufê, a comida e a bebida também (item 17.11).

O motivo da divisão é repartir a arrecadação entre estado e município. Para a empresa, o efeito é prático: a mesma ordem de serviço pode gerar duas notas.

TAB|Qual inscrição cada atividade usa|elaboração própria, com base na Lei Complementar nº 87 (Brasil, 1996) e na Lei Complementar nº 116 (Brasil, 2003). A regra do estado e do município pode acrescentar exigências.
| Atividade | Estadual | Municipal | O que trava sem ela |
| Consultoria, software, contabilidade | Não | Sim | Nota de serviço, onde a prefeitura exige |
| Loja, física ou virtual | Sim | Para o alvará, em muitas cidades | Nota de produto e compra para revenda |
| Restaurante | Sim | Para o alvará | Nota da refeição |
| Oficina e assistência com peças | Sim | Sim | Nota das peças ou da mão de obra |
| Bufê com comida e organização da festa | Sim | Sim | Uma das duas notas |
| Transporte dentro da cidade | Não | Sim | Nota de serviço |
| Transporte entre cidades | Sim | Para o alvará | Conhecimento de transporte |

A Tabela 1 mostra que o travamento é da nota, e com ela vai o pagamento. Sem inscrição estadual, o fornecedor também pode recusar a venda para revenda ou calcular o imposto como se a empresa fosse consumidora.

## O que mudou com a CBS e o IBS
A Reforma criou um cadastro com identificação única. Para as empresas, é o CNPJ (Brasil, 2025, art. 59). Desde 2026, o regulamento da CBS proíbe exigir outra inscrição para esse tributo, e manda registrar cada estabelecimento antes de começar a operar (Brasil, 2026a, art. 105). Deixar de se inscrever custa 10 unidades padrão, o que dá R$ 2 mil pelo valor de R$ 200 previsto na lei, antes da correção anual (Brasil, 2025, arts. 341-C e 341-G, I).

A proibição vale para a CBS. ICMS e ISS seguem em cobrança durante a transição, com seus cadastros. Na nota nacional de serviço, cada prefeitura ainda escolhe se usa a inscrição municipal como chave (Brasil, 2026b). Quem deixar a IE vencer porque "agora é tudo CNPJ" perde a nota de produto no mesmo dia.

## O custo de lançar peça como serviço
A assistência está no Simples, com receita de R$ 480 mil em doze meses. Pela tabela de 2027, a parte de comércio paga 6,61%, e a de serviço, 9,83% (Brasil, 2006, anexos I e III). Chegamos às taxas assim: multiplica-se a receita do ano pela alíquota da faixa, subtrai-se a parcela a deduzir e divide-se pela mesma receita.

- Tudo como serviço: R$ 40 mil × 9,825% = R$ 3.930 por mês.
- Separado: R$ 25 mil × 9,825% + R$ 15 mil × 6,6125% = R$ 3.448 por mês.

A diferença é de R$ 482 por mês, ou R$ 5.782 por ano. A empresa paga mais imposto justamente porque não tem a segunda inscrição. Além disso, o ISS recolhido sobre a peça não quita o ICMS que o estado pode cobrar sobre ela.

Se as peças fossem R$ 2 mil por mês, a economia seria de R$ 64, menos do que o contador costuma cobrar pela obrigação adicional. Nesse caso, há outra saída: o cliente compra a peça direto do fornecedor, e a assistência cobra só a instalação. A resposta se inverte, portanto, com o peso das peças e com a exigência do cliente, que pode pedir a nota mesmo quando o valor é pequeno.

AD

## A inscrição também se perde
Quem obtém a IE precisa mantê-la. No Paraná, o estado cancela a inscrição de quem fica três meses seguidos sem entregar a escrituração digital ou sem movimento, de quem não é encontrado no endereço e de quem para sem dar baixa (Paraná, 2025). Cancelada a inscrição, a empresa não emite nota.

GRAF|Gráfico 1 – O cancelamento quase triplicou de 2023 a 2024|Inscrições estaduais canceladas no Paraná no primeiro semestre de cada ano|Paraná (2024, 2025). O dado de 2025 foi divulgado como mais de 17.800
: 2023 = 9669 | 9.669
: 2024 = 26552 | 26.552 | *
: 2025 = 17800 | 17.800

O Gráfico 1 não prova que as empresas pioraram. Parte da alta vem de um cruzamento de dados mais intenso. Mostra, porém, que inscrição sem movimento tem prazo de validade. Quem pediu a IE "para o futuro" e não a usa corre esse risco e ainda acumula declarações.

As regras variam por estado, e não verificamos todas. Há também atividades em disputa, como produto sob encomenda e software com equipamento. Nelas, vale pedir a posição por escrito antes de emitir a primeira nota.

## A regularidade passa de empresa a empresa
Uma pesquisa com firmas brasileiras mostrou que a informalidade anda em cadeia: quem compra de fornecedor informal, ou vende a cliente informal, tende a ser informal também (De Paula; Scheinkman, 2010). A explicação dos autores está no crédito de imposto. O comprador que aproveita crédito exige nota, e o vendedor precisa se registrar para atendê-lo. Lemos o resumo. A assistência técnica viveu isso: foi o hotel, e não o fiscal, que apontou a falta.

A União Europeia convive há décadas com um só tipo de imposto sobre bens e serviços e, mesmo assim, cada país emite o próprio número. Quem vende em vários pode precisar de um em cada um, com um regime simplificado para vendas a consumidores (Comissão Europeia, 2026). O número único não eliminou o cadastro local por lá, e aqui a troca ainda levará anos.

## Como resolver em uma semana
Trava a atividade que emite uma nota sem o cadastro do imposto correspondente. Quem vende e presta serviço precisa das duas inscrições, ou de um contrato que separe quem faz o quê.

Liste as receitas dos últimos três meses em duas colunas, produto e serviço. Compare com as atividades do CNPJ e inclua a que faltar, seguindo a [ordem dos cadastros](/artigos/mudar-endereco-atividade-nome-ordem-dos-cadastros/). Peça a inscrição que falta e confira se o endereço serve, porque [endereço fiscal](/artigos/empresa-em-casa-coworking-endereco-fiscal/) pode não ser aceito para mercadoria. Refaça o orçamento com duas linhas, peça e mão de obra, e revise os [campos da nota](/artigos/cbs-e-ibs-na-nota-fiscal-campos-cst/). Se há imposto pago a mais, peça ao contador o cálculo do período antes de corrigir.
""",
 graficos=[],
 refs=["BRASIL. **Lei Complementar nº 87, de 13 de setembro de 1996**. Dispõe sobre o ICMS. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp87.htm>. Acesso em: 31 dez. 2026.","BRASIL. **Lei Complementar nº 116, de 31 de julho de 2003**. Dispõe sobre o imposto sobre serviços de qualquer natureza. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp116.htm>. Acesso em: 31 dez. 2026.","BRASIL. **Lei Complementar nº 123, de 14 de dezembro de 2006**. Institui o Estatuto Nacional da Microempresa e da Empresa de Pequeno Porte. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm>. Acesso em: 31 dez. 2026.","BRASIL. **Lei Complementar nº 214, de 16 de janeiro de 2025**. Institui o IBS, a CBS e o Imposto Seletivo. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm>. Acesso em: 31 dez. 2026.","BRASIL. **Decreto nº 12.955, de 29 de abril de 2026**. Regulamenta a CBS. Texto atualizado. Brasília, DF: Presidência da República, 2026a. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/d12955.htm>. Acesso em: 31 dez. 2026.","BRASIL. Secretaria-Executiva do Comitê Gestor da NFS-e. **Perguntas frequentes da NFS-e**, versão 1.5. Brasília, DF, 23 nov. 2026b. Disponível em: <https://www.gov.br/nfse/pt-br/perguntas-frequentes/perguntas-frequentes-nfs-e-v1-5-20261123.pdf>. Acesso em: 31 dez. 2026.","COMISSÃO EUROPEIA. **VAT identification numbers**. Bruxelas, 2026. Disponível em: <https://taxation-customs.ec.europa.eu/vat-identification-numbers_en>. Acesso em: 31 dez. 2026.","DE PAULA, A.; SCHEINKMAN, J. A. Value-added taxes, chain effects, and informality. **American Economic Journal: Macroeconomics**, v. 2, n. 4, p. 195-221, 2010. Resumo disponível em: <https://econpapers.repec.org/RePEc:aea:aejmac:v:2:y:2010:i:4:p:195-221>. Acesso em: 31 dez. 2026.","PARANÁ. Secretaria de Estado da Fazenda. **Documentação irregular pode provocar cancelamento de inscrição estadual**. Curitiba, 2025. Disponível em: <https://www.fazenda.pr.gov.br/Noticia/Documentacao-irregular-pode-provocar-cancelamento-de-inscricao-estadual-alerta-Receita>. Acesso em: 31 dez. 2026.","PARANÁ. Secretaria de Estado da Fazenda. **Mais de 26,5 mil inscrições estaduais foram canceladas em 2024**. Curitiba, 2024. Disponível em: <https://www.fazenda.pr.gov.br/Noticia/Mais-de-265-mil-inscricoes-estaduais-foram-canceladas-em-2024-saiba-como-regularizar>. Acesso em: 31 dez. 2026."], pitch="", msg="", chamada="",
 faq=[("MEI precisa de inscrição estadual?", "Depende do que vende e do estado. O MEI do comércio ou da indústria precisa dela para emitir nota eletrônica de produto e, em muitos estados, para comprar com preço de revenda. O MEI que só presta serviço usa o emissor nacional de nota de serviço e, em geral, dispensa a estadual. Alguns estados criam a inscrição junto com o CNPJ; outros pedem solicitação. Consulte o cadastro estadual com o seu CNPJ antes de fechar a primeira venda para outra empresa. O comprador costuma pedir a nota no ato, e o pedido de inscrição pode levar alguns dias, conforme o estado."),
      ("Prestador de serviço precisa de inscrição estadual?", "Em regra, não. O serviço que está na lista da lei do ISS paga imposto ao município (Brasil, 2003). A estadual passa a ser necessária quando há venda de mercadoria junto, transporte entre cidades, comunicação ou importação habitual. Os casos clássicos são oficina que aplica peças e bufê que fornece comida. Ter a inscrição sem precisar também traz trabalho: declarações mensais mesmo sem movimento e risco de cancelamento por inatividade. Se um cliente exige a inscrição estadual de quem só presta serviço, responda com uma declaração de que a empresa não é contribuinte de ICMS."),
      ("O CNPJ vai substituir as outras inscrições?", "Para a CBS e o IBS, o CNPJ já é o cadastro com identificação única (Brasil, 2025, art. 59). Para o ICMS e o ISS, os cadastros próprios continuam enquanto esses impostos existirem, até o fim de 2032. A lei permite que os fiscos usem dados complementares, por isso é provável que alguma informação local permaneça. Não peça baixa da inscrição estadual ou municipal por causa da Reforma. Mantenha as três com o mesmo endereço, as mesmas atividades e o mesmo quadro de sócios, porque o cruzamento entre elas ficou mais fácil, e a divergência costuma bloquear a nota."),
      ("Quanto tempo leva para sair a inscrição estadual?", "Varia por estado e por atividade. Em alguns, ela é gerada junto com o registro. Em outros, há análise de documentos ou vistoria, sobretudo para combustível, bebidas, cigarros e quem trabalha com estoque alto. Não há média nacional publicada: o Mapa de Empresas mede só viabilidade e registro. Pergunte ao contador o prazo atual do seu estado e não marque a inauguração antes. A pessoa que assinou o aluguel, contratou a equipe e não pode emitir nota gasta como empresa aberta e recebe como fechada. O protocolo do pedido, sozinho, não autoriza a emissão."),
      ("Minha inscrição estadual foi cancelada. O que faço?", "Pare de emitir nota com ela e descubra o motivo no portal da Fazenda. Os mais comuns são falta de escrituração digital, ausência de movimento e endereço não localizado (Paraná, 2025). Entregue as declarações em atraso, comprove o endereço e peça a reativação. Enquanto isso, avise os clientes: notas emitidas com inscrição irregular podem ser recusadas e tirar deles o crédito. Verifique também se há mercadoria em trânsito. Se a empresa deixou de vender produto e só presta serviço, talvez o certo seja dar baixa na inscrição de forma regular, e não reativá-la, para encerrar as declarações.")],
 fontes=[], leia=["mudar-endereco-atividade-nome-ordem-dos-cadastros", "empresa-em-casa-coworking-endereco-fiscal", "cbs-e-ibs-na-nota-fiscal-campos-cst"],
 casos=[("Vendo produto e serviço na mesma ordem", "Separamos as receitas, conferimos qual imposto cabe a cada uma e ajustamos orçamento, contrato e notas. O contador recebe a orientação pronta para aplicar.", "Olá! Li o artigo sobre inscrição estadual e municipal. Vendo produto e serviço juntos."),
  ("O cliente recusou a minha nota", "Verificamos se falta inscrição, atividade ou campo na nota e indicamos o caminho mais curto para emitir o documento certo e receber o valor.", "Olá! Li o artigo sobre inscrição estadual e municipal. Um cliente recusou a minha nota."),
  ("Minha inscrição foi cancelada", "Identificamos o motivo, organizamos as declarações e a prova do endereço e pedimos a reativação ou a baixa regular, conforme a atividade atual.", "Olá! Li o artigo sobre inscrição estadual e municipal. A minha inscrição foi cancelada.")],
 venda=dict(h="Sem a segunda inscrição, R$ 5.782 a mais de imposto por ano", abre="A prefeitura não avisa que falta o estado, e o estado não sabe que você existe. O contador lança o que recebe. Quem olha o contrato, o orçamento e as duas notas ao mesmo tempo encontra a diferença, e é essa conferência que fazemos:",
  faz=["separamos as receitas por imposto e indicamos as inscrições que faltam;", "calculamos o que foi pago a mais ou a menos e o caminho para corrigir;", "revisamos contrato e orçamento para que peça e mão de obra apareçam em linhas próprias."],
  manda="Envie primeiro o cartão de CNPJ e três notas recentes, de tipos diferentes se houver. Depois do contato, marcamos a primeira reunião e apontamos o que está travado.", prazo=None,
  msg="Olá! Li o artigo sobre inscrição estadual e municipal. Quero saber se a minha empresa precisa das duas."))
TEMA = "abrir-e-organizar"
OUTROS_TEMAS = ["credito-e-nota-fiscal"]
SUBTEMA = "abrir-e-encerrar"
AREA = "gestao-administrativa-e-processos"
ANCORA = "Inscrição estadual e municipal: quem precisa"
CONVITE = ("Vende produto e serviço? Envie três notas recentes, e verificamos se falta uma inscrição.", None)
CAPA = ("consult", lambda c: f'{c.doc(130, 150, 220, 310, 6)}{c.doc(390, 190, 220, 310, 6, "url(#gold)")}{c.arrow(650, 340, 750, 340)}{c.store(790, 190)}')
