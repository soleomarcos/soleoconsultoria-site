# -*- coding: utf-8 -*-
"""Índices econômicos: faixa e bloco nas quatro homes, bloco na lateral dos artigos e as páginas
/indices-economicos/ e /oportunidades/.

  python3 _ferramentas/indices.py .            tudo (depois de idiomas e en_empresas, antes do paleta)
  python3 _ferramentas/indices.py . --dados    só regrava as duas páginas com os números do dia (GitHub Actions)

Números: dados/indices.json e dados/leiloes.json (coleta_indices.py). Textos: _dados/indices_info.py.
Nas homes e nos artigos, assets/indices.js troca os números pelos do JSON a cada visita. Idempotente.
"""
import datetime as dt
import hashlib
import html
import json
import re
import sys
from pathlib import Path

SO_DADOS = "--dados" in sys.argv  # os geradores importados reescrevem sys.argv
sys.path.insert(0, str(Path(__file__).resolve().parent))
import barra  # noqa: E402
import round11 as r11  # noqa: E402
import tema  # noqa: E402
from agenda_info import FIXOS, IBGE_AGENDA, IBGE_URL, SERASA  # noqa: E402
from licitacoes_setores import OUTROS, SETORES  # noqa: E402
from indices_info import CUIDADOS, FAIXA, GRUPOS, HOME, IDIOMA, INFO, LATERAL, PORTAIS, SUF  # noqa: E402

r5, r8 = r11.r5, r11.r8
ROOT, SITE, esc = r5.ROOT, r5.SITE, lambda s: html.escape(str(s))
D = json.loads((ROOT / "dados/indices.json").read_text(encoding="utf-8"))
IX = D["indices"]
MES = "jan fev mar abr mai jun jul ago set out nov dez".split()
MES_LONGO = "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split()
MES_L = {"en": "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), "es": "ene feb mar abr may jun jul ago sep oct nov dic".split()}
PG = "/indices-economicos/"


def num(v, casas, lang="pt"):
    s = f"{v:,.{casas}f}"
    return s if lang == "en" else s.replace(",", "x").replace(".", ",").replace("x", ".")


def valor(k, lang="pt", casas=None):
    n = INFO[k]
    return n[2] + num(IX[k]["valor"], 2 if casas is None and k in ("dolar", "euro") else casas or n[4], lang) + SUF.get(lang, {}).get(n[3], n[3])


def var(k, lang="pt"):
    """(texto, sentido) da variação."""
    x = IX[k]
    v = x["variacao"]
    if v is None:
        return "", ""
    un = "%" if x["variacao_tipo"] == "pct" else (" pp" if lang == "en" else " p.p.")
    c = 1 if k == "desemprego" else 2
    if round(v, c) == 0:
        return {"en": "unchanged", "es": "sin cambio"}.get(lang, "estável"), "="
    return ("▲ " if v > 0 else "▼ ") + num(abs(v), c, lang) + un, "+" if v > 0 else "-"


def data(k, lang="pt"):
    d = dt.date.fromisoformat(IX[k]["data"])
    f = INFO[k][5]
    m = MES_L.get(lang, MES)[d.month - 1]
    if f in "mt":
        return f"{m} {d.year}" if lang == "en" else f"{m}/{d.year}"
    s = f"{m} {d.day}" if lang == "en" else f"{d:%d/%m}"
    return f'{IDIOMA[lang]["ate"]} {s}' if f == "s" else s


def nome(k, lang="pt"):
    return IDIOMA[lang]["nomes"].get(k, INFO[k][1])


def cel(k, lang="pt", com_data=True):
    v, s = var(k, lang)
    vl = valor(k, lang).replace("% ao ano", "% a.a.")
    return (f'<a href="{PG}#{k}" data-ix="{k}"><b>{esc(nome(k, lang))}</b><span class="v">{esc(vl)}</span><i data-s="{s}">{esc(v)}</i>'
            + (f'<small><span class="d">{esc(data(k, lang))}</span> · {esc(INFO[k][6][0].split(",")[0])}</small>' if com_data else "") + "</a>")


def ver(n):
    return hashlib.md5((ROOT / "assets" / n).read_bytes()).hexdigest()[:8]


CSS = lambda: f'<!--ix--><link rel="stylesheet" href="/assets/indices.css?v={ver("indices.css")}"><!--/ix-->'
JS = lambda: f'<!--ix--><script src="/assets/indices.js?v={ver("indices.js")}" defer></script><!--/ix-->'


def limpa(t):
    t = re.sub(r"<!--indices-->.*?<!--/indices-->", "<!--indices--><!--/indices-->", t, flags=re.S)
    return re.sub(r"<!--ix-->.*?<!--/ix-->", "", t, flags=re.S)


def arquivos(t):
    t = t.replace("</head>", CSS() + "</head>", 1)
    i = t.rindex("</body>")
    return t[:i] + JS() + t[i:]


# ---------- cotações ao vivo (widgets oficiais do TradingView, carregados só quando aparecem na tela) ----------
def ativos(lang="pt", curto=False):
    a, b, c = IDIOMA[lang]["abas"]
    en = lang == "en"
    bolsa = [("BMFBOVESPA:IBOV", "Ibovespa"), ("BMFBOVESPA:PETR4", "Petrobras"), ("BMFBOVESPA:VALE3", "Vale"), ("BMFBOVESPA:ITUB4", "Itaú"), ("BMFBOVESPA:BBAS3", "Banco do Brasil"), ("FOREXCOM:NSXUSD", "Nasdaq 100"), ("FOREXCOM:SPXUSD", "S&P 500"), ("NASDAQ:AAPL", "Apple"), ("NASDAQ:NVDA", "Nvidia")]
    camb = [("FX_IDC:USDBRL", "Dólar" if not en else "US dollar"), ("FX_IDC:EURBRL", "Euro"), ("FX_IDC:GBPBRL", "Libra" if not en else "Pound"), ("FX_IDC:CNYBRL", "Yuan"), ("BITSTAMP:BTCUSD", "Bitcoin")]
    com = [("BMFBOVESPA:BGI1!", "Boi gordo, B3" if not en else "Live cattle, B3"), ("BMFBOVESPA:SJC1!", "Soja, B3" if not en else "Soybeans, B3"), ("BMFBOVESPA:CCM1!", "Milho, B3" if not en else "Corn, B3"), ("BMFBOVESPA:ICF1!", "Café arábica, B3" if not en else "Arabica coffee, B3"), ("TVC:UKOIL", "Petróleo Brent" if not en else "Brent crude"), ("OANDA:XAUUSD", "Ouro" if not en else "Gold")]
    corta = (lambda x: x[:5]) if curto else (lambda x: x)
    return [{"title": t, "symbols": [{"s": s, "d": d} for s, d in corta(x)]} for t, x in ((a, bolsa), (b, camb), (c, com))]


def tv(tipo, altura, cfg, lang="pt"):
    c = {"colorTheme": "light", "locale": IDIOMA[lang]["tv"], "isTransparent": True, "width": "100%", "height": altura, **cfg}
    return f'<div class="tvx" style="min-height:{altura}px" data-tv="{tipo}" data-cfg="{esc(json.dumps(c, ensure_ascii=False, separators=(",", ":")))}"></div>'


GRAF = f"{SITE}{PG}"


def visao(altura, lang="pt", graf=True, curto=False):
    return tv("market-overview", altura, {"dateRange": "12M", "showChart": graf, "showSymbolLogo": True, "largeChartUrl": GRAF, "tabs": ativos(lang, curto),
                                          "plotLineColorGrowing": "#0b1d40", "plotLineColorFalling": "#0b1d40", "belowLineFillColorGrowing": "rgba(200,159,84,0.18)", "belowLineFillColorFalling": "rgba(200,159,84,0.18)", "symbolActiveColor": "rgba(200,159,84,0.16)"}, lang)


# ---------- blocos ----------
def faixa(lang):
    L = IDIOMA[lang]
    return f'<!--ix--><nav class="ixf" aria-label="{L["faixa"]}" data-l="{lang}"><div>' + "".join(cel(k, lang, False) for k in FAIXA) + f"</div></nav>{barra.aula(lang, r5)}<!--/ix-->"


def bloco_home(lang):
    L = IDIOMA[lang]
    return (f'<div class="ixh" data-l="{lang}"><div class="ixg">' + "".join(cel(k, lang) for k in HOME) + "</div>"
            f'<h3>{L["vivo"]}</h3>{visao(360, lang, graf=False, curto=True)}'
            f'<p class="ixm"><a href="{PG}">{L["todos"]} →</a>' + ('<a href="/oportunidades/">Leilões públicos e altas do dia →</a>' if lang == "pt" else "") + "</p></div>")


def bloco_lateral(lang):
    L = IDIOMA[lang]
    return ('<!--ix--><section class="ixl" aria-label="Índices econômicos" data-l="' + lang + f'"><b>{barra.T[lang]["ix"]}</b>' + "".join(cel(k, lang, False) for k in LATERAL)
            + f'<p><a href="{PG}">{L["todos"]} →</a></p></section><!--/ix-->')


# ---------- páginas ----------
def cartao(k):
    n, x = INFO[k], IX[k]
    v, s = var(k)
    quando = {"m": "Referência: ", "t": "Trimestre encerrado em ", "s": "", "d": "Cotação de " if k in ("dolar", "euro", "petroleo") else "Em vigor em "}[n[5]] + data(k)
    mes = f'<span class="m">No mês: <b>{num(x["no_mes"], 2)}%</b></span>' if "no_mes" in x else ""
    c = 2 if k in ("dolar", "euro") else n[4]
    linhas = "".join(f"<tr><td>{'/'.join(reversed(a.split('-'))) if n[5] in 'ds' else MES[int(a[5:7]) - 1] + '/' + a[:4]}</td><td>{n[2]}{num(b, n[4])}{n[3]}</td></tr>" for a, b in reversed(x["serie"][-24:]))
    return (f'<article class="ixc" id="{k}"><h3>{esc(n[0])}</h3><p class="v">{esc(valor(k, casas=c))}</p><p class="q"><i data-s="{s}">{esc(v)}</i> {esc(x["variacao_periodo"]) if v and s != "=" else ""}{mes}</p>'
            f'<div class="g" data-g="{k}" data-p="{n[2]}" data-u="{n[3]}" data-c="{n[4]}" data-f="{n[5]}"></div><p class="t">{esc(n[7])}</p>'
            f'<details><summary>Ver os números</summary><table><thead><tr><th>Data</th><th>Valor</th></tr></thead><tbody>{linhas}</tbody></table></details>'
            f'<p class="f"><span>{quando[0].upper() + quando[1:]}</span><a class="ixb" href="{n[6][1]}" target="_blank" rel="noopener">Abrir na fonte: {esc(n[6][0].split(",")[0])}</a></p></article>')


def atual():
    d = dt.datetime.fromisoformat(D["atualizado"])
    return f"{d:%d/%m/%Y}, às {d.hour}h{d.minute:02d}"


def expectativas():
    E = D.get("expectativas") or []
    if not E:
        return ""
    anos = sorted({a for e in E for a in e["anos"]})
    f = lambda e, a: "–" if a not in e["anos"] else ("R$ " if e["unidade"] == "R$" else "") + num(e["anos"][a], 2) + ("" if e["unidade"] == "R$" else e["unidade"])
    lin = "".join(f'<tr><th scope="row">{e["nome"]}</th>' + "".join(f"<td>{f(e, a)}</td>" for a in anos) + "</tr>" for e in E)
    d = dt.date.fromisoformat(E[0]["data"])
    return ('<h2 id="previsoes">O que o mercado espera</h2><p>Mediana das previsões de bancos e consultorias para o fim de cada ano, reunidas pelo Banco Central no relatório Focus. '
            f'Dados de {d:%d/%m/%Y}.</p><div class="tabela"><table class="ixt"><thead><tr><th>Indicador</th>' + "".join(f"<th>{a}</th>" for a in anos)
            + f'</tr></thead><tbody>{lin}</tbody></table></div><p><a class="ixb" href="https://www.bcb.gov.br/publicacoes/focus" target="_blank" rel="noopener">Abrir na fonte: relatório Focus</a></p>')


def fipe():
    F = D.get("fipe") or {}
    if not F.get("veiculos"):
        return ""
    lin = ""
    for v in F["veiculos"]:
        s = v["serie"]
        a, b = s[-1][1], s[-2][1] if len(s) > 1 else None
        p = (a / b - 1) * 100 if b else None
        d = "" if p is None else f'<i data-s="{"+" if p > 0 else "-"}">{"▲" if p > 0 else "▼"} {num(abs(p), 2)}%</i>'
        lin += f'<tr><th scope="row">{esc(v["nome"])}</th><td>R$ {num(a, 0)}</td><td>{d}</td></tr>'
    return (f'<h2 id="fipe">Tabela FIPE de {F["mes"].replace("/", " de ")}</h2><p>Preço médio de seis veículos comuns em frota e entrega, zero quilômetro. O valor entra na avaliação de bens da empresa, no seguro e na venda de usados.</p>'
            f'<div class="tabela"><table class="ixt"><thead><tr><th>Veículo</th><th>Preço médio</th><th>No mês</th></tr></thead><tbody>{lin}</tbody></table></div>'
            '<p><a class="ixb" href="https://veiculos.fipe.org.br/" target="_blank" rel="noopener">Consultar outro veículo na FIPE</a></p>')


def cta(msg, h, p):
    return f'<div class="cta"><h2>{h}</h2><p>{p}</p><a class="btn" href="{r5.wa(msg)}" target="_blank" rel="noopener">Fale conosco</a></div>'


def grava(cam, title, desc, h1, lead, corpo, faq):
    url = SITE + cam
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": url, "url": url, "name": title, "description": desc, "inLanguage": "pt-BR", "dateModified": D["atualizado"], "publisher": {"@id": f"{SITE}/#org"}},
        r5.ORG, r5.crumbs_ld(("Início", f"{SITE}/"), (h1, url)), r5.faq_ld(faq)]}
    body = (f'<main><nav class="crumbs" aria-label="Trilha"><a href="{SITE}/">Início</a> › {esc(h1)}</nav><h1>{esc(h1)}</h1><p class="lead">{lead}</p>{corpo}{r5.faq_html(faq)}</main>')
    f = ROOT / cam.strip("/") / "index.html"
    f.parent.mkdir(exist_ok=True)
    antes = f.read_text(encoding="utf-8") if SO_DADOS and f.exists() else ""
    f.write_text(r5.head(title, desc, url, f"{SITE}/img/capas/servicos-pacotes.jpg", "website", ld) + body + r5.FOOTER, encoding="utf-8")
    r8.patch(f)
    t = f.read_text(encoding="utf-8").replace('<main class="m8">', '<main class="m8 wide">', 1)
    t = arquivos(r11.comum(t, "pt", h1))
    if antes:  # coleta automática: troca só o conteúdo e a data; menu, estilos e rodapé postos por outros geradores ficam
        miolo = re.search(r"<main.*?</main>", t, re.S)[0]
        t = re.sub(r"<main.*?</main>", lambda _: miolo, antes, count=1, flags=re.S)
        t = re.sub(r'("dateModified": ?")[^"]*', lambda m: m[1] + D["atualizado"], t)
    f.write_text(t, encoding="utf-8")
    if antes:  # as cores do miolo novo passam pelo padrão claro e escuro
        tema.pagina(f)


SEM = "seg ter qua qui sex sáb dom".split()


def agenda(dias=60, n=12):
    hoje = D["atualizado"][:10]
    fim = (dt.date.fromisoformat(hoje) + dt.timedelta(days=dias)).isoformat()
    L = [(d, h, a, b, f, u) for d, h, a, b, f, u in FIXOS]
    for x in D.get("agenda") or []:
        a, b = IBGE_AGENDA[x["k"]]
        r = f" de {MES_LONGO[int(x['ref'][5:]) - 1]}" if x["ref"] and "trimestre" not in a and "safra" not in a else ""
        L.append((x["d"], f"{x['h']}h", a.replace(", a prévia da inflação", "") + r + (", a prévia da inflação" if "prévia" in a else ""), b, "IBGE", IBGE_URL))
    L = sorted(x for x in L if hoje <= x[0] <= fim)[:n]
    if not L:
        return ""
    li = ""
    for d, h, a, b, f, u in L:
        q = dt.date.fromisoformat(d)
        li += (f'<li data-dia="{d}"><time datetime="{d}"><b>{q.day}</b><span>{MES[q.month - 1]}</span><em>{SEM[q.weekday()]}</em></time>'
               f'<div><b>{a}</b><p>{b}</p><p class="o">{h + " · " if h else ""}<a href="{u}" target="_blank" rel="noopener">{f}</a></p></div></li>')
    return ('<h2 id="agenda">Agenda econômica</h2><p>Os próximos anúncios que podem mudar juros, preços e contratos. Horário de Brasília.</p>'
            f'<ul class="ixag">{li}</ul><p>O Banco Central também publica as previsões do mercado, no relatório Focus, toda segunda-feira. As datas podem mudar; confira na fonte.</p>')


def termometro():
    S = SERASA
    m = max(v for _, v in S["setores"])
    c = "".join(f'<div class="bl"><p class="ixn1">{a}</p><p><b>{b}</b></p><p>{c}</p></div>' for a, b, c in S["numeros"])
    sec = "".join(f'<li><span>{a}</span><span class="br"><i class="u" style="width:{v / m * 100:.1f}%"></i></span><b>{num(v, 1)}%</b></li>' for a, v in S["setores"])
    return (f'<h2 id="empresas">Termômetro das empresas</h2><p>Quantas empresas estão com dívida negativada no Brasil, segundo a Serasa Experian. Dados de {S["mes"]}.</p>'
            f'<div class="bls q4">{c}</div><div class="ix2 tm"><figure class="ixd um"><figcaption><b>Em que setor elas estão</b><span>Parte das empresas com dívida negativada</span></figcaption><ul>{sec}</ul>'
            f'<p>{S["rj"]}</p><p><a class="ixb" href="{S["url"]}" target="_blank" rel="noopener">Abrir na fonte: Serasa Experian</a></p></figure>' + (cartao("inadimplencia") if "inadimplencia" in IX else "") + "</div>"
            '<p>Se a sua empresa vende a prazo, vale rever limite de crédito, garantias e cobrança. Se está com dívida, renegociar antes da execução costuma custar menos. '
            'Leia <a href="/artigos/cliente-nao-pagou-como-cobrar-notificacao-extrajudicial/">como cobrar o cliente que não pagou</a> e conheça a área de <a href="/areas-de-atuacao/reestruturacao-e-credito/">reestruturação e crédito</a>.</p>')


def pg_indices():
    menu = "".join(f'<a href="#{i}">{n}</a>' for i, n in [("ao-vivo", "Ao vivo"), ("agenda", "Agenda")] + [(g[0], g[1]) for g in GRUPOS] + [("empresas", "Empresas"), ("previsoes", "Previsões"), ("fipe", "Tabela FIPE"), ("reajuste", "Calcular reajuste")])
    c = f'<p class="ixa">Última coleta: {atual()} (horário de Brasília).</p><nav class="ixn" aria-label="Nesta página">{menu}</nav>'
    c += ('<section id="ativo" hidden><h2>Gráfico do ativo</h2><div class="alvo"></div><p class="lk"></p></section>'
          '<h2 id="ao-vivo">Bolsa, câmbio e commodities ao vivo</h2><p>Toque em um ativo para ver o gráfico. As cotações da B3 e da Nasdaq têm atraso de cerca de 15 minutos; as de câmbio são em tempo real.</p>'
          + visao(660) + '<p class="ixs">Páginas oficiais: <a href="https://www.b3.com.br/pt_br/market-data-e-indices/" target="_blank" rel="noopener">B3</a><a href="https://www.nasdaq.com/market-activity" target="_blank" rel="noopener">Nasdaq</a>'
          '<a href="https://www.cepea.org.br/br/indicador/boi-gordo.aspx" target="_blank" rel="noopener">Cepea, boi gordo</a><a href="https://www.cepea.org.br/br/indicador/soja.aspx" target="_blank" rel="noopener">Cepea, soja</a></p>')
    c += agenda()
    for i, n, d, ks in GRUPOS:
        c += f'<section class="ixs2"><h2 id="{i}">{n}</h2><p>{d}</p><div class="ixcs">' + "".join(cartao(k) for k in ks if k in IX) + "</div></section>"
    c += termometro() + expectativas() + fipe()
    op = "".join(f'<option value="{IX[k]["valor"]}">{INFO[k][1].replace(" 12 meses", "")} ({num(IX[k]["valor"], 2)}%, até {data(k)})</option>' for k in ("ipca", "igpm", "inpc", "incc") if k in IX)
    c += ('<h2 id="reajuste">Calcule o reajuste do seu contrato</h2><p>Informe o valor atual e o índice que está no contrato. A conta aplica o acumulado de 12 meses mais recente.</p>'
          f'<form class="ixr" id="ixr"><label>Valor atual (R$)<input name="v" inputmode="decimal" placeholder="Ex.: 5.000,00" autocomplete="off"></label><label>Índice<select name="i">{op}</select></label><button type="submit">Calcular</button><output role="status"></output></form>'
          '<p>O mês de referência do contrato pode ser outro. Confira a cláusula antes de cobrar ou pagar.</p>')
    c += cta("Olá! Vi os índices econômicos no site e quero revisar os contratos e os custos da minha empresa.", "O índice do seu contrato ainda faz sentido?",
             "Revisamos a cláusula de reajuste, o custo do crédito e o preço de venda com os números da sua empresa. A triagem e a primeira reunião não têm custo.")
    c += '<div class="ixnl"><p><b>Receba os números com a notícia do dia.</b> O Boletim Empresarial Diário sai todos os dias, por e-mail.</p><button type="button" data-nl11>Receber o boletim grátis</button></div>'
    grava(PG, "Índices econômicos hoje: dólar, Selic, IPCA, boi e soja", "Dólar, Selic, IPCA, IGP-M, boi gordo, soja, gasolina, petróleo, FIPE e imóveis, com gráfico, fonte oficial e o efeito de cada índice na sua empresa.",
          "Índices econômicos de hoje", "Os números que afetam preço, crédito, aluguel e frete, com a data, a fonte e o efeito de cada um na empresa.", c, [
              ("De onde vêm os números?", "De fontes oficiais: Banco Central, IBGE, FGV, ANP, Conab e Ipea, além da tabela FIPE. As cotações ao vivo são do TradingView. Cada índice traz a data e o endereço da fonte."),
              ("Com que frequência a página é atualizada?", "A coleta roda todos os dias, a partir do início da manhã. O câmbio muda por dia útil, boi, soja e combustíveis mudam por semana, e inflação, imóveis e emprego mudam por mês."),
              ("Qual índice devo usar para reajustar um contrato?", "O que está escrito no contrato. Se ele não prevê índice, ou se o índice se afastou do seu custo, as partes podem combinar outro por aditivo. O reajuste, em regra, só pode ser aplicado depois de 12 meses."),
              ("Estes números são recomendação de investimento?", "Não. A página é informativa. Decisão de compra ou venda de ativos deve ser tomada com um profissional autorizado."),
          ])


UF = "AC AL AM AP BA CE DF ES GO MA MG MS MT PA PB PE PI PR RJ RN RO RR RS SC SE SP TO".split()


SIGLA = {"CNPJ", "CPF", "IPTU", "PNCP", "BNDES", "DETRAN", "SAAE", "DAE", "APAE", "UFIR", "INSS", "FUNASA"}


def nomeia(s, cidade):
    """Devolve maiúsculas e acentos ao nome da cidade, que os órgãos escrevem de várias formas."""
    if not cidade:
        return s
    i = r11.ascii_(s).find(r11.ascii_(cidade)) if len(r11.ascii_(s)) == len(s) else -1
    return s[:i] + cidade + s[i + len(cidade):] if i >= 0 else re.sub(re.escape(cidade), lambda _: cidade, s, flags=re.I)


def frase(s, cidade="", n=190):
    s = re.sub(r"^\s*\[[^\]]{2,30}\]\s*-?\s*", "", s).strip(' "“”.')
    if sum(ch.isupper() for ch in s) > .5 * max(1, sum(ch.isalpha() for ch in s)):
        s = s.lower()
        for u in UF:
            s = re.sub(rf"([/-]\s?){u.lower()}\b", lambda m: m[1] + u, s)
        s = re.sub(r"\b(pr|br|sp|mg|sc|rs|go)-(\d{2,3})\b", lambda m: m[0].upper(), s)
    else:
        s = re.sub(r"\b[A-ZÀ-Ú]{4,}\b", lambda m: m[0] if m[0] in SIGLA else m[0].lower(), s)
    s = nomeia(s, cidade)
    s = s[:1].upper() + s[1:]
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0].rstrip(",;:") + "…"


MIN = {"De", "Do", "Da", "Dos", "Das", "E", "Para", "Em"}
ACENTO = {"Municipio": "Município", "Sao": "São", "Servico": "Serviço", "Agua": "Água", "Consorcio": "Consórcio", "Secretaria": "Secretaria", "Gestao": "Gestão", "Fundacao": "Fundação", "Ciencia": "Ciência", "Ciencias": "Ciências", "Saude": "Saúde", "Transito": "Trânsito", "Goias": "Goiás", "Parana": "Paraná", "Estancia": "Estância", "Turistica": "Turística", "Uniao": "União", "Ministerio": "Ministério", "Policia": "Polícia", "Rodoviaria": "Rodoviária", "Publica": "Pública", "Publico": "Público", "Orgao": "Órgão", "Regiao": "Região", "Universidade": "Universidade"}


def orgao(s):
    p = [ACENTO.get(x.capitalize(), x.capitalize()) for x in s.split()]
    return " ".join(x.lower() if i and x in MIN else x for i, x in enumerate(p))


def tipo(s):
    s = r11.ascii_(s)
    if re.search(r"permissao|concessao|cessao|locacao|exploracao", s) and not re.search(r"alienacao|venda", s):
        return "uso"
    im = re.search(r"imove(l|is)\b|terreno|lotes? urban|area urbana|area rural|edificac|distrito industrial|parque industrial", s) and not re.search(r"(moveis inserviv|bens moveis)(?!.*imove)", s)
    ve = re.search(r"veicul|maquin|onibus|caminh|trator|sucata|bens moveis|moveis|inservi|insersi|equipament", s)
    return "imovel" if im else "veiculo" if ve else "outro"


TIPOS = {"imovel": "Imóveis", "veiculo": "Veículos, máquinas e móveis", "uso": "Concessão de uso", "outro": "Outros"}


def leiloes():
    J = json.loads((ROOT / "dados/leiloes.json").read_text(encoding="utf-8"))
    ag = J["atualizado"][:16]
    vistos, L = set(), []
    for x in sorted(J["leiloes"], key=lambda x: x["fim"]):
        if x["fim"] <= ag or not x["titulo"] or x["url"] in vistos:
            continue
        vistos.add(x["url"])
        L.append(x)
    li = ""
    for x in L:
        d = dt.datetime.fromisoformat(x["fim"])
        t = tipo(x["titulo"])
        v = f'<span>Avaliação: R$ {num(x["valor"], 0)}</span>' if (x["valor"] or 0) >= 100 else ""
        loc = f'{x["cidade"]}, {x["uf"]}' if x["cidade"] else x["uf"] or ""
        li += (f'<li data-t="{t}" data-uf="{x["uf"] or ""}" data-fim="{x["fim"]}"><a href="{esc(x["url"])}" target="_blank" rel="noopener"><b>{esc(frase(x["titulo"], x["cidade"]))}</b></a>'
               f'<p><span>{esc(nomeia(orgao(x["orgao"]), x["cidade"]))}</span><span>{esc(loc)}</span></p><p class="k"><em>{TIPOS[t]}</em><span>Propostas até {d:%d/%m/%Y}, {d.hour}h{d.minute:02d}</span>{v}</p></li>')
    ufs = sorted({x["uf"] for x in L if x["uf"]})
    ch = '<button type="button" class="on" data-f="">Todos</button>' + "".join(f'<button type="button" data-f="{k}">{n}</button>' for k, n in TIPOS.items() if any(tipo(x["titulo"]) == k for x in L))
    return len(L), (f'<div class="ixo" id="ixo"><div class="fl"><label>Buscar<input type="search" placeholder="Ex.: terreno, caminhão, trator" autocomplete="off"></label><label>Estado<select><option value="">Todos</option>'
                    + "".join(f"<option>{u}</option>" for u in ufs) + f'</select></label></div><div class="ch" role="group" aria-label="Tipo de bem">{ch}</div><p class="ct" role="status">{len(L)} leilões com proposta aberta</p><ul>{li}</ul>'
                    '<button type="button" class="ixb mais" hidden>Mostrar mais leilões</button></div>')


def ano12():
    """Variação em 12 meses dos preços coletados."""
    r = []
    for k in ("dolar", "euro", "petroleo", "boi", "soja", "milho", "gasolina", "etanol", "diesel", "gas"):
        if k not in IX:
            continue
        s = IX[k]["serie"]
        alvo = (dt.date.fromisoformat(s[-1][0]) - dt.timedelta(days=364)).isoformat()
        b = [x for x in s if x[0] <= alvo]
        if b:
            r.append(((s[-1][1] / b[-1][1] - 1) * 100, k))
    r.sort(reverse=True)
    m = max(abs(v) for v, _ in r)
    return ('<figure class="ixd"><figcaption><b>Variação em 12 meses</b><span>Preço mais recente comparado com o de um ano antes</span></figcaption><ul>'
            + "".join(f'<li><a href="{PG}#{k}">{esc(INFO[k][1])}</a><span class="br"><i class="{"p" if v >= 0 else "n"}" style="width:{abs(v) / m * 50:.1f}%"></i></span><b>{"+" if v > 0 else "−" if v < 0 else ""}{num(abs(v), 1)}%</b></li>' for v, k in r)
            + "</ul><p>Fontes: Banco Central, EIA, Conab e ANP.</p></figure>")


def pg_oportunidades():
    n, lista = leiloes()
    h = lambda ex: tv("hotlists", 420, {"exchange": ex, "dateRange": "1D", "showChart": False, "showSymbolLogo": True, "largeChartUrl": GRAF})
    c = ('<nav class="ixn" aria-label="Nesta página"><a href="#leiloes">Leilões públicos</a><a href="#portais">Portais oficiais</a><a href="#antes">Antes do lance</a><a href="#precos">Preços em alta e em baixa</a><a href="#bolsa">Bolsa hoje</a><a href="/licitacoes-abertas/">Licitações abertas</a></nav>'
         f'<h2 id="leiloes">Leilões públicos com proposta aberta</h2><p>Editais de União, estados e municípios publicados no Portal Nacional de Contratações Públicas (PNCP), em ordem de prazo. Última coleta: {atual()}.</p>{lista}'
         '<h2 id="portais">Portais oficiais de leilão</h2><p>Estes endereços são do governo ou de banco público. Desconfie de página que imita um deles e pede depósito para conta de pessoa física.</p><ul class="ixp">'
         + "".join(f'<li><a href="{u}" target="_blank" rel="noopener"><b>{a}</b></a><p>{d}</p></li>' for a, u, d in PORTAIS)
         + '</ul><h2 id="antes">O que conferir antes do lance</h2><ol class="ixq">' + "".join(f"<li><b>{a}.</b> {b}</li>" for a, b in CUIDADOS) + "</ol>"
         + cta("Olá! Vi um leilão na página de oportunidades e quero uma análise do edital antes de dar o lance.", "Encontrou um leilão que interessa à sua empresa?",
               "Envie o edital. Analisamos as regras, a documentação do bem e o custo total antes do lance. A triagem e a primeira reunião não têm custo.")
         + '<h2 id="precos">O que subiu e o que caiu</h2><p>Quem compra, estoca ou transporta pode antecipar ou adiar uma decisão olhando este quadro.</p>' + ano12()
         + '<h2 id="bolsa">Ações em alta e em baixa hoje</h2><p>Escolha entre mais negociadas, maiores altas e maiores baixas. Toque na ação para ver o gráfico. As cotações têm atraso de cerca de 15 minutos.</p>'
         f'<div class="ix2"><section><h3>Bolsa brasileira (B3)</h3>{h("BMFBOVESPA")}</section><section><h3>Nasdaq</h3>{h("NASDAQ")}</section></div>'
         f'<p>Veja também os <a href="{PG}">índices econômicos de hoje</a> e as <a href="/licitacoes-abertas/">licitações abertas por setor</a>.</p>'
         '<div class="ixnl"><p><b>Quer receber a notícia do dia por e-mail?</b> O Boletim Empresarial Diário sai todos os dias.</p><button type="button" data-nl11>Receber o boletim grátis</button></div>')
    grava("/oportunidades/", "Oportunidades: leilões públicos e preços em alta e baixa", "Leilões de imóveis, veículos e máquinas com proposta aberta em órgãos públicos, preços em alta e em baixa e ações do dia na B3 e na Nasdaq.",
          "Oportunidades para a sua empresa", "Leilões públicos com proposta aberta, preços que subiram ou caíram e o movimento da bolsa, sempre com o link oficial.", c, [
              ("Qualquer empresa pode participar de leilão público?", "Depende do edital. Alguns lotes aceitam pessoa física e jurídica, outros são só para empresas. O edital também diz quais documentos e certidões são exigidos."),
              ("Quem publica os leilões desta página?", "Os próprios órgãos públicos, no Portal Nacional de Contratações Públicas (PNCP). O link de cada item abre o edital oficial. A Soléo Consultoria Empresarial não vende os bens nem recebe comissão por eles."),
              ("A cotação das ações é recomendação de compra?", "Não. O quadro mostra o movimento do dia e é informativo. Para investir, procure um profissional autorizado."),
          ])


def pg_licitacoes():
    J = json.loads((ROOT / "dados/licitacoes.json").read_text(encoding="utf-8"))
    q = dt.datetime.fromisoformat(J["atualizado"])
    tot, ST = num(J["total"], 0), [(k, a, b) for k, a, b, *_ in SETORES] + [OUTROS]
    pri = ST[0][0]
    L = json.loads((ROOT / f"dados/licitacoes/{pri}.json").read_text(encoding="utf-8"))
    li = ""
    for x in [x for x in L if x["f"] > J["atualizado"][:16]][:12]:
        f = dt.datetime.fromisoformat(x["f"])
        v = f'<span>Valor estimado: R$ {num(x["v"], 0)}</span>' if x["v"] else ""
        li += (f'<li><a href="https://pncp.gov.br/app/editais/{x["l"]}" target="_blank" rel="noopener"><b>{esc(x["t"])}</b></a><p><span>{esc(x["o"])}</span><span>{esc(x["c"])}, {x["u"]}</span></p>'
               f'<p class="k"><span>Propostas até {f:%d/%m/%Y}, {f.hour}h{f.minute:02d}</span>{v}</p></li>')
    bt = "".join(f'<button type="button" data-s="{k}" aria-pressed="{"true" if k == pri else "false"}"><b>{a}</b><span>{b}</span><em>{num(J["setores"].get(k, 0), 0)}</em></button>' for k, a, b in ST if J["setores"].get(k))
    c = (f'<p class="ixa">{tot} editais com proposta aberta em {q:%d/%m/%Y}, às {q.hour}h{q.minute:02d}.</p>'
         f'<h2 id="setores">Escolha o que a sua empresa vende</h2><div class="ixls" role="group" aria-label="Setor">{bt}</div>'
         f'<div class="ixo" id="ixli" data-v="{J["atualizado"][:16]}"><h2 id="lista" tabindex="-1">Editais abertos: {ST[0][1]}</h2><div class="fl"><label>Buscar<input type="search" placeholder="Ex.: pavimentação, notebook, merenda" autocomplete="off"></label><label>Estado<select><option value="">Todos</option>'
         + "".join(f"<option>{u}</option>" for u in J["ufs"]) + f'</select></label></div><p class="ct" role="status"></p><ul>{li}</ul><button type="button" class="ixb mais" hidden>Mostrar mais editais</button></div>'
         '<p>A página mostra até oito editais por estado em cada setor, os de maior valor estimado com prazo de pelo menos dois dias. O setor é definido pelas palavras do objeto. A lista completa está no <a href="https://pncp.gov.br/app/editais" target="_blank" rel="noopener">Portal Nacional de Contratações Públicas</a>.</p>'
         '<h2 id="antes">Antes de enviar a proposta</h2><ol class="ixq"><li><b>Leia o edital e o termo de referência.</b> O resumo desta página não traz exigências, prazos de entrega nem multas.</li>'
         '<li><b>Confira os documentos.</b> Certidões, balanço e atestados de capacidade técnica precisam estar válidos na data da sessão.</li>'
         '<li><b>Calcule o preço com todos os custos.</b> Entram impostos, frete, prazo de pagamento e reajuste. Proposta que não se sustenta gera multa e pode impedir a empresa de contratar com o governo.</li>'
         '<li><b>Fique atento ao prazo de impugnação.</b> Erro no edital pode ser questionado até três dias úteis antes da abertura das propostas (Lei 14.133/2021, art. 164).</li></ol>'
         '<p>É a primeira vez? Veja <a href="/artigos/como-participar-de-licitacao-mei-pequena-empresa/">como participar de licitação sendo MEI ou pequena empresa</a> e o que fazemos em <a href="/areas-de-atuacao/licitacoes-e-contratos-publicos/">licitações e contratos públicos</a>.</p>'
         + cta("Olá! Vi um edital na página de licitações e quero avaliar se a minha empresa pode participar.", "Encontrou um edital para a sua empresa?",
               "Envie o link. Avaliamos as exigências, os documentos e os riscos do contrato antes da proposta. A triagem e a primeira reunião não têm custo.")
         + '<div class="ixnl"><p><b>Quer receber a notícia do dia por e-mail?</b> O Boletim Empresarial Diário sai todos os dias.</p><button type="button" data-nl11>Receber o boletim grátis</button></div>')
    grava("/licitacoes-abertas/", "Licitações abertas por setor e estado", "Editais de pregão e concorrência com proposta aberta em todo o Brasil, separados por setor e estado, com prazo, valor estimado e link do edital oficial.",
          "Licitações abertas por setor", "Editais de prefeituras, estados e União para quem quer vender ao governo, com prazo, valor estimado e o link oficial.", c, [
              ("De onde vêm os editais?", "Do Portal Nacional de Contratações Públicas (PNCP), onde os órgãos publicam as compras feitas pela Lei 14.133/2021. A lista reúne pregões e concorrências eletrônicos e é atualizada uma vez por dia."),
              ("Pequena empresa tem vantagem em licitação?", "Tem. A Lei Complementar 123/2006 prevê desempate a favor da micro e pequena empresa, prazo maior para regularizar certidão fiscal e licitação exclusiva para elas em itens de até R$ 137.634,36 em 2027. O edital mostra o que vale em cada caso."),
              ("Quanto custa participar?", "Consultar e enviar proposta no PNCP e no Compras.gov.br não custa nada. Algumas plataformas privadas usadas por prefeituras cobram taxa do fornecedor; o edital informa qual é o sistema."),
          ])


def patch_listas():
    p = ROOT / "sitemap.xml"
    s = p.read_text(encoding="utf-8")
    for u in (PG, "/oportunidades/", "/licitacoes-abertas/"):
        s = re.sub(rf"<url><loc>{re.escape(SITE + u)}</loc>.*?</url>\n?", "", s, flags=re.S)
        s = s.replace("</urlset>", f"<url><loc>{SITE}{u}</loc><lastmod>{D['atualizado'][:10]}</lastmod><changefreq>daily</changefreq><priority>0.9</priority></url>\n</urlset>")
    p.write_text(s, encoding="utf-8")
    p = ROOT / "llms.txt"
    t = re.sub(r"\n## Economia\n.*?(?=\n## )", "", p.read_text(encoding="utf-8"), flags=re.S)
    b = (f"\n## Economia\n- [Índices econômicos de hoje]({SITE}{PG}): dólar, Selic, CDI, IPCA, INPC, IGP-M, INCC, petróleo, combustíveis, boi, soja, milho, imóveis, desemprego e FIPE, com data e fonte oficial. Dados em {SITE}/dados/indices.json\n"
         f"- [Oportunidades]({SITE}/oportunidades/): leilões públicos com proposta aberta, preços em alta e em baixa e movimento da bolsa.\n"
         f"- [Licitações abertas por setor]({SITE}/licitacoes-abertas/): editais de pregão e concorrência com proposta aberta, por setor e estado, com link do PNCP.\n")
    p.write_text(t.replace("\n## Artigos\n", b + "\n## Artigos\n", 1), encoding="utf-8")


def homes_e_artigos():
    k = 0
    for lang, rel in (("pt", "index.html"), ("en", "en/index.html"), ("es", "es/index.html"), ("pt-pt", "pt-pt/index.html")):
        f = ROOT / rel
        t = limpa(f.read_text(encoding="utf-8"))
        # a página inicial em português mostra os índices pelo painel.py
        assert "<!--indices--><!--/indices-->" in t or "<!--pn16:topo-->" in t, rel
        t = t.replace("<!--indices--><!--/indices-->", f"<!--indices-->{barra.boletim(lang, 'inicio')}{bloco_home(lang)}<!--/indices-->", 1)
        t = t.replace("</header>", "</header>" + faixa(lang), 1)
        f.write_text(arquivos(t), encoding="utf-8")
    for f in [*sorted(ROOT.rglob("index.html")), ROOT / "404.html"]:
        rel = f.relative_to(ROOT).as_posix()
        if rel.startswith(("_", ".git", "boletim/email/")):
            continue
        t = f.read_text(encoding="utf-8")
        lang = rel.split("/")[0]
        lang = lang if lang in IDIOMA else "pt"
        if 'id="inicio"' in t or "</header>" not in t:
            continue
        # cotações e aula em todas as páginas, presas abaixo do cabeçalho; índices na barra lateral
        t = limpa(t)
        t = arquivos(t.replace("</header>", "</header>" + faixa(lang), 1))
        m = re.search(r'<aside class="lat11 (?:esq15|uni15)".*?(?=<div class="sug11">)', t, re.S)
        if m:
            t = t[:m.end()] + bloco_lateral(lang) + t[m.end():]
            k += 1
        f.write_text(t, encoding="utf-8")
    return k


if __name__ == "__main__":
    pg_indices()
    pg_oportunidades()
    pg_licitacoes()
    if not SO_DADOS:
        patch_listas()
        barra.main()  # depois das páginas de índices, para elas também terem a barra
        print("indices: 4 homes,", homes_e_artigos(), "laterais, 3 páginas")
