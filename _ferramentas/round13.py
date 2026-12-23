#!/usr/bin/env python3
"""Rodada 13: calculadoras, arquivos para baixar e exemplos nos artigos antigos.
Uso: python3 _ferramentas/round13.py .   (depois de artigos_empresa e antes do round9; idempotente)
Cada bloco fica entre <!--r13:nome--> e <!--/r13:nome-->; mudar o texto aqui e rodar de novo troca o bloco.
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
            "<li><b>A folha decide.</b> No Simples, a parte patronal do INSS está dentro do DAS. Fora dele, custa R$ 9.730 por mês neste exemplo.</li></ul>"
            "<p>Os números são hipotéticos e mostram o método. Troque receita, folha, margem e tipo de cliente antes de decidir.</p>")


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
        assert t.count(anc) == 1, (rel, anc)
        paginas[rel] = t.replace(anc, bloco + anc)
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
    print(len(paginas), "artigos com blocos da rodada 13")


def ancora(s):
    import unicodedata
    s = unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


if __name__ == "__main__":
    main()
