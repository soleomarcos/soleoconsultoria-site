#!/usr/bin/env python3
"""Formato de portal: menu lateral que abre em todas as páginas em português e capa de jornal em /artigos/.

Uso: python3 _ferramentas/portal.py .   (depois de idiomas, en_empresas, indices e noticias; antes do paleta)
O menu é montado por assets/portal.js, gerado aqui: só entram páginas que existem.
"""
import hashlib
import json
import re
import sys
from html import escape as esc
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
sys.path[:0] = [str(ROOT / "_ferramentas"), str(ROOT / "_dados")]
from secoes import FIXOS, PADRAO, SECOES  # noqa: E402

SITE = "https://www.soleoconsultoria.com.br"
ler = lambda p: (ROOT / p).read_text(encoding="utf-8")
bl = lambda s: f"<!--pt14-->{s}<!--/pt14-->"
tira = lambda t: re.sub(r"<!--pt14-->.*?<!--/pt14-->", "", t, flags=re.S)
existe = lambda u: (ROOT / u.split("#")[0].strip("/") / "index.html").exists()
data = lambda d: "/".join(reversed(d.split("-")))


# ---------- artigos ----------
def artigos():
    t = tira(ler("artigos/index.html"))
    dados = set(re.findall(r"/artigos/([\w-]+)/", re.search(r"<main.*?</main>", ler("negocios-em-dados/index.html"), re.S)[0]))
    out = []
    for m in re.finditer(r'<a class="card[^>]*?/artigos/([\w-]+)/"[^>]*>(.*?)</a>', t, re.S):
        s, c = m[1], m[2]
        p = ler(f"artigos/{s}/index.html")
        chip = re.search(r'<span class="chip ([^"]*)">([^<]*)', c)
        out.append(dict(
            slug=s, url=f"/artigos/{s}/", chip=chip[2], cls=chip[1],
            titulo=re.search(r"<h2>(.*?)</h2>", c, re.S)[1], desc=re.search(r'class="desc">(.*?)</span>', c, re.S)[1],
            data=re.search(r'"datePublished": ?"(\d{4}-\d\d-\d\d)', p)[1],
            sec=FIXOS.get(s) or ("dados" if s in dados else None) or next((i for i, _, e in SECOES if chip[2] in e), PADRAO)))
    return out


def img(s, tam, lazy=True):
    return (f'<img src="/img/capas/{s}-640.webp" srcset="/img/capas/{s}-640.webp 640w, /img/capas/{s}.webp 1200w" sizes="{tam}" width="1200" height="630" alt=""'
            + (' loading="lazy"' if lazy else "") + ' decoding="async">')


def capa(A):
    top = A[0]
    ord_ = sorted(A[1:], key=lambda a: a["data"], reverse=True)  # estável: em empate vale a ordem da lista
    ult = ord_[:6]
    li = lambda a: f'<li><a href="{a["url"]}"><b>{a["titulo"]}</b><span>{esc(a["chip"])} · {data(a["data"])}</span></a></li>'
    h = (f'<section class="cp14" aria-label="Destaques"><a class="mc14" href="{top["url"]}">{img(top["slug"], "(max-width:900px) 100vw, 720px", False)}'
         f'<span class="k14">{esc(top["chip"])}</span><h2>{top["titulo"]}</h2><p>{top["desc"]}</p><span class="d14">{data(top["data"])}</span></a>'
         f'<div class="ul14"><h2>Últimas</h2><ul>{"".join(map(li, ult))}</ul></div></section>')
    # notícias: edições do boletim
    b = ler("boletim/index.html")
    ed = re.findall(r'<li><a href="(?:https://www\.soleoconsultoria\.com\.br)?(/boletim/[^"]+)"><time datetime="[^"]*">([^<]*)</time><b>(.*?)</b>', b, re.S)[:4]
    h += ('<section class="nt14"><div class="hd14"><h2>Notícias</h2><a href="/boletim/">Todas as edições do boletim →</a></div><ul>'
          + "".join(f'<li><a href="{u}"><span>{d}</span><b>{x}</b></a></li>' for u, d, x in ed) + "</ul></section>")
    dc = re.findall(r'<article class="dec"[^>]*><p class="mt"><b>(.*?)</b>\s*([\d/]+)</p><h3[^>]*>(.*?)</h3>', ler("decisoes-e-economia/index.html"), re.S)
    dc = sorted(dc, key=lambda x: x[1].split("/")[::-1], reverse=True)[:4]
    h += ('<section class="nt14"><div class="hd14"><h2>Decisões dos tribunais</h2><a href="/decisoes-e-economia/">Todas as decisões →</a></div><ul>'
          + "".join(f'<li><a href="/decisoes-e-economia/"><span>{o} · {d}</span><b>{x}</b></a></li>' for o, d, x in dc) + "</ul></section>")
    vistos = {top["slug"]}
    h += '<div class="sc14">'
    for i, nome, _ in SECOES:
        g = [a for a in ord_ if a["sec"] == i and a["slug"] not in vistos][:4]
        if not g:
            continue
        p, *r = g
        h += (f'<section id="{i}"><h2>{nome}</h2><a class="pr14" href="{p["url"]}">{img(p["slug"], "(max-width:700px) 100vw, 540px")}<b>{p["titulo"]}</b></a>'
              + (f'<ul>{"".join(map(li, r))}</ul>' if r else "") + "</section>")
    h = h.replace('<section id="dados"><h2>Negócios em Dados</h2>', '<section id="dados"><h2><a href="/negocios-em-dados/">Negócios em Dados</a></h2>')
    return h + '</div><h2 class="td14" id="todos">Todos os artigos</h2>'


# ---------- menu ----------
def menu(A):
    from round6 import RANK
    sec = {a["sec"] for a in A}
    home = ler("index.html")
    eco = re.search(r"<!--(?:indices|noticias)-->\s*<(?!!--/)", home)
    ok = lambda xs: [[n, u] for n, u in xs if existe(u)]
    f = lambda i: [["Todos os textos", f"/artigos/#{i}"]] if i in sec else []
    # oito grupos aprovados pelo Marcos em 23/12; grupo ou item sem página não aparece
    g = [
        ["Notícias", 1, ([["Economia hoje", "/#economia"]] if eco else []) + ok([("Boletim diário", "/boletim/"), ("Tribunais e leis", "/decisoes-e-economia/")])],
        ["Indicadores", 0, ok([("Painel de índices", "/indices-economicos/"), ("Agenda econômica", "/indices-economicos/#agenda")])],
        ["Artigos", 1, ok([("Manchete e últimas", "/artigos/"), ("Negócios em Dados", "/negocios-em-dados/")])
         + [[n, f"/artigos/#{i}"] for i, n, _ in SECOES if i in sec and i not in ("dados", "colunas", "pessoas")]
         + ok([("Trilhas por tema", "/temas/"), ("84 problemas da empresa", "/problemas-da-empresa/")])],
        ["Colunas", 0, f("colunas")],
        ["Pessoas e empresas", 0, f("pessoas")],
        ["Oportunidades", 0, ok([("Bolsa e leilões públicos", "/oportunidades/"), ("Licitações abertas", "/licitacoes-abertas/")])],
        ["Setores", 0, [["Todos os 100 setores", "/reforma-tributaria-por-setor/"]] + [[n["nome"], f"/reforma-tributaria-por-setor/{n['slug']}/"] for n in RANK[:10]]],
        ["Ferramentas", 0, ok([("Simulador de CBS e IBS", "/simulador-cbs-ibs/"), ("Diagnóstico empresarial", "/diagnostico-empresarial/"), ("Materiais para baixar", "/materiais/"), ("Custo de um funcionário", "/calculadora-custo-funcionario/"), ("Calendário empresarial 2027", "/calendario-empresarial-2027/"), ("Monte seu pacote", "/monte-seu-pacote/"), ("Glossário", "/glossario-reforma-tributaria/"), ("Mapa do site", "/mapa-do-site/")])],
        ["A consultoria", 2, ok([("Pré-atendimento", "/pre-atendimento/"), ("Serviços", "/servicos/"), ("Áreas de atuação", "/areas-de-atuacao/"), ("Aulas", "/aulas/"), ("Parceiros", "/parceiros/"), ("Sobre", "/sobre/")])],
    ]
    return g


JS = r"""/* Menu lateral do portal. Gerado por _ferramentas/portal.py: não editar à mão. */
(()=>{const G=__G__;
const bs=document.querySelectorAll('.pm14');if(!bs.length||!window.HTMLDialogElement)return;let d;
const el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x)e.textContent=x;return e};
const fecha=()=>d.close();
function monta(){d=el('dialog','dw14');d.setAttribute('aria-label','Menu do site');
const h=el('div','dh14');const c=el('a','in14','Página inicial');c.href='/';c.insertAdjacentHTML('afterbegin','<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M3 11.5 12 4l9 7.5M5.5 9.8V20h13V9.8M10 20v-6h4v6"/></svg>');c.onclick=e=>{fecha();if(location.pathname==='/'){e.preventDefault();scrollTo(0,0)}};h.append(c);const x=el('button','','×');x.type='button';x.setAttribute('aria-label','Fechar menu');x.onclick=fecha;h.append(x);d.append(h);
const f=el('form');f.action='/mapa-do-site/';f.setAttribute('role','search');const l=el('label','','Buscar no site');l.htmlFor='q14';const w=el('div');const i=el('input');i.id='q14';i.name='q';i.type='search';i.placeholder='Ex.: sócio, multa, nota fiscal';const s=el('button','','Buscar');w.append(i,s);f.append(l,w);d.append(f);
for(const [n,o,ls] of G){if(!ls.length)continue;const g=el('details');g.open=!!o||ls.some(k=>k[1]===location.pathname);g.append(el('summary','',n));const u=el('ul');for(const [t,h] of ls){const a=el('a','',t);a.href=h;if(h===location.pathname)a.setAttribute('aria-current','page');a.onclick=fecha;const li=el('li');li.append(a);u.append(li)}g.append(u);if(o===2){g.className='fx14';const w=el('a','fc14','Fale conosco');w.href='__WA__';w.target='_blank';w.rel='noopener';g.append(w)}d.append(g)}
d.addEventListener('click',e=>{if(e.target===d)fecha()});d.addEventListener('close',()=>bs.forEach(b=>b.setAttribute('aria-expanded','false')));document.body.append(d)}
bs.forEach(b=>b.addEventListener('click',()=>{if(!d)monta();d.showModal();b.setAttribute('aria-expanded','true')}))})();
"""

CSS = """/* Portal: botão e menu lateral, capa de /artigos/. Gerado por _ferramentas/portal.py. */
.pm14{display:inline-flex;align-items:center;gap:9px;flex:none;min-width:44px;min-height:44px;padding:0 12px;border:1px solid rgba(255,255,255,.25);border-radius:4px;background:transparent;color:#fff;font:600 14.5px/1 Inter,system-ui,sans-serif;cursor:pointer}
.pm14:hover{border-color:#c89f54}.pm14:focus-visible,.dw14 :focus-visible{outline:3px solid #c89f54;outline-offset:2px}
.pm14 i{display:block;width:18px;height:12px;border-top:2px solid currentColor;border-bottom:2px solid currentColor;position:relative}.pm14 i::after{content:"";position:absolute;left:0;right:0;top:3px;height:2px;background:currentColor}
header .tog8,header .menu-tog{display:none!important}header.top .brand,header.hd8 .brand8{margin-right:auto}
@media(max-width:1230px){header.top #site-nav{display:none!important}header.top .hdr-cta{display:inline-flex}}
@media(max-width:620px){.pm14{padding:0 12px}.pm14 span{display:none}header.top .hdr-cta{display:none}}
.dw14{position:fixed;inset:0 auto 0 0;margin:0;width:min(360px,88vw);height:100%;max-height:none;box-sizing:border-box;border:0;border-right:3px solid #c89f54;padding:0 22px 40px;background:#fff;color:#1f2937;overflow-y:auto;overscroll-behavior:contain;font:400 16px/1.4 Inter,system-ui,sans-serif}
.dw14::backdrop{background:rgba(11,29,64,.55)}
.dh14{display:flex;justify-content:space-between;align-items:center;position:sticky;top:0;background:#fff;padding:14px 0 10px;z-index:1}.dh14{gap:10px}.in14{display:flex;flex:1;align-items:center;justify-content:center;gap:10px;min-height:46px;border-radius:6px;border:1px solid #c89f54;background:#0b1d40;color:#fff;font-weight:600;text-decoration:none;box-shadow:var(--bb)}.in14 svg{color:#c89f54;flex:none}.in14:hover{background:#132a55}.dh14 button{width:44px;height:44px;border:0;background:none;font-size:30px;line-height:1;color:#0b1d40;cursor:pointer}
.dw14 form{margin:4px 0 14px}.dw14 label{display:block;font-size:14px;font-weight:600;margin:0 0 6px;color:#0b1d40}.dw14 form div{display:flex}.dw14 input{flex:1;min-width:0;font:400 16px/1.3 Inter,system-ui,sans-serif;border:1px solid #6b7280;border-radius:4px 0 0 4px;padding:10px 12px}.dw14 form button{border:0;background:#0b1d40;color:#fff;font:600 15px/1 Inter,system-ui,sans-serif;padding:0 14px;border-radius:0 4px 4px 0;cursor:pointer}
.dw14 details{border-top:1px solid #cbd5e1}.dw14 summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center;min-height:48px;font-weight:700;color:#0b1d40}.dw14 summary::-webkit-details-marker{display:none}.dw14 summary::after{content:"+";font-size:22px;font-weight:400;color:#86662c}.dw14 details[open] summary::after{content:"–"}
.fx14{background:#f4ead6;margin:18px -22px 0;padding:4px 22px 20px}.fc14{display:block;text-align:center;background:#0b1d40;color:#fff;font-weight:600;text-decoration:none;border-radius:4px;padding:14px}.fc14:hover{background:#132a55}
.dw14 ul{list-style:none;margin:0;padding:0 0 12px}.dw14 li a{display:block;padding:10px 0 10px 12px;border-left:2px solid #cbd5e1;color:#1f2937;text-decoration:none;text-align:left}.dw14 li a:hover,.dw14 li a[aria-current]{border-color:#c89f54;color:#0b1d40;font-weight:600}
main.m8 .cp14 h2,main.m8 .nt14 h2,main.m8 .sc14 h2{margin:0}
.cp14{display:grid;grid-template-columns:minmax(0,1.9fr) minmax(0,1fr);gap:44px;padding-bottom:34px}
.mc14{display:block;color:#1f2937;text-decoration:none}.mc14 img{display:block;width:100%;height:auto;border-radius:4px;margin-bottom:16px}.mc14 h2{font-size:38px!important;line-height:1.15!important;margin:6px 0 10px!important}.mc14:hover h2{text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:5px}.mc14 p{margin:0 0 8px;font-size:18px;line-height:1.55;text-align:left}
.k14{font-size:13px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#86662c}.d14{font-size:14px;color:#4b5563}
.ul14 h2,.sc14 h2,.nt14 h2{font-size:25px!important;border-top:3px solid #0b1d40;padding-top:10px}
.ul14 ul,.sc14 ul,.nt14 ul{list-style:none;margin:0;padding:0}.ul14 li,.sc14 li{border-bottom:1px solid #cbd5e1}.ul14 li a,.sc14 li a{display:block;padding:12px 0;color:#0b1d40;text-decoration:none;text-align:left}.ul14 b,.sc14 li b,.nt14 b{font-weight:600;font-size:16.5px;line-height:1.35;display:block}.ul14 li span,.sc14 li span{display:block;font-size:13.5px;color:#4b5563;margin-top:4px}.ul14 a:hover b,.sc14 a:hover b,.nt14 a:hover b{text-decoration:underline;text-underline-offset:3px}
.nt14{padding:0 0 38px}.hd14{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:end;gap:6px 20px;border-top:3px solid #0b1d40;padding-top:10px}.nt14 h2{border:0;padding:0}.hd14 a{font-weight:600;padding:8px 0}
.nt14 ul{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px;margin-top:12px}.nt14 li{border-left:1px solid #cbd5e1;padding-left:16px}.nt14 li a{color:#0b1d40;text-decoration:none;display:block;text-align:left}.nt14 li span{display:block;font-size:13.5px;color:#86662c;font-weight:600;margin-bottom:5px}
.sc14{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:40px 44px;padding-bottom:44px}.pr14{display:block;color:#0b1d40;text-decoration:none;margin-top:14px;text-align:left}.pr14 img{display:block;width:100%;height:auto;border-radius:4px;margin-bottom:12px}.pr14 b{display:block;font:400 23px/1.25 "Playfair Display",Georgia,serif;padding-bottom:12px;border-bottom:1px solid #cbd5e1}
.sc14 section{min-width:0}main.m8 .td14{border-top:3px solid #0b1d40;padding-top:12px;margin:0 0 16px}
.cp14,.sc14{align-items:stretch}.cp14{gap:20px;padding-bottom:20px}.sc14{gap:20px;padding-bottom:20px}.mc14,.ul14,.nt14,.sc14>section{background:#fff;border:1px solid #cbd5e1;border-radius:8px;box-shadow:0 1px 2px rgba(11,29,64,.06);padding:20px;box-sizing:border-box}
.nt14{margin:0 0 20px}.ul14 h2,.sc14 h2,.hd14{border-top:0;padding-top:0}.ul14 h2,.sc14 h2{border-bottom:2px solid #0b1d40;padding-bottom:10px}.hd14{border-bottom:2px solid #0b1d40;padding-bottom:6px}.nt14 ul{margin-top:18px}.nt14 li:first-child{border-left:0;padding-left:0}.ul14 li,.sc14 li{border-color:#e5e7eb}.ul14 li:last-child,.sc14 li:last-child{border-bottom:0}.ul14 li:last-child a,.sc14 li:last-child a{padding-bottom:0}.pr14 b{border-color:#e5e7eb}main.m8 .td14{border-top:0;border-bottom:2px solid #0b1d40;padding:16px 0 10px}
@media(max-width:900px){.cp14{grid-template-columns:minmax(0,1fr);gap:30px}.mc14 h2{font-size:29px!important}.nt14 ul{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:620px){.nt14 ul,.sc14{grid-template-columns:minmax(0,1fr)}.nt14 ul{gap:16px}.nt14 li{border-left:0;padding-left:0;border-top:1px solid #e5e7eb;padding-top:14px}.nt14 li:first-child{border-top:0;padding-top:0}.mc14,.ul14,.nt14,.sc14>section{padding:16px}.pr14 b{font-size:21px}}
"""


def main():
    A = artigos()
    f = ROOT / "artigos/index.html"
    t = tira(f.read_text(encoding="utf-8"))
    t = re.sub(r'(<main class="idx[^>]*>)', lambda m: m[1] + bl(capa(A)), t, count=1)
    f.write_text(t, encoding="utf-8")
    from round8 import WA_MSG, wa
    js = JS.replace("__WA__", wa(WA_MSG)).replace("__G__", json.dumps(menu(A), ensure_ascii=False, separators=(",", ":")))
    (ROOT / "assets/portal.js").write_text(js, encoding="utf-8")
    (ROOT / "assets/portal.css").write_text(CSS, encoding="utf-8")
    v = lambda s: hashlib.md5(s.encode()).hexdigest()[:8]
    cab = bl(f'<link rel="stylesheet" href="/assets/portal.css?v={v(CSS)}"><script src="/assets/portal.js?v={v(js)}" defer></script>')
    bt = bl('<button type="button" class="pm14" aria-haspopup="dialog" aria-expanded="false" aria-label="Abrir o menu do site"><i></i><span>Menu</span></button>')
    k = 0
    for f in [*ROOT.rglob("index.html"), ROOT / "404.html"]:
        rel = f.relative_to(ROOT).as_posix()
        if rel.startswith(("_", ".git", "en/", "es/", "pt-pt/", "boletim/email/")):
            continue
        o = t = f.read_text(encoding="utf-8")
        corpo = rel != "artigos/index.html"
        t = tira(t) if corpo else re.sub(r"<!--pt14--><(?:link|button).*?<!--/pt14-->", "", t, flags=re.S)
        n = re.sub(r'(<header class="(?:top|hd8)".*?)(<a class="brand)', lambda m: m[1] + bt + m[2], t, count=1, flags=re.S)
        if n == t:
            continue
        t = n.replace("</head>", cab + "</head>", 1)
        k += 1
        if t != o:
            f.write_text(t, encoding="utf-8")
    print(f"portal: menu em {k} páginas, capa com {len(A)} artigos")


if __name__ == "__main__":
    main()
