# -*- coding: utf-8 -*-
"""Barras laterais do site: assinatura do boletim sempre no topo, índices, notícias, sugestões e contato.

- boletim(), contato() e NOTICIAS são os blocos usados também por round11.py (artigos, áreas, setores e edições),
  idiomas.py (EN/ES) e indices.py (páginas iniciais). aula() é a faixa da próxima aula, que fica presa abaixo das cotações.
- main() põe a barra única à esquerda nas páginas que não têm barra própria. É chamado por indices.py, que preenche os números
  em seguida; as manchetes vêm de noticias.py. O envio do formulário está em assets/r11.js.
"""

import hashlib, html, re, sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
esc = html.escape
NOTICIAS = '<div data-noticias="lateral"></div>'
T = {
    "pt": dict(
        nl="Boletim e notícias",
        t="Boletim diário",
        p="As notícias que mudam o dia da empresa, de segunda a sábado.",
        e="Seu melhor e-mail",
        c="Quero receber o boletim e li a",
        pp="Política de Privacidade",
        b="Assinar o boletim",
        ix="Economia hoje",
        barra="Boletim, índices e sugestões",
        leia="Leia também",
        ct="Precisa decidir isso na sua empresa?",
        cp="A primeira conversa não tem custo.",
        cb="Fale conosco",
        tema="Trocar entre modo claro e escuro",
        aula="Aula gratuita · {0:%d/%m}, {0:%H}h",
        ins="Inscreva-se",
    ),
    "pt-pt": dict(
        nl="Boletim e notícias",
        t="Boletim diário",
        p="O que mudou hoje para as empresas no Brasil, de segunda a sábado.",
        e="O seu e-mail",
        c="Quero receber o boletim e li a",
        pp="Política de Privacidade",
        b="Assinar o boletim",
        ix="Economia hoje",
        barra="Boletim, índices e sugestões",
        leia="Leia também",
        ct="Precisa de decidir isto na sua empresa?",
        cp="A primeira conversa não tem custo.",
        cb="Fale connosco",
        tema="Alternar entre modo claro e escuro",
        aula="Aula gratuita · {0:%d/%m}, {0:%H}h de Brasília",
        ins="Inscreva-se",
    ),
    "en": dict(
        nl="Bulletin",
        t="Daily bulletin",
        p="What changed today for companies in Brazil. Free, written in Portuguese.",
        e="Your email",
        c="I want to receive the bulletin and have read the",
        pp="Privacy Policy (in Portuguese)",
        b="Get the bulletin",
        ix="Brazil's economy today",
        barra="Bulletin, indicators and suggestions",
        leia="Read next",
        ct="Is this a decision your company has to make?",
        cp="The first conversation is free.",
        cb="Contact us",
        tema="Switch between light and dark mode",
        aula="Free class in Portuguese · {1} {0.day}, {0:%H}:00 Brasília",
        ins="Sign up",
    ),
    "es": dict(
        nl="Boletín",
        t="Boletín diario",
        p="Qué cambió hoy para las empresas en Brasil. Gratuito y escrito en portugués.",
        e="Su correo electrónico",
        c="Quiero recibir el boletín y leí la",
        pp="Política de Privacidad (en portugués)",
        b="Recibir el boletín",
        ix="Economía de Brasil hoy",
        barra="Boletín, indicadores y sugerencias",
        leia="Lea también",
        ct="¿Su empresa tiene que decidir sobre esto?",
        cp="La primera conversación es gratuita.",
        cb="Contáctenos",
        tema="Cambiar entre modo claro y oscuro",
        aula="Clase gratuita en portugués · {0:%d/%m}, {0:%H} h de Brasilia",
        ins="Inscríbase",
    ),
}


FONTE = "https://www.google.com/preferences/favorites?q=soleoconsultoria.com.br"


def boletim(lang, origem, setor=None):
    """setor = (slug, nome): nas páginas de setor, o convite cita o setor e a inscrição guarda de onde veio."""
    x = T[lang]
    p = x["p"]
    if setor:
        origem, p = f"setor-{setor[0]}", f"Economia, tributos e tribunais, de segunda a sábado, para quem trabalha no setor de {esc(setor[1])}."
    # link oficial do Google para marcar o site como favorito; fora da página inicial, onde o campo fica em grade
    fonte = f'<a class="fp18" href="{FONTE}" target="_blank" rel="noopener">Marcar nosso site como favorito no Google</a>' if lang == "pt" and origem != "inicio" else ""
    return (
        f'<form class="nl15" data-nl15 novalidate><b>{x["t"]}</b><p>{p}</p>'
        f'<input type="email" name="email" required autocomplete="email" placeholder="{x["e"]}" aria-label="{x["e"]}">'
        '<input class="hp11" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">'
        f'<input type="hidden" name="origem" value="barra-{origem}{"" if lang == "pt" else "-" + lang}">'
        f'<label><input type="checkbox" name="aceite" value="sim" required><span>{x["c"]} <a href="/politica-de-privacidade/">{x["pp"]}</a>.</span></label>'
        f'<button type="submit">{x["b"]}</button><p class="ms15" role="status"></p></form>{fonte}'
    )


def contato(lang, destino=None):
    x = T[lang]
    d = destino or "https://wa.me/5543991560185?text=" + quote(
        "Olá! Estou no site e quero falar sobre a minha empresa."
    )
    alvo = "" if destino else ' target="_blank" rel="noopener"'
    return f'<div class="ct15 fix15"><b>{x["ct"]}</b><p>{x["cp"]}</p><a href="{d}"{alvo}>{x["cb"]}</a></div>'


def aula(lang, r5):
    if not r5.PROXIMAS:
        return ""
    a, x = r5.PROXIMAS[0], T[lang]
    d = r5.parse(a["inicio"])
    q = x["aula"].format(
        d, "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()[d.month - 1]
    )
    s = ' lang="pt-BR"' if lang in ("en", "es") else ""
    return f'<div class="au15"><a href="/aulas/#{a["id"]}"><b>{q}</b> <span{s}>{esc(a["titulo"])}</span> <u>{x["ins"]}</u></a></div>'


# páginas de entrada quando não há sugestão pelo tema
PADRAO = (
    "/artigos/adiamento-reforma-tributaria-cbs-ibs-marco-2027/",
    "/problemas-da-empresa/",
    "/artigos/como-precificar-com-cbs-e-ibs/",
    "/areas-de-atuacao/contratos-empresariais/",
    "/calculadora-custo-funcionario/",
    "/negocios-em-dados/",
)


def lista(xs):
    return (
        "<ul>"
        + "".join(
            f'<li><a href="{u}" data-c11="lateral"><img src="{i}" width="72" height="54" alt="" loading="lazy" decoding="async"><span>{esc(t)}</span></a></li>'
            for u, t, i in xs
        )
        + "</ul>"
    )


def limpa(t):
    return re.sub(r"<!--lt15-->.*?<!--/lt15-->", "", t, flags=re.S)


def main():
    import round11 as r11

    C = r11.catalogo()
    est = {}
    for lang, cam in (("en", "insights"), ("es", "estudios")):
        t = limpa((ROOT / lang / cam / "index.html").read_text(encoding="utf-8"))
        est[lang] = [
            (u, html.unescape(re.sub(r"<[^>]+>", "", b)), i)
            for u, i, b in re.findall(
                r'<a class="est[^"]*" href="([^"]+)".*?<img src="([^"]+)".*?<b>(.*?)</b>',
                t,
                re.S,
            )
        ]
        assert len(est[lang]) > 5, f"sem estudos em {lang}"
    n = 0
    for f in [*sorted(ROOT.rglob("index.html")), ROOT / "404.html"]:
        rel = f.relative_to(ROOT).as_posix()
        if rel.startswith(("_", ".git", "boletim/email/")):
            continue
        o = f.read_text(encoding="utf-8")
        t = limpa(o)
        m = re.search(r"<main[^>]*>", t)
        if m and 'id="inicio"' not in m[0] and 'class="lat11' not in t:
            u = "/" + rel.replace("index.html", "")
            lang = u.split("/")[1] if u.split("/")[1] in T else "pt"
            if lang == "pt":
                g = C.get(u)
                xs = (
                    r11.sugestoes(g, C, set(), 5)
                    if g and getattr(g, "temas", None)
                    else []
                )
                xs = [k for k in xs if k.capa][:5] or [
                    C[p] for p in PADRAO if p != u and C[p].capa
                ][:5]
                sug, ct = [(k.url, k.titulo, k.capa) for k in xs], contato("pt")
            else:
                e = [x for x in est[lang] if x[0] != u]
                i = int(hashlib.md5(u.encode()).hexdigest(), 16) % len(e)
                sug, ct = (e + e)[i : i + 5], contato(
                    lang, "#contact" if 'id="contact"' in t else f"/{lang}/#contato"
                )
            x = T[lang]
            lat = (
                f'<aside class="lat11 uni15" aria-label="{x["barra"]}"><div class="st11">{boletim(lang, "pagina")}{NOTICIAS if lang == "pt" else ""}'
                f'<div class="sug11"><b>{x["leia"]}</b>{lista(sug)}</div>{ct}</div></aside>'
            )
            est15 = "" if re.search(r'class="[^"]*\b(?:wide|idx)\b', m[0]) else " est15"
            t = (
                t[: m.start()]
                + f'<!--lt15--><div class="fx15{est15}"><!--/lt15-->'
                + t[m.start() :].replace(
                    "</main>", f"</main><!--lt15-->{lat}</div><!--/lt15-->", 1
                )
            )
            n += 1
        if t != o:
            f.write_text(t, encoding="utf-8")
    print(f"barra: barra lateral única em {n} páginas")


if __name__ == "__main__":
    main()
