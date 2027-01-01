# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='reavaliacao-de-imovel-no-balanco-valor-justo',
    data='2027-03-02',
    chip=('consult', 'Balanço'),
    crumb='Reavaliação de imóvel',
    title='Reavaliação de imóvel no balanço: quando é permitida',
    h1='O imóvel vale três vezes o que está no balanço: dá para aumentar o patrimônio no papel?',
    desc='Sede da empresa fica pelo custo. Imóvel alugado a terceiros pode ir a valor de mercado: no exemplo, o patrimônio sobe R$ 2,24 milhões, e o caixa, nada.',
    alt='Prédio com duas etiquetas de preço, uma pequena e uma grande, ao lado de um balanço',
    llms='reavaliação de imóvel e ajuste a valor justo no Brasil: proibição da reavaliação espontânea (Lei 11.638/2007; Lei 6.404, art. 183, V; CPC 27), propriedade para investimento a valor justo (CPC 28, itens 30 a 35), pequena empresa só pelo custo (NBC TG 1001), custo atribuído na adoção inicial (ICPC 10), mudança de uso (CPC 28, itens 61 e 62), tributação do ganho (Decreto 9.580, arts. 388, 396 e 595), exemplo de R$ 1,6 milhão para R$ 5 milhões, Christensen e Nikolaev (2013), IFRS e US GAAP.',
    curta='depende do uso do imóvel. Se a empresa trabalha nele, não: desde 2008 a lei proíbe a reavaliação, e ele fica pelo custo menos a depreciação. Se está alugado a terceiros ou guardado para valorizar, e a empresa segue a norma completa ou a de médias, pode ir a valor de mercado, com o ganho no resultado e o imposto futuro descontado. Empresa com receita de até R$ 78 milhões, na norma simplificada, fica no custo nos dois casos.',
    corpo='''
## O banco olha o balanço e vê R$ 1,6 milhão
A empresa comprou o galpão em 2009, por R$ 2 milhões. Hoje ele vale R$ 5 milhões. No balanço, depois da depreciação, aparece por R$ 1,6 milhão. O patrimônio líquido é de R$ 3 milhões, as dívidas somam R$ 5 milhões, e o gerente do banco comenta que a empresa está "muito alavancada".

O dono faz a pergunta natural: por que não atualizar o valor? Até 2007, era permitido. A empresa contratava um laudo, aumentava o ativo e criava uma reserva de reavaliação. Muita gente ainda lembra da prática e supõe que ela continua.

A resposta curta seria "não pode". Ela está incompleta, porque a regra depende do que a empresa faz com o imóvel.

## A mesma construção, quatro tratamentos
**Imobilizado** é o bem usado na operação: a fábrica, a loja, o escritório. **Propriedade para investimento** é o imóvel mantido para render aluguel ou valorizar (CPC 28, item 5). **Valor justo** é o preço de uma venda normal, hoje, entre partes sem pressa.

TAB|O que fazer com um imóvel que valorizou|elaboração própria, com base em Brasil (1976; 2007), Comitê de Pronunciamentos Contábeis e Conselho Federal de Contabilidade (2021).
| Situação | Pode ir a valor de mercado? | Para onde vai o ganho |
| A empresa trabalha no imóvel | Não | Não há registro |
| Alugado ou guardado para valorizar, norma completa | Sim, se a escolha valer para todos os imóveis de investimento | Resultado do ano |
| Alugado ou guardado, norma de médias empresas | Sim, quando o valor é medido com segurança | Resultado do ano |
| Empresa na norma simplificada, qualquer uso | Não | Não há registro |
| Primeira adoção das normas atuais | Uma única vez, como custo atribuído | Patrimônio líquido |
| Imóvel de uso que passa a ser alugado | Sim, na data da mudança | Aumento no patrimônio líquido |

A proibição vem da lei de 2007, que retirou a reavaliação da Lei das Sociedades por Ações. O texto atual manda avaliar o imobilizado pelo custo, descontada a depreciação (Brasil, 1976, art. 183, V). A norma contábil brasileira avisa em nota que o método da reavaliação, previsto no padrão internacional, não se aplica aqui por causa dessa lei (CPC 27, item 29).

O motivo foi prático. Como a empresa escolhia se e quando reavaliar, usava o recurso quando o patrimônio estava negativo. O número melhorava sem que nada tivesse mudado.

O **porte** também decide. Empresa com receita de R$ 4,8 milhões a R$ 78 milhões pode seguir a norma simplificada, que mantém o custo até para o imóvel alugado (Conselho Federal de Contabilidade, 2021, item 17.7). Quem precisa do valor de mercado pode adotar a norma de médias empresas, mais trabalhosa, na qual a propriedade para investimento vai a valor justo quando isso é possível e fica no imobilizado quando não é (Rocha, 2016).

## O que muda no exemplo
Suponha que o galpão esteja alugado a terceiros e a empresa siga a norma de médias. O laudo diz R$ 5 milhões. O ganho é de R$ 3,4 milhões. Dele se desconta o imposto que seria pago na venda, estimado em 34%, ou R$ 1,16 milhão. É o **imposto diferido**, uma obrigação que aparece no passivo hoje e só vence quando o imóvel for vendido. Sobram R$ 2,24 milhões no patrimônio.

GRAF|Gráfico 1 – O patrimônio cresce 75%, e o dinheiro em caixa não muda|Exemplo do galpão alugado, em R$ milhões|elaboração própria, com imposto futuro de 34% sobre o ganho.
: Patrimônio antes = 57 | 3,00
: Patrimônio depois = 100 | 5,24 | *
: Imposto futuro no passivo = 22 | 1,16
: Dinheiro que entrou = 0 | 0,00

A relação entre dívida e patrimônio cai de 1,67 para 1,17. O banco vê uma empresa menos endividada, e tem razão em parte: existe um bem que vale mais do que o registro. Ele também verá, na demonstração, um lucro de R$ 2,24 milhões que não virou caixa. Analista treinado desconta esse valor antes de calcular a capacidade de pagamento.

Há um segundo cuidado. Esse lucro não deve ser distribuído. Nas sociedades por ações, a lei permite separar em reserva o ganho com ativos a valor de mercado que só vira dinheiro mais tarde (Brasil, 1976, art. 197, § 1º, II). Uma limitada faz bem em escrever a mesma trava no contrato social. Sócio que retira R$ 2 milhões de lucro sem caixa endivida a empresa para pagar a si mesmo.

## O imposto: sem cobrança agora, com uma condição
Registrar o ganho não gera imposto na hora, desde que o controle exista. No Lucro Real, ele precisa estar em uma subconta ligada ao imóvel. Sem ela, é tributado (Brasil, 2018, art. 388). No Presumido, o ganho não entra na base quando é registrado, e também não aumenta o custo na venda futura (art. 595). Quem passa do Presumido para o Real tem regra própria de controle (art. 396).

O erro caro é esquecer a subconta. No exemplo, a economia de um lançamento custaria R$ 1,16 milhão de imposto sobre um dinheiro que ninguém recebeu.

AD

## Três caminhos sem tocar no balanço
Se o objetivo é mostrar ao banco ou ao comprador quanto vale o imóvel, existem meios mais baratos.

**Nota explicativa.** Quem mantém o imóvel de investimento pelo custo, na norma completa, é obrigado a divulgar o valor justo em nota (CPC 28, item 32). Quem segue as outras pode fazê-lo por escolha.

**Laudo entregue ao banco.** Para dar o imóvel em garantia, o banco mandará avaliar de qualquer maneira. O valor do balanço não entra nessa conta.

**Ajuste na negociação.** Na venda da empresa ou na saída de um sócio, os imóveis são trazidos a preço de mercado em um balanço especial, feito para aquela data. O assunto está em [como calcular os haveres](/artigos/saida-de-socio-como-calcular-haveres/).

Existe ainda a mudança de uso, que precisa ser real. Empresa que se muda para outro endereço e aluga a antiga sede pode registrar o valor de mercado naquele momento, com o aumento no patrimônio (CPC 28, itens 61 e 62). Alugar a própria sede a uma empresa do mesmo grupo não resolve: no balanço consolidado, o imóvel continua sendo de uso.

## O padrão internacional permite, o americano proíbe
As normas internacionais aceitam reavaliar fábricas e escritórios, com o ganho direto no patrimônio. O americano proíbe, inclusive para imóvel alugado (Deloitte, 2026). O Brasil ficou no meio: custo para o que se usa, mercado para o que rende.

Permitir não significa que as empresas queiram. Christensen e Nikolaev (2013) observaram que, quando a escolha é livre, as companhias mantêm o custo para instalações e equipamentos quase sempre. O valor justo aparece onde a estimativa confiável é barata. Os autores duvidam que ele se torne o método principal para bens pouco líquidos. Para uma empresa média brasileira, com um galpão em cidade de poucas vendas, a dúvida é ainda maior, porque faltam vendas parecidas para comparar.

E o valor desce. Quem opta pelo mercado repete a avaliação todo ano e registra a queda quando ela vem. Em um ano ruim, a perda do imóvel se soma à perda da operação, no mesmo balanço que o banco vai ler.

## Decida pelo leitor do balanço
Antes do fechamento de 2026, que os sócios aprovam até abril, responda a três perguntas por escrito. O imóvel é usado ou rende aluguel? Qual norma a empresa segue? Quem precisa ver o valor de mercado?

Se for de uso, mantenha o custo e leve o laudo a quem pedir. Se for de investimento, compare o benefício com o custo do laudo anual e da subconta, e só mude a política com parecer do contador, porque a volta ao custo é difícil de justificar. Se a empresa pretende [vender o imóvel](/artigos/empresa-que-vende-imovel-quanto-paga-de-imposto/) em até dois anos, faça antes a conta do imposto, que depende de onde ele está registrado. E se a ideia é passar o imóvel para uma [holding familiar](/artigos/holding-familiar-o-que-e-como-funciona/), o valor de entrada é outra decisão, com outro imposto.
''',
    refs=["BRASIL. **Lei nº 6.404, de 15 de dezembro de 1976**. Dispõe sobre as sociedades por ações. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l6404consol.htm>. Acesso em: 1 jan. 2027.", "BRASIL. **Lei nº 11.638, de 28 de dezembro de 2007**. Altera a Lei nº 6.404 e estende às sociedades de grande porte regras sobre demonstrações financeiras. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2007/lei/l11638.htm>. Acesso em: 1 jan. 2027.", "BRASIL. **Decreto nº 9.580, de 22 de novembro de 2018**. Regulamenta o imposto sobre a renda. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/decreto/D9580.htm>. Acesso em: 1 jan. 2027.", "CHRISTENSEN, Hans B.; NIKOLAEV, Valeri V. Does fair value accounting for non-financial assets pass the market test? **Review of Accounting Studies**, v. 18, n. 3, p. 734-775, 2013. Resumo. Disponível em: <https://ideas.repec.org/a/spr/reaccs/v18y2013i3d10.1007_s11142-013-9232-0.html>. Acesso em: 1 jan. 2027.", "COMITÊ DE PRONUNCIAMENTOS CONTÁBEIS. **CPC 27**: ativo imobilizado. Rio de Janeiro: CVM. Disponível em: <https://conteudo.cvm.gov.br/cvm_institucional/export/sites/cvm/menu/regulados/normascontabeis/cpc/CPC_27_rev_14.pdf>. Acesso em: 1 jan. 2027.", "COMITÊ DE PRONUNCIAMENTOS CONTÁBEIS. **CPC 28**: propriedade para investimento. Rio de Janeiro: CVM. Disponível em: <https://conteudo.cvm.gov.br/cvm_institucional/export/sites/cvm/menu/regulados/normascontabeis/cpc/CPC_28_rev_14.pdf>. Acesso em: 1 jan. 2027.", "CONSELHO FEDERAL DE CONTABILIDADE. **NBC TG 1001**: contabilidade para pequenas empresas. Brasília, DF: CFC, 2021. Disponível em: <https://www.normaslegais.com.br/legislacao/nbc-tg-1001-2021.htm>. Acesso em: 1 jan. 2027.", "DELOITTE. **Roadmap**: comparing IFRS accounting standards and U.S. GAAP, seção 1.6. [S. l.]: Deloitte, 2026. Disponível em: <https://dart.deloitte.com/USDART/home/publications/deloitte/additional-deloitte-guidance/roadmap-ifrs-us-gaap-comparison/chapter-1-assets/1-6-property-plant-equipment>. Acesso em: 1 jan. 2027.", "ROCHA, João Acrísio. **Contabilidade na prática, com ênfase em IFRS para PME**. Fortaleza: CRC-CE, [2016]. Apresentação. Disponível em: <https://www.crc-ce.org.br/crcnovo/files/ContabilidadenapraticacomenfaseemIFRSPME1.pdf>. Acesso em: 1 jan. 2027."],
    pitch='Definimos com o seu contador se o imóvel pode ir a valor de mercado, o efeito no imposto e a melhor forma de mostrar o valor ao banco ou ao comprador.',
    msg='Olá! Li o artigo sobre reavaliação de imóvel e quero avaliar o caso da minha empresa.',
    chamada='Você envia o último balanço e diz como usa o imóvel, e recebe o tratamento permitido, o efeito no patrimônio e o imposto.',
    faq=[
        ('A empresa pode reavaliar a própria sede?', 'Não. Desde a Lei 11.638, de 2007, a reavaliação espontânea do imobilizado deixou de existir no Brasil, e a sede fica pelo custo de compra menos a depreciação. A exceção foi a adoção inicial das normas atuais, quando a empresa pôde atribuir um novo custo ao imóvel uma única vez. Se a sua já adotou, a oportunidade passou. O caminho que resta é informar o valor de mercado em nota explicativa ou entregar o laudo a quem precisa dele. Desconfie de proposta que promete "corrigir o ativo" para melhorar o crédito: o auditor ou o banco pedirá o estorno.'),
        ('Qual é a diferença entre reavaliação e ajuste a valor justo?', 'A reavaliação era uma escolha da empresa, feita quando quisesse, com o aumento em uma reserva do patrimônio. A lei a proibiu. O ajuste a valor justo é uma regra de medida para certos bens, como o imóvel alugado a terceiros, e precisa ser repetido a cada balanço, para cima e para baixo. O ganho ou a perda passa pelo resultado. A mudança principal está na constância. Quem adota o valor justo não pode usá-lo só no ano em que o imóvel valorizou, nem só para o imóvel que interessa.'),
        ('O aumento do valor do imóvel paga imposto?', 'No registro, não, se a empresa cumprir as condições. No Lucro Real, o ganho precisa ficar em subconta própria, ligada ao bem, e é tributado quando o imóvel é vendido ou depreciado. Sem a subconta, o imposto é cobrado no ano do registro. No Lucro Presumido, o ganho fica fora da base no momento do registro e também não serve para aumentar o custo na venda. Em qualquer caso, a contabilidade reconhece o imposto futuro no passivo, e por isso o patrimônio sobe menos do que o imóvel. Peça ao contador o controle por escrito.'),
        ('O laudo de avaliação precisa ser feito por quem?', 'A norma contábil incentiva, sem obrigar, o uso de avaliador independente, com experiência recente em imóveis parecidos e na mesma região. Engenheiros, arquitetos e corretores habilitados fazem esse trabalho, cada um dentro das regras da sua profissão. Para o balanço, o que importa é o método: comparação com vendas reais, renda de aluguel descontada ou custo de reposição. Peça que o laudo informe as vendas usadas na comparação e uma faixa de valor, e não só um número. Uma avaliação de portal de anúncios mostra preço pedido, que costuma ser maior do que o preço pago.'),
        ('Posso distribuir o lucro que veio da valorização do imóvel?', 'Não é recomendável, porque o dinheiro não entrou. O ganho aumenta o resultado do ano, mas só se realiza na venda. Distribuí-lo obriga a empresa a usar o caixa da operação ou a tomar empréstimo. Nas sociedades por ações, a lei permite separar esse valor em uma reserva de lucros a realizar. Na limitada, escreva no contrato social que o ganho de valor justo fica retido até a venda. Se os sócios querem dinheiro do imóvel, as opções reais são vendê-lo, alugá-lo por preço melhor ou usá-lo como garantia de um empréstimo com destino definido.'),
    ],
    fontes=[],
    leia=['saida-de-socio-como-calcular-haveres', 'empresa-que-vende-imovel-quanto-paga-de-imposto', 'holding-familiar-o-que-e-como-funciona'],
    casos=[
        ('O banco negou crédito por causa do patrimônio', 'Verificamos se o imóvel pode ser medido a mercado, preparamos a nota e o laudo e levamos ao banco a conta que interessa.', 'Olá! Li o artigo sobre reavaliação de imóvel. O banco negou crédito e quero mostrar o valor real.'),
        ('Já lancei o imóvel pelo valor de mercado', 'Conferimos se a norma permitia, se existe a subconta e quanto de imposto está em risco, e orientamos a correção.', 'Olá! Li o artigo sobre reavaliação de imóvel. Já atualizei o valor no balanço e quero conferir.'),
        ('Vou vender a empresa, e o imóvel vale muito mais', 'Separamos o valor do imóvel do valor do negócio e comparamos vender junto, retirar antes ou manter e alugar ao comprador.', 'Olá! Li o artigo sobre reavaliação de imóvel. Vou vender a empresa e quero tratar o imóvel corretamente.'),
    ],
    venda={'h': 'Patrimônio de R$ 3 milhões a 5,24, sem entrar um real', 'abre': 'O registro certo pode ajudar a conversa com o banco. O errado cria imposto sem dinheiro e obriga a refazer o balanço. A diferença depende do uso do imóvel, da norma da empresa e de um controle que quase ninguém confere. Nós verificamos os três com o seu contador:', 'faz': ['dizemos se o imóvel pode ir a valor de mercado e com que efeito no patrimônio;', 'conferimos a subconta e calculamos o imposto em cada regime;', 'preparamos a nota explicativa e a apresentação para banco, sócio ou comprador.'], 'manda': 'Envie o último balanço, a matrícula do imóvel e uma linha sobre o uso atual. Se houver laudo, mande também.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre reavaliação de imóvel e quero saber o que a minha empresa pode fazer.'},
)
TEMA = 'contabilidade-e-resultados'
OUTROS_TEMAS = ['imoveis']
SUBTEMA = 'balanco-e-demonstracoes'
AREA = 'contabilidade-consultiva-e-financas'
ANCORA = 'Reavaliação de imóvel no balanço'
CONVITE = ('O imóvel da empresa vale mais do que está no balanço? Diga como ele é usado, e explicamos o que a norma permite.', None)
CAPA = ("consult", lambda c: f'{c.store(130, 200, 1.3)}{c.coin(490, 440, 70, "1,6", fs=54)}{c.arrow(590, 330, 710, 330)}{c.doc(750, 170, 230, 320, 6)}{c.coin(1060, 330, 105, "5,0", fs=78)}')
