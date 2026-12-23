# -*- coding: utf-8 -*-
"""Rodada 9: comentários moderados nas páginas de conteúdo.

Entram nos artigos, nas edições do boletim e nas páginas de cada setor e de cada área.
Ficam de fora as páginas principais (home, serviços, áreas, setores, aulas, pacote, sobre,
índices, simulador, glossário e privacidade).

Back-end: Apps Script da conta atendimento@ (_comentarios/apps_script/Codigo.gs), com planilha
e moderação: nada aparece sem aprovação. Sem script de terceiros; a lista só é buscada
quando o leitor chega perto da seção. Idempotente. Rodar depois do round8.
"""

import re, sys
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
API = "https://script.google.com/macros/s/AKfycbyCMYOIgbIgnXYl6n8zAmN7Ha4gtkwtCNztj5Z2q1Z1Cg7rv8o0kZ09lrOwkY9Ryz_9/exec"
WA = "https://wa.me/5543991560185?text=" + "Ol%C3%A1!%20Li%20um%20conte%C3%BAdo%20no%20site%20e%20quero%20falar%20sobre%20o%20caso%20da%20minha%20empresa."
SECOES = ("artigos", "boletim", "reforma-tributaria-por-setor", "areas-de-atuacao")

CSS = """<style id="r9">
.cmt9{max-width:1160px;margin:0 auto;padding:10px 24px 34px}
.cmt9 .in9{max-width:820px;border-top:3px solid var(--gold,#c89f54);padding-top:26px}
.cmt9 h2{font-family:"Playfair Display",Georgia,serif;font-weight:400;color:var(--navy,#0b1d40);font-size:32px;line-height:1.2;margin:0 0 8px}
.cmt9 .sub9{color:var(--muted,#4b5563);font-size:16px;line-height:1.6;margin:0 0 20px}.cmt9 .sub9 a{color:#1a7a43;font-weight:600}
.cmt9 ol{list-style:none;margin:0 0 26px;padding:0}
.cmt9 li{background:#fff;border:1px solid rgba(0,0,0,.1);border-radius:6px;padding:16px 18px;margin:0 0 12px}
.cmt9 .q9{display:flex;gap:10px;align-items:baseline;flex-wrap:wrap;margin:0 0 6px}.cmt9 .q9 b{color:var(--navy,#0b1d40)}.cmt9 .q9 time{font-size:13.5px;color:var(--muted,#4b5563)}
.cmt9 li p{margin:0;white-space:pre-wrap;line-height:1.6}
.cmt9 .r9{margin:12px 0 0;padding:12px 14px;background:#fbf7ec;border-left:4px solid var(--gold,#c89f54);border-radius:0 4px 4px 0}
.cmt9 .r9 b{display:block;font-size:12.5px;letter-spacing:.08em;text-transform:uppercase;color:var(--gold-deep,#86662c);margin:0 0 4px}
.cmt9 .vz9{color:var(--muted,#4b5563);font-style:italic;margin:0 0 22px}
.cmt9 form{background:#fff;border:1px solid rgba(0,0,0,.1);border-top:4px solid var(--navy,#0b1d40);border-radius:6px;padding:22px}
.cmt9 .g9{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.cmt9 label{display:block;font-size:14.5px;font-weight:600;color:var(--navy,#0b1d40);margin:0 0 14px}
.cmt9 input[type=text],.cmt9 input[type=email],.cmt9 textarea{display:block;width:100%;box-sizing:border-box;margin-top:6px;font:inherit;font-weight:400;font-size:16px;padding:11px 12px;border:1px solid #cbd5e1;border-radius:4px;background:#fff;color:#1f2937}
.cmt9 textarea{min-height:130px;resize:vertical}
.cmt9 input:focus,.cmt9 textarea:focus{outline:3px solid rgba(200,159,84,.45);border-color:var(--gold-deep,#86662c)}
.cmt9 .ck9{display:flex;gap:10px;align-items:flex-start;font-weight:400;font-size:14.5px;color:#1f2937}.cmt9 .ck9 input{margin-top:4px;width:18px;height:18px;flex:none}
.cmt9 .hp9{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
.cmt9 button{background:var(--gold,#c89f54);color:var(--navy,#0b1d40);border:2px solid var(--gold,#c89f54);font:inherit;font-weight:600;font-size:16px;padding:13px 24px;border-radius:4px;cursor:pointer}
.cmt9 button:hover{background:#d8b371}.cmt9 button[disabled]{opacity:.6;cursor:wait}
.cmt9 .st9{margin:14px 0 0;font-weight:600}.cmt9 .st9.ok{color:#1a7a43}.cmt9 .st9.er{color:#8a0e22}
@media(max-width:560px){.cmt9{padding:6px 16px 26px}.cmt9 h2{font-size:26px}.cmt9 .g9{grid-template-columns:1fr;gap:0}.cmt9 form{padding:18px}.cmt9 button{width:100%}}
</style>"""

SEC = f"""<section class="cmt9" id="comentarios" aria-labelledby="cmt9-t" data-r9><div class="in9">
<h2 id="cmt9-t">Comentários e dúvidas</h2>
<p class="sub9">Conte a sua dúvida ou como o tema afeta a sua empresa. Os comentários são publicados depois de uma revisão, e as dúvidas de interesse geral recebem resposta da Soléo Consultoria Empresarial aqui mesmo. Para analisar o caso da sua empresa, <a href="{WA}" target="_blank" rel="noopener">fale conosco no WhatsApp</a>.</p>
<ol id="cmt9-l" aria-live="polite"></ol><p class="vz9" id="cmt9-v" hidden>Ainda não há comentários nesta página. Envie a primeira dúvida pelo formulário abaixo.</p>
<form id="cmt9-f" novalidate>
<div class="g9"><label>Nome<input type="text" name="nome" required maxlength="80" autocomplete="name"></label>
<label>E-mail (não é publicado)<input type="email" name="email" required maxlength="120" autocomplete="email"></label></div>
<label>Comentário<textarea name="texto" required minlength="10" maxlength="2000"></textarea></label>
<label class="hp9" aria-hidden="true">Empresa<input type="text" name="empresa" tabindex="-1" autocomplete="off"></label>
<label class="ck9"><input type="checkbox" name="aceite" value="sim" required><span>Autorizo a publicação do meu nome e do meu comentário nesta página. O e-mail fica só com a Soléo Consultoria Empresarial, para resposta (<a href="/politica-de-privacidade/">Política de Privacidade</a>).</span></label>
<button type="submit">Enviar comentário</button><p class="st9" id="cmt9-s" role="status"></p>
</form></div></section><!--/cmt9-->"""

JS = """<script id="r9-js">(function(){var A="%s",s=document.getElementById("comentarios");if(!s||A.indexOf("PENDENTE")>0){if(s)s.hidden=true;return}
var P=location.pathname,t0=Date.now(),L=document.getElementById("cmt9-l"),V=document.getElementById("cmt9-v"),F=document.getElementById("cmt9-f"),S=document.getElementById("cmt9-s"),c=!1;
function el(t,k,x){var e=document.createElement(t);if(k)e.className=k;if(x!=null)e.textContent=x;return e}
function dt(d){var m=/^(\\d{4})-(\\d{2})-(\\d{2})/.exec(d||"");return m?m[3]+"/"+m[2]+"/"+m[1]:""}
function carrega(){if(c)return;c=!0;fetch(A+"?p="+encodeURIComponent(P)).then(function(r){return r.json()}).then(function(j){var it=(j&&j.itens)||[];L.textContent="";
it.forEach(function(i){var li=el("li"),q=el("div","q9");q.appendChild(el("b",null,i.nome));var tm=el("time",null,dt(i.data));tm.setAttribute("datetime",i.data||"");q.appendChild(tm);li.appendChild(q);li.appendChild(el("p",null,i.texto));
if(i.resposta){var r=el("div","r9");r.appendChild(el("b",null,"Resposta da Soléo Consultoria Empresarial"));r.appendChild(el("p",null,i.resposta));li.appendChild(r)}L.appendChild(li)});V.hidden=it.length>0}).catch(function(){V.hidden=!1})}
if("IntersectionObserver"in window){var o=new IntersectionObserver(function(e){if(e[0].isIntersecting){carrega();o.disconnect()}},{rootMargin:"600px"});o.observe(s)}else carrega();
var M={nome:"Informe o seu nome.",email:"Informe um e-mail válido.",texto:"Escreva um comentário com pelo menos 10 caracteres.",aceite:"Marque a autorização de publicação para enviar.",rapido:"Revise o texto e envie de novo em alguns segundos.",limite:"Você já enviou vários comentários. Tente mais tarde.",links:"Use no máximo dois links."};
F.addEventListener("submit",function(ev){ev.preventDefault();var d=new FormData(F),b=F.querySelector("button");
if(!F.checkValidity()){var bad=F.querySelector(":invalid");S.className="st9 er";S.textContent=M[bad.name]||"Confira os campos.";bad.focus();return}
d.append("p",P);d.append("t",String(Date.now()-t0));b.disabled=!0;S.className="st9";S.textContent="Enviando…";
fetch(A,{method:"POST",body:new URLSearchParams(d)}).then(function(r){return r.json()}).then(function(j){b.disabled=!1;
if(j&&j.ok){F.reset();S.className="st9 ok";S.textContent="Comentário recebido. Ele aparece aqui depois da revisão."}else{S.className="st9 er";S.textContent=M[j&&j.erro]||"Não foi possível enviar agora. Tente de novo em alguns minutos ou fale conosco no WhatsApp."}})
.catch(function(){b.disabled=!1;S.className="st9 er";S.textContent="Não foi possível enviar agora. Tente de novo em alguns minutos ou fale conosco no WhatsApp."})})})();</script>""" % API


def alvo(rel):
    parts = rel.split("/")
    return len(parts) == 3 and parts[0] in SECOES and parts[2] == "index.html" and parts[1] not in ("email",)


def patch(p):
    t = o = p.read_text(encoding="utf-8")
    t = re.sub(r'<section class="cmt9".*?<!--/cmt9-->', "", t, flags=re.S)
    t = re.sub(r'<style id="r9">.*?</style>', "", t, flags=re.S)
    t = re.sub(r'<script id="r9-js">.*?</script>', "", t, flags=re.S)
    i = t.find('<section class="autores"')
    if i < 0:
        i = t.find("<footer")
    if i < 0:
        return False
    t = t[:i] + SEC + t[i:]
    t = t.replace("</head>", CSS + "</head>", 1).replace("</body>", JS + "</body>", 1)
    if t != o:
        p.write_text(t, encoding="utf-8")
        return True
    return False


if __name__ == "__main__":
    n = sum(patch(p) for p in sorted(ROOT.rglob("index.html")) if alvo(p.relative_to(ROOT).as_posix()))
    print("round9: comentários em", n, "páginas")
