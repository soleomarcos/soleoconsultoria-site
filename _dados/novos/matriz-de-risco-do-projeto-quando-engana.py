# -*- coding: utf-8 -*-
ARTIGO = dict(
    slug='matriz-de-risco-do-projeto-quando-engana',
    data='2027-01-22',
    chip=('consult', 'Gestão'),
    crumb='Matriz de risco',
    title='Matriz de risco do projeto: quando a nota engana',
    h1='Matriz de risco do projeto: quando a nota mais alta não é o risco mais caro',
    desc='Na mesma lista de cinco riscos, a matriz pôs em último o que mais custa. Veja como trocar a nota por reais e decidir onde gastar com prevenção.',
    alt='Página de riscos, seta e moeda',
    llms='matriz de risco em projetos: limites demonstrados por Cox (2008), Thomas, Bratvold e Bickel (2014) e Krisper (2021), exemplo com cinco riscos em que a nota inverte a ordem da perda média, critério para gastar com prevenção e exigência de severidade e probabilidade na NR-1.',
    curta='a matriz engana quando junta em uma mesma faixa valores muito diferentes e multiplica notas como se fossem dinheiro. Ela serve para uma primeira triagem e para conversar com a equipe. Para decidir gasto, multiplique a chance pela perda em reais e trate à parte tudo o que for maior do que o caixa da empresa, ainda que seja raro.',
    corpo='''
## O risco em último lugar era o de R$ 300 mil
Uma indústria vai ampliar o galpão. O engenheiro apresenta a matriz de risco, aquele quadro de cinco linhas por cinco colunas, verde, amarelo e vermelho. No topo, em vermelho, está “atraso do fornecedor de piso”. No fim da lista, em verde, “dano ao vizinho durante a escavação”. A diretoria aprova R$ 4 mil para fiscalizar o fornecedor e nada para o vizinho.

Quando se trocam as cores por reais, a ordem se inverte. O objetivo aqui é mostrar por que isso acontece, em que situações a matriz ainda ajuda e o que usar para decidir gasto. A quem aprova obra, contrato ou mudança de sistema interessa saber, porque é essa folha que justifica o seguro que foi ou não foi feito.

## Chance, perda e nota
A norma internacional ISO 31000 define risco como o efeito da incerteza sobre os objetivos (ISO, 2018). Na prática do projeto, cada risco tem uma chance de ocorrer e uma perda, se ocorrer. Perda média é a multiplicação das duas: um dano de R$ 10 mil com chance de 20% pesa R$ 2 mil. Ninguém pagará exatamente esse valor. Ele representa quanto o risco custaria, por projeto, se a mesma situação se repetisse muitas vezes.

A matriz faz outra coisa. Ela divide chances e perdas em faixas, dá nota de 1 a 5 a cada faixa e multiplica as notas. O número final parece uma medida, só que 5 não é cinco vezes 1. É apenas a quinta faixa, como o quinto lugar em uma corrida.

## Os cinco riscos, com as duas réguas
O engenheiro usou estas faixas. Para a chance: até 5%, até 20%, até 40%, até 60% e acima disso. Para a perda: até R$ 2 mil, até 10 mil, até 50 mil, até 100 mil e acima. São divisões comuns, e nenhuma está errada.

TAB|A nota da matriz e a perda média dos mesmos riscos|elaboração própria, com valores hipotéticos. Perda média: chance multiplicada pela perda.
| Risco | Chance | Perda, se ocorrer | Nota da matriz | Perda média |
| Fornecedor de piso atrasa | 70% | R$ 5.000 | 5 × 2 = 10 | R$ 3.500 |
| Pedido extra durante a obra | 50% | R$ 8.000 | 4 × 2 = 8 | R$ 4.000 |
| Encarregado sai no meio | 10% | R$ 60.000 | 2 × 4 = 8 | R$ 6.000 |
| Licença atrasa | 20% | R$ 45.000 | 2 × 3 = 6 | R$ 9.000 |
| Dano ao vizinho | 4% | R$ 300.000 | 1 × 5 = 5 | R$ 12.000 |

A última coluna sobe enquanto a nota desce. O fornecedor, primeiro da matriz, tem a menor perda média. O dano ao vizinho, último, tem a maior: mais de três vezes a do fornecedor. Dois riscos empatam em 8, embora um pese 50% mais do que o outro.

## De onde vem a inversão
A faixa mais alta não tem teto. Uma perda de R$ 101 mil e outra de R$ 300 mil recebem a mesma nota 5. A régua deixa de medir justamente onde o prejuízo cresce.

Louis Cox (2008) examinou a matemática das matrizes. Concluiu que uma matriz típica compara com segurança menos de 10% dos pares de riscos escolhidos ao acaso e que pode dar nota maior ao risco menor. Quando o que é frequente custa pouco e o que é raro custa muito, ela pode errar mais do que um sorteio. A situação é a da Tabela 1, e é também a de quase todo projeto.

Philip Thomas, Reidar Bratvold e Eric Bickel analisaram 30 artigos da indústria do petróleo que usavam matrizes. Cinco numeravam as faixas em ordem decrescente e os outros, em ordem crescente, e a posição dos riscos dependia dessa escolha (Wilson, 2014). Michael Krisper (2021), da Universidade Técnica de Graz, na Áustria, dá um exemplo caseiro. Um carro perde meio litro de óleo por semana e recebe nota 6. Um avião perde 100 litros a cada seis meses e recebe nota 4. Em um ano, o avião derrama 200 litros, muito mais do que o carro.

## Onde gastar com prevenção
Com valores em reais, a decisão vira comparação entre duas quantias: o custo da medida e quanto ela reduz da perda média.

TAB|Duas medidas e o que cada uma devolve|elaboração própria. A fiscalização reduz a chance do atraso pela metade; o seguro cobre 90% do dano ao vizinho.
| Medida | Custo | Redução da perda média | Diferença |
| Fiscalizar o fornecedor de piso | R$ 4.000 | R$ 1.750 | -R$ 2.250 |
| Seguro contra dano ao vizinho | R$ 5.000 | R$ 10.800 | R$ 5.800 |

A diretoria tinha aprovado a primeira. Com a segunda, troca-se um gasto que devolve menos da metade por um que devolve o dobro.

{grafico}

O Gráfico 1 responde à objeção natural, a de que ninguém sabe se a chance é mesmo 4%. Não é preciso saber com exatidão. Se ela for de 3%, o dano empata com a licença, o segundo colocado. O seguro continua valendo até uma chance de 1,9%. Só abaixo disso a conta muda. Em vez de discutir se são 3% ou 5%, a equipe discute se é mais ou menos do que 2%, e um laudo do terreno responde.

AD

## A perda que a empresa não suporta
A média tem um defeito próprio. Ela trata como iguais um prejuízo certo de R$ 12 mil e uma chance em 25 de perder R$ 300 mil. Se a empresa tem R$ 80 mil em caixa, o primeiro incomoda e o segundo pode encerrar a atividade.

Por isso, antes de calcular qualquer média, separe os riscos maiores do que o caixa e o crédito disponíveis. Para esses, a pergunta é outra: como transferir, com seguro ou contrato, ou como mudar o projeto para que não existam. O encarregado que sai no meio, com R$ 60 mil, fica abaixo do limite dos R$ 80 mil, mas perto. Um segundo profissional treinado resolve.

A divisão de riscos com o fornecedor vale entre empresas, desde que escrita. O Código Civil manda respeitar a alocação de riscos definida pelas partes (Brasil, 2002, art. 421-A, II). O lugar dela é o [contrato de prestação de serviços](/artigos/contrato-de-prestacao-de-servicos-modelo-e-clausulas/).

## A matriz que a norma pede e a que ela não pede
Em segurança do trabalho, combinar gravidade e probabilidade é obrigação. A NR-1 exige que cada risco ocupacional tenha um nível, resultado da combinação das duas, e que a empresa documente os critérios de graduação e de decisão (Brasil, 2025, itens 1.5.4.4.2 e 1.5.4.4.2.2). A escolha da ferramenta fica com a organização, conforme o risco avaliado (item 1.5.4.4.2.1).

São finalidades diferentes. Na segurança, não cabe perguntar se compensa evitar a lesão, e a gravidade considera a pior consequência. No projeto, a questão é de dinheiro e prazo. Usar a planilha de um para decidir o outro confunde as duas. Quem precisa rever a parte trabalhista encontra o caminho em [NR-1 e riscos psicossociais](/artigos/nr-1-riscos-psicossociais-o-que-a-empresa-precisa-fazer/).

A matriz ainda ajuda em três momentos: na primeira conversa, como a [reunião de premortem](/artigos/reuniao-premortem-antes-do-projeto/), para separar o irrelevante; quando não existe estimativa em reais; e para mostrar a muita gente, em uma folha, o que está sendo acompanhado. Escreva as faixas ao lado do desenho, com os valores. Sem isso, duas pessoas darão notas diferentes ao mesmo risco.

## Refaça a coluna que falta
A nota engana quando esconde o tamanho da perda, e o remédio é uma coluna com chance e reais. Pegue a matriz do seu projeto, acrescente os dois números a cada linha, ainda que aproximados, e compare as ordens. Depois marque o que passa do seu caixa. Se o risco verde estiver nessa lista, ele é o assunto da próxima reunião, e a apólice ou a cláusula precisa estar assinada antes de a escavação começar.
''',
    graficos=[
        {'titulo': 'Com chance acima de 3%, o dano ao vizinho é o maior risco', 'sub': 'Perda média, em R$, conforme a chance do dano de R$ 300 mil', 'x': 'Chance do dano ao vizinho, em %', 'esq': 54, 'eixo_x': [1, 2, 3, 4, 5, 6], 'eixo_y': [0, 3000, 6000, 9000, 12000, 15000, 18000], 'rot': ('chance de {}%', 'perda média de R$ {}'), 'fonte': 'elaboração própria, com os riscos da Tabela 1.', 'linhas': [('Dano ao vizinho', 'l', [(1, 3000), (6, 18000)], [(1, 3000, (10, 12, 'start')), (3, 9000, (10, 16, 'start')), (4, 12000, (-9, -8, 'end')), (6, 18000, (-10, 4, 'end'))]), ('Atraso da licença', 'r', [(1, 9000), (6, 9000)], [(6, 9000, (0, 20, 'end'))])]},
    ],
    refs=["BRASIL. **Lei nº 10.406, de 10 de janeiro de 2002**. Institui o Código Civil. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm>. Acesso em: 31 dez. 2026.","BRASIL. Ministério do Trabalho e Emprego. **NR-1**: disposições gerais e gerenciamento de riscos ocupacionais. Brasília, DF, 2025. Disponível em: <https://www.gov.br/trabalho-e-emprego/pt-br/acesso-a-informacao/participacao-social/conselhos-e-orgaos-colegiados/comissao-tripartite-partitaria-permanente/normas-regulamentadora/normas-regulamentadoras-vigentes/nr-01-atualizada-2025-i.pdf>. Acesso em: 31 dez. 2026.","COX, L. A. What’s wrong with risk matrices? **Risk Analysis**, v. 28, n. 2, p. 497-512, 2008. Disponível em: <https://ideas.repec.org/a/wly/riskan/v28y2008i2p497-512.html>. Acesso em: 31 dez. 2026.","ISO. INTERNATIONAL ORGANIZATION FOR STANDARDIZATION. **The new ISO 31000 keeps risk management simple**. 15 fev. 2018. Disponível em: <https://www.iso.org/news/ref2263.html>. Acesso em: 31 dez. 2026.","KRISPER, M. **Problems with risk matrices using ordinal scales**. arXiv, 2021. Disponível em: <https://arxiv.org/pdf/2103.05440>. Acesso em: 31 dez. 2026.","WILSON, A. Inherent flaws in risk matrices may preclude them from being best practices. **Journal of Petroleum Technology**, 31 jul. 2014. Resumo do artigo SPE 166269, de P. Thomas, R. B. Bratvold e J. E. Bickel. Disponível em: <https://jpt.spe.org/inherent-flaws-risk-matrices-may-preclude-them-being-best-practices>. Acesso em: 31 dez. 2026."],
    pitch='A matriz do fornecedor mostra os riscos dele. Nós refazemos a lista com os seus valores, separamos o que passa do caixa e levamos a divisão de riscos para o contrato.',
    msg='Olá! Li o artigo sobre matriz de risco e quero rever os riscos de um projeto da minha empresa.',
    chamada='Você envia a matriz ou a lista de riscos e o contrato, e recebe a ordem em reais, com o que prevenir, segurar ou dividir com o fornecedor.',
    faq=[
        ('Como estimar a chance sem histórico?', 'Pergunte de um jeito que as pessoas saibam responder. “Em cem obras como esta, em quantas isso acontece?” funciona melhor do que “qual a probabilidade?”. Peça a três pessoas, separadamente, e use o valor do meio. Depois teste o efeito: refaça a conta com metade e com o dobro da chance. Se a decisão não muda, a estimativa já serve. Se muda, vale pagar por informação, como laudo, pesquisa de licenças ou conversa com quem fez obra parecida. O custo dessa informação deve ser menor do que a perda que ela ajuda a evitar.'),
        ('Preciso jogar fora a matriz que uso hoje?', 'Não. Acrescente duas colunas, chance em percentual e perda em reais, e calcule a perda média. Use a cor para comunicar e o valor para decidir. Se o cliente ou o banco exige o formato de matriz, entregue o formato, com as faixas explicadas na mesma folha. O cuidado principal é com a faixa mais alta de perda: ponha um teto, crie uma faixa para o que passa do caixa da empresa e trate esses casos fora da matriz, um a um, com providência escrita.'),
        ('O seguro de obra cobre dano ao vizinho?', 'Depende da apólice. Procure a cobertura de responsabilidade civil, que trata do dano a terceiros, e confira limite, franquia e exclusões. Peça ao corretor, por escrito, a resposta para o caso concreto: escavação ao lado de construção existente. Faça antes um registro do estado do imóvel vizinho, com fotos e data, de preferência com a participação dele. Esse documento separa a rachadura antiga da nova e serve mesmo se não houver seguro. Compare o prêmio com a redução da perda média.'),
        ('Posso passar todos os riscos para o fornecedor no contrato?', 'Pode dividir riscos, e a lei manda respeitar a divisão combinada entre empresas (Brasil, 2002, art. 421-A). Mas passar tudo sai caro ou não funciona. O fornecedor embute o risco no preço, e, se o prejuízo for maior do que o patrimônio dele, volta para você. Além disso, o vizinho que sofreu dano pode cobrar de quem contratou a obra, conforme o caso. Uma boa regra é deixar cada risco com quem consegue evitá-lo: prazo de entrega com o fornecedor, licença com quem tem os documentos do imóvel.'),
        ('Quantos riscos devo acompanhar?', 'Poucos. Uma lista de quarenta itens não é lida depois da segunda reunião. Faça a relação completa uma vez, calcule a perda média e acompanhe de perto os cinco maiores, além de todos os que passam do caixa. Os demais ficam em uma folha à parte, revista a cada etapa. Para cada risco acompanhado, anote o sinal de que ele está para acontecer, como o fornecedor que deixa de confirmar data. O sinal vale mais do que a nota, porque dá tempo de agir.'),
    ],
    fontes=[],
    leia=['reuniao-premortem-antes-do-projeto','nr-1-riscos-psicossociais-o-que-a-empresa-precisa-fazer','contrato-de-prestacao-de-servicos-modelo-e-clausulas'],
    casos=[
        ('Vou começar uma obra ou ampliação', 'Colocamos chance e valor em cada risco, separamos o que passa do seu caixa e definimos o que vai para o seguro, para o contrato ou para a mudança do projeto.', 'Olá! Li o artigo sobre matriz de risco. Vou começar uma obra e quero saber quais riscos tratar primeiro.'),
        ('O contrato deixa todos os riscos comigo', 'A lei respeita a divisão de riscos assinada entre empresas. Lemos o contrato antes da assinatura, calculamos quanto vale cada risco e propomos a redação que os distribui.', 'Olá! Li o artigo sobre matriz de risco. Recebi um contrato que deixa os riscos comigo e quero rever antes de assinar.'),
        ('Preciso rever a matriz de segurança do trabalho', 'A NR-1 pede critérios documentados de gravidade, probabilidade e decisão. Conferimos se o seu documento traz os critérios e se o plano de ação segue a classificação.', 'Olá! Li o artigo sobre matriz de risco. Quero conferir a matriz de riscos ocupacionais da minha empresa.'),
    ],
    venda={'h': 'O risco verde da matriz podia custar R$ 300 mil', 'abre': 'A diretoria do exemplo gastou no risco errado porque a folha não mostrava reais. Preencher a coluna que falta exige conhecer o contrato, o caixa e a apólice ao mesmo tempo, e cada um deles fica com uma pessoa diferente. Fazemos a leitura conjunta:', 'faz': ['estimamos chance e perda de cada risco com a sua equipe e testamos os números duvidosos;', 'comparamos o custo de cada prevenção com a perda que ela reduz;', 'revemos contrato e cobertura de seguro para os riscos maiores do que o caixa.'], 'manda': 'Você envia a matriz atual, o contrato e a apólice, se houver. Devolvemos a lista em reais e as cláusulas a negociar.', 'prazo': None, 'msg': 'Olá! Li o artigo sobre matriz de risco e quero rever os riscos de um projeto da minha empresa.'},
)
TEMA = 'abrir-e-organizar'
OUTROS_TEMAS = []
SUBTEMA = 'projetos'
AREA = 'gestao-administrativa-e-processos'
ANCORA = 'Matriz de risco: quando a nota esconde o risco mais caro'
CONVITE = ('Tem uma matriz de risco na mão? Refazemos a lista em reais e mostramos o que tratar primeiro.', None)
CAPA = ("consult", lambda c: '<g filter="url(#sh)">' + "".join(f'<rect x="{210 + x*88}" y="{120 + y*82}" width="80" height="74" rx="6" fill="{"url(#gold)" if x + (4 - y) >= 6 else ("url(#cream)" if x + (4 - y) >= 3 else "#fff")}"/>' for x in range(5) for y in range(5)) + "</g>" + f'{c.arrow(680, 325, 790, 325)}{c.coin(930, 325, 112, "R$", fs=86)}')
