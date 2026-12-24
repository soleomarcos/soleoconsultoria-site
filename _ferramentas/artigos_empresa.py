#!/usr/bin/env python3
"""Artigos de direito empresarial (_dados/artigos_empresa.py), um por área.
Uso: python3 _ferramentas/artigos_empresa.py .   (depois de artigos_dados e antes do round9; idempotente)
Capas: python3 _ferramentas/covers_r5.py img/capas <slug>
"""
import hashlib
import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import artigos_dados as ad  # noqa: E402

sys.path.insert(0, str(ad.ROOT / "_dados"))
from artigos_empresa import ARTIGOS  # noqa: E402

ad.PUBLICADO = ad.REVISADO = "2026-12-23"
ad.REV_BR = "23/12/2026"
SITE, r5, r8 = ad.SITE, ad.r5, ad.r8


def baixar(url, nome, nota):
    return (f'<div class="baixar"><p><b>{html.escape(nome)}</b><small>{html.escape(nota)}</small></p>'
            f'<a href="{url}" download data-ev="baixar" aria-label="Baixar {html.escape(nome)}">Baixar grátis</a></div>')


def ln(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    return re.sub(r"\[([^\]]+)\]\((/[^)]+)\)", lambda m: f'<a href="{SITE}{m[2]}">{m[1]}</a>', s)


esc_ = lambda x: html.escape(x, quote=False)  # noqa: E731


def graf(cab, linhas, t=lambda s: s):
    _, tit, sub, fonte = cab.split("|")
    dados = []
    for x in linhas:
        nome, resto = x[1:].rsplit(" = ", 1)
        v = [c.strip() for c in resto.split("|")]
        dados.append((nome.strip(), float(v[0]), v[1], len(v) > 2))
    mx = max(d[1] for d in dados)
    li = "".join(f'<li{" class=\"on\"" if o else ""}><span class="rt">{esc_(n)}</span><span class="br"><i style="width:{max(v / mx * 100, .6):.1f}%"></i></span><b>{esc_(r)}</b></li>' for n, v, r, o in dados)
    return f'<figure class="graf"><figcaption><b>{esc_(tit)}</b><span>{esc_(sub)}</span></figcaption><ul>{li}</ul><p class="ft">Fonte: {esc_(fonte)}</p></figure>'


def md(t):
    out, ads = [], ["2386684593", "6022356477"]
    bl = [b.split("\n") for b in re.split(r"\n\s*\n", t.strip())]
    linhas = [x for b in bl for x in (*b, "")]
    i = 0
    while i < len(linhas):
        x = linhas[i].strip()
        if not x:
            i += 1
        elif x == "AD":
            out.append(r5.ad(ads.pop(0))); i += 1
        elif x.startswith("BAIXAR|"):
            out.append(baixar(*x.split("|")[1:])); i += 1
        elif x.startswith("GRAF|"):
            n = i + 1
            while n < len(linhas) and linhas[n].startswith(": "):
                n += 1
            out.append(graf(x, linhas[i + 1:n])); i = n
        elif x.startswith("### "):
            out.append(f"<h3>{ln(x[4:])}</h3>"); i += 1
        elif x.startswith("## "):
            out.append(f"<h2>{ln(x[3:])}</h2>"); i += 1
        elif x.startswith("|"):
            rows = []
            while i < len(linhas) and linhas[i].strip().startswith("|"):
                rows.append([ln(c.strip()) for c in linhas[i].strip().strip("|").split("|")] if not linhas[i].strip().startswith("| |") else [""] + [ln(c.strip()) for c in linhas[i].strip()[3:].strip("|").split("|")])
                i += 1
            w = len(rows[0])
            assert all(len(r) == w for r in rows), rows
            th = "".join(f'<th scope="col">{c}</th>' if c else '<th scope="col" aria-label="Item"></th>' for c in rows[0])
            out.append(f"<table><thead><tr>{th}</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows[1:]) + "</tbody></table>")
        elif x.startswith("- "):
            li = []
            while i < len(linhas) and linhas[i].strip().startswith("- "):
                li.append(f"<li>{ln(linhas[i].strip()[2:])}</li>"); i += 1
            out.append("<ul>" + "".join(li) + "</ul>")
        elif re.match(r"\d+\. ", x):
            li = []
            while i < len(linhas) and re.match(r"\d+\. ", linhas[i].strip()):
                li.append(f"<li>{ln(re.sub(r'^\d+\. ', '', linhas[i].strip()))}</li>"); i += 1
            out.append('<ol class="passos">' + "".join(li) + "</ol>")
        else:
            out.append(f"<p>{ln(x)}</p>"); i += 1
    return "".join(out)


POR = {a["slug"]: a for a in ARTIGOS}


def cartao(s):
    if s in POR:
        a = POR[s]
        return (s, a["chip"][0], a["chip"][1], a["title"], "Ler artigo")
    t = (ad.ROOT / f"artigos/{s}/index.html").read_text(encoding="utf-8")
    h = html.unescape(re.sub(r"<[^>]+>", "", re.search(r"<title>(.*?)</title>", t, re.S)[1])).split(" | ")[0]
    return (s, "consult", "Reforma Tributária" if "reforma" in s or "cbs" in s else "Gestão", h, "Ler artigo")


def monta(a):
    x = dict(a)
    corpo = md(a["corpo"])
    x["body"] = (f'<div class="resp"><p><b>Resposta curta:</b> {html.escape(a["curta"], quote=False)}</p></div>' + corpo
                 + ad.pitch(html.escape(a["pitch"], quote=False)) + ad.cta(a["msg"], html.escape(a["chamada"], quote=False)))
    n = len(re.sub(r"<[^>]+>", " ", corpo + " ".join(q + " " + r for q, r in a["faq"])).split())
    x["min"] = max(4, round(n / 200))
    x["leia"] = [cartao(s) for s in a["leia"]]
    return x


if __name__ == "__main__":
    ad.CSS += f'<link rel="stylesheet" href="/assets/r13.css?v={hashlib.sha1((ad.ROOT / "assets/r13.css").read_bytes()).hexdigest()[:8]}">'
    for a in reversed(ARTIGOS):
        x = monta(a)
        assert len(x["title"]) <= 62 and 110 <= len(x["desc"]) <= 165, (x["slug"], len(x["title"]), len(x["desc"]))
        ad.PUBLICADO = ad.REVISADO = a.get("data", "2026-12-23")
        ad.REV_BR = "/".join(reversed(ad.PUBLICADO.split("-")))
        css = ad.CSS
        if "GRAF|" in a["corpo"]:
            ad.CSS += f'<link rel="stylesheet" href="/assets/estudos.css?v={hashlib.sha1((ad.ROOT / "assets/estudos.css").read_bytes()).hexdigest()[:8]}">'
        ad.page(x)
        ad.CSS = css
        ad.indices(x)
        p = ad.ROOT / f"artigos/{x['slug']}/index.html"
        ad.autores(p)
        r8.patch(p)
    print(len(ARTIGOS), "artigos")
