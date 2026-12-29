# -*- coding: utf-8 -*-
"""Página inicial em português como painel do dia do empresário. Roda depois de noticias.py e antes de portal.py.

Preenche os marcadores <!--pn16:topo--> (empresa, setor, hoje, resolver) e <!--pn16:meio--> (pergunta, ferramentas, leitura)
e troca os ícones das áreas por fotos. O texto está em _dados/painel_dados.py; notícias, prazos e índices vêm da edição mais recente
do boletim, do calendário empresarial e de dados/indices.json. No navegador, assets/painel.js lembra o setor escolhido,
conta os dias dos prazos e troca, a cada dia, a pergunta, as dúvidas e as leituras. Idempotente: a data de referência é a da edição, não a do relógio.
Uso: python3 _ferramentas/painel.py .
"""
import datetime as dt, hashlib, html, json, re, sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
sys.path[:0] = [str(Path(__file__).resolve().parent), str(ROOT / "_dados")]
import barra  # noqa: E402
import boletim as B  # noqa: E402
import ferramentas_empresa as FE  # noqa: E402
import indices as I  # noqa: E402
import noticias as N  # noqa: E402
import painel_dados as P  # noqa: E402
from menu import SETORES  # noqa: E402
from problemas import PROBLEMAS  # noqa: E402

esc = html.escape
PROB = {p[0]: (f"/areas-de-atuacao/{a}/#{p[0]}", p[1], p[2]) for a, l in PROBLEMAS.items() for p in l}
MES = "jan fev mar abr mai jun jul ago set out nov dez".split()
WA = "https://wa.me/5543991560185?text="
R = "/reforma-tributaria-por-setor/"


def foto(n, sizes, extra=' loading="lazy"'):
    assert (ROOT / f"img/menu/{n}.webp").exists(), f"foto sem arquivo: {n}"
    return f'<img src="/img/menu/{n}.webp" srcset="/img/menu/{n}-m.webp 184w, /img/menu/{n}.webp 640w" sizes="{sizes}" width="640" height="427" alt=""{extra} decoding="async">'


def traco(k):
    """Linha com até 30 pontos da série; painel.js redesenha com o dado do dia."""
    v = [p[1] for p in I.IX[k]["serie"]]
    v = v[:: max(1, len(v) // 30)] + ([v[-1]] if (len(v) - 1) % max(1, len(v) // 30) else [])
    a, b = min(v), max(v)
    p = [f"{i / (len(v) - 1) * 88 + 2:.1f},{30 - (x - a) / ((b - a) or 1) * 26:.1f}" for i, x in enumerate(v)]
    x, y = p[-1].split(",")
    return f'<svg data-tr="{k}" viewBox="0 0 92 34" aria-hidden="true"><polyline points="{" ".join(p)}" fill="none" stroke="var(--to)" stroke-width="2.2" stroke-linejoin="round"/><circle cx="{x}" cy="{y}" r="3.2" fill="var(--tf)"/></svg>'


def dados(i, x):
    """Conteúdo que painel.js troca conforme o dia."""
    return f'<script type="application/json" id="{i}">{json.dumps(x, ensure_ascii=False, separators=(",", ":")).replace("</", "<" + chr(92) + "/")}</script>'


def empresa():
    return (
        '<section class="pe16" id="escritorio" aria-label="O que é a Soléo Consultoria Empresarial"><div class="wrap">'
        '<img src="/selo-soleo-360.webp" alt="Selo da Soléo Consultoria Empresarial" width="150" height="150" fetchpriority="high">'
        '<div class="tx16"><p class="ola16" id="ola16">Soléo Consultoria Empresarial</p><h1>Consultoria jurídica, contábil e administrativa para a sua empresa</h1>'
        f"<p>A <b>Soléo Consultoria Empresarial</b> atende empresas em {len(P.AREAS)} áreas, entre elas contratos, impostos e questões entre sócios. Nesta página estão as notícias, os prazos e os índices do dia.</p></div>"
        '<div class="ac16"><a class="btn" href="/pre-atendimento/" data-form>Agendar atendimento</a><button type="button" class="b16" id="ini16">Usar como página inicial</button>'
        "<small>A triagem e a primeira reunião não têm custo.</small></div></div></section>\n"
    )


def setores():
    tiles, pain = "", ""
    for i, (f, n, s) in enumerate(SETORES):
        ix, pr, (rot, tx, art) = P.SETOR[s]
        u, q, _ = PROB[pr]
        tiles += f'<button type="button" data-s="{s}" aria-pressed="{"false" if i else "true"}" aria-controls="p16-{s}">{foto(f, "(max-width:999px) 140px, 150px")}<span>{esc(n)}</span></button>'
        nums = "".join(f'<li><a href="/indices-economicos/#{k}" data-ix="{k}"><span class="n16"><small>{esc(I.nome(k))}</small><span class="v">{esc(I.valor(k).replace("% ao ano", "% a.a."))}</span></span>{traco(k)}<i>{esc(I.var(k)[0])}</i></a></li>' for k in ix)
        msg = quote(f"Olá! Vim pela página inicial, setor {n}. Gostaria de conversar sobre a minha empresa.")
        pain += (
            f'<div class="meu16 bl" id="p16-{s}"{" hidden" if i else ""}><a class="ft16" href="{R}{s}/">{foto(f, "(max-width:760px) 100vw, 420px")}<span><b>{esc(n)}: o que muda em 2027</b>Conta de exemplo, créditos e o que fazer até março</span></a>'
            f'<div class="nu16"><h3>Números do seu setor</h3><ul>{nums}</ul></div>'
            f'<div class="lk16"><h3>Por onde começar</h3><ul><li><a href="{u}"><small>Problema comum</small>{esc(q)}</a></li><li><a href="{art}"><small>{rot}</small>{esc(tx)}</a></li>'
            f'<li><a href="{WA}{msg}" target="_blank" rel="noopener" data-ct16="{s}"><small>Atendimento</small>Fale conosco sobre a sua empresa</a></li></ul></div></div>'
        )
    return (
        '<section class="pn16" id="setor"><div class="wrap"><div class="hd16"><h2>Qual é o seu negócio?</h2><a href="/reforma-tributaria-por-setor/">Ver os 100 setores</a>'
        "<p>Escolha uma vez. Quando você voltar, a página abre com os números e as dúvidas mais comuns do seu setor.</p></div>"
        f'<div class="st16" role="group" aria-label="Setores">{tiles}</div><div aria-live="polite" data-l="pt">{pain}</div></div></section>\n'
    )


def fotos_noticias(xs):
    usadas, out = set(), []
    for x in xs:
        t = f'{x["selo"]} {x["titulo"]}'
        f = next((f for r, f in P.NOTICIA if f not in usadas and re.search(r, t, re.I)), None) or next(f for f in P.NOTICIA_RESTO if f not in usadas)
        usadas.add(f)
        out.append(f)
    return out


def prazos(ref):
    """Próximas 40 datas a partir da edição, uma linha por dia."""
    dias = {dt.date.fromisoformat(d): [t, n] for d, t, n in P.PRAZOS_2026 if dt.date.fromisoformat(d) >= ref}
    for d, c, t, _ in FE.eventos():
        if d >= ref and c not in ("feriado", "comercio"):
            dias.setdefault(d, []).append(t)
    li = ""
    for i, (d, ts) in enumerate(sorted(dias.items())[:40]):
        mais = f" E mais {len(ts) - 2}." if len(ts) > 2 else ""
        li += (f'<li data-d="{d}"{" hidden" if i > 3 else ""}><time datetime="{d}">{d.day}<small>{MES[d.month - 1]}</small></time><div><em></em><b>{esc(ts[0])}</b>'
               + (f"<span>{esc(ts[1])}.{mais}</span>" if ts[1:] else "") + "</div></li>")
    return f'<div class="ag16 bl"><h3>Próximos prazos</h3><ul>{li}</ul><a href="/calendario-empresarial-2027/">Adicionar as datas de 2027 à minha agenda</a></div>'


def hoje():
    e = B.load(ROOT)[-1]
    xs = N.itens(e)[:5]
    fs = fotos_noticias(xs)
    m = xs[0]
    res = re.split(r"(?<=[.!?])\s+(?=[A-ZÀ-Ú])", m["resumo"])
    curto = res[0]
    for f in res[1:]:
        if len(curto) + len(f) > 260:
            break
        curto += " " + f
    ed = f"/boletim/{e['slug']}/"
    nt = "".join(f'<li><a class="bl" href="{esc(x["url"])}">{foto(f, "(max-width:760px) 116px, 280px")}<span><small>{esc(x["selo"])}</small><b>{esc(x["titulo"])}</b></span></a></li>' for x, f in zip(xs[1:], fs[1:]))
    return (
        f'<section class="pn16" id="economia"><div class="wrap"><div class="hd16"><h2>{"O que a semana traz para a sua empresa" if B.domingo(e) else "O que mudou na semana" if e.get("tipo") == "semana" else "O que mudou para a sua empresa"}</h2>'
        f'<a href="{ed}">Ler a edição completa</a><p><time datetime="{e["data"]}">{B.extenso(e["data"]).capitalize()}</time></p></div>'
        f'<div class="hj16"><div><a class="mc16 bl" href="{esc(m["url"])}">{foto(fs[0], "(max-width:760px) 100vw, 480px")}<span><small>{esc(m["selo"])}</small><b>{esc(m["titulo"])}</b><em>{esc(curto)}</em></span></a><ul class="nt16">{nt}</ul></div>'
        f'<div class="la16">{barra.boletim("pt", "inicio")}{prazos(dt.date.fromisoformat(e["data"]))}</div></div>{especial(e["data"])}'
        f'<div class="ixh" data-l="pt"><div class="ixg">{"".join(I.cel(k) for k in I.HOME)}</div><p class="ixm"><a href="/indices-economicos/">Ver todos os índices →</a><a href="/oportunidades/">Leilões públicos e altas do dia →</a></p></div></div></section>\n'
    )


def especial(ref):
    x = P.ESPECIAL
    if not x or ref > x["ate"]:
        return ""
    assert (ROOT / x["url"].strip("/") / "index.html").exists(), x["url"]
    li = "".join(f"<li><b>{esc(n)}</b>{esc(t)}</li>" for n, t in x["fatos"])
    return (f'<a class="es16 bl" id="especial" href="{x["url"]}">{foto(x["foto"], "(max-width:760px) 100vw, 420px")}<span><small>{esc(x["selo"])}</small><b class="t16">{esc(x["titulo"])}</b>'
            f'<em>{esc(x["texto"])}</em><i>Ler a análise completa</i></span><ul>{li}</ul></a>')


def resolver():
    li, rodizio = "", []
    for f, a, area in P.RESOLVER:
        rodizio.append([[q, f"/areas-de-atuacao/{area}/#{i}"] for i, q, *_ in PROBLEMAS[area]])
        q, u = rodizio[-1][0]
        li += f'<li><a class="bl" href="{u}">{foto(f, "(max-width:760px) 50vw, 280px")}<span><small>{esc(a)}</small><b>{esc(q)}</b></span></a></li>'
    return (
        f'<section class="pn16" id="resolver"><div class="wrap"><div class="hd16"><h2>O que você precisa resolver?</h2><a href="/problemas-da-empresa/">Ver as {len(PROB)} respostas</a>'
        f'<p>As dúvidas abaixo mudam todo dia. Cada resposta traz o passo a passo e a base legal.</p></div><ul class="rs16">{li}</ul>{dados("r16", rodizio)}</div></section>\n'
    )


def pergunta():
    q = [{"f": f, "a": a, "q": t, "o": o, "c": c, "r": (r or [PROB[i][2]])[0], "u": PROB[i][0]} for f, a, t, o, c, i, *r in P.PERGUNTAS]
    for x in q:
        assert 0 <= x["c"] < len(x["o"]) and (ROOT / f"img/menu/{x['f']}.webp").exists(), x["q"]
    x = q[0]
    ops = "".join(f'<button type="button">{esc(o)}</button>' for o in x["o"])
    return (
        '<section class="pn16" id="pergunta"><div class="wrap"><div class="hd16"><h2>Pergunta do dia</h2><p>Escolha uma resposta e veja o que a lei diz. Amanhã a pergunta é outra.</p></div>'
        f'<div class="qz16 bl">{foto(x["f"], "(max-width:760px) 100vw, 460px")}<div><small>{esc(x["a"])}</small><h3>{esc(x["q"])}</h3><div class="op16">{ops}</div><div class="rp16" aria-live="polite"><a href="{x["u"]}">Ver a resposta com a base legal</a></div></div></div>'
        f'{dados("q16", q)}</div></section>\n'
    )


def ferramentas():
    li = "".join(f'<li><a class="bl" href="{u}">{foto(f, "110px")}<span><b>{esc(n)}</b>{esc(d)}</span></a></li>' for f, n, d, u in P.FERRAMENTAS)
    return f'<section class="pn16" id="ferramentas"><div class="wrap"><div class="hd16"><h2>Ferramentas para a sua empresa</h2><a href="/materiais/">Ver os materiais para baixar</a></div><ul class="fe16">{li}</ul></div></section>\n'


def ler():
    li = "".join(f'<li><a class="bl" href="{u}"><img src="{f}" alt="" width="640" height="427" loading="lazy" decoding="async"><span>{esc(t)}</span></a></li>' for f, t, u, _ in P.LER[:3])
    return (f'<section class="pn16" id="leitura"><div class="wrap"><div class="hd16"><h2>Para ler com calma</h2><a href="/negocios-em-dados/">Negócios em Dados</a></div>'
            f'<ul class="hs16">{li}</ul><p class="cr16">Fotos desta página: Pexels e acervo próprio. <span>{" ".join(c for *_, c in P.LER[:3] if c)}</span></p>{dados("l16", P.LER)}</div></section>\n')


def entre(t, marca, novo):
    a, b = f"<!--pn16:{marca}-->", f"<!--/pn16:{marca}-->"
    assert t.count(a) == t.count(b) == 1, f"marcador {marca} na página inicial"
    return re.sub(re.escape(a) + ".*?" + re.escape(b), lambda _: a + "\n" + novo + b, t, flags=re.S)


def main():
    f = ROOT / "index.html"
    t = f.read_text(encoding="utf-8")
    t = entre(t, "topo", empresa() + setores() + hoje() + resolver())
    t = entre(t, "meio", pergunta() + ferramentas() + ler())

    def area(m):
        return f'{m[1]}<img src="/img/menu/{P.AREAS[m[2]]}-m.webp" width="92" height="62" alt="" loading="lazy" decoding="async">'

    t, n = re.subn(r'(<li><a href="/areas-de-atuacao/([\w-]+)/">)<img [^>]*>(?=<span><b>)', area, t)
    assert n == len(P.AREAS), f"áreas com foto: {n}"
    v = lambda a: hashlib.md5((ROOT / "assets" / a).read_bytes()).hexdigest()[:8]
    t = re.sub(r"<!--pn16-->.*?<!--/pn16-->", "", t, flags=re.S)
    t = t.replace("</head>", f'<!--pn16--><link rel="stylesheet" href="/assets/painel.css?v={v("painel.css")}"><script src="/assets/painel.js?v={v("painel.js")}" defer></script><!--/pn16--></head>', 1)
    f.write_text(t, encoding="utf-8")
    print(f"painel: {len(SETORES)} setores, {len(P.PERGUNTAS)} perguntas, notícias de {B.load(ROOT)[-1]['data']}")


if __name__ == "__main__":
    main()
