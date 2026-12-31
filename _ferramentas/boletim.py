#!/usr/bin/env python3
"""Boletim Empresarial Diário — gerador estático.

Uso:
  python3 _ferramentas/boletim.py <repo>          # gera tudo a partir de _boletim/edicoes/*.json
  python3 _ferramentas/boletim.py <repo> --qa     # só o QA de copy das edições

Entradas:
  _boletim/config.json            webapp_url do Apps Script (inscrição) e parâmetros fixos
  _boletim/edicoes/AAAA-MM-DD.json uma edição por dia (esquema em _boletim/README.md)

Saídas (publicadas):
  boletim/index.html              página da newsletter (inscrição + arquivo)
  boletim/<slug>/index.html       página de cada edição
  boletim/email/<slug>.html       versão e-mail (placeholders {{NOME}}, {{DESCADASTRO}})
  boletim/feed.json               JSON Feed lido pelo Apps Script de envio
  boletim/feed.xml                RSS 2.0
  sitemap.xml, robots.txt         atualizados de forma idempotente
  menu "Boletim" nas páginas pt-BR (idempotente, marcador data-nl-nav)
"""

import html, json, re, sys, unicodedata
from datetime import date, datetime
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "_dados"))
from chamadas_boletim import CHAMADAS_BOLETIM, PADRAO  # noqa: E402

SITE = "https://www.soleoconsultoria.com.br"
WA = "https://wa.me/5543991560185?text=Ol%C3%A1!%20Li%20o%20Boletim%20Empresarial%20e%20gostaria%20de%20agendar%20um%20atendimento."
NOME = "Boletim Empresarial Diário"
DIAS = [
    "segunda-feira",
    "terça-feira",
    "quarta-feira",
    "quinta-feira",
    "sexta-feira",
    "sábado",
    "domingo",
]
MESES = [
    "janeiro",
    "fevereiro",
    "março",
    "abril",
    "maio",
    "junho",
    "julho",
    "agosto",
    "setembro",
    "outubro",
    "novembro",
    "dezembro",
]
PROIBIDOS = re.compile(
    r"\b(ademicon|cons[óo]rcios?|d[íi]vidas?|processos?|execu[çc](?:ão|ao|ões|oes)|advogad[oa]s?|advocacia|oab)\b",
    re.I,
)
TRIB_CLS = {
    "STF": "stf",
    "STJ": "stj",
    "TST": "trab",
    "TRT": "trab",
    "TRF": "trf",
    "TJ": "tj",
    "CARF": "adm",
    "CVM": "adm",
    "CADE": "adm",
}

# Formato de noticiário (segunda a sexta, desde INICIO_NOTICIARIO). Ordem de exibição das editorias.
INICIO_NOTICIARIO = "2026-12-28"
INICIO_ACADEMICO = "2026-12-26"  # padrão da skill revisao-academica-soleo
EDITORIAS = {
    "brasil": "Brasil",
    "mundo": "Mundo",
    "mercados": "Mercados",
    "energia": "Energia e combustíveis",
    "campo": "Campo",
    "imoveis": "Imóveis",
    "empresas": "Empresas",
    "tribunais": "Tribunais",
}
EDIT_CLS = {"brasil": "stf", "mundo": "stj", "mercados": "stf", "energia": "adm", "campo": "trab", "imoveis": "adm", "empresas": "stj", "tribunais": "stf"}
HORA = "10h"  # envio do e-mail e do WhatsApp; o site é atualizado às 8h. Mudou aqui, mude JANELA_INICIO no Apps Script

esc = lambda s: html.escape(str(s), quote=True)


def slugify(s, n=70):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s[:n].rstrip("-")


def dt(d):
    return datetime.strptime(d, "%Y-%m-%d").date()


def br(d):
    return dt(d).strftime("%d/%m/%Y")


def extenso(d):
    x = dt(d)
    return f"{DIAS[x.weekday()]}, {x.day} de {MESES[x.month-1]} de {x.year}"


def trib_cls(t):
    t = t.upper()
    for k, v in TRIB_CLS.items():
        if t.startswith(k):
            return v
    return "adm"


def strip_tags(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip()


# ---------------------------------------------------------------- base do site
def base_parts(repo):
    """Reaproveita head (ícones, estilos, GA4), header e footer de /artigos/."""
    h = (repo / "artigos/index.html").read_text()
    # a rodada 8 troca cabeçalho, rodapé e fontes; volta ao molde (o round8 reaplica no fim)
    h = re.sub(
        r'<link rel="preconnect"[^>]*data-r8>|<link rel="preload"[^>]*data-r8>(?:<noscript>.*?</noscript>)?'
        r'|<style id="r8">.*?</style>|<script id="r8-js">.*?</script>|<div class="bar8" data-r8>.*?</div>',
        "",
        h,
        flags=re.S,
    )
    h = h.replace('<header class="hd8" data-r8>', '<header class="top">')
    h = h.replace('<footer class="ft8" data-r8>', "<footer>")
    head = h[h.find("<head>") + 6 : h.find("</head>")]
    head = re.sub(r"<title>.*?</title>", "", head, flags=re.S)
    head = re.sub(
        r'<meta (?:name="(?:description|robots|twitter:[a-z]+)"|property="og:[a-z:]+")[^>]*>\s*',
        "",
        head,
    )
    head = re.sub(r'<link rel="(?:canonical|alternate)"[^>]*>\s*', "", head)
    head = re.sub(
        r'<script type="application/ld\+json">.*?</script>\s*', "", head, flags=re.S
    )
    head = head.replace("region:'artigos'", "region:'boletim'")
    header = re.search(r'<header class="top">.*?</header>', h, re.S).group(0)
    header = nav_patch_str(header)
    footer = re.search(r"<footer>.*?</footer>", h, re.S).group(0)
    return head, header, footer


def nav_patch_str(s):
    if "data-nl-nav" in s:
        return s
    return s.replace(
        f'<a href="{SITE}/artigos/">Artigos</a>',
        f'<a href="{SITE}/artigos/">Artigos</a><a href="{SITE}/boletim/" data-nl-nav>Boletim</a>',
        1,
    )


# ---------------------------------------------------------------- CSS / JS próprios
CSS = """<style id="nl-css">
:root{--navy2:#132a55;--ink2:#0b1220}
.nl-wrap{max-width:1140px;margin:0 auto;padding:0 20px}
.nl-hero{position:relative;overflow:hidden;background:radial-gradient(1200px 500px at 85% -10%,#132a55 0%,rgba(19,42,85,0) 60%),linear-gradient(160deg,#0b1d40 0%,#0b1d40 70%,#0b1220 100%);color:#fff;padding:56px 0 64px}
.nl-hero:before{content:"";position:absolute;inset:0;background-image:linear-gradient(rgba(200,159,84,.09) 1px,transparent 1px),linear-gradient(90deg,rgba(200,159,84,.09) 1px,transparent 1px);background-size:56px 56px;mask-image:radial-gradient(ellipse at 70% 30%,#000 0%,transparent 70%);-webkit-mask-image:radial-gradient(ellipse at 70% 30%,#000 0%,transparent 70%);animation:nlgrid 26s linear infinite}
.nl-hero:after{content:"";position:absolute;left:-30%;top:0;width:30%;height:2px;background:linear-gradient(90deg,transparent,#c89f54,transparent);animation:nlsweep 7s ease-in-out infinite}
@keyframes nlgrid{to{background-position:56px 56px,56px 56px}}
@keyframes nlsweep{0%{left:-30%}60%,100%{left:110%}}
.nl-hero .nl-wrap{position:relative;display:grid;grid-template-columns:1.15fr .85fr;gap:48px;align-items:center}
.nl-tr{font-size:14px;margin:0 0 16px;color:#d8b371}.nl-tr a{color:#d8b371}
.nl-eyebrow{display:inline-flex;align-items:center;gap:10px;font-size:13px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#d8b371;margin:0 0 14px}
.nl-dot{width:8px;height:8px;border-radius:50%;background:#c89f54;box-shadow:0 0 0 0 rgba(200,159,84,.6);animation:nlpulse 2.4s infinite}
@keyframes nlpulse{0%{box-shadow:0 0 0 0 rgba(200,159,84,.55)}70%{box-shadow:0 0 0 10px rgba(200,159,84,0)}100%{box-shadow:0 0 0 0 rgba(200,159,84,0)}}
.nl-hero h1{font-family:"Playfair Display",Georgia,serif;color:#fff;font-size:52px;line-height:1.08;margin:0 0 16px;letter-spacing:-.01em}
.nl-hero h1 em{font-style:normal;color:#d8b371}
.nl-hero .sub{font-size:19px;line-height:1.6;color:#cbd5e1;margin:0 0 22px;max-width:560px}
.nl-pills{display:flex;flex-wrap:wrap;gap:8px;margin:0;padding:0;list-style:none}
.nl-pills li{font-size:14px;color:#e5e7eb;border:1px solid rgba(255,255,255,.18);border-radius:999px;padding:6px 12px;background:rgba(255,255,255,.04)}
.nl-pills b{color:#fff}
.nl-card{background:#fff;color:var(--ink);border-radius:6px;padding:26px;box-shadow:0 30px 60px rgba(0,0,0,.35);border-top:4px solid #c89f54}
.nl-card h2{font-family:"Playfair Display",Georgia,serif;color:var(--navy);font-size:24px;margin:0 0 6px}
.nl-card p.s{margin:0 0 16px;font-size:15px;color:var(--muted)}
.nl-form label{display:block;font-size:14px;font-weight:600;color:var(--ink);margin:0 0 12px}
.nl-form input[type=email],.nl-form input[type=text]{display:block;width:100%;margin-top:6px;font:16px Inter,system-ui,sans-serif;padding:12px 14px;border:1px solid #cbd5e1;border-radius:4px;background:#fff;color:var(--ink)}
.nl-form input:focus{outline:2px solid #c89f54;outline-offset:1px;border-color:#c89f54}
.nl-form .row{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.nl-form .ck{display:flex;gap:10px;align-items:flex-start;font-weight:400;font-size:14px;color:var(--muted)}
.nl-form .ck input{margin-top:4px;width:18px;height:18px;flex:none}
.nl-form .hp{position:absolute;left:-9999px;width:1px;height:1px;opacity:0}
.btn-gold{display:block;width:100%;border:0;cursor:pointer;background:#c89f54;color:#0b1d40;font:700 17px Inter,system-ui,sans-serif;padding:14px 20px;border-radius:4px;transition:background .2s,transform .2s}
.btn-gold:hover{background:#d8b371}.btn-gold:active{transform:translateY(1px)}.btn-gold[disabled]{opacity:.6;cursor:wait}
.nl-msg{margin:12px 0 0;font-size:15px;min-height:1px}.nl-msg.ok{color:#15693a;background:#e6f4ec;border-radius:4px;padding:12px 14px}.nl-msg.err{color:#8a0e22;background:#fbe9ec;border-radius:4px;padding:12px 14px}
.nl-ticker{background:#0b1220;border-top:1px solid rgba(200,159,84,.35);border-bottom:1px solid rgba(200,159,84,.35);overflow:hidden;white-space:nowrap}
.nl-ticker .tr{display:inline-flex;gap:0;animation:nltick 40s linear infinite;padding:12px 0}
.nl-ticker span{font-size:13px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#cbd5e1;padding:0 22px;border-right:1px solid rgba(255,255,255,.12)}
.nl-ticker span b{color:#d8b371}
@keyframes nltick{to{transform:translateX(-50%)}}
.nl-sec{padding:56px 0}.nl-sec h2.t{font-family:"Playfair Display",Georgia,serif;color:var(--navy);font-size:32px;margin:0 0 8px}.nl-sec p.st{color:var(--muted);margin:0 0 26px;max-width:720px}
.nl-feat{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.nl-feat div{background:#fff;border:1px solid var(--line);border-radius:6px;padding:22px}
.nl-feat .n{font-family:"Playfair Display",Georgia,serif;font-size:30px;color:#86662c;line-height:1}
.nl-feat h3{font-family:"Playfair Display",Georgia,serif;color:var(--navy);font-size:20px;margin:10px 0 6px}
.nl-feat p{margin:0;font-size:15px;color:var(--muted)}
.nl-last{display:grid;grid-template-columns:1.2fr .8fr;gap:0;background:#0b1d40;border-radius:6px;overflow:hidden;text-decoration:none;color:#fff;transition:transform .2s,box-shadow .2s}
.nl-last:hover{transform:translateY(-3px);box-shadow:0 18px 40px rgba(11,29,64,.25)}
.nl-last .a{padding:30px 32px}.nl-last .k{font-size:13px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#d8b371}
.nl-last h3{font-family:"Playfair Display",Georgia,serif;font-size:28px;line-height:1.25;margin:10px 0;color:#fff}
.nl-last p{color:#cbd5e1;margin:0 0 14px}.nl-last .go{font-weight:700;color:#d8b371}
.nl-last ul{list-style:none;margin:0;padding:26px 28px;background:#132a55;display:flex;flex-direction:column;gap:12px;justify-content:center}
.nl-last li{font-size:15px;color:#e5e7eb;display:flex;gap:10px;align-items:baseline}
.badge{display:inline-block;flex:none;font-size:11px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;padding:3px 8px;border-radius:999px;background:#e9eef8;color:#0b1d40}
.badge.stf{background:#0b1d40;color:#fff;box-shadow:inset 0 0 0 1px #c89f54}.badge.stj{background:#e9eef8;color:#0b1d40}.badge.trab{background:#e6f4ec;color:#15693a}.badge.trf{background:#e9eef8;color:#0b1d40}.badge.tj{background:#e9eef8;color:#0b1d40}.badge.adm{background:#f4ead6;color:#6b5122}
.nl-arch{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}
.nl-arch li{border-bottom:1px solid var(--line)}
.nl-arch a{display:grid;grid-template-columns:130px 1fr auto;gap:16px;align-items:baseline;padding:14px 4px;text-decoration:none;color:var(--ink)}
.nl-arch a:hover b{color:var(--gold-deep)}.nl-arch time{font-size:14px;color:var(--muted)}.nl-arch b{font-weight:600;color:var(--navy)}.nl-arch span{font-size:14px;color:var(--gold-deep);font-weight:700}
.nl-faq{max-width:760px}
.js .reveal{opacity:0;transform:translateY(14px);transition:opacity .5s ease,transform .5s ease}.js .reveal.in{opacity:1;transform:none}
.ed-kick{font-size:13px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--gold-deep);margin:0 0 6px}
.ed-toc{background:#fff;border:1px solid var(--line);border-radius:6px;padding:16px 20px;margin:22px 0}
.ed-toc b{display:block;font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin-bottom:6px}
.ed-toc ol{margin:0;padding-left:20px}.ed-toc li{padding:5px 0}.ed-toc a{display:inline;padding:0}
.radar{display:grid;gap:14px;margin:16px 0}
.nw{background:#fff;border:1px solid var(--line);border-left:4px solid #c89f54;border-radius:6px;padding:18px 20px}
.nw .top{display:flex;gap:10px;align-items:center;flex-wrap:wrap;font-size:14px;color:var(--muted)}
.nw h3{font-family:"Playfair Display",Georgia,serif;color:var(--navy);font-size:21px;line-height:1.3;margin:8px 0 6px}
.nw p{margin:0 0 8px}.nw .imp{font-size:16px;background:var(--gold-soft);border-radius:4px;padding:10px 12px}
.nw .src a{font-size:14px;font-weight:600;display:inline-block;padding:8px 0}
.nm{list-style:none;margin:14px 0 6px;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px}
main .nm li{background:#fff;border:1px solid var(--line);border-top:3px solid #c89f54;border-radius:6px;padding:12px 14px;margin:0;display:flex;flex-direction:column;gap:2px;text-align:left}
.nm span{font-size:14px;color:var(--muted)}.nm b{font-size:20px;line-height:1.25;color:var(--navy);font-variant-numeric:tabular-nums}.nm small{font-size:13px;color:var(--muted)}
#muda{margin-top:0}.op{border-left:4px solid #132a55;background:#e9eef8;border-radius:0 6px 6px 0;padding:14px 18px;margin:12px 0}.op p{margin:0 0 6px}.op .q{font-size:15px;margin:0;text-align:left}
.an{border-top:2px solid var(--line);margin-top:34px;padding-top:22px}.an h2{margin-top:0}
.hs{background:#fbf7ec;border:1px solid #ead7a6;border-radius:6px;padding:22px 24px;margin:34px 0}.hs h2{margin-top:0}
.ed-hoje{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;list-style:none;margin:22px 0 0;padding:0}
.ed-hoje a{display:block;height:100%;box-sizing:border-box;background:#fff;border:1px solid var(--line);border-radius:6px;padding:18px 20px;text-decoration:none;color:var(--ink)}.ed-hoje a:hover{border-color:#86662c}
.ed-hoje b{display:block;font:400 20px/1.3 "Playfair Display",Georgia,serif;color:var(--navy);margin:10px 0 0;text-align:left}
@media(max-width:900px){.ed-hoje{grid-template-columns:1fr;gap:12px}}
.nl-inline{background:linear-gradient(160deg,#0b1d40,#132a55);color:#fff;border-radius:6px;padding:26px;margin:38px 0}
.nl-inline h2{color:#fff;margin:0 0 6px;font-size:24px}.nl-inline p{color:#cbd5e1;margin:0 0 16px}
.nl-inline .nl-form label{color:#fff}.nl-inline .nl-form .ck{color:#cbd5e1}.nl-inline .nl-form .ck a{color:#d8b371}
.ed-nav{display:flex;justify-content:space-between;gap:16px;margin:30px 0;font-size:15px}.ed-nav a{display:inline-block;padding:10px 0;font-weight:600}
@media(max-width:900px){.nl-hero .nl-wrap{grid-template-columns:1fr;gap:30px}.nl-hero h1{font-size:40px}.nl-feat{grid-template-columns:1fr}.nl-last{grid-template-columns:1fr}}
@media(max-width:560px){.nl-hero{padding:36px 0 44px}.nl-hero h1{font-size:33px}.nl-hero .sub{font-size:17px}.nl-form .row{grid-template-columns:1fr}.nl-arch a{grid-template-columns:1fr;gap:2px}.nl-sec{padding:40px 0}.nl-sec h2.t{font-size:26px}.nl-card{padding:20px}.nl-last .a{padding:22px}.nl-last h3{font-size:23px}}
@media(max-width:620px){header.top nav{flex-wrap:nowrap!important}}
@media(prefers-reduced-motion:reduce){.nl-hero:before,.nl-hero:after,.nl-dot,.nl-ticker .tr{animation:none!important}.js .reveal{opacity:1;transform:none;transition:none}.nl-last,.btn-gold{transition:none}}
</style>"""

JS = """<script id="nl-js">(function(){
var R=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
if(!R&&'IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});document.querySelectorAll('.reveal').forEach(function(el){io.observe(el)})}else{document.querySelectorAll('.reveal').forEach(function(el){el.classList.add('in')})}
document.querySelectorAll('form[data-nl]').forEach(function(f){f.addEventListener('submit',function(ev){
 var url=f.getAttribute('action');if(!url||url.indexOf('script.google.com')<0)return;ev.preventDefault();
 var m=f.querySelector('.nl-msg'),b=f.querySelector('button'),em=f.email.value.trim();
 if(f.website&&f.website.value){return}
 b.disabled=true;m.className='nl-msg';m.textContent='Enviando…';
 fetch(url,{method:'POST',mode:'no-cors',body:new URLSearchParams(new FormData(f))}).then(function(){
  m.className='nl-msg ok';m.textContent='Pronto! Enviamos um link de confirmação para '+em+'. Confirme no seu e-mail para começar a receber.';f.reset();
  try{gtag('event','newsletter_signup',{origem:f.origem?f.origem.value:''});gtag('event','generate_lead',{method:'newsletter'})}catch(e){}
 }).catch(function(){m.className='nl-msg err';m.textContent='Não foi possível enviar agora. Tente de novo em instantes.'}).finally(function(){b.disabled=false});
})});
})();</script>"""


def form_html(cfg, origem, compact=False):
    url = esc(cfg.get("webapp_url", ""))
    extra = (
        ""
        if compact
        else (
            '<div class="row"><label>Nome<input type="text" name="nome" autocomplete="name"></label>'
            '<label>Empresa<input type="text" name="empresa" autocomplete="organization"></label></div>'
        )
    )
    return (
        f'<form class="nl-form" action="{url}" method="post" target="_blank" data-nl>'
        f'<label>E-mail corporativo<input type="email" name="email" required autocomplete="email" placeholder="voce@empresa.com.br"></label>'
        f"{extra}"
        '<input type="text" name="website" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">'
        f'<input type="hidden" name="origem" value="{esc(origem)}">'
        f'<label class="ck"><input type="checkbox" name="aceite" value="sim" required><span>Quero receber o {NOME} e li a <a href="{SITE}/politica-de-privacidade/">Política de Privacidade</a>.</span></label>'
        '<button class="btn-gold" type="submit">Quero receber</button>'
        '<p class="nl-msg" role="status" aria-live="polite"></p></form>'
    )


def page(head, header, footer, *, title, desc, canonical, og_type, ld, body, og_image):
    return (
        '<!doctype html>\n<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f'<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">\n'
        '<meta name="robots" content="index, follow, max-image-preview:large">'
        f'<link rel="canonical" href="{canonical}">\n'
        f'<link rel="alternate" type="application/rss+xml" title="{NOME}" href="{SITE}/boletim/feed.xml">\n'
        f'<meta property="og:type" content="{og_type}"><meta property="og:locale" content="pt_BR"><meta property="og:site_name" content="Soléo Consultoria Empresarial">\n'
        f'<meta property="og:url" content="{canonical}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">\n'
        f'<meta property="og:image" content="{og_image}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">\n'
        f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'
        + head.strip()
        + "\n"
        + CSS
        + "\n<script>document.documentElement.classList.add('js')</script>"
        + "\n</head><body>\n"
        + header
        + "\n"
        + body
        + footer
        + "\n"
        + JS
        + "</body></html>\n"
    )


AD = (
    '<aside class="ad" aria-label="Publicidade"><small>Publicidade</small><ins class="adsbygoogle" style="display:block;text-align:center" '
    'data-ad-layout="in-article" data-ad-format="fluid" data-ad-client="ca-pub-5838065593754446" data-ad-slot="{slot}"></ins>'
    "<script>(adsbygoogle=window.adsbygoogle||[]).push({{}});</script></aside>"
)
ADS_JS = '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-5838065593754446" crossorigin="anonymous"></script>'
OG = f"{SITE}/img/capas/boletim.jpg"
PERSON = {
    "@type": "Person",
    "@id": f"{SITE}/sobre/#person",
    "name": "Marcos Soléo",
    "jobTitle": "Consultor empresarial",
    "url": f"{SITE}/sobre/",
}
ORG = {
    "@type": "Organization",
    "@id": f"{SITE}/#org",
    "name": "Soléo Consultoria Empresarial",
    "url": f"{SITE}/",
    "logo": f"{SITE}/favicon-192.png",
    "sameAs": ["https://www.linkedin.com/company/soleoconsultoria/", "https://www.youtube.com/@soleoconsultoria"],
}


# ---------------------------------------------------------------- edições
def load(repo):
    eds = []
    for p in sorted((repo / "_boletim/edicoes").glob("*.json")):
        e = json.loads(p.read_text())
        e.setdefault("slug", f'{e["data"]}-{slugify(e["titulo"], 60)}')
        eds.append(e)
    eds.sort(key=lambda e: e["data"])
    for i, e in enumerate(eds, 1):
        e["n"] = i
        if semanal(e):
            sem = dt(e["data"]).isocalendar()[:2]
            e["_semana"] = [
                x for x in eds[: i - 1]
                if not semanal(x) and dt(x["data"]).isocalendar()[:2] == sem
            ]
    return eds


def semanal(e):
    """Edição de sábado: resumo da semana ("tipo": "semana")."""
    return e.get("tipo") == "semana"


MUDA = "O que muda para a sua empresa"


def domingo(e):
    """Edição de domingo: a semana que começa ("tipo": "domingo")."""
    return e.get("tipo") == "domingo"


def noticiario(e):
    """Edições montadas em blocos: noticiário de segunda a sexta ("noticiario") e domingo ("domingo")."""
    return e.get("tipo") == "noticiario" or domingo(e)


def muda_titulo(e):
    return "Para resolver nesta semana" if domingo(e) else MUDA


def selo(n):
    """(texto, classe) da etiqueta: o tribunal, quando houver, ou a editoria."""
    if n.get("tribunal"):
        return n["tribunal"], trib_cls(n["tribunal"])
    return EDITORIAS[n["editoria"]], EDIT_CLS[n["editoria"]]


def rotulos(e):
    if domingo(e):
        return {
            "kicker": "A semana que começa",
            "botao": "Ler a edição completa",
            "radar": "O que esperar da semana",
            "radar_intro": "Os prazos e as divulgações dos próximos dias, com o que cada um pede da empresa e o link da fonte.",
        }
    if noticiario(e):
        return {
            "kicker": "As principais do dia",
            "botao": "Ler a edição completa",
            "radar": "Notícias do dia",
            "radar_intro": "Economia, mercados, campo e tribunais, com o efeito de cada notícia para a empresa e o link da fonte.",
        }
    if semanal(e):
        return {
            "kicker": "Resumo da semana",
            "botao": "Ler o resumo completo",
            "radar": "Decisões da semana",
            "radar_intro": "As decisões e normas da semana com mais efeito para empresas, com o link da fonte.",
        }
    return {
        "kicker": "Artigo do dia",
        "botao": "Ler a análise completa",
        "radar": "Radar dos tribunais",
        "radar_intro": "Decisões e julgamentos de STF, STJ, TST, TRFs, TJs e TRTs com efeito para empresas, resumidos a partir das fontes oficiais.",
    }


def dia_curto(d):
    x = dt(d)
    return f"{DIAS[x.weekday()].split('-')[0].capitalize()}, {x.strftime('%d/%m')}"


def nota(e, x, antes, depois=""):
    """Aviso de que a edição x foi superada na própria semana ("notas_semana": {"AAAA-MM-DD": "…"})."""
    n = e.get("notas_semana", {}).get(x["data"])
    return f"{antes}{esc(n)}{depois}" if n else ""


def semana_html(e):
    """Lista das edições de segunda a sexta, montada a partir dos arquivos da semana."""
    if not semanal(e):
        return ""
    lis = "".join(
        f'<li><a href="{SITE}/boletim/{x["slug"]}/"><time datetime="{x["data"]}">{dia_curto(x["data"])}</time><b>{esc(x["titulo"])}{nota(e, x, "<br><small>Atualização: ", "</small>")}</b><span>Nº {x["n"]}</span></a></li>'
        for x in e["_semana"]
    )
    return f'<h2 id="semana">As edições da semana</h2><ul class="nl-arch">{lis}</ul>'


def hora_pub(e):
    return "T08:00:00-03:00" if e["data"] >= INICIO_NOTICIARIO or semanal(e) or domingo(e) else "T07:00:00-03:00"


def texto_noticia(n):
    return strip_tags(n["resumo"] + " " + n.get("texto", "") + " " + n.get("impacto", ""))


def figuras(e, h):
    """Troca [[tabela N]] e [[grafico N]] pelos blocos de artigo.tabelas e artigo.graficos."""
    def tabela(m):
        i = int(m[1])
        t = e["artigo"]["tabelas"][i - 1]
        cab = "".join(f'<th scope="col">{esc(c)}</th>' for c in t["cabecalho"])
        lin = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in x) + "</tr>" for x in t["linhas"])
        return f'<p><b>Tabela {i} – {esc(t["titulo"])}</b></p><table><thead><tr>{cab}</tr></thead><tbody>{lin}</tbody></table><p class="note">Fonte: {esc(t["fonte"])}</p>'

    def grafico(m):
        i = int(m[1])
        g = e["artigo"]["graficos"][i - 1]
        mx = max(b[1] for b in g["barras"])  # mesmo bloco dos artigos (graf em artigos_empresa.py)
        li = "".join(
            f'<li{" class=on" if len(b) > 3 and b[3] else ""}><span class="rt">{esc(b[0])}</span><span class="br"><i style="width:{max(b[1] / mx * 100, .6):.1f}%"></i></span><b>{esc(b[2])}</b></li>'
            for b in g["barras"]
        )
        return f'<figure class="graf"><figcaption><b>Gráfico {i} – {esc(g["titulo"])}</b><span>{esc(g["unidade"])}</span></figcaption><ul>{li}</ul><p class="ft">Fonte: {esc(g["fonte"])}</p></figure>'

    return re.sub(r"\[\[grafico (\d)\]\]", grafico, re.sub(r"\[\[tabela (\d)\]\]", tabela, h))


def referencias_html(e):
    li = "".join(
        f'<li>{esc(r["texto"])} Disponível em: <a href="{esc(r["url"])}" target="_blank" rel="noopener">{esc(re.sub(r"^https?://(www[.])?", "", r["url"]).split("/")[0])}</a>. Acesso em: {esc(r["acesso"])}.</li>'
        for r in e.get("referencias", [])
    )
    return li and f'<section class="src"><h2 id="referencias">Referências</h2><ul>{li}</ul></section>'


def words(e):
    t = " ".join(
        [e["artigo"]["lead"]]
        + [s["html"] for s in e["artigo"]["secoes"]]
        + [texto_noticia(n) for n in e["noticias"]]
        + [o["texto"] for o in e.get("opinioes", [])]
        + [e.get("historia", {}).get("html", "")]
        + e.get("o_que_muda", [])
    )
    return len(strip_tags(t).split())


def qa(e):
    blobs = [
        e["titulo"],
        e["descricao"],
        e["assunto"],
        e.get("preheader", ""),
        e["artigo"]["lead"],
        *e.get("notas_semana", {}).values(),
    ]
    blobs += [s["h2"] + " " + s["html"] for s in e["artigo"]["secoes"]]
    blobs += [
        n["titulo"] + " " + texto_noticia(n)
        for n in e["noticias"]
    ]
    blobs += [o["texto"] for o in e.get("opinioes", [])] + e.get("o_que_muda", [])
    blobs += [e["historia"]["titulo"] + " " + e["historia"]["html"]] if e.get("historia") else []
    blobs += [a["o_que"] for a in e.get("agenda", [])]
    hits = sorted(
        {m.group(0).lower() for b in blobs for m in PROIBIDOS.finditer(strip_tags(b))}
    )
    erros = []
    dia = dt(e["data"]).weekday()
    if (dia == 6) != domingo(e):
        erros.append('domingo é sempre "tipo": "domingo", e só domingo')
    if (dia == 5) != semanal(e):
        erros.append('sábado é sempre "tipo": "semana", e só sábado')
    if semanal(e) and not e["_semana"]:
        erros.append("resumo sem nenhuma edição na semana")
    if dia < 5 and e["data"] >= INICIO_NOTICIARIO and not noticiario(e):
        erros.append('de segunda a sexta é sempre "tipo": "noticiario"')
    if domingo(e):
        erros += qa_domingo(e)
    elif noticiario(e):
        erros += qa_noticiario(e)
    if e["data"] >= INICIO_ACADEMICO:
        erros += qa_academico(e)
    if any(re.search(r"curiosidade", strip_tags(b), re.I) for b in blobs):
        erros.append('não usar a palavra "curiosidade"')
    if hits:
        erros.append("termos proibidos: " + ", ".join(hits))
    if not e["noticias"]:
        erros.append("sem notícias")
    for n in e["noticias"]:
        if not n.get("fonte", "").startswith("https://"):
            erros.append("notícia sem fonte https: " + n["titulo"][:50])
    return erros


def qa_academico(e):
    """O que dá para conferir por máquina da skill revisao-academica-soleo (o resto vai na ficha da edição)."""
    a, erros = e["artigo"], []
    corpo = " ".join(s["html"] for s in a["secoes"])
    n = len(strip_tags(re.sub(r"\[\[[^\]]+\]\]", " ", a["lead"] + " " + corpo)).split())
    if not 900 <= n <= (2000 if semanal(e) else 1200):
        erros.append(f"matéria principal com {n} palavras (de 900 a 1.200; sábado, até 2.000)")
    for k, nome in (("tabelas", "tabela"), ("graficos", "grafico")):
        if not a.get(k):
            erros.append(f"falta {nome} na matéria principal")
        for i, x in enumerate(a.get(k, []), 1):
            if f"[[{nome} {i}]]" not in corpo or not (x.get("titulo") and x.get("fonte")):
                erros.append(f"{nome} {i} sem título, fonte ou lugar no texto")
    for x in e["noticias"]:
        p = len(texto_noticia(x).split())
        if not 180 <= p <= 300:
            erros.append(f"notícia com {p} palavras (de 180 a 300): " + x["titulo"][:50])
    refs = e.get("referencias", [])
    if len(refs) < 3 or any(not (r.get("texto") and r.get("acesso") and r.get("url", "").startswith("https://")) for r in refs):
        erros.append('"referencias" precisa de texto ABNT, link https e data de acesso')
    return erros


def qa_noticiario(e):
    erros, eds = [], {n.get("editoria") for n in e["noticias"]}
    if eds - set(EDITORIAS):
        erros.append("editoria desconhecida: " + ", ".join(map(str, eds - set(EDITORIAS))))
    if not 6 <= len(e["noticias"]) <= 10:
        erros.append(f"{len(e['noticias'])} notícias (de 6 a 10)")
    for k in ("brasil", "mundo", "tribunais"):
        if k not in eds:
            erros.append(f"falta notícia da editoria {k}")
    if len(eds) < 4:
        erros.append("menos de 4 editorias")
    for n in e["noticias"]:
        if not n.get("impacto"):
            erros.append("notícia sem efeito para a empresa: " + n["titulo"][:50])
        if (dt(e["data"]) - dt(n["data"])).days not in range(0, 5):
            erros.append(f"notícia com data fora dos últimos 4 dias ({n['data']}): " + n["titulo"][:50])
    if len(e.get("o_que_muda", [])) != 3 or any(len(x) > 160 for x in e["o_que_muda"]):
        erros.append('"o_que_muda" precisa de 3 frases de até 160 caracteres')
    if not e.get("opinioes"):
        erros.append("falta a opinião de economista")
    for o in e.get("opinioes", []):
        if not (o.get("nome") and o.get("cargo") and o.get("fonte", "").startswith("https://")):
            erros.append("opinião sem nome, cargo ou fonte https")
    h = e.get("historia") or {}
    if not (h.get("titulo") and h.get("html") and h.get("fontes")):
        erros.append("falta o texto de história com fonte")
    if not e["artigo"].get("titulo"):
        erros.append('falta "titulo" em artigo (análise do dia)')
    return erros


def qa_domingo(e):
    erros, h = [], e.get("historia") or {}
    if {n.get("editoria") for n in e["noticias"]} - set(EDITORIAS):
        erros.append("editoria desconhecida")
    if len(e["noticias"]) != 5:
        erros.append(f"{len(e['noticias'])} destaques da semana (são 5)")
    for n in e["noticias"]:
        if not n.get("impacto"):
            erros.append("destaque sem efeito para a empresa: " + n["titulo"][:50])
        if n["data"] > e["data"]:
            erros.append('"data" é a da publicação da fonte, não a do prazo: ' + n["titulo"][:50])
    if len(e.get("o_que_muda", [])) != 3 or any(len(x) > 160 for x in e["o_que_muda"]):
        erros.append('"o_que_muda" precisa de 3 frases de até 160 caracteres')
    if len(e.get("agenda", [])) < 5:
        erros.append("agenda com menos de 5 linhas")
    if not (h.get("titulo") and h.get("html") and h.get("fontes")):
        erros.append("falta o texto de história com fonte")
    elif len(strip_tags(h["html"]).split()) < 200:
        erros.append("a história de domingo tem pelo menos 200 palavras")
    if not e["artigo"].get("titulo"):
        erros.append('falta "titulo" em artigo')
    return erros


def por_editoria(e):
    """Índices das notícias na ordem de exibição. A primeira do JSON é a manchete e abre a lista."""
    if domingo(e):  # ordem do calendário, como no JSON
        return list(range(len(e["noticias"])))
    ordem = list(EDITORIAS)
    resto = sorted(range(1, len(e["noticias"])), key=lambda i: ordem.index(e["noticias"][i]["editoria"]))
    return [0] + resto


def muda_html(e):
    """Efeito prático da manchete, em três frases. A home mostra as mesmas (noticias.py)."""
    if not e.get("o_que_muda"):
        return ""
    li = "".join(f"<li>{esc(x)}</li>" for x in e["o_que_muda"])
    return f'<section class="resp" aria-labelledby="muda"><h2 id="muda">{muda_titulo(e)}</h2><ul>{li}</ul></section>'


def numeros_html(e):
    if not e.get("numeros"):
        return ""
    li = "".join(
        f'<li><span>{esc(x["nome"])}</span><b>{esc(x["valor"])}</b><small>{esc(x.get("variacao", ""))}</small><small>{esc(x["data"])}</small></li>'
        for x in e["numeros"]
    )
    fontes = " · ".join(dict.fromkeys(x["fonte_nome"] for x in e["numeros"] if x.get("fonte_nome")))
    return f'<h2 id="numeros">Os números do dia</h2><ul class="nm">{li}</ul>' + (f'<p class="note">Fontes: {esc(fontes)}.</p>' if fontes else "")


def opinioes_html(e):
    if not e.get("opinioes"):
        return ""
    return '<h2 id="opinioes">O que dizem os economistas</h2>' + "".join(
        f'<div class="op"><p>{esc(o["texto"])}</p><p class="q"><b>{esc(o["nome"])}</b>, {esc(o["cargo"])} · <a href="{esc(o["fonte"])}" target="_blank" rel="noopener">{esc(o["fonte_nome"])} ↗</a></p></div>'
        for o in e["opinioes"]
    )


def historia_html(e):
    h = e.get("historia")
    if not h:
        return ""
    fontes = " · ".join(f'<a href="{esc(f["url"])}" target="_blank" rel="noopener">{esc(f["nome"])} ↗</a>' for f in h["fontes"])
    return f'<section class="hs" aria-labelledby="historia"><p class="ed-kick">{esc(h.get("rotulo", "História dos negócios"))}</p><h2 id="historia">{esc(h["titulo"])}</h2>{h["html"]}<p class="note">Fontes: {fontes}</p></section>'


def agenda_titulo(e):
    return "A semana, dia a dia" if domingo(e) else "O que acompanhar"


def analise_rotulo(e):
    return "Para planejar" if domingo(e) else "Análise do dia"


def agenda_html(e):
    if not e.get("agenda"):
        return ""
    li = "".join(f'<tr><td>{esc(a["quando"])}</td><td>{esc(a["o_que"])}</td></tr>' for a in e["agenda"])
    return f'<h2 id="agenda">{agenda_titulo(e)}</h2><table><thead><tr><th>Quando</th><th>O quê</th></tr></thead><tbody>{li}</tbody></table>'


def news_html(e, ad_slot):
    out, half = [], (len(e["noticias"]) + 1) // 2
    ordem = por_editoria(e) if noticiario(e) else range(len(e["noticias"]))
    for pos, i in enumerate(ordem):
        n = e["noticias"][i]
        if pos == half and len(e["noticias"]) > 2:
            out.append(AD.format(slot=ad_slot))
        imp = (
            f'<p class="imp"><b>Na prática:</b> {esc(n["impacto"])}</p>'
            if n.get("impacto")
            else ""
        )
        quando = " · ".join(x for x in (esc(n.get("tema", "")), br(n["data"]) if n.get("data") else "") if x)
        rot, cls = selo(n)
        out.append(
            f'<article class="nw" id="n{i+1}"><div class="top"><span class="badge {cls}">{esc(rot)}</span>'
            f'<span>{quando}</span></div>'
            f'<h3>{esc(n["titulo"])}</h3><p>{esc(n["resumo"])}</p>{n.get("texto", "")}{imp}'
            f'<p class="src"><a href="{esc(n["fonte"])}" target="_blank" rel="noopener">Fonte: {esc(n.get("fonte_nome", rot))} ↗</a></p></article>'
        )
    return '<div class="radar">' + "".join(out) + "</div>"


def wa_edicao(e):
    return "https://wa.me/5543991560185?text=" + quote(f'Olá! Li o boletim de {br(e["data"])}: "{e["titulo"]}". Quero falar sobre o efeito na minha empresa.')


def chamada_html(e):
    """Pergunta com convite depois da matéria principal (textos em _dados/chamadas_boletim.py ou no campo "chamada" da edição)."""
    c = e.get("chamada")
    p, x = (c["pergunta"], c["texto"]) if c else CHAMADAS_BOLETIM.get(e["data"], PADRAO)
    return f'<div class="ctam"><p>{esc(p)} {esc(x)}</p><a href="{wa_edicao(e)}" target="_blank" rel="noopener" data-ev="wa_meio">Fale conosco</a></div>'


def edition_page(e, prev, nxt, cfg, parts):
    head, header, footer = parts
    url = f"{SITE}/boletim/{e['slug']}/"
    mins = max(3, round(words(e) / 200))
    secs = e["artigo"]["secoes"]
    body_secs = []
    for i, s in enumerate(secs):
        body_secs.append(f'<h2 id="s{i+1}">{esc(s["h2"])}</h2>{figuras(e, s["html"])}')
        if i == 1:
            body_secs.append(AD.format(slot="2386684593"))
    toc = "".join(
        f'<li><a href="#s{i+1}">{esc(s["h2"])}</a></li>' for i, s in enumerate(secs)
    )
    rot = rotulos(e)
    if noticiario(e):
        toc = "".join(
            f'<li><a href="#{k}">{esc(t)}</a></li>'
            for k, t, ok in [
                ("agenda", agenda_titulo(e), domingo(e)),
                ("numeros", "Os números do dia", e.get("numeros")),
                ("radar", f'{rot["radar"]} ({len(e["noticias"])})', True),
                ("opinioes", "O que dizem os economistas", e.get("opinioes")),
                ("analise", ("" if domingo(e) else "Análise: ") + e["artigo"]["titulo"], True),
                ("historia", e["historia"]["titulo"], True),
                ("agenda", agenda_titulo(e), e.get("agenda") and not domingo(e)),
            ]
            if ok
        )
    elif semanal(e):
        toc = '<li><a href="#semana">As edições da semana</a></li>' + toc
        toc += f'<li><a href="#radar">{rot["radar"]} ({len(e["noticias"])})</a></li>'
    else:
        toc += f'<li><a href="#radar">{rot["radar"]} ({len(e["noticias"])} decisões)</a></li>'
    if e.get("referencias"):
        toc += '<li><a href="#referencias">Referências</a></li>'
    fontes = "".join(
        f'<li><a href="{esc(f["url"])}" target="_blank" rel="noopener">{esc(f["nome"])}</a></li>'
        for f in e.get("fontes", [])
    )
    nav = (
        '<nav class="ed-nav" aria-label="Edições">'
        + (
            f'<a href="{SITE}/boletim/{prev["slug"]}/">← Edição anterior</a>'
            if prev
            else "<span></span>"
        )
        + f'<a href="{SITE}/boletim/">Todas as edições →</a>'
        + "</nav>"
    )
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "NewsArticle",
                "@id": url + "#article",
                "headline": e["titulo"][:110],
                "description": e["descricao"],
                "datePublished": e["data"] + hora_pub(e),
                "dateModified": e.get("atualizado", e["data"]) + hora_pub(e),
                "inLanguage": "pt-BR",
                "mainEntityOfPage": url,
                "image": [OG],
                "author": PERSON,
                "publisher": ORG,
                "isPartOf": {
                    "@type": "Periodical",
                    "name": NOME,
                    "url": f"{SITE}/boletim/",
                },
                "articleSection": e.get("tema", "Direito empresarial"),
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": 1,
                        "name": "Início",
                        "item": f"{SITE}/",
                    },
                    {
                        "@type": "ListItem",
                        "position": 2,
                        "name": "Boletim",
                        "item": f"{SITE}/boletim/",
                    },
                    {
                        "@type": "ListItem",
                        "position": 3,
                        "name": br(e["data"]),
                        "item": url,
                    },
                ],
            },
        ],
    }
    radar = f'<h2 id="radar">{rot["radar"]}</h2><p>{rot["radar_intro"]}</p>' + news_html(e, "6022356477")
    if noticiario(e):
        novos = "".join(f'<li><a href="{esc(a["url"])}">{esc(a["titulo"])}</a></li>' for a in e.get("artigos_do_dia", []))
        miolo = (
            (agenda_html(e) if domingo(e) else "") + numeros_html(e) + radar + opinioes_html(e)
            + f'<section class="an"><p class="ed-kick">{analise_rotulo(e)}</p><h2 id="analise">{esc(e["artigo"]["titulo"])}</h2>'
            + re.sub(r"<(/?)h2", r"<\1h3", "".join(body_secs)) + "</section>" + chamada_html(e)
            + (f'<h2 id="novos">Novo no site</h2><ul>{novos}</ul>' if novos else "")
            + historia_html(e) + ("" if domingo(e) else agenda_html(e))
        )
    else:
        miolo = numeros_html(e) + semana_html(e) + "".join(body_secs) + chamada_html(e) + radar + historia_html(e)
    body = (
        f'<main><nav class="crumbs"><a href="{SITE}/">Início</a> › <a href="{SITE}/boletim/">Boletim</a> › {br(e["data"])}</nav><article>'
        f'<p class="ed-kick">{NOME} · {"Resumo da semana · " if semanal(e) else "A semana que começa · " if domingo(e) else ""}Edição nº {e["n"]} · {extenso(e["data"])}</p>'
        f'<h1>{esc(e["titulo"])}</h1>'
        f'<p class="meta">Por <a href="{SITE}/sobre/">Marcos Soléo</a>, consultor empresarial · Publicado em {br(e["data"])} · {mins} min de leitura</p>'
        f'<p class="lead">{esc(e["artigo"]["lead"])}</p>'
        + (f'<div class="resp"><p><b>Atenção:</b> {e["aviso"]}</p></div>' if e.get("aviso") else "")
        + muda_html(e)
        + f'<nav class="ed-toc" aria-label="Nesta edição"><b>Nesta edição</b><ol>{toc}</ol></nav>'
        + miolo
        + f'<section class="nl-inline" aria-labelledby="nlin"><h2 id="nlin">Receba a próxima edição no seu e-mail</h2><p>De segunda a sexta, às {HORA}, as principais notícias de economia, mercados e tribunais, com o efeito para a empresa. No sábado, o resumo da semana. No domingo, a agenda da semana que começa. Gratuito; cancele quando quiser.</p>{form_html(cfg, "edicao-" + e["data"], compact=True)}</section>'
        + referencias_html(e)
        + (
            f'<section class="src"><h2>Fontes</h2><ul>{fontes}</ul><p class="note">Conteúdo informativo elaborado a partir das fontes oficiais citadas, em {br(e["data"])}.</p></section>'
            if fontes and not e.get("referencias")
            else ""
        )
        + f'<div class="cta"><h2>Quer avaliar o efeito na sua empresa?</h2><p>Triagem de 5 minutos pelo WhatsApp, sem custo e sem compromisso.</p><a class="btn" href="{wa_edicao(e)}" target="_blank" rel="noopener">Fale conosco no WhatsApp</a></div>'
        + nav
        + "</article></main>"
    )
    return page(
        head + ADS_JS + ('<link rel="stylesheet" href="/assets/estudos.css">' if e["artigo"].get("graficos") else ""),
        header,
        footer,
        title=e.get("title_seo") or e["titulo"],
        desc=e["descricao"],
        canonical=url,
        og_type="article",
        ld=ld,
        body=body,
        og_image=OG,
    )


def index_page(eds, cfg, parts):
    head, header, footer = parts
    url = f"{SITE}/boletim/"
    last = eds[-1] if eds else None
    desc = f"Notícias de economia, mercados, campo e tribunais com o efeito para a empresa. Grátis por e-mail, todos os dias, às {HORA}."
    tick = "".join(
        f"<span><b>{a}</b> {b}</span>"
        for a, b in [
            ("Brasil", "juros e inflação"),
            ("Mundo", "Estados Unidos e China"),
            ("Mercados", "dólar e bolsa"),
            ("Energia", "petróleo e gasolina"),
            ("Campo", "soja e boi gordo"),
            ("Imóveis", "preço e aluguel"),
            ("Empresas", "resultados e negócios"),
            ("Tribunais", "STF, STJ e TST"),
        ]
    )
    lastcard = ""
    if last:
        lis = "".join(
            f'<li><a href="{url}{last["slug"]}/#n{i+1}"><span class="badge {selo(last["noticias"][i])[1]}">{esc(selo(last["noticias"][i])[0])}</span><b>{esc(last["noticias"][i]["titulo"])}</b></a></li>'
            for i in (por_editoria(last) if noticiario(last) else range(len(last["noticias"])))[:6]
        )
        lastcard = (
            f'<section class="nl-sec"><div class="nl-wrap reveal"><h2 class="t">Edição mais recente</h2><p class="st">Publicada em {extenso(last["data"])}.</p>'
            f'<a class="nl-last" style="grid-template-columns:1fr" href="{url}{last["slug"]}/"><div class="a"><span class="k">Edição nº {last["n"]} · {br(last["data"])}</span><h3>{esc(last["titulo"])}</h3>'
            f'<p>{esc(last["artigo"]["lead"])}</p><span class="go">Ler a edição →</span></div></a><ul class="ed-hoje">{lis}</ul></div></section>'
        )
    arch = "".join(
        f'<li><a href="{url}{e["slug"]}/"><time datetime="{e["data"]}">{br(e["data"])}</time><b>{esc(e["titulo"])}</b><span>Nº {e["n"]}</span></a></li>'
        for e in reversed(eds)
    )
    faq = [
        ("Quanto custa?", "Nada. O boletim é gratuito."),
        (
            "Quando chega?",
            f"O e-mail sai todos os dias, por volta das {HORA} (horário de Brasília). A edição fica no site a partir das 8h. No sábado, vem o resumo da semana. No domingo, a agenda da semana que começa.",
        ),
        (
            "O que vem em cada edição?",
            "De segunda a sexta, as principais notícias de economia, mercados, energia, campo e tribunais, cada uma com o efeito para a empresa e o link da fonte. A edição traz também a avaliação de economistas, uma análise do dia e um texto curto de história dos negócios. No sábado, o que a semana mudou para a empresa, com o link das edições. No domingo, os prazos e as divulgações da semana que começa e uma história de negócios para ler com calma.",
        ),
        ("Como cancelo?", "Todo e-mail traz um link de cancelamento com um clique."),
    ]
    faq_html = "".join(
        f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq
    )
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "CollectionPage",
                "@id": url + "#page",
                "url": url,
                "name": NOME,
                "description": desc,
                "inLanguage": "pt-BR",
                "publisher": ORG,
                "hasPart": [
                    {
                        "@type": "NewsArticle",
                        "headline": e["titulo"][:110],
                        "url": f"{url}{e['slug']}/",
                        "datePublished": e["data"],
                    }
                    for e in reversed(eds[-20:])
                ],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a},
                    }
                    for q, a in faq
                ],
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": 1,
                        "name": "Início",
                        "item": f"{SITE}/",
                    },
                    {
                        "@type": "ListItem",
                        "position": 2,
                        "name": "Boletim",
                        "item": url,
                    },
                ],
            },
        ],
    }
    body = (
        '<section class="nl-hero"><div class="nl-wrap"><div>'
        f'<nav class="crumbs nl-tr" aria-label="Trilha"><a href="{SITE}/">Início</a> › Boletim</nav>'
        f'<p class="nl-eyebrow"><span class="nl-dot" aria-hidden="true"></span>Newsletter gratuita · todos os dias, às {HORA}</p>'
        f'<h1>{NOME.replace("Diário", "<em>Diário</em>")}</h1>'
        '<p class="sub">As principais notícias de economia, mercados, campo e tribunais, explicadas para quem decide na empresa. Leitura de 5 minutos.</p>'
        '<ul class="nl-pills"><li><b>Brasil</b> e mundo</li><li><b>Mercados</b>, energia e campo</li><li><b>Decisões</b> dos tribunais</li><li>Fonte em cada notícia</li></ul>'
        '</div><div class="nl-card" id="inscrever"><h2>Inscreva-se</h2><p class="s">Confirme pelo link que chega no seu e-mail. Cancele com um clique.</p>'
        + form_html(cfg, "boletim-landing")
        + "</div></div></section>"
        f'<div class="nl-ticker" aria-hidden="true"><div class="tr">{tick}{tick}</div></div>'
        '<main class="idx" style="max-width:none;padding:0">'
        '<section class="nl-sec"><div class="nl-wrap"><h2 class="t reveal">O que chega na sua caixa</h2><p class="st reveal">A edição segue sempre a mesma ordem, para você encontrar rápido o que procura.</p>'
        '<div class="nl-feat"><div class="reveal"><span class="n">01</span><h3>Notícias do dia</h3><p>Juros, inflação, dólar, petróleo, soja, boi e as decisões dos tribunais. Cada notícia vem com o efeito para a empresa e o link da fonte.</p></div>'
        '<div class="reveal"><span class="n">02</span><h3>Análise e economistas</h3><p>O que os economistas esperam e uma análise nossa sobre o assunto do dia que mais afeta contratos, tributos ou caixa.</p></div>'
        '<div class="reveal"><span class="n">03</span><h3>História dos negócios</h3><p>Todo dia, um texto curto sobre quem criou uma empresa ou um produto, ou sobre o que aconteceu naquela data.</p></div></div></div></section>'
        + lastcard
        + f'<section class="nl-sec" style="padding-top:0"><div class="nl-wrap"><h2 class="t reveal">Todas as edições</h2><p class="st reveal">Arquivo completo, da mais recente para a mais antiga. Também disponível em <a href="{url}feed.xml">RSS</a>.</p><ul class="nl-arch reveal">{arch}</ul></div></section>'
        f'<section class="nl-sec" style="padding-top:0"><div class="nl-wrap"><div class="faq nl-faq"><h2 class="t">Perguntas frequentes</h2>{faq_html}</div></div></section>'
        f'<section class="nl-sec" style="padding-top:0"><div class="nl-wrap"><div class="cta" style="max-width:760px"><h2>Quer avaliar um tema com a sua empresa?</h2><p>Triagem de 5 minutos pelo WhatsApp, sem custo e sem compromisso.</p><a class="btn" href="{WA}" target="_blank" rel="noopener">Fale conosco no WhatsApp</a></div></div></section>'
        "</main>"
    )
    return page(
        head,
        header,
        footer,
        title=f"{NOME}: economia e negócios",
        desc=desc,
        canonical=url,
        og_type="website",
        ld=ld,
        body=body,
        og_image=OG,
    )


# ---------------------------------------------------------------- e-mail
def grupo():
    """Convite da comunidade no WhatsApp (_dados/grupo_whatsapp.json, "geral"); None se não houver link."""
    p = Path(__file__).resolve().parent.parent / "_dados/grupo_whatsapp.json"
    g = (json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}).get("geral") or {}
    return g if g.get("link", "").strip() else None


def email_html(e):
    url = f"{SITE}/boletim/{e['slug']}/?utm_source=boletim&utm_medium=email&utm_campaign=boletim_{e['data']}"
    news = ""
    for i in por_editoria(e) if noticiario(e) else range(len(e["noticias"])):
        n = e["noticias"][i]
        imp = (
            f'<p style="margin:6px 0 0;font:15px/1.55 Arial,sans-serif;color:#6b5122;background:#f4ead6;padding:8px 10px;border-radius:4px"><b>Na prática:</b> {esc(n["impacto"])}</p>'
            if n.get("impacto")
            else ""
        )
        news += (
            f'<tr><td style="padding:16px 0;border-top:1px solid #e5e7eb">'
            f'<span style="display:inline-block;font:700 11px Arial,sans-serif;letter-spacing:.08em;text-transform:uppercase;background:#0b1d40;color:#ffffff;padding:3px 8px;border-radius:999px">{esc(selo(n)[0])}</span>'
            f'<h3 style="margin:8px 0 4px;font:bold 18px/1.35 Georgia,serif;color:#0b1d40">{esc(n["titulo"])}</h3>'
            f'<p style="margin:0;font:15px/1.6 Arial,sans-serif;color:#1f2937">{esc(n["resumo"])}</p>{imp}'
            f'<p style="margin:8px 0 0;font:13px Arial,sans-serif"><a href="{esc(n["fonte"])}" style="color:#86662c">Fonte: {esc(n.get("fonte_nome", "oficial"))}</a> · <a href="{url}#n{i+1}" style="color:#86662c">Ler no site</a></p></td></tr>'
        )
    secs = e["artigo"]["secoes"][:1]
    g = grupo()
    grp = (
        f'<tr><td style="padding:18px 28px 4px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td bgcolor="#132a55" style="background:#132a55;border-radius:6px;padding:18px 20px">'
        f'<p style="margin:0 0 6px;font:bold 19px/1.3 Georgia,serif;color:#ffffff">{esc(g["titulo"])}</p>'
        f'<p style="margin:0 0 14px;font:15px/1.55 Arial,sans-serif;color:#e9eef8">{esc(g["texto"])}</p>'
        f'<a href="{esc(g["link"])}" style="display:inline-block;background:#ffffff;color:#132a55;font:bold 15px Arial,sans-serif;text-decoration:none;border-radius:4px;padding:11px 18px">{esc(g["botao"])}</a>'
        f'</td></tr></table></td></tr>'
        if g else ""
    )
    rot = rotulos(e)
    first = strip_tags(secs[0]["html"])[:420].rsplit(" ", 1)[0] + "…" if secs else ""
    previa = f'<p style="margin:0 0 18px;font:15px/1.65 Arial,sans-serif;color:#1f2937">{esc(first)}</p>'
    if semanal(e):
        previa = '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:0 0 18px">' + "".join(
            f'<tr><td style="padding:10px 0;border-top:1px solid #e5e7eb;font:15px/1.5 Arial,sans-serif;color:#1f2937"><span style="color:#6b7280;font-size:13px">{dia_curto(x["data"])}</span><br>'
            f'<a href="{SITE}/boletim/{x["slug"]}/?utm_source=boletim&utm_medium=email&utm_campaign=boletim_{e["data"]}" style="color:#0b1d40;font-weight:bold">{esc(x["titulo"])}</a>{nota(e, x, "<br>Atualização: ")}</td></tr>'
            for x in e["_semana"]
        ) + "</table>"
    if noticiario(e):
        previa = email_kick(muda_titulo(e)) + '<ul style="margin:0 0 18px;padding:0 0 0 20px;font:15px/1.6 Arial,sans-serif;color:#1f2937">' + "".join(
            f'<li style="margin:0 0 6px">{esc(x)}</li>' for x in e["o_que_muda"]
        ) + "</ul>"
    botao = f'<table role="presentation" cellpadding="0" cellspacing="0"><tr><td bgcolor="#c89f54" style="border-radius:4px"><a href="{url}" style="display:inline-block;padding:13px 22px;font:bold 16px Arial,sans-serif;color:#0b1d40;text-decoration:none">{rot["botao"]} →</a></td></tr></table>'
    return f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light only"><meta name="supported-color-schemes" content="light"><meta name="robots" content="noindex"><title>{esc(e["assunto"])}</title></head>
<body style="margin:0;padding:0;background:#f4ead6">
<div style="display:none;max-height:0;overflow:hidden">{esc(e.get("preheader", e["descricao"]))}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#f4ead6"><tr><td align="center" style="padding:24px 12px">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:640px;background:#ffffff;border-radius:6px;overflow:hidden">
<tr><td bgcolor="#0b1d40" style="background:#0b1d40;border-bottom:4px solid #c89f54;padding:22px 28px">
<p style="margin:0;font:700 12px Arial,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#d8b371">{NOME}</p>
<p style="margin:6px 0 0;font:15px Arial,sans-serif;color:#cbd5e1">Edição nº {e["n"]} · {extenso(e["data"])}</p></td></tr>
<tr><td style="padding:26px 28px 8px">
<p style="margin:0 0 14px;font:15px/1.6 Arial,sans-serif;color:#1f2937">Olá{{{{NOME}}}},</p>
<p style="margin:0;font:700 12px Arial,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:#86662c">{rot["kicker"]}</p>
<h1 style="margin:6px 0 10px;font:bold 26px/1.25 Georgia,serif;color:#0b1d40">{esc(e["titulo"])}</h1>
<p style="margin:0 0 12px;font:16px/1.6 Arial,sans-serif;color:#1f2937;background:#f4ead6;border-left:4px solid #c89f54;padding:12px 14px">{esc(e["artigo"]["lead"])}</p>
{previa}
{botao}
</td></tr>
{email_agenda(e)}{email_numeros(e)}
<tr><td style="padding:22px 28px 6px"><p style="margin:0 0 4px;font:700 12px Arial,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:#86662c">{rot["radar"]}</p>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0">{news}</table></td></tr>
{email_extras(e, url)}{grp}<tr><td style="padding:10px 28px 26px"><p style="margin:0;font:15px/1.6 Arial,sans-serif;color:#1f2937">Quer avaliar o efeito de algum desses temas na sua empresa? <a href="{WA}" style="color:#86662c;font-weight:bold">Agende uma triagem de 5 minutos pelo WhatsApp</a>, sem custo.</p>
<p style="margin:18px 0 0;font:15px/1.5 Georgia,serif;color:#0b1d40"><b>Marcos Soléo</b><br><span style="font:14px Arial,sans-serif;color:#4b5563">Consultor empresarial · Soléo Consultoria Empresarial<br><a href="{SITE}/" style="color:#86662c">soleoconsultoria.com.br</a></span></p></td></tr>
<tr><td bgcolor="#0b1220" style="background:#0b1220;padding:18px 28px"><p style="margin:0;font:12px/1.6 Arial,sans-serif;color:#cbd5e1">Você recebe este boletim porque se inscreveu no site ou em uma das nossas aulas. Soléo Consultoria Empresarial · CNPJ 68.804.940/0001-77.<br><a href="{{{{DESCADASTRO}}}}" style="color:#d8b371">Cancelar inscrição</a> · <a href="{SITE}/boletim/" style="color:#d8b371">Edições anteriores</a></p></td></tr>
</table></td></tr></table></body></html>
"""


def email_kick(t):
    return f'<p style="margin:0 0 6px;font:700 12px Arial,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:#86662c">{t}</p>'


def email_numeros(e):
    """Tabela de duas colunas por linha (nome e valor), que abre igual no Gmail e no Outlook."""
    if not e.get("numeros"):
        return ""
    tr = "".join(
        f'<tr><td style="padding:8px 0;border-top:1px solid #e5e7eb;font:15px/1.4 Arial,sans-serif;color:#1f2937">{esc(x["nome"])}<br><span style="font-size:13px;color:#4b5563">{esc(x["data"])}</span></td>'
        f'<td align="right" style="padding:8px 0;border-top:1px solid #e5e7eb;font:bold 16px/1.4 Arial,sans-serif;color:#0b1d40">{esc(x["valor"])}<br><span style="font:13px Arial,sans-serif;color:#4b5563">{esc(x.get("variacao", ""))}</span></td></tr>'
        for x in e["numeros"]
    )
    return f'<tr><td style="padding:22px 28px 0">{email_kick("Os números do dia")}<table role="presentation" width="100%" cellpadding="0" cellspacing="0">{tr}</table></td></tr>'


def email_agenda(e):
    if not domingo(e):
        return ""
    td = "padding:8px 0;border-top:1px solid #e5e7eb;font:15px/1.5 Arial,sans-serif;color:#1f2937;vertical-align:top"
    tr = "".join(f'<tr><td width="118" style="{td};padding-right:10px;font-weight:bold">{esc(a["quando"])}</td><td style="{td}">{esc(a["o_que"])}</td></tr>' for a in e["agenda"])
    return f'<tr><td style="padding:22px 28px 0">{email_kick(agenda_titulo(e))}<table role="presentation" width="100%" cellpadding="0" cellspacing="0">{tr}</table></td></tr>'


def email_extras(e, url):
    """Economistas, análise do dia e história, só para as edições que têm essas partes."""
    out = ""
    p = "margin:0 0 10px;font:15px/1.6 Arial,sans-serif;color:#1f2937"
    h3 = "margin:0 0 6px;font:bold 19px/1.35 Georgia,serif;color:#0b1d40"
    lk = "color:#86662c;font-weight:bold"
    if e.get("opinioes"):
        out += f'<tr><td style="padding:16px 28px 4px">{email_kick("O que dizem os economistas")}' + "".join(
            f'<p style="{p}">{esc(o["texto"])}<br><span style="font-size:13px;color:#4b5563"><b>{esc(o["nome"])}</b>, {esc(o["cargo"])} · <a href="{esc(o["fonte"])}" style="color:#86662c">{esc(o["fonte_nome"])}</a></span></p>'
            for o in e["opinioes"]
        ) + "</td></tr>"
    if noticiario(e):
        ini = strip_tags(re.search(r"<p>.*?</p>", e["artigo"]["secoes"][0]["html"], re.S)[0])
        out += f'<tr><td style="padding:16px 28px 4px">{email_kick(analise_rotulo(e))}<h3 style="{h3}">{esc(e["artigo"]["titulo"])}</h3><p style="{p}">{esc(html.unescape(ini))} <a href="{url}#analise" style="{lk}">Ler a análise</a></p></td></tr>'
    if e.get("historia"):
        hst = e["historia"]
        corpo = re.sub(r"<p>", f'<p style="{p}">', hst["html"])
        out += f'<tr><td style="padding:16px 28px 4px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td bgcolor="#fbf7ec" style="background:#fbf7ec;border:1px solid #ead7a6;border-radius:6px;padding:18px 20px 8px">{email_kick(esc(hst.get("rotulo", "História dos negócios")))}<h3 style="{h3}">{esc(hst["titulo"])}</h3>{corpo}</td></tr></table></td></tr>'
    return out


def email_text(e):
    url = f"{SITE}/boletim/{e['slug']}/"
    t = [
        f"{NOME} · Edição nº {e['n']} · {br(e['data'])}",
        "",
        e["titulo"],
        "",
        e["artigo"]["lead"],
        "",
        *([muda_titulo(e).upper(), *("- " + x for x in e["o_que_muda"]), ""] if e.get("o_que_muda") else []),
        *(f"{dia_curto(x['data'])}: {x['titulo']}{nota(e, x, ' (Atualização: ', ')')} {SITE}/boletim/{x['slug']}/" for x in e.get("_semana", [])),
        *([""] if semanal(e) else []),
        *([agenda_titulo(e).upper(), *(f"{a['quando']}: {a['o_que']}" for a in e["agenda"]), ""] if domingo(e) else []),
        f"{rotulos(e)['botao']}: {url}",
        "",
        rotulos(e)["radar"].upper(),
    ]
    for n in e["noticias"]:
        t += [
            "",
            f"[{selo(n)[0]}] {n['titulo']}",
            n["resumo"],
            f"Fonte: {n['fonte']}",
        ]
    for o in e.get("opinioes", []):
        t += ["", f"{o['nome']}, {o['cargo']}: {o['texto']}", f"Fonte: {o['fonte']}"]
    if e.get("historia"):
        t += ["", e["historia"]["titulo"], strip_tags(html.unescape(e["historia"]["html"]))]
    t += [
        "",
        *([f"{g['titulo']}: {g['link']}", ""] if (g := grupo()) else []),
        "Marcos Soléo · Consultor empresarial · soleoconsultoria.com.br",
        "",
        "Cancelar inscrição: {{DESCADASTRO}}",
    ]
    return "\n".join(t)


# ---------------------------------------------------------------- feeds / sitemap / robots / menu
def feeds(repo, eds):
    items = []
    for e in reversed(eds[-30:]):
        items.append(
            {
                "id": e["slug"],
                "url": f"{SITE}/boletim/{e['slug']}/",
                "title": e["titulo"],
                "summary": e["descricao"],
                "date_published": e["data"] + hora_pub(e),
                "_soleo": {
                    "data": e["data"],
                    "n": e["n"],
                    "assunto": e["assunto"],
                    "preheader": e.get("preheader", ""),
                    "email_url": f"{SITE}/boletim/email/{e['slug']}.html",
                    "texto_url": f"{SITE}/boletim/email/{e['slug']}.txt",
                },
            }
        )
    jf = {
        "version": "https://jsonfeed.org/version/1.1",
        "title": NOME,
        "home_page_url": f"{SITE}/boletim/",
        "feed_url": f"{SITE}/boletim/feed.json",
        "language": "pt-BR",
        "authors": [{"name": "Marcos Soléo", "url": f"{SITE}/sobre/"}],
        "items": items,
    }
    (repo / "boletim/feed.json").write_text(
        json.dumps(jf, ensure_ascii=False, indent=1) + "\n"
    )
    rss = "".join(
        f"<item><title>{esc(e['titulo'])}</title><link>{SITE}/boletim/{e['slug']}/</link><guid isPermaLink=\"true\">{SITE}/boletim/{e['slug']}/</guid>"
        f"<pubDate>{dt(e['data']).strftime('%a, %d %b %Y')} {hora_pub(e)[1:9]} -0300</pubDate><description>{esc(e['descricao'])}</description></item>"
        for e in reversed(eds[-30:])
    )
    (repo / "boletim/feed.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>{NOME} · Soléo Consultoria Empresarial</title>'
        f"<link>{SITE}/boletim/</link><description>Notícias de economia, mercados e tribunais para empresas, todos os dias, às {HORA}.</description><language>pt-br</language>{rss}</channel></rss>\n"
    )


def sitemap(repo, eds):
    p = repo / "sitemap.xml"
    s = p.read_text()
    s = re.sub(
        r"\s*<url>\s*<loc>" + re.escape(SITE) + r"/boletim/[^<]*</loc>.*?</url>",
        "",
        s,
        flags=re.S,
    )
    today = eds[-1]["data"] if eds else date.today().isoformat()
    add = [(f"{SITE}/boletim/", today, "daily", "0.8")] + [
        (
            f"{SITE}/boletim/{e['slug']}/",
            e.get("atualizado", e["data"]),
            "monthly",
            "0.6",
        )
        for e in reversed(eds)
    ]
    block = "".join(
        f"\n  <url>\n    <loc>{u}</loc>\n    <lastmod>{d}</lastmod>\n    <changefreq>{c}</changefreq>\n    <priority>{pr}</priority>\n  </url>"
        for u, d, c, pr in add
    )
    s = s.replace("\n</urlset>", block + "\n</urlset>")
    p.write_text(s)


def robots(repo):
    p = repo / "robots.txt"
    s = p.read_text()
    if "/boletim/email/" not in s:
        s = s.replace("Allow: /\n", "Allow: /\nDisallow: /boletim/email/\n", 1)
        p.write_text(s)


def nav_all(repo):
    """Link "Boletim" no menu das páginas pt-BR internas e da home. Idempotente."""
    changed = []
    # Só a home e /artigos/: cada pasta extra vira um commit no upload pela web.
    # Para estender às demais páginas, passe --menu-completo.
    alvos = [repo / "artigos/index.html"]
    if "--menu-completo" in sys.argv:
        alvos += [
            *repo.glob("artigos/*/index.html"),
            repo / "simulador-cbs-ibs/index.html",
            repo / "glossario-reforma-tributaria/index.html",
            repo / "sobre/index.html",
            repo / "exemplo-de-parecer/index.html",
            repo / "politica-de-privacidade/index.html",
        ]
    for f in alvos:
        if not f.exists():
            continue
        s = f.read_text()
        n = nav_patch_str(s)
        if 'id="nl-nav"' not in n:
            n = n.replace("</head>", '<style id="nl-nav">@media(max-width:620px){header.top nav{flex-wrap:nowrap!important}}</style></head>', 1)
        if n != s:
            f.write_text(n)
            changed.append(str(f.relative_to(repo)))
    home = repo / "index.html"
    s = home.read_text()
    if "data-nl-nav" not in s:
        n = s.replace(
            '<a class="lk" href="#guias">Artigos</a>',
            '<a class="lk" href="#guias">Artigos</a>\n          <a class="lk" href="/boletim/" data-nl-nav>Boletim</a>',
            1,
        )
        if n != s:
            home.write_text(n)
            changed.append("index.html")
    return changed


def main():
    repo = Path(sys.argv[1]).resolve()
    cfg = json.loads((repo / "_boletim/config.json").read_text())
    eds = load(repo)
    bad = {e["data"]: qa(e) for e in eds if qa(e)}
    if "--qa" in sys.argv or bad:
        for d, errs in bad.items():
            print(f"QA {d}: " + "; ".join(errs))
        if bad:
            sys.exit(1)
        print(f"QA ok: {len(eds)} edições, 0 termos proibidos")
        return
    parts = base_parts(repo)
    (repo / "boletim/email").mkdir(parents=True, exist_ok=True)
    for i, e in enumerate(eds):
        d = repo / "boletim" / e["slug"]
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(
            edition_page(
                e,
                eds[i - 1] if i else None,
                eds[i + 1] if i + 1 < len(eds) else None,
                cfg,
                parts,
            )
        )
        (repo / "boletim/email" / f"{e['slug']}.html").write_text(email_html(e))
        (repo / "boletim/email" / f"{e['slug']}.txt").write_text(email_text(e))
    (repo / "boletim/index.html").write_text(index_page(eds, cfg, parts))
    feeds(repo, eds)
    # o que já saiu em "história", para a rotina e os artigos não repetirem
    hs = [{"data": e["data"], "titulo": e["historia"]["titulo"]} for e in eds if e.get("historia")]
    (repo / "_dados/historias.json").write_text(json.dumps(hs, ensure_ascii=False, indent=1) + "\n")
    sitemap(repo, eds)
    robots(repo)
    ch = nav_all(repo)
    print(
        f"ok: {len(eds)} edições · última {eds[-1]['slug'] if eds else '-'} · menu atualizado em {len(ch)} arquivos"
    )


if __name__ == "__main__":
    main()
