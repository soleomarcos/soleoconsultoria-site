# -*- coding: utf-8 -*-
"""Rodada 8: páginas internas no padrão visual da página inicial.

Em todas as páginas internas em português (artigos, boletim, setores, áreas, aulas,
serviços, pacote, glossário, simulador, sobre etc.):
  - cabeçalho igual ao da home: brasão, menu, botão "Fale conosco" e menu
    sanduíche no celular, com a faixa verde da próxima aula logo abaixo;
  - topo de página (hero) em faixa creme: trilha, sobretítulo, título em Playfair,
    linha do autor, resumo e dois botões; à direita, a próxima aula (em /aulas/),
    a capa do artigo ou o selo;
  - largura da home (1160 px) nas páginas de lista e coluna de leitura de 820 px
    nos textos;
  - fontes da home (Playfair Display e Inter) e rodapé em colunas.
Idempotente. Rodar por último: round5 → round6 → round7 → round8.
"""

import sys, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import round5 as r5  # noqa: E402

ROOT, SITE, esc, wa = r5.ROOT, r5.SITE, r5.esc, r5.wa
FONTS = "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Playfair+Display:ital,wght@0,400;0,600;1,400&display=swap"
WIDE = ("aulas", "servicos", "diagnostico-empresarial", "monte-seu-pacote", "areas-de-atuacao", "reforma-tributaria-por-setor", "artigos", "boletim", "glossario-reforma-tributaria", "simulador-cbs-ibs")
# Problemas, Simulador e o resto ficam no menu lateral (portal.py)
NAV = [("Serviços", "/servicos/"), ("Áreas", "/areas-de-atuacao/"), ("Setores", "/reforma-tributaria-por-setor/"),
       ("Aulas", "/aulas/"), ("Artigos", "/artigos/"), ("Boletim", "/boletim/"), ("Sobre", "/sobre/")]
WA_MSG = "Olá! Gostaria de agendar um atendimento para a minha empresa."
WA_ICO = '<svg class="ico8" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.4.8 3.2.6.5-.1 1.5-.6 1.8-1.2.2-.6.2-1.1.1-1.2l-.5-.3z"/></svg>'

CSS = """<style id="r8">
:root{--navy:#0b1d40;--navy2:#132a55;--gold:#c89f54;--gold-deep:#86662c;--gold-soft:#f4ead6;--ink:#1f2937;--muted:#4b5563;--r:4px}
body{font-family:Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--ink);background:#fafafa}
.w8{max-width:1160px;margin:0 auto;padding:0 24px}
header.hd8{background:rgba(11,29,64,.97);border-bottom:3px solid var(--gold);position:sticky;top:0;z-index:50;backdrop-filter:blur(6px)}
header.hd8 .w8{display:flex;align-items:center;justify-content:space-between;gap:16px;height:72px}
.hd8 .brand8{display:flex;align-items:center;gap:12px;text-decoration:none;min-width:0;flex:none}
.hd8 .brand8 img{width:44px;height:44px;object-fit:contain;flex:none}
.hd8 .brand8 span{font-family:"Playfair Display",Georgia,serif;font-size:20px;color:#fff;line-height:1.1;white-space:nowrap}
.hd8 nav{display:flex;align-items:center}
.hd8 nav a.lk{color:#cbd5e1;text-decoration:none;font-size:14.5px;margin-left:18px;position:relative;padding:4px 0;font-weight:500}
.hd8 nav a.lk{margin-left:15px}.hd8 nav a.lk::after{content:"";position:absolute;left:0;bottom:-2px;height:2px;width:0;background:var(--gold);transition:width .25s}
.hd8 nav a.lk:hover,.hd8 nav a.lk.on{color:#fff}.hd8 nav a.lk:hover::after,.hd8 nav a.lk.on::after{width:100%}
.btn8{display:inline-flex;align-items:center;justify-content:center;gap:10px;background:var(--gold);color:var(--navy)!important;font-weight:600;text-decoration:none!important;padding:15px 26px;border-radius:var(--r);font-size:16px;border:2px solid var(--gold);transition:transform .2s,box-shadow .2s,background .2s;line-height:1.2}
.btn8:hover{background:#d8b371;transform:translateY(-2px);box-shadow:0 8px 20px rgba(200,159,84,.35)}
.btn8.sm{padding:10px 16px;font-size:14px;margin-left:22px;white-space:nowrap}
.btn8.ol{background:transparent;color:var(--navy)!important;border-color:var(--navy)}.btn8.ol:hover{background:var(--navy);color:#fff!important;box-shadow:none}
.btn8.wa{background:transparent;color:#1a7a43!important;border-color:#1a7a43}.btn8.wa:hover{background:#1a7a43;color:#fff!important;box-shadow:none}
.ico8{width:20px;height:20px;flex:none}
.hd8 .tog8{display:none;width:44px;height:44px;border:1px solid rgba(255,255,255,.25);background:transparent;border-radius:var(--r);color:#fff;cursor:pointer;place-items:center;padding:0;flex:none}
.tog8 span,.tog8 span::before,.tog8 span::after{display:block;width:20px;height:2px;background:currentColor;position:relative;transition:transform .2s,background .2s}
.tog8 span::before,.tog8 span::after{content:"";position:absolute;left:0}.tog8 span::before{top:-6px}.tog8 span::after{top:6px}
.hd8.open .tog8 span{background:transparent}.hd8.open .tog8 span::before{transform:translateY(6px) rotate(45deg)}.hd8.open .tog8 span::after{transform:translateY(-6px) rotate(-45deg)}
.hd8 .right8{display:flex;align-items:center;gap:10px}.hd8 .cta8m{display:none}

.hero8{background:linear-gradient(180deg,#fbf7ec 0%,#fafafa 100%);border-bottom:1px solid #ead7a6;position:relative;overflow:hidden}
.hero8::before{content:"";position:absolute;right:-180px;top:-160px;width:560px;height:560px;border-radius:50%;background:radial-gradient(circle,var(--gold-soft),transparent 70%)}
.hero8 .w8{position:relative;display:grid;grid-template-columns:1.45fr 1fr;gap:48px;align-items:center;padding-top:40px;padding-bottom:52px}
.hero8.solo .w8{grid-template-columns:1fr}
.hero8 .crumbs{font-size:14px;color:var(--muted);margin:0 0 18px}.hero8 .crumbs a{color:var(--muted)}
.hero8 .eb8{margin:0 0 12px;font-size:13.5px;letter-spacing:.08em;color:var(--gold-deep);font-weight:600;text-transform:uppercase}
.hero8 .eb8 .reg{all:unset}
.hero8 h1{font-family:"Playfair Display",Georgia,serif;font-weight:400;font-size:48px;line-height:1.1;color:var(--navy);margin:0 0 14px;max-width:820px}
.hero8 .meta{font-size:14.5px;line-height:1.5;color:var(--muted);margin:0 0 6px}.hero8 .meta a{color:var(--gold-deep)}
.hero8 p.lead{background:none;border:0;padding:0;margin:16px 0 0;font-size:19px;line-height:1.6;color:var(--ink);max-width:700px;border-radius:0}
.hero8 .ctas8{display:flex;flex-wrap:wrap;gap:12px;margin-top:26px}
.hero8 .side8 .cover{margin:0}.hero8 .side8 .cover img{border-radius:6px;box-shadow:0 24px 50px rgba(11,29,64,.22)}
.hero8 .seal8{display:block;width:100%;max-width:300px;margin:0 auto;filter:drop-shadow(0 18px 36px rgba(11,29,64,.25))}
.card8{background:var(--navy);color:#fff;border-radius:8px;padding:26px 26px 24px;box-shadow:0 24px 50px rgba(11,29,64,.25);border-top:4px solid var(--gold)}
.card8 .k{font-size:12.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--gold);font-weight:700;margin:0 0 10px}
.card8 .d{display:flex;align-items:baseline;gap:12px;margin:0 0 8px}.card8 .d b{font-family:"Playfair Display",Georgia,serif;font-size:56px;line-height:1;font-weight:400}.card8 .d span{font-size:15px;color:#f4ead6;text-transform:uppercase;letter-spacing:.06em}
.card8 h2{font-family:"Playfair Display",Georgia,serif;font-weight:400;color:#fff;font-size:24px;line-height:1.3;margin:6px 0 8px}
.card8 p{color:#e5e7eb;font-size:15px;margin:0 0 18px;line-height:1.5}.card8 .btn8{width:100%}
main.m8{max-width:1160px;margin:0 auto;padding:34px 24px 10px}
main.m8:not(.wide)>*{max-width:820px}
main.m8 h2{font-family:"Playfair Display",Georgia,serif;font-weight:400;color:var(--navy);font-size:32px;line-height:1.2}
main.m8 .cta h2,main.m8 .cta6 h2,main.m8 .resumo h2{color:#fff}
main.m8 h3{color:var(--navy)}
main.m8 h3+p{margin-top:0}main.m8 h3:has(+p){margin-bottom:6px}
main.m8 .cta6 .btn,main.m8 .cta .btn{background:#c89f54;color:#0b1d40!important;border:0}main.m8 .nl-inline h2{color:#fff}
main.m8 .cta6 a:not(.btn):not(.alt):not(.btn8),main.m8 .cta a:not(.btn):not(.btn8):not(.sec){color:#d8b371}
main.m8 a.sec,main.m8 a.btn{white-space:normal;overflow-wrap:anywhere;max-width:100%}
.autores{max-width:1160px!important}
footer.ft8{background:var(--navy);color:#cbd5e1;padding:48px 0 110px;font-size:14.5px;text-align:left;border-top:3px solid var(--gold)}
.ft8 .g{display:grid;grid-template-columns:1.5fr 1fr 1fr 1fr;gap:32px}
.ft8 .b8{display:flex;gap:12px;align-items:center;margin-bottom:12px}.ft8 .b8 img{width:52px;height:52px}.ft8 .b8 b{font-family:"Playfair Display",Georgia,serif;font-weight:400;font-size:21px;color:#fff}
.ft8 p{margin:0 0 6px;line-height:1.5}.ft8 .legal{font-size:12.5px;color:#94a3b8;margin-top:12px}
.ft8 h3{margin:0 0 10px;font-size:12.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--gold);font-weight:700}
.ft8 ul{list-style:none;margin:0;padding:0}.ft8 a{color:#e5e7eb;text-decoration:none;display:inline-block;padding:7px 0}.ft8 a:hover{color:var(--gold);text-decoration:underline}
@media(max-width:1230px){.hd8 .tog8{display:grid}.hd8 .cta8m{display:inline-flex}
.hd8 nav{display:none;position:absolute;top:100%;left:0;right:0;flex-direction:column;align-items:stretch;background:var(--navy);padding:6px 24px 18px;border-bottom:3px solid var(--gold);box-shadow:0 18px 30px rgba(0,0,0,.25);max-height:calc(100vh - 70px);overflow:auto}
.hd8.open nav{display:flex}.hd8 nav a.lk{margin:0;padding:13px 2px;font-size:16px;border-bottom:1px solid rgba(255,255,255,.08)}.hd8 nav a.lk::after{display:none}
.hd8 nav .btn8.sm{margin:14px 0 0;font-size:15px;padding:14px}}
@media(max-width:900px){.hero8 .w8{grid-template-columns:1fr;gap:28px}.hero8 h1{font-size:38px}.ft8 .g{grid-template-columns:1fr 1fr}.ft8 .g>div:first-child{grid-column:1/-1}.hero8 .side8.cov{display:none}}
@media(max-width:560px){.w8{padding:0 16px}header.hd8 .w8{height:60px;gap:8px}.hd8 .brand8 img{width:34px;height:34px}.hd8 .brand8 span{font-size:15px;overflow:hidden;text-overflow:ellipsis}
.hd8 .cta8m{padding:9px 10px;font-size:13px;margin-left:0}.hero8 .w8{padding-top:22px;padding-bottom:34px}.hero8 h1{font-size:31px}.hero8 p.lead{font-size:17px}
.hero8 .ctas8 .btn8{width:100%}.hero8 .seal8{display:none}main.m8{padding:24px 16px 6px}main.m8 h2{font-size:26px}.ft8 .g{grid-template-columns:1fr}}
@media(max-width:480px){.hd8 .brand8 span{font-size:0}.hd8 .brand8 span::before{content:"Soléo Consultoria\\A Empresarial";white-space:pre;display:block;font-size:14px;line-height:1.2}.hd8 .right8{gap:8px}.hd8 .cta8m{padding:9px 8px;font-size:12px}}@media(max-width:379px){.hd8 .cta8m{display:none}}
</style>"""

JS = ('<script id="r8-js">(function(){var h=document.querySelector("header.hd8");if(!h)return;var b=h.querySelector(".tog8");'
      'b.addEventListener("click",function(){var o=h.classList.toggle("open");b.setAttribute("aria-expanded",o?"true":"false");b.setAttribute("aria-label",o?"Fechar menu":"Abrir menu")});'
      'h.querySelectorAll("nav a").forEach(function(a){a.addEventListener("click",function(){h.classList.remove("open")})})})();</script>')


def sec_of(rel):
    return "/" + rel.split("/")[0] + "/" if "/" in rel else "/"


def header(rel):
    cur = sec_of(rel)
    links = "".join(
        f'<a class="lk{" on" if u == cur else ""}" href="{u}"{" aria-current=\"page\"" if u == cur else ""}>{t}</a>' for t, u in NAV
    )
    w = wa(WA_MSG)
    return (
        '<header class="hd8" data-r8><div class="w8">'
        '<a class="brand8" href="/"><img src="/brasao-104.webp" alt="Brasão da Soléo Consultoria Empresarial" width="44" height="44"><span>Soléo Consultoria Empresarial</span></a>'
        f'<div class="right8"><a class="btn8 sm cta8m" href="{w}" target="_blank" rel="noopener">Fale conosco</a>'
        '<button class="tog8" type="button" aria-expanded="false" aria-controls="nav8" aria-label="Abrir menu"><span></span></button>'
        f'<nav id="nav8" aria-label="Menu principal">{links}<a class="btn8 sm" href="{w}" target="_blank" rel="noopener">Fale conosco</a></nav></div>'
        f"</div></header>"
    )


def footer():
    w = wa(WA_MSG)
    return (
        '<footer class="ft8" data-r8><div class="w8 g">'
        '<div><div class="b8"><img src="/brasao-104.webp" alt="" width="52" height="52" loading="lazy"><b>Soléo Consultoria Empresarial</b></div>'
        "<p>Consultoria jurídica, contábil e administrativa para empresas. Atendimento nacional e internacional, 100% online, em português, inglês e espanhol.</p>"
        '<p class="legal">Soléo Consultoria Empresarial é o nome comercial de 68.804.940 MARCOS ANTONIO GONCALVES SOLEO · CNPJ 68.804.940/0001-77 · Rua Piauí, 211, Sala 41, 4º andar, Centro, Londrina/PR, CEP 86010-420 · © 2026</p></div>'
        '<div><h3>Atuação</h3><ul><li><a href="/servicos/">Serviços</a></li><li><a href="/areas-de-atuacao/">Áreas de atuação</a></li>'
        '<li><a href="/reforma-tributaria-por-setor/">Reforma Tributária por setor</a></li><li><a href="/diagnostico-empresarial/">Diagnóstico empresarial</a></li><li><a href="/monte-seu-pacote/">Monte seu pacote</a></li><li><a href="/aulas/">Aulas</a></li></ul></div>'
        '<div><h3>Conteúdo</h3><ul><li><a href="/problemas-da-empresa/">Problemas da empresa</a></li><li><a href="/temas/">Temas</a></li><li><a href="/artigos/">Artigos</a></li><li><a href="/boletim/">Boletim diário</a></li><li><a href="/simulador-cbs-ibs/">Simulador de CBS e IBS</a></li>'
        '<li><a href="/glossario-reforma-tributaria/">Glossário</a></li><li><a href="/exemplo-de-parecer/">Exemplo de parecer</a></li></ul></div>'
        f'<div><h3>Contato</h3><ul><li><a href="{w}" target="_blank" rel="noopener">WhatsApp {r5.WA_TXT}</a></li>'
        '<li><a href="mailto:atendimento@soleoconsultoria.com.br">atendimento@soleoconsultoria.com.br</a></li><li><a href="/pre-atendimento/">Pré-atendimento</a></li><li><a href="/sobre/">Quem atende</a></li>'
        '<li><a href="https://www.linkedin.com/company/soleoconsultoria/" target="_blank" rel="noopener">LinkedIn</a></li><li><a href="https://www.youtube.com/@soleoconsultoria" target="_blank" rel="noopener">YouTube</a></li><li><a href="/materiais/">Materiais para baixar</a></li><li><a href="/politica-de-privacidade/">Privacidade</a></li><li><a href="/mapa-do-site/">Mapa do site</a></li></ul></div>'
        "</div></footer>"
    )


PIECE = re.compile(
    r'\s*(?P<crumbs><nav class="crumbs"[^>]*>.*?</nav>)?\s*(?P<art><article>)?\s*'
    r'(?P<kick><p class="ed-kick">.*?</p>|<p><span class="reg">.*?</span></p>)?\s*'
    r"(?P<h1><h1[^>]*>.*?</h1>)\s*(?P<meta><p class=\"meta\">.*?</p>)?\s*"
    r'(?P<cover><figure class="cover">.*?</figure>)?\s*(?P<lead><p class="lead">.*?</p>)?',
    re.S,
)


def hero(rel, m):
    sec = sec_of(rel)
    kick = m.group("kick") or ""
    if kick:
        kick = re.sub(r"^<p[^>]*>|</p>$", "", kick)
    else:
        kick = {
            "/aulas/": "Aulas gratuitas · online e com gravação",
            "/servicos/": "Consultoria jurídica, contábil e administrativa",
            "/diagnostico-empresarial/": "Ferramenta gratuita",
            "/calculadora-custo-funcionario/": "Ferramenta gratuita",
            "/calendario-empresarial-2027/": "Ferramenta gratuita",
            "/monte-seu-pacote/": "Proposta sob medida",
            "/pre-atendimento/": "Antes da reunião · cerca de 5 minutos",
            "/materiais/": "Material gratuito · resumo e amostra abertos",
            "/areas-de-atuacao/": "Áreas de atuação",
            "/reforma-tributaria-por-setor/": "Índice de impacto · dados da Receita Federal",
            "/artigos/": "Artigos",
            "/problemas-da-empresa/": "Central de respostas · 14 áreas",
            "/temas/": "Tema · trilha de leitura",
            "/mapa-do-site/": "Busca e navegação",
            "/glossario-reforma-tributaria/": "Glossário",
            "/simulador-cbs-ibs/": "Ferramenta gratuita",
            "/sobre/": "Quem conduz o atendimento",
            "/boletim/": "Boletim Empresarial Diário",
        }.get(sec, "Soléo Consultoria Empresarial")
    w = wa(WA_MSG)
    side, cls = "", ""
    if sec == "/aulas/" and r5.PROXIMAS:
        a = r5.PROXIMAS[0]
        d = r5.parse(a["inicio"])
        side = (f'<div class="side8"><div class="card8"><p class="k">Próxima aula · gratuita</p><p class="d"><b>{d:%d}</b><span>{r5.MESES[d.month]} · {d:%H}h</span></p>'
                f'<h2>{esc(a["titulo"])}</h2><p>{esc(a["quando"])}. {esc(a["publico"])}</p>'
                f'<a class="btn8" href="{esc(r5.insc(a))}" target="_blank" rel="noopener">{esc(a["botao"])}</a></div></div>')
        ctas = f'<a class="btn8" href="{esc(r5.insc(a))}" target="_blank" rel="noopener">Inscrever-se na aula de {d:%d/%m}</a><a class="btn8 ol" href="#proximas">Ver a agenda</a>'
    else:
        setor = re.fullmatch(r"reforma-tributaria-por-setor/([^/]+)/index\.html", rel)
        segundo = f'<a class="btn8 ol" href="/simulador-cbs-ibs/#conta-{setor[1]}">Fazer a conta</a>' if setor else '<a class="btn8 ol" href="/pre-atendimento/">Agendar reunião</a>'
        ctas = (f'<a class="btn8" href="{w}" target="_blank" rel="noopener">{WA_ICO}Fale conosco no WhatsApp</a>'
                + ('<a class="btn8 ol" href="/areas-de-atuacao/">Ver áreas de atuação</a>' if sec in ("/servicos/", "/aulas/") else
                   segundo))
        if m.group("cover"):
            side = f'<div class="side8 cov">{m.group("cover")}</div>'
    if sec == "/materiais/" and rel != "materiais/index.html":
        ctas = f'<a class="btn8" href="#receber">Receber o material</a><a class="btn8 wa" href="{w}" target="_blank" rel="noopener">{WA_ICO}Fale conosco no WhatsApp</a>'
    if sec == "/pre-atendimento/":
        ctas = '<a class="btn8" href="#formulario">Começar</a><a class="btn8 ol" href="https://calendar.app.google/mGPh5BEN2R7zxZkr6" target="_blank" rel="noopener">Escolher um horário</a>'
    if sec in ("/servicos/",) and not side:
        side = '<div class="side8"><img class="seal8" src="/selo-soleo-360.webp" alt="" width="360" height="360"></div>'
    if sec == "/servicos/":
        side = '<div class="side8"><img class="seal8" src="/selo-soleo-360.webp" alt="" width="360" height="360"></div>'
    if not side:
        cls = " solo"
    return (
        f'<section class="hero8{cls}" data-r8><div class="w8"><div class="txt8">{m.group("crumbs") or ""}'
        f'<p class="eb8">{kick}</p>{m.group("h1")}{m.group("meta") or ""}{m.group("lead") or ""}'
        f'<div class="ctas8">{ctas}</div></div>{side}</div></section>'
    )


def patch(p):
    rel = p.relative_to(ROOT).as_posix()
    t = p.read_text(encoding="utf-8")
    o = t
    if "<header" not in t:
        return False
    # cabeçalho
    t = re.sub(r'<header class="(?:top|hd8)".*?</header>\s*(?:<div class="bar8" data-r8>.*?</div>)?', lambda _: header(rel), t, count=1, flags=re.S)
    # rodapé
    t = re.sub(r"<footer(?: class=\"ft8\" data-r8)?>.*?</footer>", lambda _: footer(), t, count=1, flags=re.S)
    # fontes, CSS e JS
    t = re.sub(r'<style id="r8">.*?</style>', "", t, flags=re.S)
    t = re.sub(r'<script id="r8-js">.*?</script>', "", t, flags=re.S)
    t = re.sub(r'<link rel="preload" as="style" href="https://fonts\.googleapis\.com[^>]*data-r8>(?:<noscript>.*?</noscript>)?', "", t, flags=re.S)
    fl = (f'<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin data-r8>'
          f'<link rel="preload" as="style" href="{FONTS}" onload="this.onload=null;this.rel=\'stylesheet\'" data-r8><noscript><link rel="stylesheet" href="{FONTS}"></noscript>')
    t = re.sub(r'<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin data-r8>', "", t)
    t = t.replace("</head>", fl + CSS + "</head>", 1)
    t = t.replace("</body>", JS + "</body>", 1)
    # hero (uma vez por página; páginas geradas voltam sem hero a cada rodada)
    if 'class="hero8' not in t and 'class="nl-hero"' not in t:
        i = t.find("</header>")
        mm = re.search(r"<main([^>]*)>", t[i:])
        if mm:
            s = i + mm.end()
            m = PIECE.match(t, s)
            if m:
                rest = t[m.end():]
                art = m.group("art") or ""
                cls = re.search(r'class="([^"]*)"', mm.group(1))
                cls = (cls.group(1) + " ") if cls else ""
                wide = rel.split("/")[0] in WIDE and rel.count("/") == 1
                newmain = f'<main class="{cls}m8{" wide" if wide else ""}">'
                t = t[: i + mm.start()] + hero(rel, m) + newmain + art + rest
    # âncora da agenda
    if rel == "aulas/index.html" and 'id="proximas"' not in t:
        t = t.replace("<h2>Próximas aulas</h2>", '<h2 id="proximas">Próximas aulas</h2>', 1)
    if t != o:
        p.write_text(t, encoding="utf-8")
        return True
    return False


if __name__ == "__main__":
    k = 0
    for p in sorted(ROOT.rglob("index.html")):
        rel = p.relative_to(ROOT).as_posix()
        if rel == "index.html" or rel.startswith(("en/", "es/", "pt-pt/", "_", ".git", "boletim/email/")):
            continue
        k += patch(p)
    print("round8: páginas no padrão da home:", k)
