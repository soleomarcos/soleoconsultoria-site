# -*- coding: utf-8 -*-
"""Revisão de conteúdo de 23/12/2026: corrige o que venceu e aprofunda os artigos antigos.

Troca trechos exatos nos HTML (e nos geradores que os recriam). Idempotente: se o texto novo
já está lá, não faz nada; se nenhum dos dois existe, avisa. Depois recalcula tempo de leitura,
datas, FAQPage e sitemap das páginas tocadas. Rodar uma vez, antes do round11.
"""

import html, json, re, sys
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
HOJE, HOJE_BR = "2026-12-23", "23/12/2026"
SITE = "https://www.soleoconsultoria.com.br"
LC214 = "https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm"
tocadas, falhas = set(), []


def rep(rel, *pares, todos=False):
    p = ROOT / rel
    t = o = p.read_text(encoding="utf-8")
    for a, b in pares:
        if b and b in t:
            continue
        n = t.count(a)
        if not n:
            if b:
                falhas.append((rel, a[:70]))
            continue
        t = t.replace(a, b) if todos else t.replace(a, b, 1)
    if t != o:
        p.write_text(t, encoding="utf-8")
        if rel.endswith(".html"):
            tocadas.add(rel)


def corta(rel, ini, fim):
    """Remove de `ini` (inclusive) até `fim` (exclusive)."""
    p = ROOT / rel
    t = p.read_text(encoding="utf-8")
    i = t.find(ini)
    if i < 0:
        return
    j = t.index(fim, i + len(ini))
    p.write_text(t[:i] + t[j:], encoding="utf-8")
    tocadas.add(rel)


def art(s):
    return f"artigos/{s}/index.html"


def tab(cab, linhas):
    return ("<table><thead><tr>" + "".join(f"<th>{c}</th>" for c in cab) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in l) + "</tr>" for l in linhas) + "</tbody></table>")


# ---------- Financiamento e capital de giro ----------
f = art("financiamento-ou-capital-de-giro-custo-total")
CMN = "https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20CMN&numero=4881"
rep(f,
 ("A Resolução CMN 3.517/2007 padronizou a divulgação do CET em operações com pessoa física; em operações empresariais, a prática é pedir a cada instituição, por escrito, o custo total para o mesmo valor, prazo e garantia, e comparar em condições iguais.",
  "A regra em vigor é a Resolução CMN 4.881/2020, que substituiu a antiga 3.517/2007. Ela obriga o banco a informar o CET antes da contratação a pessoas naturais, empresários individuais, <b>microempresas e empresas de pequeno porte</b>, com um demonstrativo em reais e a taxa anual com duas casas decimais. Empresas maiores não têm essa garantia na norma e devem pedir o cálculo por escrito."),
 ('<h2>Exemplo numérico (ilustrativo)</h2><p>Duas propostas de R$ 100.000 em 24 meses: a A tem taxa nominal menor, mas cobra tarifa de abertura e seguro; a B tem taxa nominal maior, sem tarifas. Somando todos os encargos, a proposta A pode ter CET maior. Só a comparação de CET, no mesmo prazo e valor, mostra isso. Os números reais variam por instituição e por perfil de risco.</p>',
  '<h2>Exemplo: a taxa menor que custa mais (hipotético)</h2><p>Duas propostas de R$ 100.000 em 24 parcelas iguais. A proposta A anuncia taxa menor, mas cobra tarifa de R$ 2.500 na liberação e seguro de R$ 95 por mês. A proposta B não cobra tarifa nem seguro.</p>'
  + tab(("Item", "Proposta A", "Proposta B"), [
      ("Taxa anunciada", "1,69% ao mês", "1,89% ao mês"),
      ("Dinheiro que entra no caixa", "R$ 97.500,00", "R$ 100.000,00"),
      ("Parcela com seguro", "R$ 5.198,27", "R$ 5.221,46"),
      ("Total desembolsado, com a tarifa", "R$ 127.258,46", "R$ 125.314,97"),
      ("Custo efetivo ao mês", "2,07%", "1,89%"),
      ("<b>Custo efetivo ao ano</b>", "<b>27,93%</b>", "<b>25,19%</b>")])
  + "<p>A proposta A perde por 2,7 pontos ao ano, mesmo com a taxa anunciada menor. O IOF ficou fora da conta porque é igual nas duas. Os valores são hipotéticos e servem para mostrar o método: some tudo o que sai do caixa e compare com o que de fato entrou.</p>"),
 ("Teste o impacto da parcela no fluxo de caixa, inclusive com o efeito do split payment sobre o capital de giro em 2027.",
  "Teste a parcela no fluxo de caixa dos três meses mais fracos do ano, não na média."),
 ('<li><a href="https://www.bcb.gov.br/pre/normativos/res/2007/pdf/res_3517_v1_O.pdf" target="_blank" rel="noopener">Resolução CMN 3.517/2007: CET (Banco Central)</a></li>',
  f'<li><a href="{CMN}" target="_blank" rel="noopener">Resolução CMN 4.881/2020: custo efetivo total (Banco Central)</a></li>'),
 ("<h2>Olhe o fluxo de caixa antes da taxa</h2>",
  "<h2>Qual linha combina com cada necessidade</h2>" + tab(("Necessidade", "Linha que costuma servir", "Cuidado"), [
      ("Cobrir de 15 a 45 dias entre pagar e receber", "Antecipação de recebíveis ou desconto de duplicatas", "Antecipar todo mês vira custo fixo e esconde um problema de prazo"),
      ("Formar estoque para uma data", "Capital de giro com prazo igual ao da venda do estoque", "Se a venda atrasar, a parcela não espera"),
      ("Comprar máquina ou veículo", "Financiamento do bem", "O bem fica em garantia e pode ser retomado"),
      ("Reformar ou ampliar", "Linha de investimento com carência", "A carência adia a parcela, mas os juros seguem correndo"),
      ("Trocar dívida cara", "Portabilidade ou nova operação com CET menor", "Compare o saldo de quitação, não a parcela")])
  + "<p>A regra é casar o prazo do dinheiro com o prazo do retorno. Dívida curta para investimento longo obriga a empresa a renovar crédito no pior momento.</p><h2>Olhe o fluxo de caixa antes da taxa</h2>"),
 ("<h2>Resumo prático</h2>",
  "<h2>Garantias: o que você entrega junto com a assinatura</h2><ul><li><b>Aval dos sócios:</b> o banco pode cobrar direto do patrimônio pessoal, sem antes esgotar os bens da empresa.</li><li><b>Alienação fiduciária:</b> o bem é do banco até a quitação e, em atraso, pode ser retomado. Também fica fora de uma eventual recuperação judicial.</li><li><b>Cessão de recebíveis:</b> as vendas futuras já nascem comprometidas, o que reduz o caixa dos próximos meses.</li><li><b>Fundos garantidores:</b> cobrem parte do risco do banco, têm custo e não apagam a dívida da empresa.</li></ul><p>Se o banco pedir aval, peça prazo, limite de valor e a saída do avalista quando ele deixar a sociedade. Veja também o que fazer <a href=\"/areas-de-atuacao/reestruturacao-e-credito/#divida-com-banco\">antes de atrasar uma dívida com o banco</a> e <a href=\"/areas-de-atuacao/contabilidade-consultiva-e-financas/#vende-e-nao-sobra\">por que a empresa vende e o dinheiro não sobra</a>.</p><h2>Resumo prático</h2>"),
)
corta(f, "<h2>Exemplo de comparação (ilustrativo)</h2>", "<p>A decisão deve considerar, além do CET")

# ---------- Alíquota ----------
f = art("aliquota-cbs-ibs-2026-2027")
rep(f,
 ("A CBS passa a ser exigida pela alíquota de referência menos 0,1 ponto percentual, e PIS e Cofins são extintos. O Senado aprovou em 9/12/2026 a alíquota de referência da CBS de 10,5% para 2027, abaixo dos 11,3% estimados pelo TCU em outubro. Com o desconto de 0,1 ponto percentual, a CBS cobrada em 2027 fica em 10,4%.</p>",
  "A CBS é cobrada pela alíquota de referência menos 0,1 ponto percentual. A Resolução do Senado 61, de 10/12/2026, fixou a referência em 10,5%, abaixo dos 11,3% estimados pelo TCU em outubro. Com o desconto, a CBS cobrada fica em <b>10,4%</b>, e a soma com o IBS em 10,5%.</p>"
  "<p>A cobrança começa em <b>1º de março de 2027</b>, por acordo homologado no STF em 21/12/2026. Até lá continuam o PIS e a Cofins, e a CBS e o IBS aparecem na nota só como teste, com 10,4% e 0,1% a partir de janeiro. O plenário do STF ainda vai julgar o caso, sem data marcada. <a href=\"/artigos/adiamento-reforma-tributaria-cbs-ibs-marco-2027/\">Veja o que está decidido e o que pode mudar</a>.</p>"
  + tab(("Período", "CBS", "IBS", "PIS, Cofins, ICMS e ISS"), [
      ("2026", "0,9% (teste)", "0,1% (teste)", "Continuam"),
      ("Janeiro e fevereiro de 2027", "10,4% na nota, sem cobrança", "0,1% na nota, sem cobrança", "Continuam"),
      ("De março a dezembro de 2027", "10,4%", "0,1%", "PIS e Cofins saem; ICMS e ISS continuam"),
      ("2028", "Referência a fixar, menos 0,1 ponto", "0,1%", "ICMS e ISS continuam"),
      ("2029 a 2032", "Referência do ano", "Cresce a cada ano", "ICMS e ISS caem para 90%, 80%, 70% e 60%"),
      ("2033", "Referência do ano", "Referência cheia", "ICMS e ISS extintos")])),
 ("trabalhe com cenários: um conservador (alíquota de referência de 10,5% aprovada pelo Senado) e um intermediário.",
  "use 10,5% sobre o preço líquido como base e teste o que acontece se o cliente aproveitar o crédito e se não aproveitar."),
 ("<li>Não revisar a simulação quando o Senado fixar o valor ou quando a legislação for alterada.</li>",
  "<li>Somar os 10,5% ao preço atual sem antes tirar o PIS e a Cofins que já estão embutidos nele.</li><li>Esquecer que o ICMS e o ISS continuam sendo cobrados junto, até 2032.</li>"),
 ("<h2>Exemplo: como a alíquota padrão vira alíquota efetiva (hipotético)</h2><p>Os números abaixo são <b>ilustrativos</b> e não representam as alíquotas reais, que ainda dependem de resolução do Senado. Imagine uma alíquota padrão combinada de 20%:</p>",
  "<h2>Quanto fica a alíquota de 2027 em cada situação</h2><p>A conta é alíquota padrão × (1 − redução). Com os 10,5% somados de CBS e IBS em 2027, o resultado aproximado é este:</p>"),
 ("<tr><td>Regra geral</td><td>nenhuma</td><td>20%</td></tr><tr><td>Redução de 30%</td><td>30%</td><td>14%</td></tr><tr><td>Redução de 60%</td><td>60%</td><td>8%</td></tr></tbody></table><p>A conta é simples: alíquota padrão × (1 − redução). Por isso, o enquadramento correto da atividade pesa tanto quanto o valor da alíquota de referência. Troque os 20% por qualquer valor no",
  "<tr><td>Regra geral</td><td>nenhuma</td><td>10,5%</td></tr><tr><td>Profissões regulamentadas (art. 127)</td><td>30%</td><td>7,35%</td></tr><tr><td>Bares e restaurantes</td><td>40%</td><td>6,3%</td></tr><tr><td>Saúde e educação (arts. 128 e seguintes)</td><td>60%</td><td>4,2%</td></tr><tr><td>Cesta básica nacional</td><td>100%</td><td>0%</td></tr></tbody></table><p>Um serviço de R$ 10.000 líquidos destaca R$ 1.050 na regra geral e R$ 735 com a redução de 30%. Para o governo, a mesma resolução do Senado fixou um redutor de 39,7% nas compras públicas de 2027. O enquadramento correto pesa tanto quanto a alíquota. Teste o seu caso no"),
 ("<h2>Como acompanhar a definição da alíquota</h2><p>Até a fixação oficial, vale uma rotina curta de acompanhamento:</p>",
  "<h2>Como manter a conta atualizada</h2><p>A referência é revista todo ano. Uma rotina curta evita trabalhar com número velho:</p>"),
 ("<li>Use a alíquota aprovada pelo Senado em 9/12/2026 (CBS de referência de 10,5%, cobrada a 10,4% em 2027) como cenário-base.</li><li>Atualize a planilha de preços e contratos quando o Senado publicar a resolução.</li>",
  "<li>Use a CBS de 10,4% e o IBS de 0,1% para o que for faturado a partir de março de 2027.</li><li>Em dezembro de cada ano, atualize a planilha com a nova resolução do Senado.</li>"),
 ("Em 2027, a CBS entra de fato e o IBS ainda é simbólico. A alíquota de referência final será conhecida por resolução do Senado, dentro da trava de 26,5% para a soma. Planeje com cenários, atualize quando houver ato oficial e valide os números com o contador.",
  "A partir de 1º de março de 2027, a CBS passa a 10,4% e o IBS segue simbólico, em 0,1%. A trava de 26,5% vale para a soma no fim da transição. Calcule sempre sobre o preço líquido, com a redução do seu setor e o crédito das compras."),
 ("Ainda não há valor final. A lei fixa uma trava de 26,5% para a soma das alíquotas de referência, e, para 2027, o Senado aprovou a CBS de referência de 10,5% em 9/12/2026.",
  "Em 2027, 10,5%: 10,4% de CBS e 0,1% de IBS. O valor do fim da transição, em 2033, ainda não existe. A lei fixa uma trava de 26,5% para a soma das alíquotas de referência."),
 ('por que o valor de referência depende do Senado', 'quanto o Senado fixou para 2027'),
)

# ---------- Crédito ----------
f = art("credito-de-cbs-e-ibs-como-funciona")
corta(f, "<h2>Saldos de ICMS e a transição</h2>", '<aside class="ad"')
corta(f, "<h2>Documentos que sustentam o crédito</h2>", "<h2>Rotina mensal de conferência</h2>")
rep(f,
 ("O saldo é o que recolhe. Por isso o destaque correto em nota fiscal é essencial: crédito sem documento adequado não se sustenta.</p>",
  "O saldo é o que recolhe. Quatro regras da LC 214/2025 definem o resultado:</p><ul><li><b>Pagamento importa.</b> O crédito nasce quando o tributo da compra é extinto, seja pelo recolhimento do fornecedor, pelo split payment ou pelo pagamento feito pelo comprador (art. 47).</li><li><b>Cada tributo no seu lugar.</b> Crédito de CBS só abate CBS, e crédito de IBS só abate IBS.</li><li><b>Prazo de cinco anos</b> para usar o crédito, contados do período em que ele nasceu (art. 54).</li><li><b>Sem venda de crédito.</b> Ele não pode ser transferido a outra empresa, salvo em fusão, incorporação ou cisão (art. 55).</li></ul>"),
 ("como uso e consumo pessoal.</li></ul><p>Confira as exceções no texto da LC 214/2025 e nas atualizações da LC 227/2026 para o seu setor.</p>",
  "como uso e consumo pessoal.</li></ul><h2>O que não gera crédito</h2>"
  + tab(("Despesa", "Gera crédito?", "Por quê"), [
      ("Matéria-prima, mercadoria, energia, aluguel de empresa, software, contador", "Sim", "É usada na atividade"),
      ("Uniforme, EPI, refeição e creche no local de trabalho", "Sim", "Exceção prevista no art. 57"),
      ("Plano de saúde e educação dos empregados", "Sim, se previsto em acordo ou convenção coletiva", "Exceção prevista no art. 57"),
      ("Vale-transporte, vale-refeição e vale-alimentação", "Sim", "Exceção prevista no art. 57"),
      ("Carro, combustível, seguro e moradia de sócio ou parente", "Não", "Uso pessoal"),
      ("Joias, obras de arte, bebidas alcoólicas, tabaco, armas, itens recreativos e estéticos", "Não, salvo se forem o negócio da empresa", "Lista do art. 57"),
      ("Folha de pagamento", "Não", "Salário não é compra tributada")])
  + "<p>Por isso empresas de serviço, em que a maior despesa é gente, têm menos crédito do que a indústria e o comércio.</p>"),
 ("Saldos credores de ICMS homologados até o fim de 2032 poderão ser compensados com IBS em parcelas, nos termos do art. 134 do ADCT. Empresas com saldo relevante devem acompanhar esse calendário.",
  "Saldos credores de ICMS existentes no fim de 2032 e homologados pelo Estado poderão ser compensados com o IBS em 240 parcelas mensais, conforme o art. 134 do ADCT. Quem tem saldo relevante deve levantar agora o valor, a origem e as notas: homologar um crédito antigo sem documento é bem mais difícil do que organizar um crédito recente."),
 ("Uma empresa vende serviços por R$ 100.000 líquidos e destaca tributo de R$ 28.000 (alíquota ilustrativa). No mesmo mês compra insumos e serviços tributados que somam R$ 40.000 líquidos, com R$ 11.200 de tributo destacado. O débito é R$ 28.000 e o crédito é R$ 11.200, então ela recolhe R$ 16.800.",
  "Uma empresa vende serviços por R$ 100.000 líquidos em abril de 2027 e destaca R$ 10.500 de CBS e IBS (10,4% e 0,1%). No mesmo mês compra insumos e serviços tributados que somam R$ 40.000 líquidos, com R$ 4.200 destacados. Ela recolhe a diferença: R$ 6.300. O ICMS e o ISS continuam sendo apurados à parte."),
 ("<h2>Boas práticas para sustentar o crédito</h2>",
  "<h2>Sobrou crédito: como usar e quando pedir de volta</h2><p>O crédito é usado nesta ordem: débitos antigos da própria CBS ou do próprio IBS, débitos do mês e débitos dos meses seguintes. Se ainda sobrar, a empresa escolhe entre guardar e pedir o ressarcimento, com estes prazos de análise (arts. 39 e 40):</p>"
  + tab(("Situação", "Prazo para o Fisco analisar"), [
      ("Empresa em programa de conformidade, dentro dos limites da lei", "30 dias"),
      ("Compra de bens do ativo imobilizado ou saldo de até 150% da média mensal", "60 dias"),
      ("Demais casos", "180 dias")])
  + "<p>Sem resposta no prazo, o valor deve ser pago nos 15 dias seguintes. A fiscalização pode suspender a análise, mas tem limite de 360 dias. Exportadores e empresas que vendem com alíquota reduzida são os que mais acumulam saldo e devem planejar esse caixa.</p><h2>Boas práticas para sustentar o crédito</h2>"),
 ("pode tornar a venda mais atraente para clientes que se creditam. A escolha depende do perfil de clientes, e a janela de opção para 2027 foi de 1º de setembro a 30 de outubro de 2026; depois disso, há novas oportunidades semestrais.",
  "pode tornar a venda mais atraente para clientes que se creditam. A próxima janela de opção vai de 1º a 31 de março de 2027 e vale para o segundo semestre. Um detalhe pesa na decisão: quem pede ressarcimento de crédito no regime regular não pode voltar ao DAS no mesmo ano nem no seguinte (art. 41)."),
 ("Não necessariamente. Há exceções legais e dependência do regime do fornecedor.",
  "Não. Compras de uso pessoal e a lista do art. 57 ficam fora, e a compra de empresa do Simples que recolhe tudo no DAS gera só o valor que ela pagou."),
 ("Depende da opção: no Simples padrão o crédito é limitado ao valor recolhido; no regime regular, é o do tributo destacado. Confirme na regra vigente.",
  "Gera. Se ele recolhe tudo no DAS, o crédito é limitado ao valor de CBS e IBS pago na guia. Se optou pelo regime regular, o crédito é o destacado na nota (LC 214/2025, art. 47, § 9º)."),
)

# ---------- Preço ----------
f = art("como-precificar-com-cbs-e-ibs")
corta(f, "<h2>Erros comuns de precificação</h2>", '<aside class="ad"')
rep(f,
 ("<h2>Passo 1: separe preço líquido e tributo</h2><p>",
  "<h2>Antes de começar: tire o imposto antigo do preço</h2><p>O preço de hoje já carrega PIS e Cofins. Quem soma a CBS em cima dele cobra duas vezes. Veja a conta de um serviço vendido a R$ 10.000 no lucro presumido, com PIS e Cofins de 3,65%:</p>"
  + tab(("Etapa", "Conta", "Valor"), [
      ("Preço atual", "", "R$ 10.000,00"),
      ("Retira PIS e Cofins", "10.000 × 3,65%", "− R$ 365,00"),
      ("Preço sem os tributos que saem", "", "R$ 9.635,00"),
      ("Soma CBS e IBS de 2027", "9.635 × 10,5%", "+ R$ 1.011,68"),
      ("<b>Preço novo na nota</b>", "", "<b>R$ 10.646,68</b>"),
      ("Custo para o cliente que toma crédito", "10.646,68 − 1.011,68", "R$ 9.635,00")])
  + "<p>O cliente empresa passa a gastar R$ 365 a menos, e o consumidor final gasta R$ 646,68 a mais. O mesmo serviço pede duas conversas diferentes. O exemplo não considera o crédito das suas compras, que entra no passo 2, e o ISS continua à parte até 2032.</p><h2>Passo 1: separe preço líquido e tributo</h2><p>"),
 ("Considere uma prestadora de serviços B2B com preço líquido-alvo de R$ 10.000, e uma alíquota combinada hipotética de 28% apenas para ilustrar.",
  "Uma prestadora que vende para empresas precisa receber R$ 10.000 líquidos. A alíquota é a de 2027: 10,4% de CBS mais 0,1% de IBS."),
 ("<tr><td>Tributo (hipotético, 28% por fora)</td><td>R$ 2.800,00</td></tr><tr><td>Preço total ao cliente</td><td>R$ 12.800,00</td></tr><tr><td>Crédito que o cliente do lucro real/presumido aproveita</td><td>R$ 2.800,00</td></tr>",
  "<tr><td>CBS e IBS (10,5% por fora)</td><td>R$ 1.050,00</td></tr><tr><td>Preço total ao cliente</td><td>R$ 11.050,00</td></tr><tr><td>Crédito que o cliente do lucro real ou presumido aproveita</td><td>R$ 1.050,00</td></tr>"),
 ("o custo é R$ 12.800, e o preço pode ficar menos competitivo. A alíquota acima é apenas ilustrativa; a real depende do produto, do serviço e da fixação pelo Senado.",
  "o custo é R$ 11.050, e o preço pode ficar menos competitivo. Se a sua atividade tiver redução de 30% ou de 60%, a alíquota cai para 7,35% ou 4,2%."),
 ("com tributo de R$ 1.680 destacado na nota (alíquota ilustrativa de 28% por fora)", "com R$ 630 de CBS e IBS destacados na nota"),
 ("e o tributo de venda é R$ 2.240. Ela recolhe a diferença entre o débito (R$ 2.240) e o crédito (R$ 1.680): R$ 560.", "e o tributo de venda é R$ 840. Ela recolhe a diferença entre o débito (R$ 840) e o crédito (R$ 630): R$ 210."),
 ("<li>Não projetar o efeito do split payment no capital de giro.</li></ul>",
  "<li>Não projetar o efeito do split payment no capital de giro.</li><li>Somar o tributo novo ao preço antigo sem tirar PIS e Cofins.</li><li>Fixar preço para 2027 sem cláusula de revisão por mudança de carga.</li></ul>"),
 ("<h2>Exemplo para serviços entre empresas (hipotético)</h2>", "<h2>Quanto desconto a margem aguenta</h2>"
  "<p>Antes de dar desconto, veja quanto a mais é preciso vender para manter o mesmo lucro. A conta usa a margem de contribuição, que é o preço líquido menos os custos que só existem quando há venda.</p>"
  + tab(("Margem de contribuição", "Desconto de 5%", "Desconto de 10%"), [
      ("20%", "vender 33% a mais", "vender 100% a mais"),
      ("30%", "vender 20% a mais", "vender 50% a mais"),
      ("40%", "vender 14% a mais", "vender 33% a mais"),
      ("50%", "vender 11% a mais", "vender 25% a mais")])
  + "<p>A fórmula é desconto ÷ (margem − desconto). Com margem de 20%, um desconto de 10% obriga a empresa a dobrar as vendas só para ficar no mesmo lugar.</p>"),
 ("Revise os números quando a alíquota de referência for fixada e quando o regime tributário da empresa mudar.",
  "Revise os números todo dezembro, quando o Senado fixa a alíquota do ano seguinte, e sempre que o regime tributário da empresa mudar."),
 ("Teste pelo menos dois cenários de alíquota e revise quando o valor definitivo for conhecido.",
  "Prepare a tabela antes de 1º de março de 2027 e teste os dois públicos: quem aproveita crédito e quem não aproveita."),
)
corta(f, "<p>Considere um serviço vendido por R$ 10.000,00 sem tributo, com alíquota combinada ilustrativa de 20%", "<h2>Planilha mínima para precificar</h2>")

# ---------- Split payment ----------
f = art("split-payment-reforma-tributaria-quando-comeca")
rep(f,
 ("A Receita informou que ainda não é possível afirmar quando o uso se tornará obrigatório.</p>",
  "A obrigatoriedade nas operações entre empresas está prevista para 2028, ainda sem data definitiva. A própria lei permite que a implantação seja gradual e, no começo, facultativa (LC 214/2025, art. 35).</p>"),
 ("<h2>Modelos de split previstos</h2><p>A LC 214/2025 admite diferentes formas de recolhimento na liquidação: um modelo mais integrado, em que o sistema financeiro identifica e separa o tributo a partir da informação do documento fiscal, e modelos em que a separação depende de ações do contribuinte ou de informações adicionais. A forma que será usada em 2027 ainda está sendo detalhada em testes e atos do Comitê Gestor e da Receita. Acompanhe esses atos antes de adaptar processos internos.</p>",
  "<h2>Os dois modelos previstos na lei</h2>"
  + tab(("", "Padrão (art. 32)", "Simplificado (art. 33)"), [
      ("Como calcula", "Consulta em tempo real quanto a empresa ainda deve", "Aplica um percentual fixado antes"),
      ("Crédito das compras", "Já é descontado na consulta", "Só aparece no acerto posterior"),
      ("Para quem", "Regra geral, entre empresas", "Opcional, em vendas a quem não é do regime regular"),
      ("Se reter a mais", "Diferença mínima, porque o saldo é consultado", "O excesso volta em até 3 dias úteis")])
  + "<p>O modelo padrão pesa bem menos no caixa do que se costuma dizer: a empresa com crédito acumulado pode ter retenção pequena ou nenhuma naquela venda.</p>"
  "<h2>Parcelas, antecipação e devolução</h2><ul><li><b>Venda parcelada:</b> o tributo sai na proporção de cada parcela recebida, não todo na primeira.</li><li><b>Antecipação de recebíveis:</b> adiantar o dinheiro com o banco não muda a data nem o valor do recolhimento.</li><li><b>Devolução:</b> o tributo já recolhido volta como crédito ou ressarcimento, e a nota precisa ser ajustada.</li><li><b>Falha no sistema:</b> o banco não vira devedor do imposto. A responsabilidade continua com a empresa.</li></ul><p>Os três primeiros pontos estão nos arts. 34 e 47 da LC 214/2025.</p>"),
 ('<section class="src"><h2>Fontes</h2><ul>', f'<section class="src"><h2>Fontes</h2><ul><li><a href="{LC214}" target="_blank" rel="noopener">Lei Complementar 214/2025, arts. 31 a 35 (Planalto)</a></li>'),
 ("a disponibilidade é esperada para o segundo semestre de 2027 e a data de obrigatoriedade ainda não foi definida.",
  "o uso opcional é esperado para o segundo semestre de 2027 e a obrigatoriedade entre empresas está prevista para 2028, sem data definitiva."),
)

# ---------- Contratos ----------
f = art("contratos-longo-prazo-reforma-tributaria-clausulas")
rep(f,
 ("<h2>Cláusulas a revisar</h2>",
  "<h2>Contrato público e contrato privado seguem regras diferentes</h2>"
  + tab(("", "Com o poder público", "Entre empresas privadas"), [
      ("Regra", "Arts. 373 a 377 da LC 214/2025", "O próprio contrato e o Código Civil"),
      ("Direito ao reequilíbrio", "Garantido, para mais ou para menos, mesmo com matriz de risco", "Só se houver cláusula ou acordo"),
      ("Como pedir", "Com cálculo do efeito, durante a vigência e antes da prorrogação", "Proposta de aditivo, com números"),
      ("Prazo de resposta", "90 dias, prorrogáveis uma vez", "O que as partes combinarem"),
      ("Sem acordo", "Ajuste provisório é possível até a decisão", "Discussão judicial, com resultado incerto")])
  + "<p>A LC 214/2025 exclui os contratos privados da regra de reequilíbrio (art. 373, § 2º). Para usar os arts. 317 e 478 do Código Civil, seria preciso mostrar um fato imprevisível, e a reforma foi publicada anos antes de produzir efeito. Por isso, em contrato privado, sente para negociar antes de março de 2027. Reclamar depois é bem mais difícil.</p><h2>Cláusulas a revisar</h2>"),
 ("Liste os contratos com vigência além de 31/12/2026, por valor e prazo.", "Liste os contratos com vigência além de 28/2/2027, por valor e prazo."),
 ("<li>publicação da resolução do Senado que fixa a alíquota de referência;</li><li>início da cobrança efetiva da CBS, em 2027;</li>",
  "<li>início da cobrança da CBS, em 1º de março de 2027;</li><li>resolução anual do Senado que fixa a alíquota de referência do ano seguinte;</li>"),
 ("<h2>Dados para preparar o aditivo</h2>",
  "<h2>Exemplo: o que muda em um contrato de R$ 20.000 por mês (hipotético)</h2><p>Prestador no lucro presumido, com PIS e Cofins de 3,65% embutidos no preço, e cliente que aproveita crédito.</p>"
  + tab(("Cenário", "Nota", "CBS e IBS", "Prestador recebe", "Custo do cliente"), [
      ("Hoje", "R$ 20.000,00", "não há", "R$ 19.270,00", "R$ 20.000,00"),
      ("Preço cheio mantido em R$ 20.000", "R$ 20.000,00", "R$ 1.900,45", "R$ 18.099,55", "R$ 18.099,55"),
      ("Preço líquido mantido, imposto por fora", "R$ 21.293,35", "R$ 2.023,35", "R$ 19.270,00", "R$ 19.270,00")])
  + "<p>Sem mexer no contrato, o prestador perde R$ 1.170 por mês e o cliente ganha R$ 1.900. Com o preço líquido e o imposto destacado, o prestador fica como estava e o cliente ainda economiza R$ 730. É essa tabela que convence na negociação. O ISS e o crédito das compras do prestador ficaram fora da conta.</p><h2>Dados para preparar o aditivo</h2>"),
)

# ---------- Prestadores de serviços ----------
f = art("reforma-tributaria-prestadores-de-servicos")
rep(f,
 ("O art. 127 da LC 214/2025 prevê redução de 30% das alíquotas de IBS e CBS para serviços de 18 profissões intelectuais, científicas, literárias ou artísticas fiscalizadas por conselho profissional, como administradores, advogados, contabilistas, economistas, engenheiros e arquitetos. Algumas fontes indicam que o benefício se aplica quando a empresa paga IBS e CBS fora da guia única do Simples. Profissões não listadas, como a de desenvolvedor de software, não entram automaticamente.</p>",
  "O art. 127 da LC 214/2025 reduz em 30% as alíquotas de IBS e CBS para 18 profissões fiscalizadas por conselho. Em 2027, a soma cai de 10,5% para 7,35%. A lista é fechada:</p><ul><li><b>Gestão e direito:</b> administradores, advogados, contabilistas, economistas, estatísticos e relações públicas.</li><li><b>Engenharia e técnica:</b> arquitetos e urbanistas, engenheiros e agrônomos, químicos, técnicos industriais e técnicos agrícolas.</li><li><b>Ciências, cultura e saúde animal:</b> biólogos, bibliotecários, museólogos, médicos veterinários e zootecnistas.</li><li><b>Social e bem-estar:</b> assistentes sociais, economistas domésticos e profissionais de educação física.</li></ul><p>Para a empresa usar a redução, os sócios precisam ter habilitação ligada ao serviço e registro no conselho, a sociedade não pode ter outra empresa como sócia nem ser sócia de outra, e o serviço deve ser prestado pelos próprios sócios ou por equipe sob a supervisão deles. A redução vale para quem apura CBS e IBS no regime regular. Desenvolvimento de software, publicidade e consultoria sem conselho ficam na regra geral.</p>"),
 ("e a janela para 2027 foi de 1º de setembro a 30 de outubro de 2026, com novas oportunidades semestrais.", "e a próxima janela vai de 1º a 31 de março de 2027, com efeito no segundo semestre."),
 ("enquanto a CBS já substitui PIS e Cofins em 2027.", "enquanto a CBS substitui PIS e Cofins a partir de 1º de março de 2027."),
 ("<h2>Impacto nos contratos de prestação</h2>",
  "<h2>Três prestadores, três resultados (hipotético)</h2><p>Todos no lucro presumido, com R$ 100.000 de receita líquida no mês. Hoje pagam 3,65% de PIS e Cofins. O ISS não muda até 2028 e ficou fora da tabela.</p>"
  + tab(("Prestador", "Compras com crédito", "Débito em 2027", "Crédito", "A recolher", "Hoje"), [
      ("Escritório de engenharia (redução de 30%)", "R$ 15.000", "R$ 7.350", "R$ 1.575", "R$ 5.775", "R$ 3.650"),
      ("Agência de publicidade (regra geral)", "R$ 40.000", "R$ 10.500", "R$ 4.200", "R$ 6.300", "R$ 3.650"),
      ("Clínica (redução de 60%)", "R$ 25.000", "R$ 4.200", "R$ 2.625", "R$ 1.575", "R$ 3.650")])
  + "<p>O valor maior não é necessariamente custo do prestador: se o cliente é empresa do regime regular, o débito destacado volta para ele como crédito. Quem atende pessoa física sente a diferença no preço.</p><h2>Impacto nos contratos de prestação</h2>"),
)

# ---------- Nota fiscal ----------
f = art("cbs-e-ibs-na-nota-fiscal-campos-cst")
rep(f,
 ("<h2>Como se preparar</h2>",
  "<h2>Tabela de CST da CBS e do IBS</h2><p>O CST tem três dígitos e diz a situação geral. O cClassTrib tem seis, começa com o CST e aponta o artigo da lei. Os mais usados:</p>"
  + tab(("CST", "Situação", "Exemplos de cClassTrib"), [
      ("000", "Tributação integral", "000001: regra geral de venda e serviço"),
      ("200", "Alíquota reduzida ou zero", "200003: cesta básica nacional; 200028 a 200045: redução de 60%; 200047: bares e restaurantes; 200052: profissões regulamentadas"),
      ("210", "Redução com redutor de base", "210003: aluguel residencial"),
      ("220 e 221", "Alíquota fixa", "Regimes com valor definido em lei"),
      ("400", "Isenção", "Operações isentas"),
      ("410", "Imunidade e não incidência", "410004: exportação"),
      ("510", "Diferimento", "Cobrança adiada para etapa seguinte"),
      ("550", "Suspensão", "Regimes aduaneiros e incentivados"),
      ("620", "Monofásica", "Combustíveis"),
      ("800 e 810", "Transferência de crédito e ajustes", "Uso em notas de ajuste"),
      ("820", "Regime específico com documento próprio", "Operações declaradas fora da nota")])
  + "<p>A tabela oficial recebe códigos novos por nota técnica. Use a versão que o seu sistema baixa do Portal da NF-e e confira os vinte itens que mais faturam, um a um. O erro mais caro é usar 000001 para tudo: a empresa paga alíquota cheia no que teria redução.</p><h2>Como se preparar</h2>"),
)

# ---------- O que são ----------
rep(art("cbs-e-ibs-o-que-sao-e-diferencas"),
 ("Em 2026 funciona como ano de teste, com alíquota de 0,9%; a cobrança efetiva começa em 2027.", "Em 2026 funciona como ano de teste, com alíquota de 0,9%. A cobrança efetiva, de 10,4%, começa em 1º de março de 2027."),
 ("PIS e Cofins são extintos em 2027, quando a CBS passa a ser cobrada de fato. O IPI tem as alíquotas zeradas em 2027,", "PIS e Cofins deixam de ser cobrados em 1º de março de 2027, quando a CBS passa a valer de fato. O IPI tem as alíquotas zeradas na mesma data,"),
 ("<td>A partir de 2027</td>", "<td>A partir de 1º/3/2027 (10,4%)</td>"),
)

# ---------- Simples ----------
rep(art("reforma-tributaria-simples-nacional-o-que-muda"),
 ("Como a janela de opção passou a ser semestral depois do período inicial de 1º de setembro a 30 de outubro de 2026,", "Como a janela de opção é semestral, e a próxima vai de 1º a 31 de março de 2027,"),
)

# ---------- Holding (HTML e gerador) ----------
ITBI = "O ITBI não incide sobre o valor usado para formar o capital, e em 19/10/2026 o STF decidiu que isso vale também para empresa de atividade imobiliária (Tema 1.348). O que exceder o capital integralizado paga imposto (Tema 796), e a operação simulada perde a proteção."
for g in (art("holding-familiar-o-que-e-como-funciona"), "_ferramentas/artigos_dados.py"):
    rep(g, ("O ITBI pode ter imunidade, que a Constituição afasta quando a atividade preponderante da empresa é imobiliária. O STF limita a imunidade ao valor do capital integralizado (Tema 796).", ITBI))
    rep(g, ("ITBI quando a imunidade não se aplica", "ITBI sobre o valor que passar do capital integralizado"), todos=True)
    rep(g, ("<li>Transferir imóveis sem verificar se a imunidade do ITBI se aplica.</li>" if g.endswith(".html") else "Transferir imóveis sem verificar se a imunidade do ITBI se aplica.",
            "<li>Integralizar imóveis por valor acima do capital e pagar ITBI sobre a diferença.</li>" if g.endswith(".html") else "Integralizar imóveis por valor acima do capital e pagar ITBI sobre a diferença."))

# ---------- Trabalhista (HTML e dados) ----------
for g in ("areas-de-atuacao/trabalhista-preventivo/index.html", "_dados/areas.py"):
    rep(g, ("a NR-1 também exige que a empresa avalie riscos psicossociais, e a fiscalização já pode multar.", "a NR-1 também exige que a empresa avalie riscos psicossociais. As multas estão suspensas pelo STF até março de 2027."), todos=True)

# ---------- Boletim, aulas, sobre, privacidade, parecer ----------
for g in ("boletim/index.html", "_ferramentas/boletim.py"):
    rep(g, ("Todos os dias, por volta das 7h (horário de Brasília), inclusive fins de semana com o resumo dos temas da semana.", "De segunda a sexta, por volta das 7h (horário de Brasília)."), todos=True)
rep("aulas/index.html", ("3.600 buscas por mês, clique entre os mais caros da área e nenhuma página do site sobre o tema ainda.", "3.600 buscas por mês. Já temos um guia com as oito decisões para revisar antes de março; a aula mostra a conta com números de empresa."))
rep("sobre/index.html",
 ("Novos conteúdos são publicados em ritmo semanal, depois de conferidas as fontes.", "O boletim sai de segunda a sábado, e os artigos e guias são publicados e revisados ao longo da semana, depois de conferidas as fontes."),
 ("<h2>O que a consultoria faz e o que não faz</h2>",
  '<h2>Quem mais atende</h2><div class="prof"><img src="/img/autores/mariana-ehlers-160.webp" alt="Retrato de Mariana Ehlers Pinto" width="160" height="160" loading="lazy" decoding="async"><div><p><b>Mariana Ehlers Pinto</b> é consultora da Soléo Consultoria Empresarial e cuida da rotina fiscal, das notas e da implantação de processos. É quem transforma o parecer em tarefa, com responsável e prazo.</p></div></div><h2>O que a consultoria faz e o que não faz</h2>'),
 ("em tributos (CBS, IBS e escolha de regime), contratos, crédito e preço. Veja um",
  'em tributos, contratos, sociedade, trabalho, crédito e gestão. São <a href="/areas-de-atuacao/">catorze áreas de atuação</a>, e a <a href="/problemas-da-empresa/">central de problemas da empresa</a> responde às dúvidas mais comuns de cada uma. Veja um'),
)
rep("politica-de-privacidade/index.html",
 ("<li><b>Publicidade:</b> as páginas de artigos exibem anúncios do Google AdSense.",
  "<li><b>Boletim por e-mail:</b> ao se inscrever, tratamos o e-mail e, se você informar, o nome e a empresa, com o seu consentimento e só para enviar o boletim. A inscrição é confirmada por uma mensagem, e todo envio traz o link para sair.</li> <li><b>Comentários:</b> ao comentar, tratamos o nome, o e-mail e o texto. O nome e o comentário são publicados depois de revisão; o e-mail não aparece no site e serve para responder a você.</li> <li><b>Preferências no seu navegador:</b> guardamos no próprio aparelho, sem enviar a ninguém, que você fechou o convite do boletim ou o aviso do WhatsApp, para não repetir, as páginas já lidas, para sugerir outras, e o setor escolhido na página inicial, para abrir nele na próxima visita.</li> <li><b>Publicidade:</b> as páginas do site exibem anúncios do Google AdSense."),
 ("Dados de contato são mantidos pelo tempo necessário ao atendimento e ao cumprimento de obrigações legais.",
  "Dados de contato são mantidos pelo tempo necessário ao atendimento e ao cumprimento de obrigações legais. O e-mail do boletim fica na lista até você sair. Comentários ficam publicados até o pedido de exclusão."),
 ("e no consentimento, quando exigido, para cookies de publicidade e de medição.", "e no consentimento, para o boletim, para os comentários e, quando exigido, para cookies de publicidade e de medição."),
)
rep("exemplo-de-parecer/index.html",
 ("até dezembro de 2026).", "até fevereiro de 2027)."), todos=True)
rep("exemplo-de-parecer/index.html",
 ("(janeiro de 2027).", "(antes de 1º de março de 2027)."),
 ("pela CBS em 2027.", "pela CBS a partir de 1º de março de 2027."),
 ("<p><i>Base legal consultada:",
  "<h3>4. Quanto vale cada medida</h3><p>A conta usa 70% das vendas para construtoras (R$ 420 mil por mês) e PIS e Cofins de 3,65% embutidos no preço.</p>"
  '<div class="tblw"><table> <tr><th>Se a empresa…</th><th>CBS e IBS</th><th>Receita líquida</th><th>Diferença por mês</th></tr>'
  "<tr><td>Hoje</td><td>não há</td><td>R$ 404.670</td><td>referência</td></tr>"
  "<tr><td>Mantiver o preço cheio dos contratos</td><td>R$ 39.910</td><td>R$ 380.090</td><td>− R$ 24.580</td></tr>"
  "<tr><td>Assinar o aditivo, com imposto por fora</td><td>R$ 42.490</td><td>R$ 404.670</td><td>zero</td></tr></table></div>"
  "<p>O crédito das compras, que reduz o valor a recolher, entra na planilha que acompanha o parecer. Pela conta, o aditivo é a primeira medida: cada mês sem ele custa cerca de R$ 24,6 mil.</p><p><i>Base legal consultada:"),
)


# ---------- Datas, tempo de leitura, FAQPage, sitemap ----------
def faq_ld(t):
    m = re.search(r'<section class="faq">.*?</section>', t, re.S)
    if not m:
        return t
    pares = re.findall(r"<summary>(.*?)</summary>\s*(?:<p>)?(.*?)(?:</p>)?\s*</details>", m[0], re.S)
    limpa = lambda s: html.unescape(re.sub(r"<[^>]+>", "", s)).strip()

    def troca(mm):
        try:
            d = json.loads(mm[1])
        except ValueError:
            return mm[0]
        for n in d.get("@graph", [d]):
            if n.get("@type") == "FAQPage":
                n["mainEntity"] = [{"@type": "Question", "name": limpa(q), "acceptedAnswer": {"@type": "Answer", "text": limpa(a)}} for q, a in pares]
            if "dateModified" in n:
                n["dateModified"] = HOJE
        return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + "</script>"

    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', troca, t, flags=re.S)


def minutos(t):
    m = t[t.index("<main"):t.index("</main>")]
    m = re.sub(r'<(script|style|aside)\b.*?</\1>', "", m, flags=re.S)
    m = re.sub(r'<section class="(rel|src)">.*?</section>', "", m, flags=re.S)
    return max(2, round(len(re.sub(r"<[^>]+>", " ", m).split()) / 200))


sm = ROOT / "sitemap.xml"
s = sm.read_text(encoding="utf-8")
for rel in sorted(tocadas):
    p = ROOT / rel
    t = p.read_text(encoding="utf-8")
    t = faq_ld(t)
    n = minutos(t)
    if rel.startswith("artigos/"):
        t = re.sub(r"\d+ min de leitura", f"{n} min de leitura", t, count=1)
        if "Atualizado em" in t.split("<main")[0]:
            t = re.sub(r"Atualizado em \d\d/\d\d/\d{4}", f"Atualizado em {HOJE_BR}", t, count=1)
        else:
            t = re.sub(r"(Publicado em \d\d/\d\d/\d{4})", rf"\1 · Atualizado em {HOJE_BR}", t, count=1)
        t = re.sub(r"disponíveis em \d\d/\d\d/\d{4}", f"disponíveis em {HOJE_BR}", t)
    p.write_text(t, encoding="utf-8")
    url = f"{SITE}/{rel[:-10]}"
    s = re.sub(rf"(<loc>{re.escape(url)}</loc>\s*<lastmod>)[\d-]+", rf"\g<1>{HOJE}", s)
    slug = rel.split("/")[1] if rel.startswith("artigos/") else None
    if slug:  # tempo no card de /artigos/ e nos relacionados
        for q in [ROOT / "artigos/index.html", *ROOT.glob("artigos/*/index.html")]:
            u = q.read_text(encoding="utf-8")
            v = re.sub(rf'(<a class="card ci" href="[^"]*/artigos/{slug}/".*?<span class="rtime">)\d+ min', rf"\g<1>{n} min", u, flags=re.S) if f"/artigos/{slug}/" in u else u
            if v != u:
                q.write_text(v, encoding="utf-8")
sm.write_text(s, encoding="utf-8")
print("páginas revisadas:", len(tocadas))
for x in falhas:
    print("NÃO ACHEI", x)
