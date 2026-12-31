# -*- coding: utf-8 -*-
"""Pergunta com convite logo depois da matéria principal do boletim: (pergunta, frase).
Edição nova: campo opcional "chamada": {"pergunta": "…?", "texto": "…"} no JSON. Sem ele, sai PADRAO.
A pergunta termina em "?" e fala do assunto da matéria; a mensagem do WhatsApp leva a data da edição."""

PADRAO = ("Esse assunto afeta a sua empresa?", "Conte o caso pelo WhatsApp e dizemos, em uma triagem de 5 minutos, se há algo a fazer e em que prazo.")

CHAMADAS_BOLETIM = {
    "2026-11-26": ("A escala da sua empresa já cabe em 42 horas?", "Calculamos quantas pessoas a operação precisa e o custo por mês."),
    "2026-11-27": ("O contrato do seu vale-refeição segue o decreto?", "Conferimos taxa, prazo de repasse e o risco para a empresa."),
    "2026-12-21": ("Preço, nota e contrato da sua empresa já consideram a CBS?", "Fazemos a conta com os seus números e montamos a ordem das tarefas."),
    "2026-12-22": ("O que a sua empresa precisa decidir até 1º de março?", "Montamos a ordem das tarefas: preço, nota, contrato e regime."),
    "2026-12-23": ("Vale a pena fazer acordo com a Receita ou seguir na defesa?", "Comparamos o desconto, as parcelas e a chance da discussão."),
    "2026-12-24": ("Quem cobre os 10 dias de licença na sua equipe?", "Organizamos a escala, o pagamento e o pedido de reembolso."),
    "2026-12-25": ("Quanto as vendas a prazo aumentam a sua guia de dezembro?", "Fazemos a conta do saldo a receber e do efeito no caixa de janeiro."),
    "2026-12-26": ("O caixa de janeiro da sua empresa cobre a guia e a folha?", "Montamos a previsão com os seus números e a ordem dos pagamentos."),
    "2026-12-27": ("Quanto a sua folha aumenta com o novo salário mínimo?", "Calculamos o custo com encargos e o efeito no preço."),
    "2026-12-28": ("O seu contrato de frete permite repassar a alta do diesel?", "Conferimos a cláusula de reajuste e calculamos o valor."),
    "2026-12-29": ("Quantas vendas a sua empresa precisa para repor um calote?", "Calculamos com a sua margem e revisamos prazo, garantia e cobrança."),
    "2026-12-30": ("Trocar o índice do aluguel reduz o custo da sua empresa?", "Comparamos IGP-M e IPCA no seu contrato e redigimos o aditivo."),
    "2026-12-31": ("Vale a pena travar o câmbio da sua próxima compra?", "Comparamos o custo com a margem do produto e o prazo de pagamento."),
}
