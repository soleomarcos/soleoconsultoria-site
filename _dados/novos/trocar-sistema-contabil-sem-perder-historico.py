# -*- coding: utf-8 -*-
ARTIGO = dict(slug="trocar-sistema-contabil-sem-perder-historico", data="2027-01-14", chip=("consult", "Escritórios contábeis"), crumb="Troca de sistema contábil",
 title="Trocar o sistema contábil sem perder o histórico",
 h1="Trocar o sistema contábil sem perder o histórico: 90 dias e um teste antes de cancelar",
 desc="Dois meses com dois sistemas custam R$ 2.400; refazer o histórico, R$ 7.200. Veja o que exportar, a cláusula de saída e o teste antes de cancelar.",
 alt="Figura de dois documentos com uma seta entre eles e um sinal de conferido",
 llms="troca de sistema contábil: CTN, art. 195, parágrafo único; Código Civil, arts. 421-A, 473 e 476; LGPD, arts. 15, 16, 18 e 39; ITG 2000 (R1); Regulamento Europeu de Dados (Data Act), aviso de dois meses e 30 dias de transição; exemplo com 60 clientes, dois sistemas por dois meses e 120 horas de redigitação.",
 curta="só cancele o sistema antigo depois de exportar tudo, importar no novo e conferir uma amostra de clientes com os saldos batendo. Leia antes o contrato: aviso prévio, multa, formato da exportação e por quanto tempo os dados ficam disponíveis. Se nada disso estiver escrito, peça por e-mail e guarde a resposta. A empresa cliente precisa dos livros e comprovantes por anos, e a falta deles vira problema do escritório.",
 corpo="""
## O sistema novo está contratado, e o antigo vence no dia 30
A proposta era boa, o vendedor prometeu migrar tudo, e o escritório avisou o fornecedor antigo. Na semana seguinte, descobriu que a exportação saía em PDF. Sessenta clientes, cinco anos de lançamentos, e nenhum arquivo que o programa novo conseguisse ler.

O que exigir no contrato e o que testar antes de cancelar? O roteiro serve para quem está insatisfeito com o sistema atual e para quem vai assinar com um novo, que é o melhor momento para negociar a saída.

## O que é "histórico" e de quem ele é
**Exportar** é tirar os dados do sistema. **Formato estruturado** é aquele que outro programa lê, como planilha, texto separado por colunas ou XML. PDF serve para ler e imprimir, e é quase inútil para migrar. **Migrar** é importar, conferir e corrigir.

Há uma confusão frequente com a LGPD. A lei dá à pessoa o direito de levar os seus dados de um serviço a outro (Brasil, 2018, art. 18, V). Esse direito é do titular, uma pessoa física. O escritório que quer tirar a contabilidade de 60 empresas de dentro do programa depende do contrato. A LGPD ajuda por outro caminho: o fornecedor trata os dados pessoais segundo as instruções de quem o contratou (art. 39).

## Por que não dá para abrir mão
O Código Tributário manda conservar livros e comprovantes até a prescrição dos créditos tributários ligados a eles (Brasil, 1966, art. 195, parágrafo único). Na prática, trabalha-se com cinco anos cheios, e mais quando há parcelamento, processo ou prejuízo fiscal a compensar. Se o cliente for fiscalizado sobre 2024, alguém vai precisar abrir 2024.

O contrato com o fornecedor segue o Código Civil: as partes podem definir como o risco se divide (Brasil, 2002, art. 421-A), e contrato sem prazo pode ser encerrado com aviso (art. 473). O juiz pode estender o aviso quando o outro lado fez investimento considerável. O que a lei não traz é um dever detalhado de entregar os dados em certo formato. Por isso ele precisa estar escrito.

## A cláusula de saída
Use este texto no contrato novo e peça que o antigo o aceite por e-mail:

- **dados:** "Os dados inseridos pelo CONTRATANTE são dele e de seus clientes."
- **formato:** "A exportação completa será feita em formato estruturado e aberto, com os anexos, a qualquer tempo."
- **prazo:** "Após o fim do contrato, o acesso de leitura e a exportação continuam disponíveis por 60 dias, sem custo."
- **apoio:** "O fornecedor responde a dúvidas de migração em até dois dias úteis."
- **eliminação:** "Encerrado esse período, os dados são apagados, com declaração por escrito."

A referência mais avançada é europeia. Pelo regulamento de dados da União Europeia, o cliente de serviço em nuvem pode sair com aviso de no máximo dois meses. A transição leva até 30 dias, há pelo menos outros 30 para buscar os dados, e a cobrança pela troca fica proibida a partir de 12 de janeiro de 2027 (DLA Piper, 2026). Não vale no Brasil. Serve para mostrar ao fornecedor que o pedido é razoável, sobretudo se ele também vende lá fora.

## O calendário de 90 dias
TAB|Da decisão ao cancelamento|elaboração própria. Ajuste os dias ao aviso prévio do seu contrato.
| Dia | O que fazer | Só avance se |
| 1 a 10 | Ler o contrato atual; pedir por escrito o formato e o prazo da exportação | A resposta veio por escrito |
| 11 a 25 | Exportar três clientes: um simples, um com folha, um com estoque | O arquivo abre e está completo |
| 26 a 45 | Importar os três e comparar saldos, folha e obrigações entregues | As diferenças foram explicadas |
| 46 a 75 | Migrar a carteira por grupos, com os dois sistemas no ar | O fechamento do mês saiu igual nos dois |
| 76 a 85 | Baixar cópia integral: escrituração enviada, XML, folha, razão, balancetes, anexos | A cópia foi aberta em outro computador |
| 86 a 90 | Dar o aviso de cancelamento e pedir a declaração de eliminação | Os itens acima estão feitos |

O aviso no fim, e não no começo, é o ponto que mais gera dúvida. Ele custa um ou dois meses a mais de mensalidade e mantém você com força para negociar. Se o contrato pedir 60 dias de aviso, antecipe para o dia 46, quando o teste já terminou.

Escolha os três clientes do teste pela dificuldade. Se o mais complicado passar, os outros passam. Evite começar em dezembro ou no mês de entrega das declarações anuais.

## O preço da sobreposição e o preço da pressa
Imagine um sistema de R$ 1.200 por mês. Manter os dois por dois meses custa R$ 2.400. Se a migração falhar e a equipe tiver de recompor saldos e cadastros de 60 clientes, a duas horas cada e R$ 60 por hora, são 120 horas e R$ 7.200.

GRAF|Gráfico 1 – Dois meses de sobreposição custam um terço do retrabalho|Custo em R$ para um escritório com 60 clientes|elaboração própria, com mensalidade de R$ 1.200 e duas horas por cliente a R$ 60
: Manter dois sistemas por dois meses = 2400 | R$ 2.400 | *
: Refazer saldos e cadastros = 7200 | R$ 7.200

AD

A sobreposição compensa enquanto a chance de falha for maior do que um terço. Com dez clientes, o retrabalho cai para R$ 1.200, e pode ser mais barato migrar de uma vez e corrigir à mão. Com 60 e cinco anos de história, não é. Acima do dinheiro há o prazo: 120 horas não cabem na semana do fechamento.

E se o fornecedor já bloqueou o acesso? Boleto em aberto dá a ele o direito de não prestar o serviço (Brasil, 2002, art. 476). Reter dados que não são dele é outra conversa, e a discussão muda de tom quando há folha de pagamento de terceiros no meio. Pague ou deposite o valor incontroverso, notifique com prazo curto e peça a exportação. O resultado de um pedido judicial desses varia, e não encontramos orientação consolidada.

## O que fazer antes de assinar com o próximo
A troca dá certo quando a saída foi combinada na entrada e testada antes do cancelamento. Comece pelo contrato atual: procure as palavras exportação, encerramento e backup. Se nenhuma aparecer, mande hoje o e-mail pedindo formato e prazo.

Com a resposta, monte o calendário e marque os três clientes do teste. Aproveite para rever quem tem senha, já que a [divisão de acessos](/artigos/lgpd-escritorio-contabil-controlador-ou-operador/) costuma vir errada do sistema antigo. Se o programa novo tiver recursos de inteligência artificial, defina antes [o que a equipe pode usar](/artigos/ia-no-escritorio-contabil-o-que-a-equipe-pode-usar/). A revisão do contrato com o fornecedor é um dos mais de 200 serviços da área [para contadores](/para-contadores/); a migração em si fica com a sua equipe ou com o fornecedor.
""",
 refs=["BRASIL. **Lei nº 5.172, de 25 de outubro de 1966**. Código Tributário Nacional. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l5172compilado.htm>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei nº 10.406, de 10 de janeiro de 2002**. Institui o Código Civil. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm>. Acesso em: 31 dez. 2026.", "BRASIL. **Lei nº 13.709, de 14 de agosto de 2018**. Lei Geral de Proteção de Dados Pessoais. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>. Acesso em: 31 dez. 2026.", "DLA PIPER. **Cloud exit under the EU Data Act**. 2026. Disponível em: <https://www.dlapiper.com/en/insights/publications/law-in-tech/2026/cloud-exit-under-the-eu-data-act>. Acesso em: 31 dez. 2026."],
 casos=[
  ("Vou assinar com um sistema novo", "Lemos o contrato antes da assinatura e devolvemos as cláusulas de dados, saída e suporte que faltam, com o e-mail pronto para o vendedor.", "Olá! Vou contratar um sistema contábil novo e quero revisar o contrato antes de assinar."),
  ("Quero sair e o contrato não fala de exportação", "Redigimos o pedido formal de exportação, com formato e prazo, e montamos o calendário para você não perder o acesso no meio da migração.", "Olá! Quero trocar de sistema contábil e o contrato não trata da exportação dos dados."),
  ("O fornecedor bloqueou meus dados", "Conferimos a cobrança e o contrato, separamos o que é devido do que é retenção e notificamos com prazo curto, mostrando os dados de terceiros envolvidos.", "Olá! O fornecedor do sistema contábil bloqueou o acesso aos dados dos meus clientes."),
 ],
 venda=dict(h="R$ 2.400 de sobreposição evitam R$ 7.200 de retrabalho",
  abre="A conta é a do exemplo, com 60 clientes. Ela só funciona se o contrato permitir exportar tudo em formato útil e manter o acesso por um tempo. Essa parte se resolve antes de assinar com o novo ou de avisar o antigo. O que entregamos por escrito:",
  faz=["revisão do contrato com o fornecedor, com as cláusulas de dados, saída e suporte;", "pedido formal de exportação ao sistema atual;", "calendário de migração com os pontos em que não se deve avançar."],
  manda="Você envia o contrato atual, a proposta do sistema novo e o número de clientes.",
  prazo=None, msg="Olá! Li o artigo sobre troca de sistema contábil e quero revisar o contrato com o fornecedor."),
 pitch="Revisamos o contrato do sistema contábil, com exportação, prazo de saída e suporte.",
 msg="Olá! Li o artigo sobre troca de sistema contábil e quero revisar o contrato com o fornecedor.",
 chamada="Diga qual sistema usa hoje e quando vence o contrato.",
 faq=[
  ("O que devo exportar, no mínimo?", "Para cada cliente: escriturações transmitidas com os recibos, XML das notas emitidas e recebidas, razão e balancetes mensais, cadastro de bens com depreciação, folha com fichas de empregados e férias, parcelamentos e anexos digitalizados. Exporte também o plano de contas e as regras de classificação, que costumam ser esquecidas e dão trabalho para refazer. Guarde tudo em dois lugares e abra alguns arquivos ao acaso. Cópia que ninguém abriu ainda é uma suposição."),
  ("O fornecedor pode cobrar para exportar?", "Pode, se o contrato previr, e muitas vezes cobra por hora técnica. O que se discute é cobrança criada só depois do pedido de saída. Pergunte por escrito, antes do aviso, se há custo e qual é. No contrato novo, negocie ao menos uma exportação completa por ano sem cobrança, que serve de cópia de segurança e de teste. Na União Europeia, a cobrança pela troca passa a ser proibida em janeiro de 2027 (DLA Piper, 2026). Aqui, vale o que for combinado."),
  ("Migrar só o ano atual é suficiente?", "Pode ser, se o histórico ficar acessível em outro lugar. Uma escolha comum é importar saldos e o ano corrente no sistema novo, e guardar os anos anteriores em arquivos abertos, com índice por cliente. Fica mais barato e reduz erro. O cuidado é não depender do programa antigo para ler esses arquivos. Clientes com processo, parcelamento longo, prejuízo fiscal ou bens de alto valor merecem histórico completo. Decida cliente por cliente e anote o motivo, para ninguém precisar adivinhar daqui a três anos."),
  ("Preciso avisar os clientes da troca?", "É recomendável, principalmente se eles usam o portal para enviar documentos ou receber guias. Avise a data, o endereço novo e o período em que os dois funcionam. Se o fornecedor novo tratar dados da folha, ele passa a ser suboperador, e o guia da autoridade de proteção de dados recomenda autorização do cliente para isso. Verifique se o seu contrato já autoriza a troca de fornecedores. Aproveite a mensagem para corrigir e-mails antigos, porque é nessa hora que guia vai parar na caixa errada."),
 ],
 fontes=[], leia=["lgpd-escritorio-contabil-controlador-ou-operador", "ia-no-escritorio-contabil-o-que-a-equipe-pode-usar", "contrato-de-prestacao-de-servicos-modelo-e-clausulas"])
TEMA = "marca-software-e-dados"
OUTROS_TEMAS = ["contabilidade-e-resultados"]
SUBTEMA = "ia-e-software"
AREA = "contratos-empresariais"
ANCORA = "Trocar o sistema contábil sem perder o histórico"
CONVITE = ("Vai trocar de sistema? Envie o contrato atual e a proposta nova, e mostramos o que falta sobre os dados.", None)
CAPA = ("consult", lambda c: f'{c.doc(210, 160, 250, 340, 8)}{c.arrow(500, 330, 700, 330)}{c.doc(740, 160, 250, 340, 8, "url(#gold)")}{c._check(980, 440, 52)}')
