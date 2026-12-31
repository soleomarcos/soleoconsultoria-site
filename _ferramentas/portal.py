#!/usr/bin/env python3
"""Formato de portal: menu lateral que abre em todas as páginas em português e capa de jornal em /artigos/.

Uso: python3 _ferramentas/portal.py .   (depois de idiomas, en_empresas, indices e noticias; antes do paleta)
Menus com fotos em _dados/menu.py: faixa do topo no computador, menu lateral e barra do celular.
Os painéis são montados por assets/portal.js, gerado aqui: só entram páginas que existem e a foto só baixa quando o painel abre.
"""
import hashlib
import json
import re
import sys
from html import escape as esc
from pathlib import Path
from urllib.parse import quote

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
sys.path[:0] = [str(ROOT / "_ferramentas"), str(ROOT / "_dados")]
from menu import GRUPOS  # noqa: E402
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
    sec = {a["sec"] for a in A}
    eco = re.search(r'id="economia"', ler("index.html"))
    ids = {i for i, _, _ in SECOES}

    def ok(u):
        a = u.partition("#")[2]
        if u == "/#economia":
            return bool(eco)
        return existe(u) and (a not in ids or a in sec)

    g = [[n, f, x, u, [i for i in its if ok(i[2])]] for n, f, x, u, its in GRUPOS]
    for f in {f for x in g for f in [x[1], *(i[0] for i in x[4])]}:
        assert (ROOT / f"img/menu/{f}-m.webp").exists(), f"foto do menu sem arquivo: {f}"
    return g


SETA = '<svg width="11" height="7" viewBox="0 0 11 7" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m1 1 4.5 4.5L10 1"/></svg>'
ICONE = lambda d: f'<svg width="23" height="23" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true">{d}</svg>'
BUSCA = '<form class="bq14" action="/mapa-do-site/" role="search"><input type="search" name="q" aria-label="Buscar no site" placeholder="Ex.: sócio, multa, nota fiscal"><button>Buscar</button></form>'


def faixa(G):
    return ('<div class="mg14" role="navigation" aria-label="Assuntos do site"><div>'
            + "".join(f'<span><a href="{u}" data-g="{i}">{n}{SETA}</a></span>' for i, (n, _, _, u, _) in enumerate(G)) + "</div></div>")


def barra(G, url):
    fer = next(i for i, g in enumerate(G) if g[0] == "Ferramentas")
    xs = [("Fale conosco", "https://wa.me/5543991560185?text=" + quote("Olá! Gostaria de agendar um atendimento para a minha empresa."), ' target="_blank" rel="noopener"', '<path d="M4 5h16v11H9l-5 4z"/>'),
          ("Meu setor", "/reforma-tributaria-por-setor/", " data-setor", '<path d="M4 10v10h16V10M3 10l2-6h14l2 6zM9 20v-6h6v6"/>'),
          ("Resolver", "/problemas-da-empresa/", "", '<circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5"/>'),
          ("Calcular", "/calculadora-custo-funcionario/", f' data-abre="{fer}"', '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 12h2m4 0h2M8 16h2m4 0h2"/>'),
          ("Menu", "/mapa-do-site/", ' data-abre=""', '<path d="M4 6h16M4 12h16M4 18h16"/>')]
    return ('<div class="bx14" role="navigation" aria-label="Atalhos">'
            + "".join(f'<a href="{u}"{d}{" aria-current=" + chr(34) + "page" + chr(34) if u == url and "abre" not in d else ""}>{ICONE(i)}{n}</a>' for n, u, d, i in xs) + "</div>")


JS = r"""/* Menus do portal. Gerado por _ferramentas/portal.py a partir de _dados/menu.py: não editar à mão. */
(()=>{const G=__G__;
const el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x)e.textContent=x;return e};
const foto=(f,m)=>{const i=el('img');i.src='/img/menu/'+f+(m?'-m':'')+'.webp';i.alt='';i.width=m?184:640;i.height=m?124:427;i.decoding='async';return i};
const ev=(g,t,o)=>{if(window.gtag)gtag('event','menu_clique',{menu_grupo:g,menu_item:t,menu_origem:o})};
const aqui=(a,h)=>{if(h===location.pathname)a.setAttribute('aria-current','page')};
/* faixa do topo, no computador */
const mg=document.querySelector('.mg14');
if(mg){const as=[...mg.querySelectorAll('a[data-g]')];let ab=-1,tm;
const abre=i=>{clearTimeout(tm);if(i===ab)return;ab=i;as.forEach((a,j)=>{a.setAttribute('aria-expanded',j===i);let p=a.nextElementSibling;
if(j===i&&!p){const g=G[i];p=el('div','pn14');p.id='pn14-'+i;const w=el('div'),f=el('a','pf14');f.href=g[3];f.append(foto(g[1]),el('b','',g[2]));f.onclick=()=>ev(g[0],g[2],'faixa');const l=el('div','pl14');
for(const [ft,t,h] of g[4]){const k=el('a');k.href=h;k.append(foto(ft,1),el('span','',t));aqui(k,h);k.onclick=()=>{ev(g[0],t,'faixa');abre(-1)};l.append(k)}
w.append(f,l);p.append(w);a.after(p)}
if(p)p.hidden=j!==i})};
as.forEach((a,i)=>{a.setAttribute('role','button');a.setAttribute('aria-expanded','false');a.setAttribute('aria-controls','pn14-'+i);if(G[i][3]===location.pathname||G[i][4].some(k=>k[2]===location.pathname))a.classList.add('on');
a.onclick=e=>{if(e.ctrlKey||e.metaKey||e.shiftKey)return;e.preventDefault();abre(e.detail||ab!==i?i:-1)};
a.onkeydown=e=>{if(e.key===' '){e.preventDefault();a.click()}};
a.onpointerenter=e=>{if(e.pointerType==='mouse'){clearTimeout(tm);tm=setTimeout(()=>abre(i),130)}}});
mg.addEventListener('pointerleave',e=>{if(e.pointerType==='mouse'){clearTimeout(tm);tm=setTimeout(()=>abre(-1),260)}});
mg.addEventListener('pointerover',e=>{if(e.target.closest('.pn14'))clearTimeout(tm)});
mg.addEventListener('focusout',e=>{if(e.relatedTarget&&!mg.contains(e.relatedTarget))abre(-1)});
addEventListener('keydown',e=>{if(e.key==='Escape'&&ab>=0){const a=as[ab];abre(-1);a.focus()}});
document.addEventListener('click',e=>{if(ab>=0&&!mg.contains(e.target))abre(-1)})}
/* barra do celular: "Meu setor" abre o setor escolhido na página inicial */
const ms=document.querySelector('.bx14 [data-setor]');if(ms){let s;try{s=localStorage.getItem('setor')}catch(e){}if(location.pathname==='/')ms.href='#setor';else if(s&&/^[\w-]+$/.test(s)&&!location.pathname.includes(s))ms.href+=s+'/'}
/* menu lateral */
const bs=[...document.querySelectorAll('.pm14,.bx14 [data-abre]')];if(!bs.length||!window.HTMLDialogElement)return;let d;
const fecha=()=>d.close();
function monta(){d=el('dialog','dw14');d.setAttribute('aria-label','Menu do site');
const h=el('div','dh14');const c=el('a','in14','Página inicial');c.href='/';c.insertAdjacentHTML('afterbegin','<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M3 11.5 12 4l9 7.5M5.5 9.8V20h13V9.8M10 20v-6h4v6"/></svg>');c.onclick=e=>{fecha();if(location.pathname==='/'){e.preventDefault();scrollTo(0,0)}};h.append(c);const x=el('button','','×');x.type='button';x.setAttribute('aria-label','Fechar menu');x.onclick=fecha;h.append(x);d.append(h);
const f=el('form');f.action='/mapa-do-site/';f.setAttribute('role','search');const l=el('label','','Buscar no site');l.htmlFor='q14';const w=el('div');const i=el('input');i.id='q14';i.name='q';i.type='search';i.placeholder='Ex.: sócio, multa, nota fiscal';const s=el('button','','Buscar');w.append(i,s);f.append(l,w);d.append(f);
for(const [n,ft,x,u0,ls] of G){const g=el('details');const s=el('summary');s.append(foto(ft,1),el('span','',n));g.append(s);const u=el('ul');for(const [,t,h] of ls){const a=el('a','',t);a.href=h;aqui(a,h);a.onclick=()=>{ev(n,t,'lateral');fecha()};const li=el('li');li.append(a);u.append(li)}g.append(u);g.addEventListener('toggle',()=>{if(g.open)d.querySelectorAll('details[open]').forEach(o=>{if(o!==g)o.open=false})});d.append(g)}
const z=el('a','fc14','Fale conosco');z.href='__WA__';z.target='_blank';z.rel='noopener';d.append(z);
d.addEventListener('click',e=>{if(e.target===d)fecha()});d.addEventListener('close',()=>bs.forEach(b=>b.setAttribute('aria-expanded','false')));document.body.append(d)}
bs.forEach(b=>{if(b.dataset.abre!=null){b.setAttribute('role','button');b.setAttribute('aria-haspopup','dialog');b.setAttribute('aria-expanded','false')}
b.addEventListener('click',e=>{e.preventDefault();if(!d)monta();const k=b.dataset.abre?+b.dataset.abre:G.findIndex(g=>g[4].some(l=>l[2]===location.pathname));d.querySelectorAll('details').forEach((x,j)=>x.open=j===k);d.showModal();d.scrollTop=0;if(b.dataset.abre)d.querySelectorAll('details')[k].scrollIntoView({block:'center'});b.setAttribute('aria-expanded','true')})})})();
"""

CSS = """/* Portal: menus com fotos, barra do celular, menu lateral e capa de /artigos/. Gerado por _ferramentas/portal.py. */
.pm14{display:inline-flex;align-items:center;gap:9px;flex:none;min-width:44px;min-height:44px;padding:0 13px;border:1px solid #6b7280;border-radius:6px;background:#132a55;color:#fff;font:600 15.5px/1 Inter,system-ui,sans-serif;cursor:pointer}
.pm14:hover{border-color:#c89f54}.pm14:focus-visible,.mg14 a:focus-visible,.bx14 a:focus-visible,.dw14 :focus-visible{outline:3px solid #c89f54;outline-offset:-3px}
.pm14 i{display:block;width:18px;height:12px;border-top:2px solid currentColor;border-bottom:2px solid currentColor;position:relative}.pm14 i::after{content:"";position:absolute;left:0;right:0;top:3px;height:2px;background:currentColor}
header .tog8,header .menu-tog,header.hd8 #nav8,header.top #site-nav{display:none!important}header.top .brand,header.hd8 .brand8{margin-right:auto}
header.top .hdr-cta,header.hd8 .cta8m{display:inline-flex}
header.hd8 .w8,header.top .wrap{height:66px;gap:14px}
.bq14{display:flex;flex:1;max-width:430px;margin:0;min-width:0}.bq14 input{flex:1;min-width:0;height:44px;box-sizing:border-box;border:1px solid #6b7280;border-right:0;border-radius:6px 0 0 6px;background:#fff;color:#1f2937;padding:0 14px;font:400 16px/1.3 Inter,system-ui,sans-serif}.bq14 button{height:44px;border:1px solid #c89f54;border-radius:0 6px 6px 0;background:#132a55;color:#fff;font:600 15.5px/1 Inter,system-ui,sans-serif;padding:0 14px;cursor:pointer}.bq14 button:hover{background:#0b1220}
.mg14{border-top:1px solid #132a55;background:#0b1d40}.mg14>div{display:flex;max-width:1240px;margin:0 auto;padding:0 16px}.mg14>div>span{flex:1 1 auto;display:block}
.mg14>div>span>a{display:flex;align-items:center;justify-content:center;gap:9px;min-height:44px;padding:0 8px;border-bottom:3px solid transparent;color:#fff;font:600 16px/1.2 Inter,system-ui,sans-serif;white-space:nowrap;text-decoration:none}.mg14>div>span>a svg{color:#c89f54;flex:none}
.mg14>div>span>a:hover,.mg14>div>span>a[aria-expanded=true]{background:#132a55;border-color:#c89f54}.mg14>div>span>a.on{border-color:#c89f54}
.pn14{position:absolute;left:0;right:0;top:100%;background:#fff;color:#1f2937;border-bottom:3px solid #c89f54;box-shadow:var(--bs2);max-height:calc(100vh - 130px);overflow-y:auto;text-align:left}.pn14[hidden]{display:none}
.pn14>div{display:grid;grid-template-columns:320px minmax(0,1fr);gap:26px;max-width:1240px;margin:0 auto;padding:22px 24px 24px;box-sizing:border-box}
.pf14{position:relative;display:block;min-height:216px;border-radius:8px;overflow:hidden;box-shadow:var(--bs);background:#0b1d40}.pf14 img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.pf14 b{position:absolute;inset:auto 0 0;padding:54px 16px 14px;color:#fff;background:linear-gradient(transparent,#0b1220);font:600 20px/1.22 "Playfair Display",Georgia,serif}.pf14:hover b{text-decoration:underline;text-underline-offset:4px;text-decoration-thickness:1px}
.pl14{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;align-content:start}.pl14 a{display:flex;align-items:center;gap:12px;padding:8px;border:1px solid #cbd5e1;border-radius:8px;background:#fafafa;color:#0b1d40;font:600 16px/1.25 Inter,system-ui,sans-serif;text-decoration:none;box-shadow:0 1px 3px rgba(11,29,64,.14)}.pl14 a:hover,.pl14 a[aria-current]{border-color:#c89f54;box-shadow:var(--bs)}.pl14 img{width:74px;height:50px;object-fit:cover;border-radius:5px;flex:none}
.bx14{display:none}
@media(max-width:1180px){.mg14>div{padding:0 8px}.mg14>div>span>a{font-size:15px;gap:6px;padding:0 5px}}
@media(min-width:1000px){html:root{--pilha:calc(var(--topo,113px) + var(--faixa,44px))}
html .au15{top:var(--topo,113px);height:var(--faixa,44px);margin:calc(var(--faixa,44px)*-1) 0 0 auto;width:max-content;z-index:49;box-shadow:none;border-left:1px solid #c89f54;box-sizing:border-box}html .au15 span{display:none}html .au15 a{display:flex;align-items:center;gap:8px;height:100%;padding:0 22px;box-sizing:border-box;font-size:15px}html .au15 u{margin:0;color:#d8b371}
html .ixf>div{max-width:none;margin-right:340px;justify-content:safe flex-end;gap:4px}}
@media(max-width:999px){.mg14,.bq14,header .pm14{display:none!important}html body{padding-bottom:calc(64px + env(safe-area-inset-bottom))}
.bx14{display:grid;grid-template-columns:minmax(0,1.3fr) repeat(4,minmax(0,1fr));position:fixed;inset:auto 0 0;z-index:58;background:#0b1d40;border-top:2px solid #c89f54;padding-bottom:env(safe-area-inset-bottom);box-shadow:0 -4px 16px rgba(11,29,64,.28)}.bx14 a{display:grid;justify-items:center;align-content:center;gap:4px;min-height:62px;color:#fff;font:600 13.5px/1.1 Inter,system-ui,sans-serif;text-decoration:none;text-align:center}.bx14 svg{color:#d8b371}.bx14 a[aria-current]{background:#132a55}
.bx14 a{white-space:nowrap}html .wa11{display:none}html .nl11{bottom:calc(76px + env(safe-area-inset-bottom));max-height:calc(100vh - 100px)}html .tray{bottom:76px}}
@media(max-width:620px){header.top .hdr-cta{display:none}header.hd8 .w8,header.top .wrap{height:60px;gap:8px}}
@media print{.mg14,.bx14,.bq14{display:none!important}}
.dw14{position:fixed;inset:0 auto 0 0;margin:0;width:min(390px,92vw);height:100%;max-height:none;box-sizing:border-box;border:0;border-right:3px solid #c89f54;padding:0 18px 40px;background:#fff;color:#1f2937;overflow-y:auto;overscroll-behavior:contain;font:400 16px/1.4 Inter,system-ui,sans-serif}
.dw14::backdrop{background:rgba(11,29,64,.55)}
.dh14{display:flex;gap:10px;justify-content:space-between;align-items:center;position:sticky;top:0;background:#fff;padding:14px 0 10px;z-index:1}.in14{display:flex;flex:1;align-items:center;justify-content:center;gap:10px;min-height:46px;border-radius:6px;border:1px solid #c89f54;background:#0b1d40;color:#fff;font-weight:600;text-decoration:none;box-shadow:var(--bb)}.in14 svg{color:#c89f54;flex:none}.in14:hover{background:#132a55}.dh14 button{width:46px;height:46px;border:1px solid #cbd5e1;border-radius:6px;background:#fafafa;font-size:28px;line-height:1;color:#0b1d40;cursor:pointer}
.dw14 form{margin:4px 0 16px}.dw14 label{display:block;font-size:14.5px;font-weight:600;margin:0 0 6px;color:#0b1d40}.dw14 form div{display:flex}.dw14 input{flex:1;min-width:0;font:400 16px/1.3 Inter,system-ui,sans-serif;border:1px solid #6b7280;border-radius:4px 0 0 4px;padding:10px 12px}.dw14 form button{border:0;background:#0b1d40;color:#fff;font:600 15px/1 Inter,system-ui,sans-serif;padding:0 14px;border-radius:0 4px 4px 0;cursor:pointer}
.dw14 details{border:1px solid #cbd5e1;border-radius:8px;margin:0 0 10px;overflow:hidden;background:#fafafa;box-shadow:0 1px 3px rgba(11,29,64,.18)}.dw14 summary{cursor:pointer;list-style:none;display:flex;align-items:center;gap:13px;padding-right:14px;font:700 17px/1.2 Inter,system-ui,sans-serif;color:#0b1d40}.dw14 summary img{width:92px;height:62px;object-fit:cover;flex:none}.dw14 summary::-webkit-details-marker{display:none}.dw14 summary::after{content:"+";margin-left:auto;font-size:23px;font-weight:400;color:#86662c}.dw14 details[open] summary::after{content:"–"}
.dw14 ul{list-style:none;margin:0;padding:0}.dw14 li a{display:block;padding:12px 14px;border-top:1px solid #e5e7eb;color:#1f2937;font-weight:600;text-decoration:none;text-align:left}.dw14 li a:hover,.dw14 li a[aria-current]{background:#fff;color:#0b1d40;box-shadow:inset 4px 0 0 #c89f54}
.fc14{display:block;text-align:center;background:#c89f54;color:#0b1d40;font-weight:700;text-decoration:none;border-radius:6px;padding:15px;margin-top:18px;box-shadow:var(--bb)}.fc14:hover{background:#d8b371}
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
    G = menu(A)
    js = JS.replace("__WA__", wa(WA_MSG)).replace("__G__", json.dumps(G, ensure_ascii=False, separators=(",", ":")))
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
        t = tira(t) if corpo else re.sub(r"<!--pt14--><(?:link|button|form|div class=\"(?:mg|bx)14).*?<!--/pt14-->", "", t, flags=re.S)
        n = re.sub(r'(<header class="(?:top|hd8)".*?)(<a class="brand)', lambda m: m[1] + bt + m[2], t, count=1, flags=re.S)
        if n == t:
            continue
        n = re.sub(r'<div class="(?:right8|hdr-right)">', lambda m: bl(BUSCA) + m[0], n, count=1)
        n = n.replace("</header>", bl(faixa(G)) + "</header>", 1)
        a, z, r = n.rpartition("</body>")
        n = a + bl(barra(G, "/" + rel.replace("index.html", ""))) + z + r
        t = n.replace("</head>", cab + "</head>", 1)
        k += 1
        if t != o:
            f.write_text(t, encoding="utf-8")
    print(f"portal: menu em {k} páginas, capa com {len(A)} artigos")


if __name__ == "__main__":
    main()
