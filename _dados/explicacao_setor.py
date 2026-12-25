"""Explicação da conta de cada setor: o raciocínio por trás da tabela, passo a passo.

Vem logo depois da tabela, no lugar da frase curta (campo obs de setores.py). Setor sem texto aqui mantém a frase curta.
Padrão em _dados/CRITERIOS.md, "Como explicar uma conta".
"""

EXPLICA = {
"comercio-de-veiculos-usados": """
A tabela responde quanto a loja recolhe na venda de um carro, mas ainda não mostra por quê. Esta explicação reconstrói os R$ 945 a partir da lei, testa o que acontece quando o preço do carro não pode subir e mede o efeito de uma compra sem documento. Com esse raciocínio, você consegue repetir a conta para qualquer carro do seu estoque.

O exemplo parte de três premissas. A loja está no regime regular, comprou o carro de uma pessoa física que não é contribuinte e usa as alíquotas de 2027, de 10,4% de CBS e 0,1% de IBS. O ICMS fica fora da conta, porque continua a ser cobrado à parte e, até 2032, não integra a base dos dois tributos novos (LC 214/2025, art. 12, § 2º).

### Por que a loja não paga sobre o preço inteiro
A CBS e o IBS incidem sobre o valor da venda (LC 214/2025, art. 12). Se a lei parasse aí, a revenda pagaria 10,5% de R$ 80.000, ou R$ 8.400, em um carro no qual ganhou R$ 12.000 brutos.

Entre empresas, essa distorção é corrigida pelo crédito. Quem compra recebe a nota com o imposto destacado e desconta esse valor do que deve na venda, de modo que cada empresa paga apenas sobre o que acrescentou ao preço. A revenda de usados, porém, costuma comprar de pessoa física, que não destaca imposto. Sem uma regra própria, a loja não teria o que descontar e pagaria sobre o carro inteiro.

A regra própria é o crédito presumido do art. 171. A lei autoriza a loja a calcular um crédito sobre o valor pago ao dono do carro, com a alíquota aplicável a esse tipo de bem, como se o imposto tivesse sido cobrado na compra. Ele se chama "presumido" porque não corresponde a um imposto destacado em nota. Assim, a revenda passa a ter o desconto que teria se comprasse de outra empresa.

### Como se chega aos R$ 945
Com a regra definida, a conta tem três etapas, e cada uma parte do resultado da anterior.

1. **Calcular o imposto da venda.** A alíquota de 10,5% sobre R$ 80.000 resulta em R$ 8.400. Esse é o débito, ou seja, o valor que a loja deveria se não tivesse nenhum desconto.
2. **Descontar o crédito do carro.** A mesma alíquota sobre os R$ 68.000 da compra resulta em R$ 7.140. Restam R$ 1.260, que equivalem a 10,5% dos R$ 12.000 de diferença entre a compra e a venda. É por isso que se diz que o imposto recai sobre a margem, embora a lei não use essa expressão.
3. **Descontar o crédito das despesas.** Oficina, anúncio e vistoria custaram R$ 3.000, mais R$ 315 de imposto destacado nas notas. Como a loja usou esses serviços para vender o carro, o imposto pago neles também é descontado. R$ 1.260 menos R$ 315 resultam nos R$ 945 da tabela.

A terceira etapa depende de quem prestou o serviço. Os R$ 315 supõem que todos estejam no regime regular. Uma oficina do Simples transfere um crédito menor, limitado ao que ela paga de CBS e IBS dentro do DAS (art. 47, § 9º). Na prática, o regime do fornecedor também entra no custo do serviço e deve ser considerado na hora de contratar.

### E se o preço do carro não puder subir?
Há uma premissa na tabela que muda bastante o resultado. Os R$ 80.000 estão sem imposto. Com CBS e IBS por cima, o cliente pagaria R$ 88.400. Quem compra carro usado, porém, compara anúncios pelo preço final. Se o mercado paga R$ 80.000 por aquele modelo, o imposto precisa caber dentro desse valor.

Nesse caso, a base se obtém dividindo o preço final por 1,105. Os R$ 80.000 viram R$ 72.398 de carro e R$ 7.602 de imposto. O crédito não diminui, porque é calculado sobre os R$ 68.000 efetivamente pagos.

| Etapa | Preço de R$ 80.000 mais imposto | Preço final de R$ 80.000 |
| O cliente paga | R$ 88.400 | R$ 80.000 |
| Imposto da venda | R$ 8.400 | R$ 7.602 |
| Crédito do carro | R$ 7.140 | R$ 7.140 |
| Crédito das despesas | R$ 315 | R$ 315 |
| Imposto a recolher | R$ 945 | R$ 147 |
| Sobra para a loja | R$ 16.140 | R$ 8.538 |

A sobra é o que o cliente pagou, menos os R$ 68.000 do carro, os R$ 3.315 das despesas com imposto e o valor recolhido. Dela ainda saem comissão, aluguel, garantia, ICMS, imposto de renda e CSLL.

O imposto cai de R$ 945 para R$ 147 porque a base da venda ficou menor e os créditos permaneceram iguais. A sobra também cai, e muito, porque na primeira coluna era o cliente quem pagava R$ 8.400 a mais. As duas colunas mostram, portanto, que recolher menos imposto não significa ganhar mais.

Consideramos a segunda coluna mais próxima da realidade de uma loja de usados, e ela permite a comparação com o sistema atual. No lucro presumido, a loja paga PIS e Cofins de 3,65% sobre a diferença entre venda e compra (Lei 9.716/1998, art. 5º), o que dá R$ 438 sobre os R$ 12.000. Neste exemplo, a CBS e o IBS ficariam abaixo desse valor, desde que a loja aproveite todos os créditos.

### O que acontece quando falta o documento da compra
Todo o raciocínio até aqui depende do crédito de R$ 7.140, e a lei o calcula sobre o valor registrado em documento. Se a loja não consegue comprovar a compra, esse crédito deixa de existir, enquanto o débito da venda continua o mesmo. A tabela abaixo repete o caso do preço final de R$ 80.000 nas duas situações.

| Preço final de R$ 80.000 | Com documento | Sem documento |
| Imposto a recolher | R$ 147 | R$ 7.287 |
| Sobra para a loja | R$ 8.538 | R$ 1.398 |

A diferença de R$ 7.140 entre as colunas é exatamente o crédito perdido. O carro, o cliente e o preço são os mesmos, e só mudou o registro da compra. O mesmo raciocínio explica o efeito de declarar um valor menor do que o pago, porque a cada R$ 1.000 omitidos a loja perde R$ 105 de crédito.

Como o documento sustenta o crédito, o regulamento da CBS detalha o seu conteúdo (Decreto 12.955/2026, art. 258). Quem o emite é a própria loja, com a identificação do vendedor, o valor pago, a data, a descrição do carro, a declaração de que o vendedor não é contribuinte ou é MEI e o valor do crédito. O Renavam deve constar na nota de compra e na de venda, porque é ele que liga uma à outra. Contrato e comprovante de pagamento ficam guardados para o caso de fiscalização.

### Quando a conta muda
O exemplo trata do caso mais comum, a compra de pessoa física com margem suficiente. Em cinco situações, uma das premissas deixa de valer e o resultado precisa ser refeito.

- **Venda com margem muito baixa.** O crédito de um carro só abate o imposto da venda daquele mesmo carro. Se a loja paga R$ 68.000 e vende por menos de R$ 75.140, com imposto incluído, o crédito passa a ser maior do que o débito. A parte excedente se perde, porque não pode ser usada em outra venda.
- **Carro comprado de empresa.** O crédito presumido não se aplica, porque o art. 171 trata só da compra de pessoa física ou de MEI. Se a vendedora destaca CBS e IBS na nota, a loja usa o crédito comum. Se vende um carro da própria frota, comprado até 2026 e usado por mais de um ano, a alíquota da CBS pode ser zero até o valor de aquisição, e parte desse benefício acompanha a revenda (arts. 406 e 407).
- **Estoque comprado de pessoa física até dezembro de 2026.** Também gera crédito, com a alíquota em vigor no dia da revenda. Convém revisar os documentos desses carros antes de março.
- **Carro comprado em janeiro ou fevereiro de 2027.** Para a CBS, a lei usa a alíquota vigente na data da compra, e a cobrança só começa em 1º de março. Não localizamos orientação específica para esse intervalo e sugerimos controlar essas compras à parte.
- **Loja no Simples.** Quem recolhe tudo no DAS não usa esse crédito. O DAS incide sobre o preço de venda, e a comparação entre os regimes está em [impostos na revenda de usados](/artigos/impostos-revenda-de-veiculos-usados/).

### Conclusão
Os R$ 945 da tabela resultam de um débito calculado sobre a venda e de créditos calculados sobre a compra e as despesas. O crédito da compra é o que aproxima a base do imposto da margem da loja, e ele só existe com documento. Por isso, no exemplo com preço final de R$ 80.000, o recolhimento varia de R$ 147 a R$ 7.287 sem que a negociação do carro tenha mudado.

Para aplicar o raciocínio à sua loja, escolha dez carros vendidos nos últimos meses e refaça a conta com o preço que o cliente pagou, o valor da compra e as notas das despesas. O resultado mostra se o preço atual comporta o imposto e quais compras precisam de documentação melhor antes de março.
""",
}
