# -*- coding: utf-8 -*-
"""Notícias do dia no site, a partir da edição mais recente do boletim.

1. boletim/noticias.json: manchetes que o assets/noticias.js mostra na lateral. Os artigos não mudam
   todo dia; só este arquivo muda.
2. Home em português: manchete e quatro notícias entre <!--noticias--> e <!--/noticias--> (texto na página).
3. Lateral de artigos, setores, áreas e edições: <div data-noticias="lateral">, vazio, preenchido pelo script.
   Se outro gerador já pôs o <div>, só acrescenta o script.

Idempotente. Rodar depois do en_empresas (e do indices, quando existir) e antes do paleta.
Uso: python3 _ferramentas/noticias.py .
     python3 _ferramentas/noticias.py . --numeros   imprime o bloco "numeros" da edição, de dados/indices.json
"""
import hashlib, html, json, re, sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import boletim as B

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
esc = html.escape
LATERAL = '<div data-noticias="lateral"></div>'
# dentro do marcador da rodada 11, que os outros geradores já limpam do molde
MARCA = re.compile(r'<!--r11--><!--nt-->.*?<!--/nt--><!--/r11-->', re.S)

# chave em indices.json: (nome, casas decimais, prefixo, sufixo)
NUMEROS = {
    "dolar": ("Dólar", 2, "R$ ", ""),
    "selic": ("Selic", 2, "", "% ao ano"),
    "ipca": ("IPCA em 12 meses", 2, "", "%"),
    "igpm": ("IGP-M em 12 meses", 2, "", "%"),
    "petroleo": ("Petróleo Brent", 2, "US$ ", ""),
    "gasolina": ("Gasolina", 2, "R$ ", " o litro"),
    "soja": ("Soja", 2, "R$ ", " a saca"),
    "boi": ("Boi gordo", 2, "R$ ", " a arroba"),
}


def num(v, casas=2):
    return f"{v:,.{casas}f}".replace(",", "x").replace(".", ",").replace("x", ".")


def numeros():
    d = json.loads((ROOT / "dados/indices.json").read_text(encoding="utf-8"))["indices"]
    out = []
    for k, (nome, casas, pre, suf) in NUMEROS.items():
        x = d.get(k)
        if not x or x.get("valor") is None:
            continue
        var = ""
        if x.get("variacao") is not None:
            un = " p.p." if x.get("variacao_tipo") == "pp" else "%"
            var = f"{'+' if x['variacao'] > 0 else ''}{num(x['variacao'])}{un} {x.get('variacao_periodo', '')}".strip()
        out.append({"nome": nome, "valor": pre + num(x["valor"], casas) + suf, "variacao": var,
                    "data": date.fromisoformat(x["data"]).strftime("%m/%Y" if k in ("ipca", "igpm") else "%d/%m/%Y"), **({"fonte_nome": x["fonte"]} if isinstance(x.get("fonte"), str) else {})})
    return out


def itens(e):
    ordem = B.por_editoria(e) if B.noticiario(e) else range(len(e["noticias"]))
    vistos, out, resto = set(), [], []
    for i in ordem:  # uma notícia de cada editoria antes de repetir
        n = e["noticias"][i]
        x = {"selo": B.selo(n)[0], "titulo": n["titulo"], "resumo": n["resumo"], "url": f"/boletim/{e['slug']}/#n{i + 1}"}
        k = n.get("editoria") or n.get("tribunal")
        (resto if k in vistos else out).append(x)
        vistos.add(k)
    return out + resto


def bloco_home(e, xs):
    m, menores = xs[0], xs[1:5]
    li = "".join(f'<li><a href="{esc(x["url"])}"><span>{esc(x["selo"])}</span>{esc(x["titulo"])}</a></li>' for x in menores)
    muda = "".join(f"<li>{esc(x)}</li>" for x in e.get("o_que_muda", []))
    muda = f'<div class="nt-e"><h4>{B.MUDA}</h4><ul>{muda}</ul></div>' if muda else ""
    return (f'<div class="nth"><h3>Notícias do dia</h3><p class="nt-d"><time datetime="{e["data"]}">{B.extenso(e["data"]).capitalize()}</time></p>'
            f'<a class="nt-m" href="{esc(m["url"])}"><span>{esc(m["selo"])}</span><b>{esc(m["titulo"])}</b><em>{esc(m["resumo"])}</em></a>{muda}'
            f'<ul class="nt-o">{li}</ul><p class="nt-l"><a href="/boletim/{e["slug"]}/">Ler a edição completa</a> <a href="/boletim/#inscrever">Receber por e-mail</a></p></div>')


def versao(nome):
    return hashlib.md5((ROOT / "assets" / nome).read_bytes()).hexdigest()[:8]


def main():
    if "--numeros" in sys.argv:
        print(json.dumps(numeros(), ensure_ascii=False, indent=1))
        return
    e = B.load(ROOT)[-1]
    xs = itens(e)
    d = {"data": e["data"], "edicao": f"/boletim/{e['slug']}/", "o_que_muda": e.get("o_que_muda", []), "itens": [{k: x[k] for k in ("selo", "titulo", "url")} for x in xs[:5]]}
    (ROOT / "boletim/noticias.json").write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    css = f'<!--r11--><!--nt--><link rel="stylesheet" href="/assets/noticias.css?v={versao("noticias.css")}"><!--/nt--><!--/r11-->'
    js = f'<!--r11--><!--nt--><script defer src="/assets/noticias.js?v={versao("noticias.js")}"></script><!--/nt--><!--/r11-->'
    home = ROOT / "index.html"
    t = o = home.read_text(encoding="utf-8")
    tem_home = "<!--noticias-->" in t and "<!--/noticias-->" in t
    if tem_home:
        t = MARCA.sub("", t)
        t = re.sub(r"<!--noticias-->.*?<!--/noticias-->", lambda _: f"<!--noticias-->{bloco_home(e, xs)}<!--/noticias-->", t, flags=re.S)
        t = t.replace("</head>", css + "</head>", 1)
        if t != o:
            home.write_text(t, encoding="utf-8")
    n = 0
    for f in sorted(ROOT.rglob("index.html")):
        rel = f.relative_to(ROOT).as_posix()
        if rel.startswith(("_", ".git", "en/", "es/", "pt-pt/", "boletim/email/")) or f == home:
            continue
        t = o = f.read_text(encoding="utf-8")
        t = MARCA.sub("", t)
        if 'class="lat11"' not in t:
            continue
        if LATERAL not in t:
            t = t.replace('<div class="sug11">', f"<!--r11--><!--nt-->{LATERAL}<!--/nt--><!--/r11-->" + '<div class="sug11">', 1)
        t = t.replace("</head>", css + "</head>", 1).replace("</body>", js + "</body>", 1)
        n += 1
        if t != o:
            f.write_text(t, encoding="utf-8")
    print(f"noticias: {len(xs)} da edição de {e['data']}, lateral em {n} páginas, home {'atualizada' if tem_home else 'sem o espaço <!--noticias-->'}")


if __name__ == "__main__":
    main()
