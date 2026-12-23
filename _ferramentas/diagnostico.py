# -*- coding: utf-8 -*-
"""Diagnóstico empresarial: /diagnostico-empresarial/.

Uma pergunta por frente da consultoria (lista FRENTES). A resposta pesa pela prioridade
da frente (0 a 100) e a página mostra as três primeiras, com o próximo passo e o resumo
pronto para o WhatsApp. Nada é gravado. Idempotente. Rodar depois do round5 e antes do round8.
"""

import json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import round5 as r5  # noqa: E402

ROOT, SITE, esc, wa, write = r5.ROOT, r5.SITE, r5.esc, r5.wa, r5.write
URL = f"{SITE}/diagnostico-empresarial/"
AR = "/areas-de-atuacao/"

# bloco, frente, pergunta ("sim" = em ordem), peso, primeiro passo, página
FRENTES = [
    ("Contratos e riscos", "Contratos", "Os contratos com clientes e fornecedores estão assinados e dizem como o preço se ajusta à CBS e ao IBS?", 79.0,
     "Liste os contratos com mais de um ano e preço fechado. São os primeiros a revisar antes de 1º de março.", AR + "contratos-empresariais/"),
    ("Contratos e riscos", "Responsabilidade civil", "A empresa sabe quanto pode ter de pagar se um produto, serviço ou empregado causar dano, e tem isso no contrato ou no seguro?", 72.5,
     "Reúna as reclamações e indenizações dos últimos anos e a apólice de seguro vigente.", AR + "responsabilidade-civil/"),
    ("Contratos e riscos", "Imóveis da empresa", "Os contratos de locação, compra ou obra foram revistos para 2027?", 79.5,
     "Separe os contratos de locação por data de assinatura: os anteriores a 16/1/2025 podem ter opção própria de imposto.", "/servicos/#imoveis"),
    ("Contratos e riscos", "Atividade rural", "Arrendamento, parceria e venda de safra estão em contrato escrito, com prazo, preço e risco definidos?", 73.5,
     "Liste os contratos rurais, os verbais também, com prazo e forma de pagamento.", "/servicos/#contratos-riscos"),
    ("Contratos e riscos", "Cobranças e disputas", "A empresa tem um caminho definido para cobrar, notificar e fazer acordo antes de ir à Justiça?", 65.0,
     "Separe os valores em atraso por cliente e por tempo de atraso.", AR + "reestruturacao-e-credito/"),
    ("Sócios e patrimônio", "Sócios e governança", "O contrato social está atualizado e há regra escrita para saída, falecimento e retirada de lucros?", 71.5,
     "Confira a data da última alteração do contrato social e o que ele diz sobre a saída de um sócio.", AR + "societario-e-governanca/"),
    ("Sócios e patrimônio", "Holding e sucessão", "A família já decidiu como o patrimônio e a empresa passam para a próxima geração?", 72.0,
     "Faça a lista de bens, em nome de quem estão e quem são os herdeiros.", AR + "holding-e-sucessao/"),
    ("Sócios e patrimônio", "Marcas e propriedade intelectual", "O nome, a marca e os sistemas da empresa estão registrados ou cedidos por escrito a ela?", 53.0,
     "Verifique no INPI se o nome que a empresa usa já tem pedido ou registro.", AR + "marcas-e-propriedade-intelectual/"),
    ("Tributos e finanças", "Tributário", "A empresa já comparou os regimes de imposto para 2027 com os próprios números?", 88.0,
     "Peça ao contador o faturamento, as compras e a folha dos últimos 12 meses.", AR + "consultoria-tributaria/"),
    ("Tributos e finanças", "Finanças e preço", "A empresa sabe a margem de cada produto ou serviço e o caixa dos próximos três meses?", 79.0,
     "Comece pelos cinco produtos ou serviços que mais vendem: preço, custo e imposto.", AR + "contabilidade-consultiva-e-financas/"),
    ("Tributos e finanças", "Licitações e contratos públicos", "Se vende ao governo, a empresa está com certidões em dia e já avaliou o reequilíbrio dos contratos pela reforma?", 53.5,
     "Liste os contratos públicos vigentes com a data da proposta e o fim da vigência.", "/servicos/#pareceres"),
    ("Pessoas e rotina", "Trabalhista e NR-1", "Jornada, terceirizados e riscos psicossociais da NR-1 estão documentados?", 79.5,
     "Confira se o PGR trata de riscos psicossociais e como a jornada é registrada.", AR + "trabalhista-preventivo/"),
    ("Pessoas e rotina", "LGPD e compliance", "A empresa sabe que dados pessoais guarda, onde estão e quem responde por eles?", 60.5,
     "Liste os sistemas e planilhas com dados de clientes e empregados.", AR + "lgpd-e-compliance/"),
    ("Pessoas e rotina", "Processos e regularização", "Certidões, alvarás, cadastros e prazos têm um responsável e um calendário?", 68.5,
     "Emita as certidões federal, estadual e municipal e anote o que aparecer.", AR + "gestao-administrativa-e-processos/"),
    ("Pessoas e rotina", "Estratégia e vendas", "Há metas do ano por escrito, com responsável e acompanhamento mensal?", 55.0,
     "Escreva três metas para o ano, com número, prazo e responsável.", "/servicos/#atendimento"),
    ("Pessoas e rotina", "Dívidas e crédito", "As dívidas da empresa cabem no caixa e as condições foram negociadas nos últimos 12 meses?", 65.0,
     "Monte um quadro das dívidas com saldo, taxa, parcela e garantia.", AR + "reestruturacao-e-credito/"),
]
OPS = [("0", "Sim"), ("1", "Em parte"), ("2", "Não"), ("2", "Não sei"), ("x", "Não se aplica")]

CSS = """<style id="diag-css">
.dg fieldset.bl{border:0;padding:0;margin:0 0 26px}.dg legend.bt{font-family:"Playfair Display",Georgia,serif;font-size:25px;color:var(--navy);padding:0;margin:0 0 10px}
.dg .q{border:1px solid var(--line);border-radius:6px;background:#fff;padding:16px 18px;margin:0 0 12px;min-width:0}
.dg .q legend{float:left;width:100%;padding:0;margin:0 0 12px;font-weight:600;color:var(--navy);line-height:1.45}.dg .q legend small{display:block;color:#132a55;font-weight:700;font-size:13px;margin-bottom:2px}
.dg .os{clear:both;display:flex;flex-wrap:wrap;gap:8px}
.dg .os label{display:flex;align-items:center;gap:8px;min-height:44px;padding:0 14px;border:1px solid var(--line);border-radius:6px;cursor:pointer;box-sizing:border-box}
.dg .os label:has(input:checked){border-color:#132a55;background:#fbf7ec;font-weight:600}.dg .os label:focus-within{outline:3px solid #c89f54;outline-offset:2px}
.dg .os input{width:18px;height:18px;accent-color:#132a55;margin:0}
.dg .res{background:var(--navy);color:#fff;border-radius:6px;padding:22px 24px;margin:18px 0;scroll-margin-top:90px}.dg .res h2{color:#fff;margin:0 0 8px}.dg .res p{color:#e5e7eb;margin:0 0 12px}
.dg .res ol{padding-left:22px;margin:0 0 16px}.dg .res li{margin:0 0 12px;color:#e5e7eb}.dg .res li b{color:#fff}.dg .res li a{color:#f4ead6}
.dg .btn2{display:inline-block;margin:6px 0 0 10px;color:#f4ead6;background:none;border:1px solid #f4ead6;border-radius:4px;padding:11px 16px;font:inherit;font-weight:600;cursor:pointer;min-height:44px}
.dg [hidden]{display:none}
@media (max-width:480px){.dg .btn2{margin-left:0}}
</style>"""

JS = """<script>(function(){var f=document.getElementById('diag');if(!f)return;var F=%s,N='%s';
var p=document.getElementById('dg-p'),o=document.getElementById('dg-l'),a=document.getElementById('dg-wa'),c=document.getElementById('dg-c'),txt='';
function r(){var n=0,l=[];F.forEach(function(q,i){var e=f.querySelector('input[name=q'+i+']:checked');if(!e)return;n++;if(e.value==='x'||e.value==='0')return;l.push({q:q,r:e.getAttribute('data-r'),s:q.p*Number(e.value)})});
l.sort(function(x,y){return y.s-x.s});var t=l.slice(0,3),ok=n>=F.length;o.textContent='';
if(!ok){p.textContent='Você respondeu '+n+' de '+F.length+'. O resultado aparece quando todas estiverem respondidas.'}
else if(!t.length){p.textContent='Nenhuma pendência apareceu nas suas respostas. Vale repetir quando a lei ou a empresa mudar.'}
else{p.textContent=t.length===1?'Comece por aqui:':'Comece por estas '+(t.length===2?'duas':'três')+' frentes, nesta ordem:';t.forEach(function(x){var i=document.createElement('li'),b=document.createElement('b'),k=document.createElement('a');b.textContent=x.q.n+'. ';k.href=x.q.u;k.textContent='Ver como funciona';i.appendChild(b);i.appendChild(document.createTextNode(x.q.d+' '));i.appendChild(k);o.appendChild(i)})}
txt='Olá! Fiz o diagnóstico empresarial no site.';if(ok&&t.length){txt+='\\n\\nPrioridades:\\n'+t.map(function(x,i){return (i+1)+'. '+x.q.n+' ('+x.r.toLowerCase()+')'}).join('\\n');var z=l.slice(3).map(function(x){return x.q.n});if(z.length)txt+='\\n\\nTambém apareceram: '+z.join(', ')+'.'}
a.href='https://wa.me/'+N+'?text='+encodeURIComponent(txt);a.hidden=c.hidden=!ok;c.textContent='Copiar resumo'}
f.addEventListener('change',r);f.addEventListener('submit',function(e){e.preventDefault()});
a.addEventListener('click',function(){try{gtag('event','diagnostico_enviado')}catch(e){}});
c.addEventListener('click',function(){try{navigator.clipboard.writeText(txt).then(function(){c.textContent='Resumo copiado'})}catch(e){}});r()})();</script>"""


def pagina():
    title = "Diagnóstico empresarial gratuito: 16 perguntas"
    desc = "Responda a 16 perguntas sobre contratos, riscos, tributos, sócios, equipe e finanças e veja as três prioridades da sua empresa. Gratuito, sem cadastro."
    faq = [
        ("O diagnóstico é gratuito?", "Sim. O resultado aparece na própria página, sem cadastro."),
        ("Minhas respostas ficam gravadas?", "Não. Elas ficam só no seu navegador. A Soléo Consultoria Empresarial recebe o resumo apenas se você enviar pelo WhatsApp."),
        ("Como a ordem das prioridades é calculada?", f'Cada "não" ou "não sei" vale o dobro de "em parte". O valor é multiplicado pela prioridade da frente, uma nota de 0 a 100 que soma demanda, urgência até 2027, espaço nas buscas, aderência e recorrência. O método está em <a href="{SITE}{AR}">áreas de atuação</a>.'),
        ("O resultado substitui um parecer?", "Não. Ele mostra por onde começar. O parecer vem depois da reunião, com os documentos e os números da empresa."),
    ]
    ld = {"@context": "https://schema.org", "@graph": [
        r5.ORG,
        {"@type": "WebPage", "@id": URL, "url": URL, "name": title, "description": desc, "inLanguage": "pt-BR", "dateModified": r5.HOJE, "about": [f[1] for f in FRENTES]},
        r5.crumbs_ld(("Início", f"{SITE}/"), ("Serviços", f"{SITE}/servicos/"), ("Diagnóstico empresarial", URL)),
        r5.faq_ld(faq)]}
    blocos, atual = "", None
    for i, (bl, nome, perg, *_r) in enumerate(FRENTES):
        if bl != atual:
            blocos += ("</fieldset>" if atual else "") + f'<fieldset class="bl"><legend class="bt">{esc(bl)}</legend>'
            atual = bl
        ops = "".join(f'<label><input type="radio" name="q{i}" value="{v}" data-r="{t}">{t}</label>' for v, t in OPS)
        blocos += f'<fieldset class="q"><legend><small>{i + 1}. {esc(nome)}</small>{esc(perg)}</legend><div class="os">{ops}</div></fieldset>'
    blocos += "</fieldset>"
    dados = json.dumps([{"n": f[1], "p": f[3], "d": f[4], "u": f[5]} for f in FRENTES], ensure_ascii=False)
    body = (
        f'<main><nav class="crumbs"><a href="{SITE}/">Início</a> › <a href="{SITE}/servicos/">Serviços</a> › Diagnóstico empresarial</nav>'
        "<h1>Diagnóstico empresarial: por onde a sua empresa deve começar</h1>"
        f'<p class="meta">Por <a href="{SITE}/sobre/">Marcos Soléo</a>, consultor empresarial · 16 perguntas · sem cadastro</p>'
        '<p class="lead">Responda a uma pergunta por área: contratos, riscos, sócios, tributos, finanças, equipe e rotina. No fim, você vê as três prioridades da empresa e o primeiro passo de cada uma.</p>'
        f'<form class="dg" id="diag" novalidate>{blocos}'
        '<div class="res" id="resultado" aria-live="polite"><h2>Suas prioridades</h2><p id="dg-p">Responda às 16 perguntas para ver o resultado.</p><ol id="dg-l"></ol>'
        f'<a class="btn" id="dg-wa" hidden href="{wa("Olá! Fiz o diagnóstico empresarial no site.")}" target="_blank" rel="noopener">Enviar o resultado pelo WhatsApp</a>'
        '<button type="button" class="btn2" id="dg-c" hidden>Copiar resumo</button></div></form>'
        "<h2>O que acontece depois</h2><ol><li>Você envia o resultado pelo WhatsApp, se quiser.</li><li>Em uma triagem de 5 minutos, confirmamos o que é urgente.</li>"
        "<li>Na reunião online de 50 minutos, olhamos os documentos da primeira prioridade.</li><li>Você sai da reunião com as três prioridades definidas. Essa etapa é sem custo; o parecer escrito é contratado por proposta.</li></ol>"
        + r5.faq_html(faq)
        + f'<p><a href="{SITE}/servicos/">Ver os serviços</a> · <a href="{SITE}{AR}">Ver as áreas de atuação</a></p></main>'
    )
    h = r5.head(title, desc, URL, f"{SITE}/img/capas/servicos-pacotes.jpg", "website", ld).replace("</head>", CSS + "</head>", 1)
    write("diagnostico-empresarial/index.html", h + body + JS % (dados.replace("</", "<\\/"), r5.WA_NUM) + r5.FOOTER)


def patch_sitemap():
    p = ROOT / "sitemap.xml"
    s = re.sub(rf"<url><loc>{re.escape(URL)}</loc>.*?</url>\n?", "", p.read_text(encoding="utf-8"), flags=re.S)
    p.write_text(s.replace("</urlset>", f"<url><loc>{URL}</loc><lastmod>{r5.HOJE}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>\n</urlset>"), encoding="utf-8")


def patch_llms():
    p = ROOT / "llms.txt"
    t = re.sub(r"- \[Diagnóstico empresarial\][^\n]*\n", "", p.read_text(encoding="utf-8"))
    alvo = f"- [Monte seu pacote]({SITE}/monte-seu-pacote/)"
    linha = f"- [Diagnóstico empresarial]({URL}): 16 perguntas sobre contratos, riscos, sócios, tributos, finanças e equipe, com as três prioridades da empresa e o primeiro passo de cada uma. Gratuito e sem cadastro.\n"
    assert alvo in t
    p.write_text(t.replace(alvo, linha + alvo, 1), encoding="utf-8")


if __name__ == "__main__":
    pagina()
    patch_sitemap()
    patch_llms()
    print("diagnóstico ok")
