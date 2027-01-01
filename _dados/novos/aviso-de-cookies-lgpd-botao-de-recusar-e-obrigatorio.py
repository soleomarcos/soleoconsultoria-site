# -*- coding: utf-8 -*-
# contas: B101/contas.py, bloco 1
ARTIGO = dict(slug="aviso-de-cookies-lgpd-botao-de-recusar-e-obrigatorio", data="2027-03-09", chip=("contratos", "LGPD"), crumb="Aviso de cookies",
 title="Aviso de cookies: o botão de recusar é obrigatório?",
 h1="Aviso de cookies no site: o botão de recusar é obrigatório?",
 desc="A lei não desenha o botão, mas exige recusa real quando o cookie depende de aceite. Veja que cookies precisam de licença e como testar o seu site.",
 alt="Biscoito mordido ao lado de dois botões do mesmo tamanho, Aceitar e Recusar",
 llms="Aviso de cookies na LGPD: o guia da ANPD de 2022 recomenda botão de rejeitar cookies não necessários na primeira tela; não há norma que obrigue o botão em si, mas o consentimento sem opção de recusa não vale (LGPD, arts. 5º e 8º). Tabela por tipo de cookie (necessário, audiência, publicidade), conta do ganho de aceites sem o botão, teste de cinco minutos, multa da CNIL à Shein (150 milhões de euros) e estudo de Nouwens et al. (2020) com 680 sites.",
 curta="nenhuma norma brasileira obriga o botão em si. Mas, se o cookie depende de consentimento, como o de publicidade, o visitante precisa poder recusar com a mesma facilidade com que aceita, e a ANPD recomenda fazer isso com um botão na primeira tela. Quem usa só cookies necessários pode apenas informar.",
 corpo="""
## Abra o seu site em uma janela anônima
Faça isso agora, antes de ler o resto. Se aparecer uma faixa com um único botão, “Aceitar” ou “Estou de acordo”, o seu site pede uma autorização que não permite negar. Se não aparecer faixa nenhuma, pode estar tudo certo ou tudo errado. Depende do que o site grava no aparelho de quem entra.

**Cookie** é um pequeno arquivo que o site deixa no navegador do visitante para reconhecê-lo depois. Ele lembra o carrinho de compras, conta visitas ou mostra o mesmo sapato em outro site três dias mais tarde. Quando permite identificar alguém, mesmo por um número, entra na Lei Geral de Proteção de Dados (LGPD), que exige uma **base legal**, isto é, um motivo aceito pela lei para usar a informação (Brasil, 2018, art. 7º).

A dúvida do dono do site costuma ser sobre o botão. A resposta passa por outra pergunta: para que serve cada cookie que você usa?

## O motivo do cookie decide se há botão
Uma loja virtual de chás de Londrina usa três tipos. O primeiro mantém o carrinho. O segundo conta quantas pessoas visitaram cada página. O terceiro segue o visitante para exibir anúncio em outros sites.

O guia da Agência Nacional de Proteção de Dados (ANPD, 2022) trata cada um de um jeito:

TAB|Que cookie precisa de licença do visitante|elaboração própria, com base em ANPD (2022)
| Tipo | Exemplo na loja | Motivo que costuma servir | Precisa de recusa? |
| Necessário | Carrinho, login, segurança | Funcionamento do serviço pedido | Não, basta informar |
| Audiência em números gerais | Total de visitas por página | Interesse legítimo, com teste escrito | Precisa permitir oposição |
| Publicidade | Anúncio que segue a pessoa | Consentimento | Sim, antes de gravar |

**Consentimento** é a autorização livre, informada e sem dúvida sobre o que foi aceito. Pedir essa autorização para o carrinho é erro, porque a pessoa não teria escolha de verdade: sem ele, a compra não acontece. O guia diz que, nesse caso, o consentimento nem é o motivo adequado (p. 20).

No segundo tipo, a loja pode usar o [interesse legítimo, com o teste por escrito](/artigos/legitimo-interesse-lgpd-como-fazer-o-teste/), se os números forem gerais e não montarem perfil de ninguém. No terceiro, o guia considera difícil sustentar qualquer motivo que não seja o consentimento (p. 25). E consentimento que só pode ser “sim” não vale: o silêncio e a caixa já marcada ficam fora.

Por isso a resposta tem duas partes. Nenhum artigo de lei ou resolução manda colocar um botão escrito “Recusar”. O guia o apresenta como boa prática (p. 30 e 31), e guia é orientação. Só que o mesmo documento analisa um site com o botão “Estou de acordo” sozinho e conclui que ele contraria a lei (p. 21). A recusa é obrigatória. O formato dela é que fica por sua conta.

AD

## Quanto a loja ganha escondendo a recusa
Há um motivo comercial para o botão sumir. Um experimento com 40 pessoas nos Estados Unidos mediu o efeito de tirar a recusa da primeira tela: os aceites subiram 22 ou 23 pontos percentuais, conforme o formato do aviso (Nouwens et al., 2020).

Ponha isso na loja de chás, com números de exemplo. São 10 mil visitantes por mês. Com os dois botões, suponha que 60% aceitem: 6.000 pessoas. Sem a recusa, seriam 83%, ou 8.300. O ganho é de 2.300 pessoas a mais para os anúncios. Se uma em cada mil comprar por causa deles, e cada compra deixar R$ 90 de margem, entram R$ 207 por mês.

Agora o outro lado. Os 8.300 aceites foram colhidos em uma tela que não deixava negar. Todos ficam sem valor, inclusive os 6.000 que teriam vindo de boa vontade. A loja trocou uma lista menor e válida por uma lista maior que não pode defender. Com margem dez vezes maior, a conta daria R$ 2.070 e a conclusão seria igual, porque o defeito atinge a lista inteira.

O costume, porém, é esse. O mesmo estudo examinou 680 sites britânicos com avisos prontos de cinco fornecedores:

GRAF|Metade dos sites não oferecia recusa geral em nenhuma tela|Percentual de 680 sites do Reino Unido, 2020|Nouwens et al. (2020)
: Opcionais já marcados = 56.2 | 56,2%
: Sem botão de rejeitar tudo = 50.1 | 50,1% | *
: Aceite presumido pela navegação = 32.5 | 32,5%
: Recusar tão fácil quanto aceitar = 12.6 | 12,6%

Um mesmo site pode aparecer em mais de uma barra. Repare que os avisos vinham de empresas especializadas. Instalar a ferramenta deixou o problema onde estava, porque a configuração de fábrica favorecia o aceite. A pesquisa é britânica e de 2020, e não encontramos levantamento igual no Brasil.

## Ter o botão também pode dar multa
A francesa CNIL, equivalente à nossa Agência, multou a Shein em 150 milhões de euros em setembro de 2025. O site tinha o botão “recusar tudo”. O problema estava atrás dele: cookies de publicidade eram gravados assim que a pessoa entrava, antes de qualquer clique, e novos apareciam depois da recusa (CNIL, 2025). Pesou no valor o tamanho do público, de 12 milhões de visitantes por mês na França.

O Brasil não tem decisão parecida sobre cookies publicada até 1º de janeiro de 2027, ao menos nas que localizamos. A lição serve mesmo assim, porque a falha é técnica e comum: a faixa é instalada por uma pessoa, e o código de anúncio, por outra.

O teste leva cinco minutos e não pede programador:

- **Antes do clique:** na janela anônima, aperte F12 e procure a aba de armazenamento, onde ficam os cookies. Anote os nomes que já estão lá.
- **Depois da recusa:** recuse, recarregue a página e compare. Nome novo de empresa de anúncio indica que o botão não está ligado a nada.
- **Mudança de ideia:** procure onde o visitante desfaz o aceite. A lei pede caminho gratuito e fácil (Brasil, 2018, art. 8º, § 5º).

## Quando a faixa pode sair
Se a loja de Londrina desistir dos anúncios que seguem o visitante, a resposta muda. Sobram o carrinho e a contagem geral de visitas. Ela pode retirar a faixa, explicar os dois cookies no [aviso de privacidade do site](/artigos/aviso-de-privacidade-do-site-o-que-precisa-constar-lgpd/) e indicar como se opor à contagem. O guia aceita que a explicação sobre cookies seja uma seção desse aviso (p. 28).

Muitas empresas pequenas estão nessa situação sem saber. O código de anúncio foi instalado para uma campanha de 2023, a campanha acabou e o cookie ficou. Retirar o código custa menos do que administrar autorizações que ninguém usa.

Comece pela lista. Peça a quem cuida do site o nome de cada cookie, para que serve, quem recebe e quanto dura. Apague o que não tem uso. Só depois escolha a faixa, com “aceitar” e “recusar” do mesmo tamanho. Se a sua empresa também recolhe autorização por formulário, confira o [modelo de consentimento](/artigos/consentimento-lgpd-modelo-de-formulario/), porque as exigências são as mesmas.
""",
 refs=["AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS (ANPD). **Guia orientativo**: cookies e proteção de dados pessoais. Versão 1.0. Brasília, DF, 2022. Disponível em: <https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia-orientativo-cookies-e-protecao-de-dados-pessoais.pdf>. Acesso em: 1 jan. 2027.","BRASIL. **Lei nº 13.709, de 14 de agosto de 2018**. Lei Geral de Proteção de Dados Pessoais (LGPD). Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>. Acesso em: 1 jan. 2027.","COMMISSION NATIONALE DE L’INFORMATIQUE ET DES LIBERTÉS (CNIL). **Cookies déposés sans consentement**: la CNIL sanctionne Shein d’une amende de 150 millions d’euros. Paris, 3 set. 2025. Disponível em: <https://www.cnil.fr/fr/cookies-deposes-sans-consentement-la-cnil-sanctionne-shein-dune-amende-de-150-millions-deuros>. Acesso em: 1 jan. 2027.","NOUWENS, M. et al. Dark patterns after the GDPR: scraping consent pop-ups and demonstrating their influence. In: CHI CONFERENCE ON HUMAN FACTORS IN COMPUTING SYSTEMS, 2020, Honolulu. **Proceedings** […]. Nova York: ACM, 2020. Disponível em: <https://arxiv.org/abs/2001.02479>. Acesso em: 1 jan. 2027."], pitch="Conferimos o que o seu site grava antes e depois do clique, separamos o que precisa de licença e escrevemos o aviso e a faixa.",
 msg="Olá! Li o artigo sobre aviso de cookies e quero conferir o meu site.",
 chamada="Você manda o endereço do site. Devolvemos a lista do que ele grava, o motivo legal de cada item e o texto da faixa.",
 faq=[("Posso bloquear o site para quem recusar os cookies?", "Em regra, não convém. O guia da ANPD descreve a autorização livre como aquela que pode ser negada sem consequência negativa. Trancar o conteúdo até o visitante aceitar publicidade transforma a escolha em condição. Há discussão na Europa sobre oferecer uma alternativa, como pagar pelo acesso, e a autoridade francesa admite o modelo em certas condições. No Brasil, o tema ainda não tem decisão que dê segurança. Para loja e prestador de serviço, o bloqueio ainda prejudica a venda: quem ia comprar encontra uma porta. Deixe o site funcionar com os cookies necessários e trate os demais como opcionais."),
      ("Uso só o Google Analytics. Preciso da faixa?", "Depende da configuração. Se a ferramenta apenas soma visitas e não cruza dados com anúncios nem com outros sites, há espaço para o interesse legítimo, com teste escrito e um caminho para a pessoa se opor. O guia da ANPD aceita essa leitura para medição em números gerais (p. 24). Se você ligou os recursos de publicidade, a integração com campanhas ou a identificação do usuário entre aparelhos, o uso mudou de natureza e a autorização prévia passa a ser o caminho. Peça a quem administra a conta uma tela com as opções ativas e guarde o arquivo. Ele é a prova do que o site fazia naquela data."),
      ("O aviso pode dizer “ao continuar navegando, você aceita”?", "Não é recomendável. A lei pede manifestação livre, informada e inequívoca, e rolar a página pode significar só que a pessoa quer ler. O guia rejeita a autorização tácita. Essa frase ainda é comum porque veio de modelos antigos, anteriores à lei ou traduzidos de outros países. Se o seu site só usa cookies necessários, a frase sobra: troque por uma informação simples, sem pedir nada. Se usa cookies de publicidade, ela não resolve, porque o arquivo já foi gravado quando a pessoa começou a ler. Nesse caso, o código de anúncio deve esperar o clique."),
      ("Preciso guardar prova de quem aceitou?", "Sim, quando o motivo for o consentimento. Cabe à empresa provar que a autorização foi dada conforme a lei (Brasil, 2018, art. 8º, § 2º). A ferramenta da faixa costuma registrar data, versão do texto e escolha feita, associadas a um código do navegador. Confira se esse registro está ligado e por quanto tempo ele fica guardado. Salve também uma imagem da faixa a cada mudança de texto ou de cor, com a data. Sem a imagem, a empresa prova que houve um clique, mas não consegue mostrar o que a pessoa viu antes de clicar, e é aí que a discussão costuma ficar.")],
 fontes=[], leia=["aviso-de-privacidade-do-site-o-que-precisa-constar-lgpd","legitimo-interesse-lgpd-como-fazer-o-teste","consentimento-lgpd-modelo-de-formulario"],
 casos=[("Minha faixa só tem o botão de aceitar", "Separamos os cookies por motivo, retiramos os que não têm uso e refazemos a faixa com aceite e recusa iguais, ligados ao código do site.", "Olá! Li o artigo sobre cookies. A faixa do meu site só tem o botão de aceitar."),
        ("Não sei o que o meu site grava", "Fazemos o teste antes e depois do clique, listamos cada cookie com nome, dono e prazo, e apontamos o que pode sair hoje.", "Olá! Li o artigo sobre cookies. Quero saber o que o meu site grava."),
        ("Minha agência instalou códigos de anúncio", "Conferimos quem recebe os dados, ajustamos o contrato com a agência e dizemos que autorização o visitante precisa dar antes de cada código.", "Olá! Li o artigo sobre cookies. Uma agência instalou códigos de anúncio no meu site.")],
 venda=dict(h="Um botão único pode invalidar 8.300 aceites por mês", abre="Na loja do exemplo, esconder a recusa rendia R$ 207 mensais e punha em dúvida a lista inteira. O acerto é pequeno quando alguém olha o código e o texto juntos. É o que fazemos:", faz=["testamos o site antes e depois do clique e listamos cada cookie;","definimos o motivo legal e apagamos o que não serve mais;","escrevemos a faixa e a seção do aviso, prontas para o seu programador."], manda="Você envia o endereço do site e o contato de quem cuida dele. Recebe a lista e os textos.", prazo=None, msg="Olá! Li o artigo sobre aviso de cookies e quero um teste do meu site."),
)
TEMA = "marca-software-e-dados"
OUTROS_TEMAS = []
SUBTEMA = "dados-e-lgpd"
AREA = "lgpd-e-compliance"
ANCORA = "Aviso de cookies: quando a recusa é obrigatória e como testar"
CONVITE = ("O seu site grava cookie antes do clique? Testamos e mostramos o que muda.", None)
CAPA = ("consult", lambda c: f'<g filter="url(#sh)"><g transform="translate(320 320) scale(1.25)"><circle r="120" fill="url(#gold)"/><path d="M120 -40 a60 60 0 0 1 -80 -70 a40 40 0 0 1 20 -14 a120 120 0 0 1 60 84 z" fill="#0d1f45"/><circle cx="-50" cy="-30" r="17" fill="#0d1f45"/><circle cx="10" cy="40" r="17" fill="#0d1f45"/><circle cx="-40" cy="60" r="13" fill="#0d1f45"/><circle cx="20" cy="-40" r="12" fill="#0d1f45"/><circle cx="66" cy="30" r="12" fill="#0d1f45"/></g></g><g filter="url(#sh)"><g transform="translate(620 190)"><rect width="330" height="100" rx="20" fill="url(#cream)"/><text x="165" y="66" text-anchor="middle" font-family="Georgia" font-size="46" fill="#0d1f45">Aceitar</text></g></g><g filter="url(#sh)"><g transform="translate(620 340)"><rect width="330" height="100" rx="20" fill="url(#gold)"/><text x="165" y="66" text-anchor="middle" font-family="Georgia" font-size="46" fill="#0d1f45">Recusar</text></g></g>')
