# -*- coding: utf-8 -*-
ARTIGO = dict(slug="folha-enviada-ao-cliente-errado-tres-dias", data="2027-01-18", chip=("consult", "Escritórios contábeis"), crumb="Folha enviada ao cliente errado",
 title="Folha enviada ao cliente errado: o que fazer em três dias",
 h1="A folha foi para o cliente errado: três dias úteis, hora a hora, e quem avisa quem",
 desc="Trinta e oito salários foram para a caixa de outro cliente. Veja o que fazer na primeira hora, quem avisa os empregados e a ANPD e quando o prazo dobra.",
 alt="Calendário de três dias e envelope com folha",
 llms="envio de folha de pagamento ao destinatário errado: escritório é operador e avisa o cliente (controlador) de imediato; o cliente comunica ANPD e titulares em 3 dias úteis se houver risco relevante (LGPD, art. 48; Resolução ANPD 15/2024, arts. 5º, 6º e 9º); prazo em dobro para pequeno porte; registro por 5 anos mesmo sem comunicar.",
 curta="na primeira hora, peça a quem recebeu que apague e confirme por escrito, e avise o dono da folha. Quem comunica os empregados e a autoridade de dados é a empresa cliente, e não o escritório. O prazo é de três dias úteis a partir do conhecimento, e dobra para empresa de pequeno porte. Mesmo que não seja preciso comunicar, o registro fica guardado por cinco anos.",
 corpo="""
## Terça, 16h: o nome completou sozinho
O programa de e-mail sugeriu "Marcos" e a analista aceitou. Era outro Marcos. A folha de dezembro da metalúrgica, com 38 empregados, salário, conta bancária e desconto de sindicato, foi para a caixa do dono de uma padaria. Os dois são clientes do escritório.

O que fazer nos três primeiros dias, quem avisa os empregados e quem fala com a autoridade de dados? O texto acompanha esse caso a partir de terça, 12 de janeiro de 2027, porque a ordem dos atos importa tanto quanto os atos. Os nomes são inventados. O tipo de erro, não.

## Quem decide e quem executa
**Titular** é a pessoa de quem o dado fala: cada um dos 38. **Controlador** é quem decide o que fazer com os dados: a metalúrgica, que os colheu para pagar salário. **Operador** é quem trata os dados por ordem dela: o escritório.

**Incidente de segurança** é qualquer acesso, perda ou envio não autorizado, e o e-mail trocado entra na definição. Os papéis respondem à pergunta de quem avisa. A lei põe a comunicação nas mãos do controlador (Brasil, 2018, art. 48). O escritório, que errou, tem de contar ao cliente, e depressa, porque é ele quem tem prazo a cumprir.

## Primeira hora: conter
O escritório faz quatro coisas, nesta ordem. Pede ao destinatário, por telefone e por escrito, que não abra, não encaminhe e apague, inclusive da lixeira. Guarda a confirmação dele. Desfaz o acesso, se o arquivo estava em link. E salva o e-mail original com data e hora, antes que alguém o apague por vergonha.

A mensagem ao padeiro pode ser esta: "Enviamos a você, por engano, um arquivo com dados de outra empresa. Pedimos que não abra, não copie e apague agora, também da lixeira. Responda a esta mensagem dizendo que apagou e se chegou a abrir." A última parte é a que importa para medir o risco, e quase sempre é esquecida.

Depois liga para a metalúrgica. Não espere a apuração terminar. Conte o que se sabe: que arquivo, quantas pessoas, que dados, para quem, a que horas.

## Quarta: medir o risco
Nem todo incidente é comunicado. A regra da autoridade, a ANPD, pede duas condições juntas: que o fato possa afetar de modo relevante os interesses dos titulares, e que envolva ao menos um dado de lista fechada, na qual estão os financeiros, os sensíveis e os protegidos por sigilo profissional (Brasil, 2024, art. 5º).

A folha preenche a segunda sem esforço. Conta bancária e salário são financeiros. Desconto de sindicato revela filiação, dado que a lei chama de sensível.

A primeira condição depende do destinatário. Padeiro conhecido, que confirmou ter apagado em uma hora, sem abrir, é uma situação. Arquivo que ficou três dias na caixa de um concorrente é outra. A decisão é da metalúrgica, com o parecer do escritório por escrito. Na dúvida, com dado bancário no meio, recomendamos comunicar.

TAB|O caso em cinco datas, com ciência da metalúrgica em 13/01/2027|elaboração própria, com base em Brasil (2018; 2024).
| Quando | Quem age | Ato |
| ter., 12/01, 16h | escritório | envio errado e contenção |
| qua., 13/01, 9h | escritório | aviso por escrito ao cliente |
| qua., 13/01 | metalúrgica | decide se há risco relevante |
| até seg., 18/01 | metalúrgica | comunica ANPD e empregados (3 dias úteis) |
| até qui., 21/01 | metalúrgica, se de pequeno porte | mesmo ato, prazo em dobro |

## Quinta a segunda: comunicar
O prazo conta da data em que o controlador soube que o incidente afetou dados pessoais. São três dias úteis para a autoridade e três para os titulares (Brasil, 2024, arts. 6º e 9º). Se faltar informação, a comunicação vai com o que há, e o complemento pode seguir em até vinte dias úteis.

Aos empregados, a mensagem é individual e em linguagem simples: o que aconteceu, que dados, que risco, o que a empresa fez e o que ele pode fazer, como observar a conta e desconfiar de contato que cite o salário. Evite o aviso coletivo no mural. O escritório pode redigir tudo. Quem assina é a empresa.

O motivo de o prazo ser curto, a nosso ver, é prático. O aviso só serve se chegar antes do golpe.

## O erro mais comum do Reino Unido também é este
O órgão britânico de dados recebeu, de 2020 a 2025, 11.214 comunicações de e-mail com dado pessoal enviado à pessoa errada, a maior causa entre as falhas humanas (Intelligent CIO, 2026). Lá o prazo é de 72 horas corridas. Em 26% dos casos, o aviso chegou no primeiro dia.

GRAF|Gráfico 1 – E-mail trocado é a falha humana mais comunicada|Comunicações ao órgão britânico, 2020 a 2025|Intelligent CIO (2026)
: E-mail à pessoa errada = 11214 | 11.214 | *
: Correio ou fax errado = 4750 | 4.750
: Falta de tarja = 3353 | 3.353
: Falta de cópia oculta = 2060 | 2.060
: Conversa = 1826 | 1.826

AD

O número mede o que foi comunicado, e o costume de comunicar é maior lá do que aqui. A proporção é o que interessa: o risco maior do escritório está no campo "para", e não no invasor.

## O que muda a resposta
- **Arquivo com senha enviada por outro canal.** Quem recebeu não consegue ler. O risco cai muito, e o registro pode bastar.
- **O escritório é pequeno, o cliente não.** O prazo em dobro é do controlador. Se a metalúrgica não for de pequeno porte, valem os três dias.
- **O destinatário não responde.** Trate como lido e comunique.
- **O empregado sofre prejuízo.** Responde quem deu causa por não adotar medidas de segurança, controlador ou operador (Brasil, 2018, art. 44). O contrato entre os dois define a divisão, e muitos contratos de contabilidade nada dizem.
- **Ninguém comunicou e ninguém notou.** O registro do incidente continua obrigatório, por cinco anos, com a razão de não ter comunicado (Brasil, 2024, art. 10).

## Terça seguinte: fechar a porta
Escreva em uma página o que houve, o que foi decidido e por quem, e arquive com a confirmação do destinatário. Depois mude o processo, porque aviso para "prestar mais atenção" não funciona. Folha não vai por anexo: vai por portal com acesso de cada cliente. Se ainda for por e-mail, com senha combinada antes e com o preenchimento automático desligado na máquina da folha. Faça hoje dois modelos, o aviso ao cliente e o pedido ao destinatário, porque às 16h de uma terça ninguém redige bem. O [custo médio de um vazamento](/artigos/custo-de-vazamento-de-dados-brasil-2026/) e a [divisão de responsabilidade no contrato](/artigos/lgpd-fornecedor-contrato-quem-responde-vazamento/) completam o assunto.
""",
 refs=["BRASIL. **Lei nº 13.709, de 14 de agosto de 2018**. Lei Geral de Proteção de Dados Pessoais. Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm>. Acesso em: 31 dez. 2026.", "BRASIL. Autoridade Nacional de Proteção de Dados. **Resolução CD/ANPD nº 15, de 24 de abril de 2024**. Comunicação de incidente de segurança. Disponível em: <https://www.legisweb.com.br/legislacao/?id=458235>. Acesso em: 31 dez. 2026.", "INTELLIGENT CIO. **UK organisations report over 26,000 data breaches caused by staff mistakes since 2020**. 14 out. 2026. Disponível em: <https://www.intelligentcio.com/blog/2026/10/14/uk-organisations-report-over-26000-data-breaches-caused-by-staff-mistakes-since-2020/>. Acesso em: 31 dez. 2026."],
 casos=[
  ("Aconteceu hoje", "Entramos na contenção, avaliamos o risco com o cliente e redigimos as comunicações dentro do prazo, com o registro para o arquivo.", "Olá! Enviamos dados de um cliente à pessoa errada e preciso de orientação para hoje."),
  ("Aconteceu e ninguém registrou", "Reconstruímos os fatos, avaliamos se ainda cabe comunicar e montamos o registro com a data e a justificativa da decisão.", "Olá! Houve um envio errado de dados no escritório e não foi registrado. Quero avaliar."),
  ("Quero prevenir", "Revisamos o envio da folha, o contrato com os clientes e os modelos de aviso, e treinamos a equipe com um caso simulado.", "Olá! Quero organizar o envio de folha e o plano de resposta do meu escritório."),
 ],
 venda=dict(h="38 salários no e-mail errado e três dias úteis para agir",
  abre="Quando a folha sai para a pessoa errada, o escritório precisa cuidar do cliente e de si ao mesmo tempo. Assumimos a condução com você: fatos, decisão, comunicações e contrato. A entrega traz:",
  faz=["roteiro das primeiras horas, com modelos de aviso prontos;", "parecer de risco para o cliente decidir se comunica;", "cláusula de dados para o contrato de contabilidade."],
  manda="Você envia o e-mail original, a lista dos dados que constavam e o contrato com o cliente.",
  prazo="A comunicação à ANPD e aos titulares vence em três dias úteis, contados da ciência do cliente.", msg="Olá! Li o artigo sobre folha enviada ao cliente errado e quero preparar o meu escritório."),
 pitch="Conduzimos os três dias do incidente e deixamos o processo de envio corrigido.",
 msg="Olá! Li o artigo sobre folha enviada ao cliente errado e quero preparar o meu escritório.",
 chamada="Diga quantos clientes recebem folha por e-mail hoje.",
 faq=[
  ("O escritório pode avisar os empregados direto?", "Só se o cliente pedir. O vínculo dos empregados é com a empresa, e a lei encarrega o controlador da comunicação (Brasil, 2018, art. 48). Um e-mail do escritório a 38 pessoas que não o conhecem gera mais dúvida do que informação, e pode parecer golpe. O melhor caminho é redigir o texto, indicar o canal e responder às perguntas técnicas por meio do cliente. Se o contrato entre os dois já delega essa tarefa ao escritório, siga o contrato e guarde a autorização por escrito, com o conteúdo aprovado."),
  ("O destinatário apagou. Ainda precisa comunicar?", "Depende do risco que sobrou. Se ele é conhecido, confirmou por escrito, apagou em pouco tempo e não abriu, a empresa pode concluir que não houve risco relevante e só registrar o caso. Se abriu, demorou ou tem interesse contrário ao dos empregados, a conclusão muda. A confirmação é uma declaração, e não uma prova técnica. Por isso o parecer deve dizer por que se confiou nela. Em qualquer hipótese, o registro com data, dados, avaliação e decisão fica guardado por cinco anos (Brasil, 2024, art. 10)."),
  ("Como se conta o prazo se o erro foi descoberto na sexta?", "O prazo é em dias úteis e começa a correr depois da ciência do controlador. Se a empresa soube na sexta, os três dias são segunda, terça e quarta, se não houver feriado. Empresa de pequeno porte que não faça tratamento de alto risco tem o dobro. O tempo entre o erro e o aviso do escritório ao cliente não está previsto como folga: a autoridade pode perguntar por que o operador demorou. Combine no contrato que o escritório avisa no mesmo dia, e o cliente saberá a que horas começou a contar."),
  ("Existe multa para o escritório?", "A lei prevê sanções que vão de advertência a multa de até 2% do faturamento, limitada a R$ 50 milhões por infração, e considera gravidade, boa-fé, cooperação e medidas de prevenção (Brasil, 2018, art. 52). Não há tabela que diga quanto custa um e-mail trocado. Além da autoridade, há o risco de o empregado pedir indenização e de o cliente rescindir. O que pesa a favor é o que foi feito nas primeiras horas e o que já existia antes: contrato com cláusula de dados, canal seguro e equipe treinada."),
 ],
 fontes=[], leia=["vazamento-de-dados-o-que-fazer-lgpd", "lgpd-fornecedor-contrato-quem-responde-vazamento", "custo-de-vazamento-de-dados-brasil-2026"])
TEMA = "marca-software-e-dados"
OUTROS_TEMAS = ["contabilidade-e-resultados"]
SUBTEMA = "dados-e-lgpd"
AREA = "lgpd-e-compliance"
ANCORA = "Folha enviada ao cliente errado: o que fazer em três dias"
CONVITE = ("Quer deixar pronto o plano para o dia em que a folha sair errada? Fale conosco.", None)
CAPA = ("consult", lambda c: f"""{c.doc(170, 150, 250, 340, 7)}{c.arrow(440, 320, 530, 320)}{c._pessoa(640, 370, 1.4)}{c._cal(790, 180, 'DIAS', '3')}""")
