#!/usr/bin/env python3
"""Ferramentas do empresário: /calculadora-custo-funcionario/ e /calendario-empresarial-2027/ (com arquivo .ics em /baixar/).
Uso: python3 _ferramentas/ferramentas_empresa.py .   (depois do parceiros e antes do round6; idempotente)
A conta da calculadora fica em assets/r13.js (função clt) e é repetida aqui em custo(), para a tabela de exemplo.
As datas do calendário saem de regras (dia útil, antecipa ou prorroga). Mudou um prazo na norma: mude aqui e rode de novo.
"""
import datetime as dt
import hashlib
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import round5 as r5  # noqa: E402

ROOT, SITE, esc, wa = r5.ROOT, r5.SITE, r5.esc, r5.wa
CUSTO, CAL = f"{SITE}/calculadora-custo-funcionario/", f"{SITE}/calendario-empresarial-2027/"
ICS = "/baixar/calendario-empresarial-2027.ics"
ANO = 2027
CONFERIDO = "23/12/2026"
MESES = "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split()
SEM = "seg ter qua qui sex sáb dom".split()
V = {x: hashlib.sha1((ROOT / f"assets/{x}").read_bytes()).hexdigest()[:8] for x in ("r13.css", "r13.js")}


def botao(msg, txt="Fale conosco"):
    return f'<a class="btn" href="{wa(msg)}" target="_blank" rel="noopener">{txt}</a>'


def fontes(xs):
    return '<h2>Fontes</h2><ul class="fontes">' + "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{esc(t)}</a></li>' for t, u in xs) + "</ul>"


def tabela(cab, linhas):
    return "<table><thead><tr>" + "".join(f'<th scope="col">{c}</th>' for c in cab) + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in x) + "</tr>" for x in linhas) + "</tbody></table>"


def grava(slug, title, desc, nome, faq, body, img, extra_head="", extra_ld=()):
    url = f"{SITE}/{slug}/"
    ld = {"@context": "https://schema.org", "@graph": [
        r5.ORG,
        {"@type": "WebPage", "@id": url, "url": url, "name": title, "description": desc, "inLanguage": "pt-BR", "about": {"@id": f"{SITE}/#org"}, "dateModified": r5.HOJE},
        *extra_ld, r5.crumbs_ld(("Início", f"{SITE}/"), ("Serviços", f"{SITE}/servicos/"), (nome, url)), r5.faq_ld(faq)]}
    crumbs = f'<nav class="crumbs"><a href="{SITE}/">Início</a> › <a href="{SITE}/servicos/">Serviços</a> › {nome}</nav>'
    h = r5.head(title, desc, url, f"{SITE}/img/capas/{img}.jpg", "website", ld).replace("</head>", extra_head + "</head>", 1)
    r5.write(f"{slug}/index.html", h + f"<main>{crumbs}{body}</main>" + r5.FOOTER)


# ---------- calculadora ----------
def reais(v):
    return "R$\u00a0" + f"{v:,.2f}".replace(",", "x").replace(".", ",").replace("x", ".")


def custo(sal, regime, rat=2.0, fap=1.0, terc=5.8, multa=True):
    """Média mensal em 12 meses: salário, 13º, terço de férias, encargos sobre os três e reserva para a multa do FGTS."""
    base = sal * (1 + 1 / 12 + 1 / 36)
    al = 8 + (20 + rat * fap if regime != "s" else 0) + (terc if regime == "p" else 0) + (3.2 if multa else 0)
    return base * (1 + al / 100)


def redondo(v):
    return reais(round(v))[:-3]


def campo(rot, nome, val, nota=""):
    return f'<label>{rot}<input name="{nome}" type="number" inputmode="decimal" min="0" step="any" value="{val}">' + (f"<small>{nota}</small>" if nota else "") + "</label>"


def escolha(rot, nome, ops, nota=""):
    return f'<label>{rot}<select name="{nome}">' + "".join(f'<option value="{v}"{" selected" if s else ""}>{t}</option>' for v, t, s in ops) + "</select>" + (f"<small>{nota}</small>" if nota else "") + "</label>"


def pg_custo():
    title = "Calculadora: quanto custa um funcionário em 2027"
    desc = "Calcule o custo mensal de um funcionário CLT no Simples, no Lucro Presumido e no Lucro Real: salário, INSS, FGTS, 13º, férias, benefícios e reserva para rescisão."
    msg = "Olá! Usei a calculadora de custo de um funcionário e quero falar sobre a contratação na minha empresa."
    s, iv, p = (custo(2500, r) for r in ("s", "iv", "p"))
    pct = lambda v: f"{(v / 2500 - 1) * 100:.1f}".replace(".", ",") + "%"
    faq = [
        ("Quanto custa um funcionário que ganha R$ 2.500?", f"Sem contar benefícios, cerca de {redondo(s)} por mês no Simples Nacional (Anexos I, II, III e V) e {redondo(p)} no Lucro Presumido ou Real, com risco médio e a reserva para a multa do FGTS. É a média de 12 meses."),
        ("Empresa do Simples paga INSS patronal?", "Nos Anexos I, II, III e V, a contribuição da empresa já está dentro do DAS. No Anexo IV, que inclui construção, vigilância, limpeza e serviços advocatícios, ela é paga à parte, sobre a folha."),
        ("O INSS e o imposto de renda do funcionário entram na conta?", "Não. Eles são descontados do salário bruto, que já está no cálculo. A empresa retém e recolhe, mas o valor sai do que o funcionário receberia."),
        ("Por que a calculadora soma só um terço das férias?", "Porque o salário do mês de férias já está entre os 12 salários do ano. O acréscimo é o terço. Se você precisar contratar alguém para cobrir a ausência, some o custo dessa pessoa."),
        ("Minha empresa paga contribuição sobre a receita bruta. A conta muda?", "Muda. Em 2027, os setores que ainda estão na desoneração pagam 40% da alíquota sobre a receita e 75% da contribuição sobre a folha. A calculadora não faz essa combinação. Envie os seus números e fazemos a conta com você."),
        ("Qual é o salário mínimo de 2027?", f"R$ 1.743, valor confirmado pelo governo em 18/12/2026. Em {CONFERIDO}, não encontramos o decreto publicado. Confira também o piso da categoria na convenção coletiva, que pode ser maior."),
    ]
    form = ('<form class="calc" data-calc="clt" aria-label="Calculadora de custo de um funcionário"><div class="g">'
            + campo("Salário bruto por mês (R$)", "sal", 2500)
            + escolha("Regime da empresa", "reg", [("s", "Simples: Anexos I, II, III ou V", 1), ("iv", "Simples: Anexo IV", 0), ("p", "Lucro Presumido ou Real", 0)])
            + escolha("Risco da atividade (RAT)", "rat", [("1", "Leve: 1%", 0), ("2", "Médio: 2%", 1), ("3", "Grave: 3%", 0)], "Conta só no Anexo IV e no Lucro Presumido ou Real.")
            + campo("FAP da empresa", "fap", 1, "De 0,5 a 2. Sem o número, deixe 1.")
            + campo("Contribuição a terceiros (%)", "ter", "5.8", "5,8% na indústria e no comércio em geral. Conta só no Lucro Presumido ou Real.")
            + campo("Vale-transporte por mês (R$)", "vt", 0, "Valor cheio. Descontamos os 6% do salário que o funcionário paga.")
            + campo("Alimentação ou refeição por mês (R$)", "vr", 0)
            + campo("Outros custos por mês (R$)", "out", 0, "Plano de saúde, uniforme, exames, curso.")
            + escolha("Reserva para a multa do FGTS", "mul", [("1", "Incluir", 1), ("0", "Não incluir", 0)], "40% dos depósitos, em caso de dispensa sem justa causa.")
            + campo("Margem de contribuição da empresa (%)", "mar", 30, "Do que você vende, quanto sobra depois dos custos variáveis.")
            + '</div><div class="r" aria-live="polite"></div></form>')
    body = (
        "<h1>Quanto custa um funcionário para a sua empresa</h1>"
        f'<p class="lead">Um salário de R$ 2.500 custa cerca de {redondo(s)} por mês no Simples e {redondo(p)} no Lucro Presumido, antes dos benefícios. Troque os números pelos da sua empresa e veja também quanto é preciso vender para pagar a contratação.</p>'
        + form +
        f'<div class="cta"><p>Vai contratar ou reduzir a equipe? Envie os números e analisamos com você o contrato, o regime de imposto e o efeito no caixa. A primeira reunião, de 50 minutos, não tem custo.</p>{botao(msg)}</div>'
        "<h2>O regime de imposto muda o custo</h2>"
        "<p>O mesmo salário de R$ 2.500, com risco médio, FAP 1, contribuição a terceiros de 5,8%, reserva para a multa do FGTS e nenhum benefício:</p>"
        + tabela(["Regime", "Custo médio por mês", "Acima do salário"], [["Simples: Anexos I, II, III e V", reais(s), pct(s)], ["Simples: Anexo IV", reais(iv), pct(iv)], ["Lucro Presumido ou Real", reais(p), pct(p)]])
        + "<p>No Simples, a diferença aparece em outro lugar: a contribuição da empresa está embutida no DAS e é paga conforme o faturamento, com ou sem funcionários. Por isso, a comparação entre regimes precisa olhar a folha e o imposto juntos.</p>"
        f'<p>Para prestadores de serviços, a folha também pode mudar o anexo. Quando ela chega a 28% da receita de 12 meses, algumas atividades passam do Anexo V para o III. Veja <a href="{SITE}/artigos/planejamento-tributario-2027-empresas/">como comparar os regimes em 2027</a>.</p>'
        "<h2>O que entra na conta</h2>"
        + tabela(["Item", "Quanto", "Quem paga"], [
            ["FGTS", "8% da remuneração", "Todas as empresas"],
            ["INSS da empresa", "20% da folha", "Anexo IV, Lucro Presumido e Lucro Real"],
            ["RAT, multiplicado pelo FAP", "1%, 2% ou 3%", "Anexo IV, Lucro Presumido e Lucro Real"],
            ["Terceiros (Sesc, Senac, Sesi, Senai, Sebrae, Incra e salário-educação)", "5,8% no caso geral", "Lucro Presumido e Lucro Real"],
            ["13º salário", "1/12 do salário por mês", "Todas as empresas"],
            ["Terço de férias", "1/36 do salário por mês", "Todas as empresas"],
            ["Reserva para a multa do FGTS", "3,2% da remuneração", "Só se houver dispensa sem justa causa"]])
        + "<p>Os encargos também incidem sobre o 13º e o terço de férias, e a calculadora já faz isso. O percentual de terceiros varia com a atividade: escolas, por exemplo, pagam 4,5%.</p>"
        "<h2>O que fica fora</h2><p>Horas extras, adicionais, comissões e aviso-prévio indenizado dependem do contrato e da jornada. A convenção coletiva da categoria pode criar outros custos, como seguro de vida e cesta básica. Antes de contratar, leia a convenção do seu município.</p>"
        "<h2>Vale mais contratar um prestador?</h2>"
        f'<p>O prestador emite nota e não gera 13º nem FGTS. Mas, se ele cumpre horário, recebe ordens e trabalha só para você, a Justiça do Trabalho pode reconhecer o vínculo e cobrar tudo o que não foi pago. O <a href="{SITE}/areas-de-atuacao/trabalhista-preventivo/">trabalho preventivo</a> serve para escolher o formato antes de assinar.</p>'
        + r5.faq_html(faq)
        + f'<p>Veja também as <a href="{CAL}">datas de folha, 13º e impostos no calendário empresarial de 2027</a>.</p>'
        + fontes([
            ("Lei 8.212/1991, art. 22: INSS da empresa e RAT (Planalto)", "https://www.planalto.gov.br/ccivil_03/leis/l8212compilado.htm"),
            ("Lei 8.036/1990, arts. 15 e 18: FGTS e multa de 40% (Planalto)", "https://www.planalto.gov.br/ccivil_03/leis/l8036consol.htm"),
            ("Lei Complementar 123/2006, arts. 13 e 18: Simples e Anexo IV (Planalto)", "https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm"),
            ("IN RFB 2.321/2026: contribuição a terceiros por atividade (LegisWeb)", "https://www.legisweb.com.br/legislacao/?id=494154"),
            ("Salário mínimo de 2027 (Correio da Manhã, 18/12/2026)", "https://www.correiodamanha.com.br/economia/2026/12/344780-governo-confirma-salario-minimo-de-rs-1-743-para-2027-decreto-deve-ser-assinado-antes-do-natal.html"),
            ("Desoneração da folha em 2027 (Jurídico Certo)", "https://juridicocerto.com/p/thiago-reis2/artigos/desoneracao-da-folha-em-2027-como-fica-o-calculo-para-empresas-de-software-e-ti-8218")])
        + f'<p class="meta">Regras conferidas em {CONFERIDO}. O resultado é uma estimativa e não substitui o cálculo da folha feito pelo seu contador.</p>'
        f'<div class="cta"><h2>Antes de contratar, faça a conta inteira</h2><p>Conte quantas pessoas você quer contratar e qual é o regime da empresa. Respondemos pelo WhatsApp.</p>{botao(msg)}</div>')
    grava("calculadora-custo-funcionario", title, desc, "Calculadora de custo de um funcionário", faq, body, "calculadora-custo-funcionario",
          f'<link rel="stylesheet" href="/assets/r13.css?v={V["r13.css"]}"><script src="/assets/r13.js?v={V["r13.js"]}" defer></script>',
          [{"@type": "WebApplication", "name": "Calculadora de custo de um funcionário", "url": CUSTO, "applicationCategory": "BusinessApplication", "operatingSystem": "Web", "inLanguage": "pt-BR", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "BRL"}, "provider": {"@id": f"{SITE}/#org"}}])


# ---------- calendário ----------
D = lambda m, d, a=ANO: dt.date(a, m, d)
UM = dt.timedelta(days=1)
PASCOA = D(3, 28)
FERIADOS = {D(1, 1): "Confraternização Universal", PASCOA - 2 * UM: "Paixão de Cristo", D(4, 21): "Tiradentes", D(5, 1): "Dia do Trabalho", D(9, 7): "Independência do Brasil", D(10, 12): "Nossa Senhora Aparecida",
            D(11, 2): "Finados", D(11, 15): "Proclamação da República", D(11, 20): "Consciência Negra", D(12, 25): "Natal"}
# sem expediente bancário, embora não sejam feriados nacionais por lei; 31/12 não tem atendimento nos bancos
SEM_BANCO = {PASCOA - 48 * UM, PASCOA - 47 * UM, PASCOA + 60 * UM, D(12, 31)}


def util(d):
    return d.weekday() < 5 and d not in FERIADOS and d not in SEM_BANCO


def anda(d, passo):
    while not util(d):
        d += passo * UM
    return d


def ultimo(m):
    return anda((D(m + 1, 1) if m < 12 else D(1, 1, ANO + 1)) - UM, -1)


def enesimo(m, n, sabado=False):
    d, c = D(m, 1), 0
    while True:
        c += (d.weekday() < 6 and d not in FERIADOS) if sabado else util(d)
        if c == n:
            return d
        d += UM


CATS = [("imposto", "Impostos"), ("equipe", "Equipe"), ("societario", "Sócios e declarações"), ("reforma", "Reforma e Simples"), ("economia", "Juros"), ("comercio", "Comércio"), ("feriado", "Feriados")]


LIVRES = ("feriado", "comercio", "economia")  # sem aviso na agenda


def eventos():
    e = []
    add = lambda d, c, t, n="": e.append((d, c, t, n))
    for m in range(1, 13):
        ant = MESES[m - 2]
        d5 = enesimo(m, 5, True)
        add(d5, "equipe", f"Salários de {ant}: último dia para pagar", "Quinto dia útil, contando o sábado." + (" Cai em um sábado: programe o pagamento para sexta." if d5.weekday() == 5 else ""))
        add(anda(D(m, 15), 1), "imposto", f"EFD-Reinf de {ant}", "Retenções informadas pela empresa.")
        add(anda(D(m, 20), -1), "equipe", f"FGTS e INSS da folha de {ant}", "Vence no mesmo dia o imposto de renda retido na fonte.")
        add(anda(D(m, 20), 1), "imposto", f"DAS do Simples e do MEI de {ant}", "")
        add(ultimo(m), "imposto", f"DCTFWeb de {ant}", "Vence no mesmo dia o IRPJ e a CSLL de quem paga por estimativa mensal.")
    for m, tri in ((1, "4º trimestre de 2026"), (4, "1º trimestre"), (7, "2º trimestre"), (10, "3º trimestre")):
        add(ultimo(m), "imposto", f"IRPJ e CSLL do {tri}: quota única ou primeira quota", "Lucro Presumido e Lucro Real trimestral.")
    for m in (1, 2, 3):
        add(anda(D(m, 25), -1), "imposto", f"PIS e Cofins de {MESES[m - 2]}", "Último pagamento antes da CBS." if m == 3 else "")
    for m in (1, 2, 3, 4):
        add(enesimo(m, 10), "imposto", f"EFD-Contribuições de {MESES[m - 3]}", "")
    # CBS e IBS no regime regular: Ato Conjunto RFB/CGIBS 15/2026 (março a outubro); novembro volta à regra geral
    for m in range(3, 12):
        add(ultimo(m + 1), "reforma", ("CBS e IBS de " if m > 3 else "CBS de ") + MESES[m - 1] + (": valor estimado" if m < 11 else ""), "Empresas no regime regular.")
        if m < 11:
            add(ultimo(m + 2) if m < 6 else anda(D(m + 2, 15), -1), "reforma", ("CBS e IBS de " if m > 3 else "CBS de ") + MESES[m - 1] + ": saldo", "Diferença entre o valor estimado e o apurado.")
    add(ultimo(4), "reforma", "IBS de março", "Empresas no regime regular.")
    add(D(1, 29), "reforma", "Fim do prazo do edital da PGFN para negociar dívida ativa", "Edital PGDAU 6/2026, até as 19h.")
    add(D(2, 28), "reforma", "Último dia do PIS e da Cofins", "Feche preço, sistema e contratos para a virada.")
    add(D(3, 1), "reforma", "Começa a cobrança da CBS", "Data do acordo homologado no STF em 21/12/2026. Falta a confirmação do plenário.")
    add(D(3, 1), "reforma", "Simples: abre a opção por CBS e IBS fora do DAS", "Vale para o segundo semestre de 2027.")
    add(D(3, 31), "reforma", "Simples: último dia da opção por CBS e IBS fora do DAS", "Vale a partir de 1º de julho.")
    add(D(9, 1), "reforma", "Simples: abre a opção por CBS e IBS fora do DAS para 2028", "Vale para o primeiro semestre de 2028.")
    add(D(9, 30), "reforma", "Simples: último dia da opção por CBS e IBS fora do DAS para 2028", "")
    add(ultimo(2), "societario", "Informe de rendimentos: entrega a funcionários e sócios", "")
    add(ultimo(2), "societario", "Dimob e Dmed", "Imobiliárias, construtoras e serviços de saúde.")
    add(D(3, 31), "societario", "Defis de 2026", "Declaração anual das empresas do Simples.")
    add(ultimo(3), "societario", "Ajuste anual do IRPJ e da CSLL de 2026", "Lucro Real anual.")
    add(D(4, 30), "societario", "Aprovação das contas de 2026 pelos sócios", "Até quatro meses depois do fim do exercício, com ata.")
    add(D(5, 31), "societario", "Declaração anual do MEI", "")
    add(ultimo(6), "societario", "ECD de 2026", "Escrituração contábil digital.")
    add(ultimo(7), "societario", "ECF de 2026", "Escrituração contábil fiscal.")
    add(D(11, 30), "equipe", "13º salário: último dia da primeira parcela", "")
    add(D(12, 20), "equipe", "13º salário: último dia da segunda parcela", "Vence no mesmo dia o INSS do 13º.")
    for a, b in ((D(1, 26), D(1, 27)), (D(3, 16), D(3, 17)), (D(4, 27), D(4, 28)), (D(6, 15), D(6, 16)), (D(8, 3), D(8, 4)), (D(9, 21), D(9, 22)), (D(10, 26), D(10, 27)), (D(12, 7), D(12, 8))):
        add(b, "economia", "Copom decide a taxa Selic", f"Reunião de {a.day} e {b.day}/{b.month:02d}. A decisão sai no fim da tarde.")
    dom = lambda m, n: [x for x in (D(m, i) for i in range(1, 29)) if x.weekday() == 6][n - 1]
    bf = [x for x in (D(11, i) for i in range(1, 31)) if x.weekday() == 3][3] + UM
    for d, t in ((D(3, 15), "Dia do Consumidor"), (PASCOA, "Páscoa"), (dom(5, 2), "Dia das Mães"), (D(6, 12), "Dia dos Namorados"), (dom(8, 2), "Dia dos Pais"), (D(10, 12), "Dia das Crianças"), (bf, "Black Friday"), (bf + 3 * UM, "Cyber Monday")):
        add(d, "comercio", t, "")
    for d, t in FERIADOS.items():
        add(d, "feriado", t, "Feriado nacional.")
    for d, t in ((PASCOA - 48 * UM, "Carnaval (segunda-feira)"), (PASCOA - 47 * UM, "Carnaval (terça-feira)"), (PASCOA + 60 * UM, "Corpus Christi")):
        add(d, "feriado", t, "Não é feriado nacional. Confira a lei da sua cidade e a convenção coletiva.")
    ordem = [c for c, _ in CATS]
    return sorted(e, key=lambda x: (x[0], ordem.index(x[1]), x[2]))


def ics(ev):
    def dobra(s):
        out, b = [], s.encode()
        while len(b) > 73:
            k = 73
            while b[k] & 0xC0 == 0x80:
                k -= 1
            out.append(b[:k].decode())
            b = b" " + b[k:]
        return "\r\n".join(out + [b.decode()])

    lim = lambda s: s.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,")
    nome = dict(CATS)
    ls = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Soleo Consultoria Empresarial//Calendario 2027//PT", "CALSCALE:GREGORIAN", "METHOD:PUBLISH", "X-WR-CALNAME:Calendário empresarial 2027"]
    for d, c, t, n in ev:
        uid = hashlib.sha1(f"{c}|{t}|{d.month if c == 'economia' else 0}".encode()).hexdigest()[:16]
        ls += ["BEGIN:VEVENT", f"UID:{uid}-{ANO}@soleoconsultoria.com.br", "DTSTAMP:20261223T120000Z", f"DTSTART;VALUE=DATE:{d:%Y%m%d}", f"DTEND;VALUE=DATE:{d + UM:%Y%m%d}",
               "SUMMARY:" + lim(t), "DESCRIPTION:" + lim((n + " " if n else "") + ("" if c in LIVRES else "Confirme a data com o seu contador. ") + CAL), "CATEGORIES:" + lim(nome[c]), "TRANSP:TRANSPARENT"]
        if c not in LIVRES:
            ls += ["BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:" + lim(t), "TRIGGER:-P2D", "END:VALARM"]
        ls.append("END:VEVENT")
    (ROOT / ICS.strip("/")).write_bytes(("\r\n".join(dobra(x) for x in ls + ["END:VCALENDAR"]) + "\r\n").encode())


CSS_CAL = """<style id="cal27">
.fc{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0}.fc button{font:inherit;font-size:14px;font-weight:600;min-height:44px;padding:8px 14px;border:1px solid #6b7280;border-radius:999px;background:#fff;color:#0b1d40;cursor:pointer}
.fc button[aria-pressed=true]{background:#0b1d40;color:#fff;border-color:#0b1d40}.fc button:focus-visible{outline:3px solid #86662c;outline-offset:2px}
.mc{display:flex;flex-wrap:wrap;gap:4px 14px;margin:0 0 18px}.mc a{padding:8px 0;font-size:15px}
ul.dt27{list-style:none;padding:0;margin:0 0 26px}.dt27 li{display:grid;grid-template-columns:76px 1fr;gap:14px;padding:12px 0;border-bottom:1px solid #cbd5e1;margin:0;text-align:left}
.dt27 li[hidden]{display:none}.dt27 time{font-weight:700;color:#0b1d40;line-height:1.3}.dt27 time small{display:block;font-weight:400;color:#4b5563;font-size:13px}
.dt27 b{display:block;color:#0b1d40}.dt27 span{display:block;font-size:14px;color:#4b5563}.dt27 .ct{font-size:13px;font-weight:600;color:#86662c}
.px27{background:#fbf7ec;border-left:4px solid #c89f54;border-radius:6px;padding:14px 18px;margin:20px 0}.px27 h2{margin-top:0;font-size:20px}.px27 ul{margin:0}.px27 li:last-child{border:0}
@media print{header,footer,.fc,.mc,.px27,.cta,.faq,aside{display:none!important}.dt27 li{padding:4px 0;break-inside:avoid}}
</style>"""
JS_CAL = """<script>
(function(){var bs=[].slice.call(document.querySelectorAll('.fc button')),ls=[].slice.call(document.querySelectorAll('#datas li')),ms=[].slice.call(document.querySelectorAll('#datas section'));
bs.forEach(function(b){b.addEventListener('click',function(){var c=b.dataset.c;bs.forEach(function(x){x.setAttribute('aria-pressed',String(x===b))});
ls.forEach(function(l){l.hidden=!!c&&l.dataset.c!==c});ms.forEach(function(m){m.hidden=!m.querySelector('li:not([hidden])')});
if(window.gtag)gtag('event','calendario',{nome:c||'todas'})})});
var h=new Date(),k=h.getFullYear()+'-'+('0'+(h.getMonth()+1)).slice(-2)+'-'+('0'+h.getDate()).slice(-2),p=ls.filter(function(l){return l.dataset.d>=k}).slice(0,5);
if(p.length){var u=document.querySelector('.px27 ul');u.innerHTML='';p.forEach(function(l){u.appendChild(l.cloneNode(true))})}})();
</script>"""


def item(ev):
    d, c, t, n = ev
    return (f'<li data-c="{c}" data-d="{d}"><time datetime="{d}">{d.day:02d}/{d.month:02d}<small>{SEM[d.weekday()]}</small></time>'
            f'<div><b>{esc(t)}</b>' + (f"<span>{esc(n)}</span>" if n else "") + f'<span class="ct">{dict(CATS)[c]}</span></div></li>')


def pg_calendario():
    ev = eventos()
    ics(ev)
    title = "Calendário empresarial 2027: impostos, folha e feriados"
    desc = "Datas de 2027 para a empresa: DAS, FGTS, INSS, CBS, declarações, 13º, Copom, feriados e datas do comércio. Baixe grátis e receba os avisos na sua agenda."
    msg = "Olá! Vi o calendário empresarial de 2027 e quero organizar os prazos da minha empresa."
    uteis = sum(d.weekday() < 5 for d in FERIADOS)
    faq = [
        ("Qual é o vencimento do Simples Nacional em 2027?", "O DAS vence no dia 20 do mês seguinte. Quando o dia 20 não é útil, passa para o próximo dia útil: em 2027 isso acontece em fevereiro (22), março (22), junho (21) e novembro (22)."),
        ("O FGTS também passa para o próximo dia útil?", "Não. O FGTS e o INSS da folha são antecipados. Em fevereiro, março, junho e novembro de 2027, você paga antes do dia 20."),
        ("Quantos feriados nacionais há em 2027?", f"São {len(FERIADOS)}, dos quais {uteis} caem de segunda a sexta. Carnaval e Corpus Christi não são feriados nacionais, e a folga depende da lei do município, da convenção coletiva ou de acordo."),
        ("Quando vence a primeira CBS?", "Em 30 de abril de 2027, com o valor estimado de março. O saldo vence em 31 de maio. São as datas do Ato Conjunto RFB/CGIBS 15/2026, publicado antes do adiamento da cobrança para março, e podem ser ajustadas."),
        ("Como coloco as datas na minha agenda?", "Baixe o arquivo e abra no computador ou no celular. Ele funciona no Google Agenda, no Outlook e no calendário do iPhone. Os prazos de pagamento e entrega vêm com aviso dois dias antes."),
    ]
    baixar = (f'<div class="baixar"><p><b>Calendário empresarial 2027 para a sua agenda</b><small>Arquivo .ics com {len(ev)} datas, para Google Agenda, Outlook e iPhone.</small></p>'
              f'<a href="{ICS}" download data-ev="baixar" aria-label="Baixar o calendário empresarial 2027">Baixar grátis</a></div>')
    secoes = "".join(f'<section><h3 id="{MESES[m - 1]}">{MESES[m - 1].capitalize()}</h3><ul class="dt27">' + "".join(item(x) for x in ev if x[0].month == m) + "</ul></section>" for m in range(1, 13))
    body = (
        "<h1>Calendário empresarial de 2027</h1>"
        '<p class="lead">As datas de imposto, folha, declarações, juros, feriados e vendas em um só lugar. Baixe o arquivo e receba os avisos na sua agenda.</p>'
        + baixar +
        '<div class="px27"><h2>Próximas datas</h2><ul class="dt27">' + "".join(item(x) for x in ev[:5]) + "</ul></div>"
        "<h2>Três datas para planejar agora</h2>"
        f'<p><b>1º de março.</b> A CBS começa a ser cobrada, e o PIS e a Cofins terminam na véspera. Quem usa janeiro e fevereiro para rever preço e contratos chega à virada com a tabela pronta. Veja <a href="{SITE}/artigos/adiamento-reforma-tributaria-cbs-ibs-marco-2027/">o que já foi decidido sobre o adiamento</a>.</p>'
        "<p><b>31 de março.</b> Termina o prazo para a empresa do Simples escolher se recolhe CBS e IBS fora do DAS no segundo semestre. Para quem vende a outras empresas, essa escolha afeta o crédito do cliente.</p>"
        "<p><b>30 de abril.</b> É o prazo para os sócios aprovarem as contas de 2026. A ata registra o lucro e a forma de distribuição, e evita discussão mais tarde.</p>"
        f'<div class="cta"><p>Quer saber quais dessas datas valem para a sua empresa? Informe o regime e a atividade, e montamos a lista com você.</p>{botao(msg)}</div>'
        '<h2>Todas as datas, mês a mês</h2><div class="fc" role="group" aria-label="Filtrar as datas por assunto"><button type="button" data-c="" aria-pressed="true">Todas</button>'
        + "".join(f'<button type="button" data-c="{c}" aria-pressed="false">{t}</button>' for c, t in CATS) + "</div>"
        '<nav class="mc" aria-label="Ir para o mês">' + "".join(f'<a href="#{m}">{m.capitalize()}</a>' for m in MESES) + "</nav>"
        f'<div id="datas">{secoes}</div>'
        "<h2>O que ainda não tem data</h2>"
        f"<p>Em {CONFERIDO}, estas datas de 2027 ainda não haviam sido publicadas ou confirmadas:</p>"
        "<ul><li>Entrega da declaração do imposto de renda da pessoa física.</li><li>Entrega da declaração do ITR, para imóveis rurais.</li><li>Pontos facultativos federais, definidos por portaria.</li><li>Prazo para entrar no Simples em 2028. A opção para 2027 foi feita entre setembro e outubro de 2026.</li></ul>"
        "<h2>Como as datas foram calculadas</h2>"
        f"<p>A agenda tributária oficial de 2027 ainda não havia sido divulgada em {CONFERIDO}. Aplicamos as regras de cada norma ao calendário de 2027, considerando só feriados nacionais e dias sem expediente bancário. FGTS, INSS, imposto retido, PIS e Cofins são antecipados quando o vencimento não é dia útil. O DAS e a EFD-Reinf passam para o dia útil seguinte.</p>"
        "<p>ICMS, ISS, IPTU, IPVA e feriados locais mudam conforme o estado e o município, por isso ficaram fora. Confirme com o seu contador antes de pagar.</p>"
        + r5.faq_html(faq)
        + f'<p>Vai contratar em 2027? Calcule <a href="{CUSTO}">quanto custa um funcionário</a> no regime da sua empresa.</p>'
        + fontes([
            ("Prazos de pagamento da CBS e do IBS em 2027 (Receita Federal, 16/12/2026)", "https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/dezembro/receita-federal-e-comite-gestor-ampliam-prazo-para-pagar-cbs-e-ibs-de-janeiro-a-outubro-de-2027"),
            ("Agenda tributária federal de 2027, com a norma de cada prazo (Scholante, 18/12/2026)", "https://scholante.com/agenda-tributaria-2027-prazos-obrigacoes-federais/"),
            ("Lei 8.212/1991, art. 30: vencimento do INSS (Planalto)", "https://www.planalto.gov.br/ccivil_03/leis/l8212compilado.htm"),
            ("Lei 8.036/1990, art. 15: vencimento do FGTS (Planalto)", "https://www.planalto.gov.br/ccivil_03/leis/l8036consol.htm"),
            ("Simples: opção por CBS e IBS fora do DAS em março e setembro (é-Simples)", "https://blog.esimplesauditoria.com.br/calendario-regime-regular-ibs-cbs"),
            ("Defis de 2026 (Company Hero)", "https://www.companyhero.com/blog/defis-2027-a-declaracao-de-2026-ainda-existe-e-vence-em-31-de-marco"),
            ("13º salário: regras e prazos (Agência Gov, 12/2026)", "https://agenciagov.ebc.com.br/noticias/202612/decimo-terceiro-salario-saiba-quem-tem-direito-como-calcular-e-quando-receber"),
            ("Reuniões do Copom em 2027 (InvestNews)", "https://investnews.com.br/economia/calendario-do-copom-2027-selic-juros/"),
            ("Feriados de 2027 (Metrópoles, 21/12/2026)", "https://www.metropoles.com/brasil/calendario-2027-veja-feriados-e-pontos-facultativos-do-ano")])
        + f'<div class="cta"><h2>Prazo perdido vira multa e juros</h2><p>Se já existe algo em atraso, envie a situação. Dizemos o que resolver primeiro e o que pode ser parcelado.</p>{botao(msg)}</div>' + JS_CAL)
    grava("calendario-empresarial-2027", title, desc, "Calendário empresarial 2027", faq, body, "calendario-empresarial-2027", f'<link rel="stylesheet" href="/assets/r13.css?v={V["r13.css"]}">' + CSS_CAL)
    return len(ev)


def patch_listas():
    p = ROOT / "sitemap.xml"
    s = p.read_text(encoding="utf-8")
    for u in (CUSTO, CAL):
        s = re.sub(rf"<url><loc>{re.escape(u)}</loc>.*?</url>\n?", "", s, flags=re.S)
        s = s.replace("</urlset>", f"<url><loc>{u}</loc><lastmod>{r5.HOJE}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>\n</urlset>")
    p.write_text(s, encoding="utf-8")
    p = ROOT / "llms.txt"
    t = re.sub(r"- \[(?:Calculadora de custo de um funcionário|Calendário empresarial 2027)\][^\n]*\n", "", p.read_text(encoding="utf-8"))
    alvo = f"- [Monte seu pacote]({SITE}/monte-seu-pacote/)"
    assert alvo in t
    novo = (f"- [Calculadora de custo de um funcionário]({CUSTO}): custo mensal de um empregado no Simples, no Lucro Presumido e no Lucro Real em 2027, com encargos, 13º, férias e benefícios.\n"
            f"- [Calendário empresarial 2027]({CAL}): prazos de impostos, folha, declarações e reforma tributária, reuniões do Copom, feriados e datas do comércio, com arquivo para a agenda.\n")
    p.write_text(t.replace(alvo, novo + alvo, 1), encoding="utf-8")


if __name__ == "__main__":
    pg_custo()
    n = pg_calendario()
    patch_listas()
    print(f"ferramentas_empresa ok: {n} datas")
