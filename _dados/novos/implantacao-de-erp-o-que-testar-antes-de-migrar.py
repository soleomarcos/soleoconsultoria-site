# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='implantacao-de-erp-o-que-testar-antes-de-migrar',
    data='2027-02-16',
    chip=('consult', 'Gestão'),
    crumb='Implantação de ERP',
    title='Implantação de ERP: o que testar antes de migrar',
    h1='Implantação de ERP: cinco testes antes de desligar o sistema antigo, e quantos cadastros conferir',
    desc='Conferir 300 cadastros sem achar erro indica, com 95% de confiança, menos de 1% errado. Veja os cinco testes antes de trocar o sistema de gestão.',
    alt='Dois computadores representados por folhas, com seta entre eles e selo de conferência',
    llms='implantação de ERP (sistema de gestão) em pequena e média empresa: por que o desempenho cai logo depois da troca (Hitt, Wu e Zhou, 2002; Cotteleer e Bendoly, 2006), cinco testes com critério de aprovação, tabela de amostra para conferir cadastros migrados, conta de manter dois sistemas por um mês, caso Hershey de 1999, estudos brasileiros de 2012 e 2025.',
    curta='refaça no sistema novo um mês que já fechou, com os seus pedidos, e só desligue o antigo quando estoque, contas a receber e impostos baterem. Teste também a nota fiscal, o pico do dia, os cadastros por amostra e a volta ao sistema anterior. Evite virar a chave em mês forte: estudos mostram desempenho pior logo depois da troca, mesmo em empresas que ganharam mais tarde.',
    corpo='''
## O desempenho piora antes de melhorar
Um sistema de gestão, ou **ERP**, reúne em um só lugar vendas, estoque, compras, financeiro e fiscal. A proposta comercial mostra o ganho no fim do caminho. Os dados mostram o que acontece no meio.

Cotteleer e Bendoly (2006) acompanharam uma indústria com 113 mil pedidos, do sistema velho ao novo. O prazo médio entre pedido e entrega era de 30,8 dias antes e de 23,9 depois. O ganho demorou: por cerca de seis meses, o prazo ficou parado ou piorou um pouco. Só então caiu, até perto de 17 dias.

Hitt, Wu e Zhou (2002) compararam cerca de 350 companhias dos Estados Unidos que compraram o mesmo sistema. Em geral, elas iam melhor do que as outras. Mas, logo depois da implantação, o valor que produziam ficava 4,7% menor do que o esperado (p. 90).

São empresas grandes e dados antigos. A queda inicial, porém, explica por que **tantas desistem no meio**: quem não espera o vale conclui que escolheu errado. A pergunta prática passa a ser o que testar para que esse vale seja curto.

## O que trava nas empresas brasileiras
Oliveira e Hatakeyama (2012) ouviram 30 indústrias de grande porte. Metade levou de 13 a 24 meses para implantar. As dificuldades mais citadas foram a resistência das pessoas, em 67%, e a adaptação dos processos, em 57%.

Nas menores, o retrato é parecido. Barbieri e Sott (2025) entrevistaram dez pessoas de cinco pequenas e médias empresas, com 37 a 420 empregados. O fator mais mencionado foi o conhecimento do sistema por quem usa, com 65 menções. Outro, que não aparecia na literatura anterior, foi definir o processo antes de configurar a tela.

Nenhum desses pontos é defeito do programa. E quase todos aparecem em um teste feito com a equipe, usando pedidos de verdade.

## Cinco testes, com regra para aprovar
TAB|O que testar antes de desligar o sistema antigo|elaboração própria. Os limites são de exemplo e devem ser ajustados ao negócio.
| Teste | Como se faz | Só aprova se |
| Mês refeito | Lançar de novo, no sistema novo, todos os pedidos de um mês fechado | Estoque, contas a receber e impostos fecham com o mês original |
| Nota fiscal | Emitir, em ambiente de homologação, os dez tipos de venda mais comuns, mais devolução e troca | Todas são autorizadas, com os campos de CBS e IBS preenchidos |
| Hora de pico | A equipe lança em uma hora o dobro do pico do ano passado | Ninguém volta para a planilha |
| Cadastros | Conferir uma amostra sorteada de produtos e clientes | Nenhum erro na amostra |
| Caminho de volta | Devolver um dia de movimento ao sistema antigo | A operação retoma em até 4 horas |

O mês refeito é o que mais ensina. Os resultados certos já são conhecidos, então toda diferença é erro de configuração, de cadastro ou de treinamento. Escolha um mês que tenha devolução, desconto e venda parcelada. Separe as diferenças por tipo: quantidade, valor, imposto, cliente trocado. Vinte diferenças iguais costumam ter uma causa só, e corrigir a regra resolve todas.

A linha da nota fiscal ganhou peso em 2027, com [os campos dos novos tributos](/artigos/cbs-e-ibs-na-nota-fiscal-campos-cst/). Uma nota recusada na primeira manhã para a expedição inteira, e a correção depende do cadastro de cada produto.

O último teste quase nunca é feito. Sem caminho de volta, a empresa continua com um sistema que não funciona porque já não tem outro.

AD

## Quantos cadastros conferir
Uma distribuidora de embalagens vai migrar 8.000 produtos. Conferir todos levaria semanas. Conferir vinte não prova nada. Quantos bastam?

Há uma conta simples. Se você sorteia uma amostra e não encontra erro, a proporção de errados no total fica, com 95% de confiança, abaixo de um teto. O teto é próximo de 3 dividido pelo tamanho da amostra.

GRAF|Gráfico 1 – Nenhum erro na amostra: quanto ainda pode estar errado|% máximo de cadastros errados, com 95% de confiança|elaboração própria, a partir da fórmula 1 − 0,05^(1/n).
: 30 conferidos = 95 | 9,5%
: 60 conferidos = 49 | 4,9%
: 100 conferidos = 30 | 3,0%
: 150 conferidos = 20 | 2,0%
: 300 conferidos = 10 | 1,0% | *
: 1.000 conferidos = 3 | 0,3%

Com 300 fichas sem erro, sobram no máximo 79 produtos errados entre os 8.000. A dois minutos por ficha, são dez horas. Passar para mil fichas custa mais 23 horas e reduz o teto para 24 produtos. Para a maioria das empresas, a amostra de 300 é um bom ponto de parada.

Duas condições sustentam a conta. A amostra precisa ser sorteada, porque os primeiros da lista costumam ser os mais bem cuidados. E um único erro encontrado derruba a conclusão: corrija a causa, importe de novo e sorteie outra amostra.

Há uma exceção ao sorteio. Os produtos que mais vendem devem ser conferidos todos. Se 200 itens fazem 80% da receita, um erro de preço ou de imposto neles pesa mais do que dezenas de erros no fundo do catálogo.

## Pagar dois sistemas por um mês
Manter o antigo ligado parece desperdício. Ponha em número. A distribuidora paga R$ 1.800 por mês pelo sistema velho. Lançar em dobro as vendas, por quatro semanas, ocupa uma pessoa em meio período, R$ 2.200. Total: R$ 4.000.

Do outro lado, ela vende R$ 20 mil por dia, com margem de 25%. Um dia sem faturar custa R$ 5.000. **Se a sobreposição evitar um só dia parado, já se pagou.** A conta se inverte em empresas que vendem pouco por dia e conseguem anotar pedidos à mão. Nelas, basta uma semana em dobro, com o mês refeito antes.

A data pesa tanto quanto o teste. Em 1999, a fabricante de chocolates Hershey ligou um conjunto de sistemas de US$ 112 milhões perto do Halloween, a sua melhor época de venda. Cerca de US$ 100 milhões em pedidos deixaram de ser entregues, com produto em estoque (Koch, 2002). A lição usada até hoje é de calendário: vire a chave no mês mais fraco.

## Quem assina que está pronto
O fornecedor do sistema não deve ser o único a aprovar os testes. Escolha uma pessoa de cada área e peça a assinatura dela na linha que lhe cabe. Prenda a última parcela do pagamento a essa folha assinada. Se ela for negada, o motivo estará escrito, e isso muda a discussão quando o [projeto estoura o prazo](/artigos/projeto-de-sistema-estourou-quem-paga/).

Antes de assinar o contrato, peça por escrito o formato em que os dados saem do sistema novo. Um dia você vai querer trocar de novo.

Os testes têm limite. Eles pegam erro de cadastro e de configuração, e pouco dizem sobre a equipe no terceiro mês. Por isso, reserve horas de apoio para os 90 dias seguintes e [refaça o teste da cópia de segurança](/artigos/plano-de-continuidade-de-negocios-o-que-testar/) no sistema novo.

Comece nesta semana por duas escolhas: o mês que será refeito e o mês fraco da virada.
''',
    refs=["BARBIERI, D. S.; SOTT, M. K. Fatores críticos na implantação de ERP em pequenas e médias empresas. **REGEPE**, v. 14, e2624, 2025. Disponível em: <https://www.redalyc.org/journal/5615/561581799003/html/>. Acesso em: 31 dez. 2026.", "COTTELEER, M. J.; BENDOLY, E. Order lead-time improvement following enterprise information technology implementation: an empirical study. **MIS Quarterly**, v. 30, n. 3, p. 643-660, 2006. Disponível em: <https://scispace.com/pdf/order-lead-time-improvement-following-enterprise-information-1savyn28eb.pdf>. Acesso em: 31 dez. 2026.", "HITT, L. M.; WU, D. J.; ZHOU, X. Investment in enterprise resource planning: business impact and productivity measures. **Journal of Management Information Systems**, v. 19, n. 1, p. 71-98, 2002. Disponível em: <https://www.scheller.gatech.edu/directory/research/information-technology-management/wu/pdf/hitt_wu_zhou_jmis_2002.pdf>. Acesso em: 31 dez. 2026.", "KOCH, C. Supply chain: Hershey's bittersweet lesson. **CIO**, 15 nov. 2002. Disponível em: <https://www.cio.com/article/270245/supply-chain-management-supply-chain-hershey-s-bittersweet-lesson.html>. Acesso em: 31 dez. 2026.", "OLIVEIRA, L. S.; HATAKEYAMA, K. Um estudo sobre a implantação de sistemas ERP: pesquisa realizada em grandes empresas industriais. **Production**, v. 22, n. 3, p. 596-611, 2012. Disponível em: <https://www.scielo.br/j/prod/a/89PCXVGqZvgmDxNRFtK7yvv/>. Acesso em: 31 dez. 2026."],
    pitch='Montamos o roteiro de testes, a regra de aprovação e a cláusula que prende a última parcela ao sistema funcionando.',
    msg='Olá! Li o artigo sobre implantação de ERP e quero preparar os testes antes da migração.',
    chamada='Você envia a proposta do sistema e a lista do que a empresa faz hoje, e recebe os cinco testes com critério, data e responsável.',
    faq=[
        ('Quanto tempo leva uma implantação de ERP?', 'Depende do número de áreas e de quanto o processo muda. Na pesquisa de Oliveira e Hatakeyama, com 30 indústrias de grande porte, metade levou de 13 a 24 meses, e três em cada dez passaram disso. Pequenas empresas que usam o sistema como ele vem da fábrica andam mais rápido, porque adaptam a rotina em vez de encomendar mudanças. Peça ao fornecedor o prazo real dos últimos cinco clientes do seu porte, com telefone de contato. Se a proposta promete muito menos do que esses cinco levaram, trate a data como meta e mantenha o sistema antigo contratado.'),
        ('É melhor migrar tudo de uma vez ou por partes?', 'Por partes, quando as áreas funcionam separadas e dá para conferir uma antes da seguinte. Financeiro e fiscal costumam ir juntos, porque um alimenta o outro. A virada única faz sentido em empresa pequena, com poucos usuários, em que manter duas bases gera mais erro do que mudar de vez. Nos dois casos, a regra é a mesma: cada parte só entra no ar depois do seu teste aprovado, e o sistema anterior continua disponível para consulta. Evite virar no fechamento do mês, porque um problema de cadastro se mistura com a apuração de imposto.'),
        ('Por que tantas empresas trocam de sistema no meio?', 'Porque o desempenho costuma cair nos primeiros meses, e a queda é lida como prova de que o sistema é ruim. Parte das vezes é mesmo. Em outra parte, faltou definir o processo, treinar quem usa ou limpar o cadastro, e o sistema seguinte vai encontrar o mesmo problema. Antes de trocar, refaça um mês fechado e classifique cada diferença: configuração, cadastro, treinamento ou falta de função. Só a última justifica outro programa. As três primeiras se corrigem com horas de trabalho e custam menos do que recomeçar do zero.'),
        ('O que fazer se o sistema não passar nos testes?', 'Não vire a chave, e comunique por escrito no mesmo dia. Envie ao fornecedor a lista dos testes reprovados, com o resultado esperado e o obtido, e peça data para nova rodada. Guarde as telas e os e-mails. Enquanto isso, continue no sistema antigo e não assine termo de aceite, nem parcial, sem ressalva. Se o contrato liga pagamento a entregas, a parcela daquela etapa ainda não venceu. Se não liga, releia as cláusulas de prazo e de multa antes de suspender qualquer pagamento, porque parar de pagar sem base no contrato pode inverter a culpa.'),
        ('Preciso levar todo o histórico para o sistema novo?', 'Leve os cadastros ativos, os saldos e os títulos em aberto, e mantenha o resto disponível para consulta em arquivo que abra sem o programa antigo. Migrar dez anos de movimento encarece o projeto e traz erros velhos para dentro. Mas não apague nada: notas, livros e comprovantes precisam ser guardados pelo prazo dos tributos, e documentos de empregados, por mais tempo. Antes de cancelar o contrato antigo, exporte tudo, abra os arquivos em outro computador e confira o total de um mês escolhido ao acaso. Só então peça o encerramento por escrito.'),
    ],
    fontes=[],
    leia=['projeto-de-sistema-estourou-quem-paga', 'plano-de-continuidade-de-negocios-o-que-testar', 'como-precificar-com-cbs-e-ibs'],
    casos=[
        ('Vou contratar e ainda não assinei', 'Comparamos as propostas pelo que cada uma entrega, escrevemos os testes de aceite no contrato e ligamos a última parcela ao mês refeito sem diferença.', 'Olá! Li o artigo sobre implantação de ERP. Vou contratar e quero revisar a proposta.'),
        ('O sistema entrou e os números não batem', 'Separamos as diferenças em configuração, cadastro e treinamento, com a prova de cada uma, e definimos o que o fornecedor corrige e em que prazo.', 'Olá! Li o artigo sobre implantação de ERP. O sistema entrou e os números não batem.'),
        ('Estou no segundo sistema em dois anos', 'Verificamos se o problema está no programa ou no processo, desenhamos a rotina que falta e só então dizemos se vale trocar outra vez.', 'Olá! Li o artigo sobre implantação de ERP. Já troquei de sistema e continua errado.'),
    ],
    venda={'h': 'Confira 300 cadastros antes de confiar em 8.000', 'abre': 'A troca de sistema dá errado no dia em que o antigo é desligado sem prova de que o novo funciona. Cinco testes com regra de aprovação tornam essa decisão simples. Nós escrevemos os testes, acompanhamos a rodada e colocamos o aceite no contrato com o fornecedor:', 'faz': ['desenhamos o processo de venda, compra e financeiro antes da configuração;', 'escolhemos o mês que será refeito e conferimos as diferenças com a sua equipe;', 'redigimos as cláusulas de aceite, prazo, dados de saída e última parcela.'], 'manda': 'Envie primeiro a proposta do fornecedor e o nome do sistema atual. Devolvemos a lista de testes para o seu caso.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre implantação de ERP e quero o roteiro de testes para a minha empresa.'},
)
TEMA = 'abrir-e-organizar'
OUTROS_TEMAS = []
SUBTEMA = 'processos-e-gestao'
AREA = 'gestao-administrativa-e-processos'
ANCORA = 'O que testar antes de migrar o ERP'
CONVITE = ('Vai trocar de sistema neste semestre? Diga o mês da virada, e mostramos os testes que precisam vir antes.', None)
CAPA = ("consult", lambda c: f'{c.doc(190, 180, 250, 320, 6)}{c.arrow(480, 340, 660, 340)}{c.doc(700, 180, 250, 320, 6, fill="#fff")}{c.coin(950, 470, 80, "300", fs=58)}')
