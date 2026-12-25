#!/usr/bin/env python3
"""Rodada 13: calculadoras, arquivos para baixar e exemplos nos artigos antigos.
Uso: python3 _ferramentas/round13.py .   (depois de artigos_empresa e antes do round9; idempotente)
A ordem é artigos_empresa → round13 → round9. Cada bloco fica entre <!--r13:nome--> e <!--/r13:nome-->; mudar o texto aqui e rodar de novo troca o bloco.
Estilo e script ficam em /assets/r13.css e /assets/r13.js, carregados só nas páginas que usam.
"""
import hashlib
import html
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
HOJE, HOJE_BR, SITE = "2026-12-23", "23/12/2026", "https://www.soleoconsultoria.com.br"
V = {x: hashlib.sha1((ROOT / f"assets/{x}").read_bytes()).hexdigest()[:8] for x in ("r13.css", "r13.js")}
CSS = f'<link rel="stylesheet" href="/assets/r13.css?v={V["r13.css"]}">'
JS = f'<script src="/assets/r13.js?v={V["r13.js"]}" defer></script>'


def baixar(url, nome, nota):
    return (f'<div class="baixar"><p><b>{html.escape(nome)}</b><small>{html.escape(nota)}</small></p>'
            f'<a href="{url}" download data-ev="baixar" aria-label="Baixar {html.escape(nome)}">Baixar grátis</a></div>')


def campo(rot, nome, val, nota="", mx=""):
    return (f'<label>{rot}<input name="{nome}" type="number" inputmode="decimal" min="0"{mx} step="any" value="{val}">' + (f"<small>{nota}</small>" if nota else "") + "</label>")


def tab(cab, linhas):
    return ("<table><thead><tr>" + "".join(f'<th scope="col">{c}</th>' for c in cab) + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in x) + "</tr>" for x in linhas) + "</tbody></table>")


def brl(v):
    return "R$ " + f"{v:,.0f}".replace(",", ".")


def prop(k, nome, t, f, s):
    return (f"<fieldset><legend>{nome}</legend><div class=\"g\">" + campo("Taxa anunciada ao mês (%)", k + "t", t) + campo("Tarifa na liberação (R$)", k + "f", f)
            + campo("Seguro por mês (R$)", k + "s", s) + campo("IOF (R$)", k + "i", 0, "Copie da proposta, se for descontado do valor liberado.") + "</div></fieldset>")


CET = ('<h2>Calculadora: custo efetivo de duas propostas</h2><p>Troque os números pelos das suas propostas. A conta considera parcelas iguais e mensais, com a primeira 30 dias depois da liberação.</p>'
       '<form class="calc" data-calc="cet" aria-label="Calculadora de custo efetivo do crédito"><div class="g">' + campo("Valor do empréstimo (R$)", "valor", 100000) + campo("Número de parcelas", "meses", 24)
       + '</div><div class="duo" style="margin-top:18px">' + prop("a", "Proposta A", 1.69, 2500, 95) + prop("b", "Proposta B", 1.89, 0, 0) + '</div><div class="r" aria-live="polite"></div></form>'
       "<p>O resultado serve para comparar. O número oficial é o CET que o banco informa por escrito: se ele vier maior que o da calculadora, pergunte qual custo faltou.</p>")

DAS = ('<h2>Calculadora: DAS ou CBS e IBS por fora</h2><p>A conta mantém o custo do seu cliente igual nos dois caminhos. Para a empresa que toma crédito, isso significa preço sem CBS e IBS mais o imposto destacado. Para o consumidor, significa o mesmo preço final de hoje.</p>'
       '<form class="calc" data-calc="das" aria-label="Calculadora do Simples: DAS ou regime regular de CBS e IBS"><div class="g">'
       '<label>Anexo do Simples<select name="anexo"><option value="I">I: comércio</option><option value="II">II: indústria</option><option value="III" selected>III: serviços</option><option value="IV">IV: limpeza, vigilância, obras e advocacia</option><option value="V">V: serviços com folha menor que 28%</option></select></label>'
       + campo("Receita dos últimos 12 meses (R$)", "rbt", 1200000, "Até R$ 3,6 milhões.") + campo("Receita do mês (R$)", "rec", 100000)
       + campo("Vendas para empresas que tomam crédito (%)", "b2b", 80, "Clientes do lucro presumido ou real.", ' max="100"')
       + campo("Compras do mês com CBS e IBS na nota (R$)", "comp", 10000, "Valor sem o imposto. Não inclua folha.")
       + '<label>Redução da sua atividade<select name="red"><option value="0">Nenhuma</option><option value="30">30%</option><option value="40">40%</option><option value="50">50%</option><option value="60">60%</option></select></label>'
       '</div><div class="r" aria-live="polite"></div></form>'
       "<p>Alíquotas de 2027: DAS pelas tabelas novas da LC 214/2025 e 10,5% de CBS e IBS. A estimativa não separa receitas de anexos diferentes, substituição tributária nem o custo de apurar mais dois tributos. "
       "Repare no que decide: a parcela de vendas para empresas e o volume de compras com crédito.</p>")


def regimes():
    rec, folha, comp, out = 100000, 35000, 10000, 15000
    e = (1200000 * .16 - 35640) / 1200000
    p = e * (.1641 + .0019)
    cpp, iss = folha * .278, rec * .05
    base = rec - iss - folha - cpp - comp - out
    pres = rec * .32 * .15 + (rec * .32 - 20000) * .10 + rec * .32 * .09
    real = base * .15 + max(0, base - 20000) * .10 + base * .09
    liq = rec * (1 - p)
    L = [("Simples, tudo no DAS", rec * e, rec - rec * e - folha - comp * 1.105 - out, rec * (1 - p)),
         ("Simples, CBS e IBS por fora", liq * (e - p), liq * (1 - e + p) - folha - comp - out, liq),
         ("Lucro presumido", pres + cpp + iss, rec - pres - cpp - iss - folha - comp - out, rec),
         ("Lucro real", real + cpp + iss, rec - real - cpp - iss - folha - comp - out, rec)]
    q = {x[0]: x for x in L}
    assert q["Simples, CBS e IBS por fora"][2] > q["Simples, tudo no DAS"][2] > q["Lucro real"][2] > q["Lucro presumido"][2]
    return ("<h2>Exemplo: a mesma empresa em quatro caminhos</h2><p>Prestadora de serviços com receita de R$ 100 mil por mês (R$ 1,2 milhão por ano) e todos os clientes no lucro presumido ou real. Gasta R$ 35 mil com salários, "
            "R$ 10 mil com compras que dão crédito e R$ 15 mil com despesas sem crédito. O ISS é de 5%. No Simples, está no Anexo III porque a folha passa de 28% da receita.</p>"
            + tab(("Caminho em 2027", "Tributos da empresa", "Lucro no mês", "Custo para o cliente"), [(n, brl(a), f"<b>{brl(b)}</b>", brl(c)) for n, a, b, c in L])
            + f"<p>Os tributos somam DAS, ou IRPJ, CSLL, ISS e a parte patronal do INSS (27,8% da folha: 20% de INSS, 2% de risco e 5,8% de terceiros). A CBS e o IBS destacados não entram, porque o cliente paga e recupera. No Simples com tudo no DAS, o imposto das compras vira custo: R$ 1.050 por mês.</p>"
            "<h3>O que a tabela ensina</h3><ul>"
            f"<li><b>O lucro real ganha do presumido</b> porque a empresa lucra {base/rec*100:.0f}% antes do imposto de renda, e o presumido cobra como se ela lucrasse 32%. Com margem acima de 32%, o resultado se inverte.</li>"
            + "<li><b>O Simples por fora ganha do DAS cheio</b> porque todos os clientes tomam crédito e a empresa recupera o imposto das compras. Se vendesse ao consumidor, perderia. Teste na <a href=\"" + SITE + "/artigos/reforma-tributaria-simples-nacional-o-que-muda/#calculadora-das-ou-cbs-e-ibs-por-fora\">calculadora do Simples</a>.</li>"
            "<li><b>Olhe primeiro a folha.</b> No Simples, a parte patronal do INSS está dentro do DAS. Fora dele, custa R$ 9.730 por mês neste exemplo.</li></ul>"
            "<p>Os números são hipotéticos e mostram o método. Troque receita, folha, margem e tipo de cliente antes de decidir.</p>")


def xml(t):
    return '<pre class="xml" tabindex="0"><code>' + html.escape(t.strip("\n"), quote=False) + "</code></pre>"


ATO12 = "https://cgibs.gov.br/upload/arquivos/202612/14071000-ato-conjunto-rfb-cgibs-12-09-12-dou-958751507-0-1.pdf"
CORRIGE = ('<h2>Como corrigir uma nota de 2026</h2><p>A correção depende do erro. A regra está no <a href="' + ATO12 + '" target="_blank" rel="noopener">Ato Conjunto RFB/CGIBS 12/2026</a>, em vigor desde 14 de dezembro.</p>'
 + tab(("O que aconteceu", "O que fazer na NF-e", "O que fazer na NFS-e"), [
   ("Nota emitida sem CBS e IBS, ou com valor menor", "NF-e complementar, que cita a chave da nota original", "Nota substituta, que cancela a anterior"),
   ("CBS e IBS destacados a mais", "NF-e de crédito, que cita a nota original. O comprador pode precisar registrar o aceite", "Nota substituta"),
   ("Código CST ou cClassTrib errado", "Complementar ou de crédito, conforme o tributo fique maior ou menor. Corrija o cadastro antes da próxima venda", "Nota substituta"),
   ("Venda que não aconteceu", "Cancelamento em até 24 horas da autorização", "Cancelamento, no prazo do município"),
   ("Mercadoria devolvida", "Nota de devolução ou de crédito", "Não se aplica")])
 + "<p>A carta de correção não serve para base, alíquota ou valor de tributo. E não cancele nota de operação que aconteceu só para emitir outra.</p>"
 "<h3>Quanto custa cancelar errado</h3><p>A LC 227/2026 criou multas próprias para o cancelamento. Em 2026, elas são calculadas sobre 18% do valor da operação (6% da CBS e 12% do IBS). Em uma nota de R$ 10.000:</p>"
 + tab(("Situação", "Conta", "Multa"), [("Cancelar depois de a operação ter ocorrido", "10.000 × 18% × 66%", "R$ 1.188,00"), ("Cancelar fora do prazo", "10.000 × 18% × 33%", "R$ 594,00")])
 + "<p>Há uma saída para os fatos de 2026: a empresa autuada por falha nas obrigações de CBS e IBS é intimada e tem 60 dias para corrigir. Quem corrige no prazo fica sem a multa (art. 348, §§ 3º e 4º, da LC 214/2025).</p>"
 "<h3>Por onde começar</h3><ol><li>Peça ao sistema a lista das notas emitidas desde agosto sem CST ou cClassTrib.</li><li>Separe por causa: cadastro, regra do sistema ou digitação.</li><li>Corrija o cadastro primeiro, para o erro não continuar.</li><li>Regularize as notas de clientes que tomam crédito e as de maior valor.</li><li>Guarde a relação do que foi corrigido e quando.</li></ol>")

XML = ("<h2>Exemplo de XML: como o grupo aparece na nota</h2><p>Item de R$ 1.000,00 na NF-e, com as alíquotas que valem a partir de 1º de março de 2027. O grupo fica dentro dos impostos de cada item.</p><h3>Venda comum, alíquota cheia</h3>"
 + xml("""
<IBSCBS>
  <CST>000</CST>
  <cClassTrib>000001</cClassTrib>
  <gIBSCBS>
    <vBC>1000.00</vBC>
    <gIBSUF>
      <pIBSUF>0.0500</pIBSUF>
      <vIBSUF>0.50</vIBSUF>
    </gIBSUF>
    <gIBSMun>
      <pIBSMun>0.0500</pIBSMun>
      <vIBSMun>0.50</vIBSMun>
    </gIBSMun>
    <vIBS>1.00</vIBS>
    <gCBS>
      <pCBS>10.4000</pCBS>
      <vCBS>104.00</vCBS>
    </gCBS>
  </gIBSCBS>
</IBSCBS>""")
 + "<h3>Alimento com redução de 60%</h3><p>Muda o código e entra o grupo de redução, com a alíquota efetiva. Só a parte da CBS, para comparar:</p>"
 + xml("""
<CST>200</CST>
<cClassTrib>200034</cClassTrib>
...
<gCBS>
  <pCBS>10.4000</pCBS>
  <gRed>
    <pRedAliq>60.0000</pRedAliq>
    <pAliqEfet>4.1600</pAliqEfet>
  </gRed>
  <vCBS>41.60</vCBS>
</gCBS>""")
 + "<h3>O que conferir no seu arquivo</h3><ul><li><b>vBC:</b> a base não inclui o ICMS, o ISS, o PIS, a Cofins nem a própria CBS e o IBS.</li><li><b>pCBS:</b> até 31 de dezembro de 2026, 0,9. A partir de 1º de janeiro de 2027, 10,4, ainda sem cobrança até 28 de fevereiro. A alíquota cheia continua no campo mesmo quando há redução.</li>"
 "<li><b>cClassTrib:</b> os três primeiros números repetem o CST.</li><li><b>IBS em 2026:</b> 0,1 no campo do estado e zero no do município.</li></ul>"
 "<p>Na NFS-e nacional, quem emite informa o CST, o cClassTrib e o código da operação (cIndOp), e o sistema calcula os valores. Por isso, em serviço, o erro quase sempre está no código escolhido.</p>")

def alug():
    al = .105 * .3
    pf = 9000 * .275 - 908.73
    cbs = 3 * (3000 - 600) * al
    ir = 9000 * (.32 * .15 + .32 * .09)
    c = lambda v: "R$ " + f"{v:,.2f}".replace(",", "x").replace(".", ",").replace("x", ".")
    quatro = 4 * (6000 - 600) * al
    return ("<h2>Exemplo: três imóveis alugados</h2><p>Família com três apartamentos alugados para moradia, a R$ 3.000 cada um: R$ 9.000 por mês e R$ 108 mil por ano. Compare o imposto mensal a partir de março de 2027:</p>"
            + tab(("", "Pessoa física", "Holding no lucro presumido"), [
              ("CBS e IBS", "Não paga: são três imóveis e a receita fica abaixo do limite", f"3 × (3.000 − 600) × 3,15% = {c(cbs)}"),
              ("Imposto de renda e CSLL", f"9.000 × 27,5% − 908,73 = {c(pf)}", f"9.000 × 7,68% = {c(ir)}"),
              ("<b>Total por mês</b>", f"<b>{c(pf)}</b>", f"<b>{c(cbs + ir)}</b>")]).replace('<th scope="col"></th>', '<th scope="col" aria-label="Item"></th>')
            + f"<p>A holding economiza {c(pf - cbs - ir)} por mês, antes do contador, do ITBI, do cartório e da declaração da empresa. Se esses custos somam R$ 700 por mês, a economia some. A conta da pessoa física não inclui deduções nem outras rendas, que mudam o resultado.</p>"
            f"<h3>E se houver um quarto imóvel?</h3><p>Com quatro apartamentos a R$ 6.000, a receita vai a R$ 288 mil por ano. A pessoa física passa os dois limites, de mais de três imóveis e mais de R$ 240 mil corrigidos pelo IPCA, e vira contribuinte no ano seguinte: 4 × (6.000 − 600) × 3,15% = {c(quatro)} por mês de CBS e IBS, além do imposto de renda. "
            "Se a receita do próprio ano passar do limite em mais de 20%, a cobrança começa no mesmo ano (art. 251, § 2º). Nesse ponto, vale refazer a comparação com a <a href=\"" + SITE + "/artigos/holding-familiar-o-que-e-como-funciona/\">holding familiar</a>.</p>")


PARECER = ('<h2 id="exemplo-contratos">Segundo exemplo: contratos</h2><p>O mesmo formato serve para temas fora dos tributos. Este parecer também é fictício.</p><div class="doc">'
 "<h2>Parecer: Empresa Modelo Manutenção Ltda. (fictícia)</h2><p><b>Perfil informado na triagem e na reunião:</b> manutenção de ar-condicionado para comércio e condomínios, Simples Nacional, faturamento mensal de R$ 180 mil, 42 contratos ativos e 14 empregados. Procurou a consultoria depois de um cliente cancelar com três meses de atraso e outro cobrar o prejuízo de um vazamento.</p>"
 '<h3>1. Necessidades parametrizadas</h3><div class="tblw"><table><tr><th>Tema</th><th>Situação encontrada</th><th>Efeito esperado</th><th>Urgência</th></tr>'
 "<tr><td>Cobrança</td><td>31 dos 42 contratos não têm multa nem juros. Atraso médio de 38 dias.</td><td>R$ 54 mil vencidos sem encargo definido.</td><td>Alta</td></tr>"
 "<tr><td>Responsabilidade</td><td>Nenhum contrato limita a indenização ou descreve o que está fora do serviço.</td><td>Um vazamento pode custar mais do que o contrato rende em um ano.</td><td>Alta</td></tr>"
 "<tr><td>Rescisão</td><td>Aviso prévio só em 9 contratos.</td><td>Perda de receita sem tempo de realocar a equipe.</td><td>Média</td></tr>"
 "<tr><td>Reajuste</td><td>Índice previsto, mas não aplicado há dois anos em 17 contratos.</td><td>Margem menor a cada dissídio.</td><td>Média</td></tr></table></div>"
 "<h3>2. Soluções possíveis</h3><ul><li><b>Contratos:</b> (a) modelo único para os novos e aditivo para os 12 maiores; ou (b) troca de todos na renovação, em até 12 meses.</li>"
 "<li><b>Cobrança:</b> calendário de cobrança com data para mensagem, notificação e protesto, e suspensão do atendimento depois de 30 dias, com aviso.</li>"
 "<li><b>Risco:</b> limite de indenização igual ao valor anual do contrato para danos entre empresas, relatório com fotos a cada visita e seguro de responsabilidade civil.</li></ul>"
 "<h3>3. Medidas por prioridade</h3><ol><li>Notificar os clientes com mais de 15 dias de atraso (primeira semana).</li><li>Adotar o modelo novo em toda proposta (até 15 dias).</li><li>Assinar aditivo com os 12 contratos maiores, que somam 68% da receita (até 60 dias).</li><li>Cotar o seguro com três corretoras (até 45 dias).</li><li>Aplicar o reajuste em atraso daqui para a frente, com aviso de 30 dias (próximo vencimento).</li></ol>"
 '<h3>4. Quanto vale cada medida</h3><div class="tblw"><table><tr><th>Medida</th><th>Conta</th><th>Valor</th></tr>'
 "<tr><td>Reajuste daqui para a frente</td><td>17 contratos, R$ 61 mil por mês × 4,5%</td><td>R$ 2.745 por mês</td></tr>"
 "<tr><td>Multa e juros nos contratos novos</td><td>R$ 54 mil vencidos × (10% + 1% ao mês, por 38 dias)</td><td>R$ 6.084</td></tr>"
 "<tr><td>Atraso médio de 38 para 15 dias</td><td>R$ 180 mil ÷ 30 × 23 dias</td><td>R$ 138 mil a mais no caixa</td></tr></table></div>"
 "<p>Comece pela cobrança, que não custa nada e pode trazer dinheiro já neste mês. O contrato novo vem em seguida, para o atraso não se repetir.</p><p><i>Base legal consultada: Código Civil, arts. 389, 406, 408 a 416, 473 e 944. O limite de indenização não vale para o consumidor pessoa física (CDC, arts. 25 e 51). Os números são da empresa fictícia.</i></p></div>")


A = "artigos/{}/index.html".format
BLOCOS = [  # página, nome, âncora (o bloco entra antes dela), conteúdo, usa script
 (A("financiamento-ou-capital-de-giro-custo-total"), "cet", '<h2 id="checklist-de-decisao">', CET, True),
 (A("reforma-tributaria-simples-nacional-o-que-muda"), "das", '<h2 id="checklist-para-o-simples">', DAS, True),
 (A("planejamento-tributario-2027-empresas"), "regimes", '<h2 id="calendario-das-escolhas-de-2027">', regimes(), False),
 (A("como-precificar-com-cbs-e-ibs"), "planilha", '<h2 id="resumo-pratico">',
  baixar("/baixar/planilha-preco-cbs-ibs.xlsx", "Planilha de preço com CBS e IBS (Excel)", "Já com as fórmulas de 2027 e três exemplos. Abre também no Google Planilhas."), False),
 (A("como-precificar-com-cbs-e-ibs"), "base", '<h2 id="passo-1-separe-preco-liquido-e-tributo">',
  "<h3>E o ICMS e o ISS que estão dentro do preço?</h3><p>Até 2032, eles não entram na base da CBS e do IBS (art. 12, § 2º, V, da LC 214/2025). No serviço do exemplo, com ISS de 5%, saem R$ 481,75 da conta: a base cai de R$ 9.635,00 para R$ 9.153,25, o tributo de R$ 1.011,68 para R$ 961,09, "
  "e a nota fica em R$ 10.596,09. Os exemplos deste guia usam a conta simples, sem ICMS e ISS; a planilha para baixar já faz o desconto.</p>", False),
 (A("contratos-longo-prazo-reforma-tributaria-clausulas"), "aditivo", '<h2 id="contratos-que-merecem-prioridade">',
  baixar("/baixar/modelo-aditivo-cbs-ibs.docx", "Modelo de aditivo de CBS e IBS (Word)", "Oito cláusulas, com opção para cliente que toma crédito e para cliente que não toma."), False),
 (A("cbs-e-ibs-2026-ano-de-teste"), "corrige", '<h2 id="o-que-vem-em-2027">', CORRIGE, False),
 (A("cbs-e-ibs-na-nota-fiscal-campos-cst"), "xml", '<h2 id="como-se-preparar">', XML, False),
 (A("reforma-tributaria-aluguel-venda-imoveis"), "tres", '<h2 id="venda-construcao-e-incorporacao">', alug(), False),
 ("exemplo-de-parecer/index.html", "contratos", "<p>Quer um parecer para a sua empresa?", PARECER, False),
]


def minutos(t):
    m = t[t.index("<main"):t.index("</main>")]
    m = re.sub(r'<(script|style|aside)\b.*?</\1>', "", m, flags=re.S)
    m = re.sub(r'<section class="(rel|src)">.*?</section>', "", m, flags=re.S)
    return max(2, round(len(re.sub(r"<[^>]+>", " ", m).split()) / 200))


def main():
    paginas, scripts = {}, set()
    for rel, nome, anc, corpo, js in BLOCOS:
        t = paginas.get(rel) or (ROOT / rel).read_text(encoding="utf-8")
        ini, fim = f"<!--r13:{nome}-->", f"<!--/r13:{nome}-->"
        bloco = ini + re.sub(r"<h2>(.*?)</h2>", lambda m: f'<h2 id="{ancora(m[1])}">{m[1]}</h2>', corpo) + fim
        t = re.sub(re.escape(ini) + ".*?" + re.escape(fim), "", t, flags=re.S)
        i = posicao(t, anc)
        assert i >= 0, (rel, anc)
        paginas[rel] = t[:i] + bloco + t[i:]
        if js:
            scripts.add(rel)
    sm = ROOT / "sitemap.xml"
    s = sm.read_text(encoding="utf-8")
    for rel, t in paginas.items():
        t = re.sub(r'<link rel="stylesheet" href="/assets/r13\.css[^>]*>|<script src="/assets/r13\.js[^>]*></script>', "", t)
        t = t.replace("</head>", CSS + (JS if rel in scripts else "") + "</head>", 1)
        t = re.sub(r"\d+ min de leitura", f"{minutos(t)} min de leitura", t, count=1)
        (ROOT / rel).write_text(t, encoding="utf-8")
        s = re.sub(rf"(<loc>{re.escape(SITE + '/' + rel[:-10])}</loc>\s*<lastmod>)([\d-]+)", lambda m: m[1] + max(m[2], HOJE), s)
    sm.write_text(s, encoding="utf-8")
    p = ROOT / "simulador-cbs-ibs/index.html"
    t = p.read_text(encoding="utf-8")
    a = "O simulador não inclui ICMS, ISS, IPI, Imposto Seletivo, regimes específicos nem o cálculo do DAS."
    b = a[:-1] + f': para o Simples, use a <a href="{SITE}/artigos/reforma-tributaria-simples-nacional-o-que-muda/#calculadora-das-ou-cbs-e-ibs-por-fora">calculadora de DAS ou CBS e IBS por fora</a>.'
    if b not in t:
        assert a in t
        p.write_text(t.replace(a, b, 1), encoding="utf-8")
    print(len(paginas), "páginas com blocos da rodada 13")


def posicao(t, anc):
    """Onde começa a âncora. O id dos títulos só entra no round11: sem ele, compara pelo texto do h2."""
    if t.count(anc) == 1:
        return t.index(anc)
    alvo = re.search(r'id="([^"]+)"', anc)
    for m in re.finditer(r"<h2[^>]*>(.*?)</h2>", t, re.S) if alvo else ():
        if ancora(re.sub(r"<[^>]+>", "", m[1])) == alvo[1]:
            return m.start()
    return -1


def ancora(s):
    import unicodedata
    s = unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


if __name__ == "__main__":
    main()
