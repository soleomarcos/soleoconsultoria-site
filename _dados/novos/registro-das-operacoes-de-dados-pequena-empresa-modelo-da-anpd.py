# -*- coding: utf-8 -*-
# contas: B101/contas.py, bloco 7
ARTIGO = dict(slug="registro-das-operacoes-de-dados-pequena-empresa-modelo-da-anpd", data="2027-03-09", chip=("contratos", "LGPD"), crumb="Registro das operações",
 title="Mapa de dados da pequena empresa: o modelo simples da ANPD",
 h1="Mapeamento de dados na pequena empresa: que versão simplificada a ANPD aceita?",
 desc="O modelo oficial tem oito campos e cabe em uma página. Veja um preenchido para uma empresa de nove pessoas e o que tira o direito à versão simples.",
 alt="Folha preenchida, o número oito e uma lupa",
 llms="Registro das operações de tratamento (LGPD, art. 37) na pequena empresa: modelo simplificado da ANPD de 2023, com oito campos e uso não obrigatório, previsto na Resolução CD/ANPD 2/2022, art. 9º. Exemplo preenchido de pet shop com seis processos, estimativa de quatro horas, erro do exemplo oficial com consentimento para cadastro de clientes, casos que tiram a simplificação (alto risco). Comparação com a União Europeia, que desde 18 de janeiro de 2027 dispensa empresas com menos de mil pessoas.",
 curta="a ANPD aceita um formulário de oito campos, que ela mesma publicou em planilha e PDF, feito para empresas de pequeno porte. Nenhuma empresa está dispensada do registro. A versão simples deixa de valer para quem faz uso de alto risco, como vigiar local público ou tratar dados sensíveis em grande quantidade.",
 corpo="""
## Uma folha preenchida
Este é o registro de um processo de um pet shop de Maringá com nove empregados. O negócio é inventado, e os campos são os do formulário oficial.

TAB|O modelo da ANPD preenchido: agenda de banho e tosa|elaboração própria, com os campos de ANPD (2023a)
| Campo | Preenchimento |
| Contato | Razão social, CNPJ, endereço, responsável, e-mail, telefone e data |
| Titulares | Donos dos animais, em geral adultos |
| Dados pessoais | Nome, telefone, endereço e CPF para a nota |
| Processo, finalidade e motivo legal | Agenda de banho; marcar e cobrar; execução de contrato |
| Compartilhamento | Motorista do leva e traz; contador |
| Período de armazenamento | Dois anos após o último serviço; nota fiscal, pelo prazo da lei |
| Medidas de segurança | Senha por pessoa, cópia diária, celular da loja com bloqueio |
| Observações | Sistema de agenda da empresa X, com contrato de 2025 |

O nome formal é **registro das operações de tratamento de dados pessoais**. “Tratamento” é qualquer coisa que se faça com um dado: receber, guardar, consultar, enviar, apagar. Na conversa do dia a dia, chamam de mapa ou mapeamento de dados.

A Lei Geral de Proteção de Dados (LGPD) manda quem decide sobre os dados e quem os usa por encomenda manterem esse registro (Brasil, 2018, art. 37). Ela não abre exceção por tamanho. O que a Agência Nacional de Proteção de Dados fez foi encurtar o formulário para as pequenas (ANPD, 2022, art. 9º).

## Oito campos, sem obrigação de usar aquele papel
O modelo saiu em junho de 2023, em planilha e em PDF (ANPD, 2023a). O voto que o aprovou conta que a primeira versão era maior e foi cortada para ficar só com o que a fiscalização precisa ler. Diz também que usar o formulário é facultativo (ANPD, 2023b). A empresa pode ter a própria tabela, desde que as informações estejam lá.

Uma ressalva sobre o exemplo que vem nas instruções. Para “cadastro de clientes”, com finalidade de venda, a Agência escreveu “consentimento” como motivo legal. Para a maioria das lojas, há caminho melhor. Quem compra um banho para o cachorro está pedindo um serviço, e o motivo é a execução desse contrato (Brasil, 2018, art. 7º, V). A diferença é prática: o consentimento pode ser retirado a qualquer momento, e a loja ficaria sem base para guardar o telefone de um cliente que ainda deve. Reserve-o para o que é opcional, como a foto do animal com o dono na rede social. O texto sobre [quando não é preciso pedir consentimento](/artigos/bases-legais-lgpd-quando-nao-precisa-de-consentimento/) ajuda a escolher.

AD

## Quatro horas para seis processos
O formulário é repetido para cada **processo**, isto é, cada rotina que usa dados com uma finalidade. O pet shop chegou a seis: agenda e cobrança, venda no balcão, folha de pagamento, currículos, câmeras e ofertas por WhatsApp.

Reserve 40 minutos para cada um, conversando com quem executa. São quatro horas, que podem ser divididas em duas manhãs. A revisão anual leva menos, talvez 15 minutos por processo, uma hora e meia ao todo. São estimativas nossas, para empresa desse porte com rotina simples. Se cada processo tiver três sistemas e dois fornecedores, dobre.

A ordem importa. Comece pelo processo em que mais gente mexe, porque ali aparecem as surpresas. No pet shop, foi a agenda: o motorista do leva e traz mantinha nome e endereço de 300 clientes no celular particular. Ninguém tinha decidido isso. O formulário não corrige o problema, mas mostra onde ele está, e a correção coube em uma linha: o motorista passou a receber só a rota do dia.

Uma pesquisa com organizações europeias, feita logo que a lei de lá entrou em vigor, encontrou essa dificuldade. Empresas menores e menos acostumadas ao assunto travavam em três pontos, e um deles era justamente mapear por onde os dados passavam (Sirur; Nurse; Webb, 2018).

No Brasil, o tamanho também pesa. O Comitê Gestor da Internet perguntou a empresas se já tinham, ou estavam criando, políticas de proteção de dados:

GRAF|Entre as menores, só um terço concorda totalmente que já cuida do tema|Percentual que respondeu “concordo totalmente”, por número de pessoas ocupadas, 2023|CGI.br (2024)
: 10 a 49 pessoas = 34 | 34% | *
: 50 a 249 pessoas = 45 | 45%
: 250 ou mais = 60 | 60%

A pergunta mede opinião, e a resposta tende a ser generosa. Empresas com menos de dez pessoas, como o pet shop, ficaram fora da amostra.

## A Europa dispensou; o Brasil, não
Desde 18 de janeiro de 2027, empresas europeias com menos de mil pessoas deixaram de ser obrigadas a manter o registro, salvo para a atividade que traga risco alto (União Europeia, 2026; EU firms, 2026). O limite anterior era de 250 pessoas e tinha tantas exceções que poucos escapavam.

Alguém vai lhe dizer que “isso caiu”. Caiu lá. Aqui, a obrigação continua para todos, e a única facilidade é o formulário curto. Empresa brasileira que atende clientes na Europa pode ficar com as duas situações: dispensada pela regra de lá e obrigada pela daqui.

Há razão para manter o registro mesmo onde ele é dispensado. Um guia do governo federal explica que o documento costuma ser dos primeiros pedidos em uma apuração e que dele saem o [aviso de privacidade](/artigos/aviso-de-privacidade-do-site-o-que-precisa-constar-lgpd/) e a resposta ao cliente (Brasil, 2026). Quem tem a folha responde em uma hora. Quem não tem precisa descobrir, com prazo correndo, o que a própria empresa faz. O passo a passo desse momento está no texto sobre [notificação da ANPD](/artigos/notificacao-da-anpd-documentos-e-prazos-para-responder/).

## Quando a versão simples deixa de servir
Duas perguntas decidem. A sua empresa é de pequeno porte, pelo faturamento e pelo grupo a que pertence? E algum uso é de **alto risco**? Para a norma, alto risco junta uma condição geral, como grande quantidade de pessoas ou efeito sério sobre os direitos delas, e uma específica, como tecnologia nova, vigilância de área pública, decisão só por máquina ou dados sensíveis, de crianças e de idosos (ANPD, 2022, art. 4º).

O pet shop passa no teste. As câmeras filmam o balcão e guardam imagens por 15 dias. Agora mude um fato. O dono instala reconhecimento facial na calçada para identificar clientes que voltam. Há tecnologia nova, área pública e pedestres que nem são clientes. Ele perde o direito ao formulário curto, aos prazos dobrados e à dispensa de **encarregado**, a pessoa que atende os titulares. Uma câmera de poucos milhares de reais muda a categoria da empresa inteira.

Entre os dois casos há uma faixa sem resposta pronta. A norma não diz quantos clientes formam “grande quantidade”. Uma clínica veterinária com 3.000 fichas dificilmente entra; uma clínica de exames humanos com o mesmo número pode entrar, pelo tipo de dado. A Agência também pode exigir de qualquer pequena o que havia dispensado (art. 16). Na dúvida, use o formulário curto e acrescente três linhas: origem do dado, lista de fornecedores e forma de apagar.

Marque duas manhãs. Baixe o modelo, escolha o processo com mais gente e preencha a primeira folha com quem faz o trabalho. Ao terminar cada uma, anote o que precisa mudar e quem vai mudar. O registro envelhece rápido, e por isso a data no alto é o campo que mais importa em uma fiscalização.
""",
 refs=["AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS (ANPD). **Resolução CD/ANPD nº 2, de 27 de janeiro de 2022**. Regulamento para agentes de tratamento de pequeno porte. Brasília, DF, 2022. Disponível em: <https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd/resolucao-cd-anpd-no-2-de-27-de-janeiro-de-2022>. Acesso em: 1 jan. 2027.","AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS (ANPD). **Modelo de registro das operações de tratamento de dados pessoais para agentes de tratamento de pequeno porte**. Brasília, DF, 2023a. Disponível em: <https://www.gov.br/anpd/pt-br/centrais-de-conteudo/modelo_de_ropa_para_atpp.pdf>. Acesso em: 1 jan. 2027.","AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS (ANPD). **Voto nº 14/2023**: modelo de registro das operações de tratamento para agentes de pequeno porte. Circuito deliberativo nº 14/2023. Brasília, DF, 2023b. Disponível em: <https://www.gov.br/anpd/pt-br/assuntos/deliberacoes-do-conselho-diretor-1/cds-ano-2023/cd-14-2023-votos.pdf>. Acesso em: 1 jan. 2027.","BRASIL. **Lei nº 13.709, de 14 de agosto de 2018**. Lei Geral de Proteção de Dados Pessoais (LGPD). Texto atualizado. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>. Acesso em: 1 jan. 2027.","BRASIL. Ministério da Gestão e da Inovação em Serviços Públicos. **Guia para elaboração do registro das operações de tratamento**. Versão 1.0. Brasília, DF, 1 jul. 2026. Disponível em: <https://www.gov.br/governodigital/pt-br/privacidade-e-seguranca/ppsi-2.0/arquivos/guia-para-elaboracao-do-registro-das-operacoes-de-tratamento-v1-0-01072026.pdf>. Acesso em: 1 jan. 2027.","COMITÊ GESTOR DA INTERNET NO BRASIL (CGI.br). **Privacidade e proteção de dados pessoais 2023**: indicador XP01A, empresas. São Paulo: Cetic.br, 2024. Disponível em: <https://cetic.br/en/tics/privacidade-e-protecao-de-dados-pessoais/2023/empresas/XP01A/>. Acesso em: 1 jan. 2027.","EU FIRMS under 1,000 staff can drop low-risk GDPR records from January 18. **PPC Land**, dez. 2026. Disponível em: <https://ppc.land/eu-firms-under-1-000-staff-can-drop-low-risk-gdpr-records-from-january-18/>. Acesso em: 1 jan. 2027.","SIRUR, S.; NURSE, J. R. C.; WEBB, H. **Are we there yet?** Understanding the challenges faced in complying with the General Data Protection Regulation (GDPR). arXiv, 2018. Disponível em: <https://arxiv.org/abs/1808.07338>. Acesso em: 1 jan. 2027.","UNIÃO EUROPEIA. **Regulamento (UE) 2026/2835**. Altera, entre outros, o art. 30, 5, do Regulamento Geral sobre a Proteção de Dados. Texto aprovado (PE 49/2026). Bruxelas, 2026. Disponível em: <https://data.consilium.europa.eu/doc/document/PE-49-2026-REV-1/en/pdf>. Acesso em: 1 jan. 2027."], pitch="Preenchemos o registro com a sua equipe, em duas manhãs, e deixamos a lista do que corrigir em cada processo.",
 msg="Olá! Li o artigo sobre o registro de dados da pequena empresa e quero fazer o meu.",
 chamada="Você diz quantas pessoas trabalham na empresa e que sistemas usam. Devolvemos a lista de processos para começar.",
 faq=[("Preciso enviar o registro para a ANPD?", "Não. O registro fica na empresa e é apresentado quando a Agência pedir, em uma fiscalização ou depois de uma reclamação. Também serve para responder a clientes e para preencher questionário de empresa maior que contrata a sua. Guarde em local de acesso controlado, porque ele mostra onde estão os dados e como são protegidos. Não coloque nele os dados das pessoas: o campo pede o tipo de informação, como “CPF”, e nunca o número. Mantenha as versões anteriores com data, para provar que o controle existia antes do pedido e vem sendo atualizado."),
      ("O contador pode fazer o registro por mim?", "Pode ajudar, e costuma conhecer bem a parte de folha e nota fiscal. Mas ele não vê o motorista com a lista no celular nem a planilha de ofertas. O registro precisa da conversa com quem executa cada rotina. Há outro ponto: o escritório contábil trata os dados dos seus empregados por encomenda sua e tem de manter o registro dele. Combine a divisão por escrito. Você registra a folha como processo seu e indica o escritório no compartilhamento. Ele registra que presta esse serviço a vários clientes, com as medidas de segurança que adota."),
      ("Microempreendedor individual também precisa?", "Precisa, com a mesma versão simplificada. A lei não dispensa pelo tamanho, e a norma da Agência inclui o microempreendedor individual entre os agentes de pequeno porte. Na prática, quem trabalha sozinho costuma ter dois ou três processos: atendimento por WhatsApp, emissão de nota e, às vezes, lista de ofertas. Uma tabela de três linhas resolve. Se a pessoa atende apenas empresas e guarda só o contato de quem trabalha nelas, o registro fica ainda menor, mas existe, porque nome e telefone de um comprador também são dados pessoais. Reserve uma hora e guarde o arquivo com data."),
      ("Registro e relatório de impacto são a mesma coisa?", "Não. O registro lista todas as rotinas da empresa, em poucas linhas cada. O relatório de impacto estuda uma só, em profundidade: descreve o uso, mede os riscos para as pessoas e diz o que será feito para reduzi-los. A pequena empresa comum costuma precisar apenas do primeiro. O segundo aparece quando há uso de risco, como biometria de empregados ou dados de saúde em volume. O registro ajuda a decidir, porque mostra quais processos têm dado sensível, muitas pessoas ou tecnologia nova. Se nenhuma folha tem essas marcas, anote essa conclusão e a data, e guarde junto.")],
 fontes=[], leia=["bases-legais-lgpd-quando-nao-precisa-de-consentimento","aviso-de-privacidade-do-site-o-que-precisa-constar-lgpd","notificacao-da-anpd-documentos-e-prazos-para-responder"],
 casos=[("Nunca fiz nenhum mapa de dados", "Listamos os seus processos em uma conversa, preenchemos as folhas com quem executa e entregamos o que precisa ser corrigido primeiro.", "Olá! Li o artigo sobre registro de dados. Nunca fiz o mapa da minha empresa."),
        ("Não sei se ainda posso usar a versão simples", "Conferimos porte, grupo econômico e uso de risco, e dizemos por escrito se o formulário curto serve ou se é preciso o completo.", "Olá! Li o artigo sobre registro de dados. Quero saber se a versão simplificada serve para mim."),
        ("Um cliente grande pediu o meu registro", "Preparamos uma versão que responde ao questionário sem revelar segredo do negócio e revisamos a cláusula de dados do contrato.", "Olá! Li o artigo sobre registro de dados. Um cliente grande pediu o meu registro.")],
 venda=dict(h="Oito campos mostraram 300 endereços no celular do motorista", abre="O pet shop do exemplo só descobriu a lista porque alguém perguntou, folha em mãos, quem recebia a agenda. O valor do registro está nessa conversa. Conduzimos as duas manhãs e cuidamos do que aparecer:", faz=["definimos os processos e a ordem de preenchimento;","preenchemos as folhas com a sua equipe e escolhemos o motivo legal de cada uso;","entregamos a lista de correções, com responsável e data."], manda="Você envia o número de empregados e os sistemas que usa. Recebe a lista de processos e a agenda das duas manhãs.", prazo=None, msg="Olá! Li o artigo sobre registro de dados e quero fazer o da minha empresa."),
)
TEMA = "marca-software-e-dados"
OUTROS_TEMAS = []
SUBTEMA = "dados-e-lgpd"
AREA = "lgpd-e-compliance"
ANCORA = "Mapa de dados: o modelo de oito campos da ANPD, preenchido"
CONVITE = ("Falta o registro de dados da sua empresa? Preenchemos com você em duas manhãs.", None)
CAPA = ("consult", lambda c: f'{c.doc(180, 120, 300, 400, 8)}{c.coin(650, 310, 130, "8", fs=120)}<text x="650" y="500" text-anchor="middle" font-family="Georgia" font-size="44" fill="#f4ead6">campos</text><g filter="url(#sh)"><g transform="translate(950 280)"><path d="M70 70 L170 170" stroke="url(#gold)" stroke-width="34" stroke-linecap="round"/><circle r="96" fill="#dfe9f2" fill-opacity=".35" stroke="url(#cream)" stroke-width="24"/></g></g>')
