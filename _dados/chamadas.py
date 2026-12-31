# -*- coding: utf-8 -*-
"""Chamadas dos artigos: bloco "Qual é o caso da sua empresa?" e tópico comercial antes das perguntas frequentes.

Modelo aprovado pelo Marcos em 31/12/2026. Aqui ficam os artigos já publicados. Artigo novo traz os mesmos dois campos,
casos e venda, no próprio dict em _dados/artigos_empresa*.py. O gerador _ferramentas/chamadas.py junta os dois e confere
tamanho e palavras. Regras de texto em _ferramentas/README.md, seção "Chamadas dos artigos".

casos  três situações: (rótulo que a pessoa reconhece, o que muda no caso dela e o que fazemos, mensagem do WhatsApp)
venda  h      subtítulo do tópico, com um número ou fato do próprio artigo
       abre   o que a empresa perde ao decidir sem conferir; termina apresentando a lista, com dois-pontos
       faz    três itens
       manda  o que a pessoa envia ao chamar
       prazo  só quando a lei, o edital ou o contrato tem data; senão None
       msg    mensagem do WhatsApp do botão principal
"""


CHAMADAS = {
    "transacao-pgfn-divida-ativa-desconto": dict(
        casos=[
            ("Cada inscrição é de até R$ 97.260", "Pessoa física, MEI, micro e pequena empresa têm desconto de 30% a 50% do total nas inscrições feitas até 1º de outubro de 2025. O prazo mais curto dá o desconto maior. Calculamos com você qual parcela o caixa aguenta.", "Olá! Li o artigo sobre a dívida ativa da União. Minhas inscrições são de até R$ 97.260 e quero ver o desconto."),
            ("Tenho inscrição acima desse valor", "O desconto depende da capacidade de pagamento calculada pela PGFN. Se a empresa piorou e o cálculo não mostra isso, preparamos o pedido de revisão com balanço, extratos e fluxo de caixa.", "Olá! Li o artigo sobre a dívida ativa da União. Tenho inscrição acima de R$ 97.260 e quero conferir a capacidade de pagamento."),
            ("Já tenho parcelamento ou execução", "Para trocar de plano é preciso desistir do parcelamento atual, e a desistência não volta atrás. Comparamos os dois antes de você assinar e verificamos os bens penhorados.", "Olá! Li o artigo sobre a dívida ativa da União. Já tenho parcelamento ou execução e quero comparar antes de trocar."),
        ],
        venda=dict(
        h="R$ 104.800 ou R$ 180.000: quanto a sua empresa vai pagar?",
        abre="Os dois valores quitam a mesma dívida do exemplo. O que separa um do outro é a classificação da capacidade de pagamento, que pode ser revista com documentos. Quem adere sem conferir aceita o número que a tela mostrar. Nós conferimos antes:",
        faz=["separamos as inscrições prescritas ou já pagas, para a empresa não negociar o que não deve;", "comparamos as modalidades, com o total e a parcela de cada uma;", "preparamos o pedido de revisão quando o balanço mostra menos fôlego do que a PGFN calculou."],
        manda="Você manda o valor aproximado da dívida e diz se há parcelamento ou execução. A lista do Regularize ajuda, mas pode ficar para depois.",
        prazo="A adesão termina em 29 de janeiro, às 19h, e o pedido de revisão precisa ser feito antes disso.",
        msg="Olá! Li o artigo sobre a dívida ativa da União. Quero saber quanto a minha empresa pagaria no acordo antes de 29 de janeiro.",
        ),
    ),
}
