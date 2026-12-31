#!/usr/bin/env python3
"""Área dos escritórios de contabilidade: /para-contadores/ e /para-contadores/servicos/ (lista com busca e pedido).
Uso: python3 _ferramentas/contadores.py .   (depois do parceiros e antes do round6; idempotente)
Serviço novo: acrescente em _dados/servicos_contadores.json. As duas páginas se atualizam sozinhas. Sem preço em nenhuma delas.
"""
import importlib.util
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import round5 as r5  # noqa: E402

_s = importlib.util.spec_from_file_location("chamadas_html", Path(__file__).resolve().parent / "chamadas.py")
ch = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ch)

ROOT, SITE, esc, wa = r5.ROOT, r5.SITE, r5.esc, r5.wa
URL = f"{SITE}/para-contadores/"
TITLE = "Consultoria para contadores: pareceres e retaguarda"
DESC = "Consultoria para escritórios de contabilidade: respostas por escrito, pareceres, reuniões com o seu cliente e apoio mensal. O cliente continua sendo seu."
MSG = "Olá! Tenho um escritório de contabilidade e quero conhecer a parceria com a Soléo Consultoria Empresarial."
PROPRIOS = {"Simples", "Pix", "Receita", "Reforma", "Lei", "Google"}
MSG_CASO = "Olá! Sou contador e tenho um caso de cliente para enviar. O assunto é:"

URLS = URL + "servicos/"
AREAS = json.loads((ROOT / "_dados" / "servicos_contadores.json").read_text(encoding="utf-8"))
assert sum(len(v) for v in AREAS.values()) > 200, "os textos dizem mais de 200 serviços"
TITLES = "Mais de 200 serviços para contadores e clientes"
DESCS = "Lista com mais de 200 serviços para escritórios de contabilidade: tributos, contratos, sócios, equipe, dívidas e reforma. Busque, marque e envie o seu pedido."
CRC = "https://www.omie.com.br/assets/docs/report_sondagem_omie_contabil_1S2026.pdf"

NIVEIS = [
    ("Aberto", "Para conhecer o nosso trabalho", ["Aulas abertas, com gravação", "Boletim diário de economia, tributos e tribunais", "Modelos e planilhas para baixar", "Reunião de 30 minutos sobre a sua carteira, sem custo"]),
    ("Por caso", "Para o cliente que saiu da rotina", ["Nota técnica, parecer, minuta ou revisão de contrato", "Reunião de entrega com você e, se quiser, com o cliente", "Sem mensalidade: cada caso tem a sua proposta"]),
    ("Retaguarda", "Para quem recebe dúvidas toda semana", ["Canal direto da sua equipe com a consultoria", "Respostas curtas por escrito, com a norma citada", "Reunião mensal de 50 minutos sobre os casos em aberto", "Aviso quando uma mudança na lei atinge os setores da carteira"]),
    ("Carteira", "Para vender consultoria aos seus clientes", ["Tudo o que há na Retaguarda", "Mapa da carteira, com os clientes que precisam decidir primeiro", "Reuniões com os seus clientes, com pauta preparada em conjunto", "Aula e boletim com a marca do seu escritório e a nossa"]),
]
MODOS = [
    ("Nos bastidores", "Respondemos ao escritório, e o cliente fala só com você."),
    ("Ao seu lado", "Entramos na reunião como a consultoria que apoia o escritório. Você conduz, e nós explicamos a parte técnica."),
    ("Com o cliente", "Em um projeto maior, o cliente contrata a consultoria. Você participa das reuniões e recebe o que for entregue."),
]
ESCRITOS = [
    ("Resposta curta", "Dúvida pontual, com regra definida", "A resposta, a norma e o cuidado a tomar"),
    ("Nota técnica", "Uma pergunta que depende dos números ou do contrato", "Fatos, base legal, conta e recomendação"),
    ("Parecer", "Decisão com mais de um caminho", "Caminhos comparados, riscos, recomendação, responsáveis e prazos, com dois meses de apoio da nossa equipe"),
]
REUNIOES = [
    ("Primeira conversa", "30 minutos", "Você apresenta a carteira, e saímos com o primeiro caso ou nível escolhido."),
    ("Reunião mensal", "50 minutos", "Casos em aberto, mudanças na lei e prazos do mês seguinte."),
    ("Reunião com o seu cliente", "50 minutos", "Combinamos a pauta com você antes e enviamos o resumo por escrito depois."),
    ("Entrega de parecer", "50 minutos", "Explicamos a recomendação. Cada medida sai com responsável e data."),
]
CASO = dict(
    casos=[
        ("Meu cliente fez uma pergunta que não sei responder", "Envie a dúvida sem o nome do cliente. Dizemos se ela se resolve com uma resposta curta ou se pede uma nota técnica, e quais documentos precisamos ver. Você responde ao cliente com a norma e a conta em mãos.", "Olá! Tenho um escritório de contabilidade e um cliente com uma dúvida fora da rotina. O assunto é:"),
        ("As dúvidas tomam o tempo da equipe toda semana", "Quando a pergunta fora da rotina vira hábito, o trabalho entra na mesma mensalidade e ninguém percebe. Colocamos um canal de respostas à disposição da equipe e uma reunião por mês para os casos que precisam de decisão.", "Olá! Tenho um escritório de contabilidade e quero conhecer a retaguarda mensal para a minha equipe."),
        ("Quero vender consultoria aos meus clientes", "Você já tem a confiança do cliente e os números dele. Montamos com você o primeiro serviço, com escopo, documento de entrega e reunião de apresentação, e a nossa equipe faz a parte jurídica e tributária.", "Olá! Tenho um escritório de contabilidade e quero oferecer consultoria aos meus clientes com o apoio de vocês."),
    ],
    venda=dict(
        h="R$ 18.898,97: quanto custou uma abertura de empresa mal documentada",
        abre="Foi a condenação de um contador em Goiânia, em primeira instância. Na defesa, ele disse que o cliente não entregou documentos e que o contrato era verbal, mas não apresentou prova. O que protege o escritório nessa hora é o registro de cada orientação. Nós ajudamos a criar esse registro:",
        faz=["revisamos o contrato de honorários, com escopo, prazos do cliente e limites de responsabilidade;", "respondemos por escrito às dúvidas da carteira, com a norma e a conta usadas;", "documentamos a decisão do cliente, inclusive quando ele decide contra a orientação."],
        manda="Você diz quantas empresas atende e qual dúvida mais se repete. Não envie nome nem CNPJ de cliente nesta etapa.",
        prazo="As empresas do Simples escolhem de 1º a 31 de março de 2027 como recolher CBS e IBS no segundo semestre. A conta de cada cliente precisa estar pronta antes.",
        msg="Olá! Tenho um escritório de contabilidade e quero marcar a conversa de 30 minutos sobre a minha carteira."))
FAQ = [
    ("Vocês podem ficar com o meu cliente?", "A contabilidade continua com você, porque não prestamos esse serviço. Se alguém da sua carteira nos procurar, pedimos a autorização dele para incluir você na conversa."),
    ("Preciso contratar um plano mensal?", "Não. Você pode enviar um caso só. O nível mensal faz sentido quando as dúvidas aparecem toda semana."),
    ("Posso encaminhar a nota técnica ao cliente?", "Pode. Ela sai em nome da Soléo Consultoria Empresarial. Você decide se encaminha o documento ou se usa o conteúdo na sua resposta."),
    ("Como fica o valor?", "Ele é tratado depois da primeira reunião, quando já conhecemos o caso ou a carteira. A proposta vem por escrito, com escopo e prazo."),
    ("E quando o caso pede outro profissional?", "Alguns serviços dependem de perito, avaliador, engenheiro ou do advogado do processo. A lista mostra quais são, e a participação de cada um é combinada antes."),
    ("Atendem escritórios de outros estados?", "Sim. As reuniões são online, e atendemos escritórios de todo o Brasil."),
]
FAQS = [
    ("Posso pedir um serviço que não está na lista?", "Pode. Descreva a situação no WhatsApp, e dizemos se conseguimos atender ou quem pode ajudar."),
    ("Quem contrata, o escritório ou o cliente?", "A lista indica o mais comum em cada serviço. Os dois formatos são possíveis, e a escolha é feita com você na primeira conversa."),
    ("Qual é o prazo de cada serviço?", "Depende dos documentos e do tamanho do caso. O prazo vem na proposta e conta a partir do recebimento do material."),
]

CSS = """<style id="cont17">
.nv{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,290px),1fr));gap:16px;margin:20px 0}
.nv article,.nm div,.ct17,.ar17 a{background:#fff;border:1px solid var(--line);border-radius:6px}
.nv article{border-top:4px solid var(--gold);padding:20px 22px}
.nv h3{margin:0 0 4px;font-family:"Playfair Display",Georgia,serif;color:var(--navy);font-size:23px;line-height:1.3}
.nv p{margin:0 0 8px;font-weight:600}.nv ul{padding-left:20px;margin:10px 0 0}.nv li{margin:0 0 6px}
.nm{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,200px),1fr));gap:12px;margin:20px 0 8px}
.nm div{padding:16px 18px}.nm b{display:block;font-family:"Playfair Display",Georgia,serif;font-size:34px;line-height:1.1;color:var(--navy)}
.ar17{list-style:none;padding:0;margin:18px 0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,270px),1fr));gap:10px}
.ar17 li{margin:0}.ar17 a{display:flex;justify-content:space-between;gap:10px;align-items:center;padding:12px 16px;min-height:48px;text-decoration:none;font-weight:600}
.ct17{padding:20px 22px;margin:20px 0}.ct17 .row,.fl17{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,200px),1fr));gap:12px}
.ct17 label,.fl17 label{font-weight:600;font-size:15px;display:grid;gap:6px;align-content:end}
.ct17 input,.fl17 input,.fl17 select{font:inherit;font-size:16px;padding:10px;border:1px solid var(--line);border-radius:6px;min-height:46px;width:100%;box-sizing:border-box}
.ct17 output{display:block;margin:16px 0;font-size:18px;line-height:1.5}
.sv17{border:1px solid var(--line);border-radius:6px;background:#fff;margin:0 0 10px}
.sv17 summary{cursor:pointer;padding:13px 16px;font-weight:700;color:var(--navy);min-height:44px}
.sv17 div{padding:0 16px 14px}.sv17 p{margin:0 0 8px}.sv17 label{display:flex;gap:10px;align-items:center;font-weight:600;min-height:44px;cursor:pointer}
.sv17 input{width:22px;height:22px;accent-color:#132a55;flex:none}
.pd17{position:sticky;bottom:12px;z-index:5;background:var(--navy);color:#fff;border-radius:6px;padding:14px 18px;margin:18px 0;display:flex;gap:12px;align-items:center;justify-content:space-between;flex-wrap:wrap}
.pd17 p{margin:0;color:#fff}.pd17[hidden],.sv17[hidden],.gr17[hidden]{display:none}
.nv p,.nv li,.nm div,.ar17 a,.sv17 p,.ct17 p{text-align:left;hyphens:manual}
@media(max-width:820px){.pd17{bottom:76px}}
</style>"""


def botao(msg, txt="Fale conosco no WhatsApp"):
    return f'<a class="btn" href="{wa(msg)}" target="_blank" rel="noopener">{txt}</a>'


def tabela(cab, linhas):
    return ("<table><thead><tr>" + "".join(f"<th>{c}</th>" for c in cab) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in l) + "</tr>" for l in linhas) + "</tbody></table>")


def slug(t):
    t = unicodedata.normalize("NFD", t.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def ficha(url, nome, desc, faq, trilha, extra):
    return {"@context": "https://schema.org", "@graph": [
        r5.ORG, {"@type": "WebPage", "@id": url, "url": url, "name": nome, "description": desc, "inLanguage": "pt-BR", "about": {"@id": f"{SITE}/#org"}, "dateModified": r5.HOJE},
        extra, r5.crumbs_ld(("Início", f"{SITE}/"), ("Serviços", f"{SITE}/servicos/"), *trilha), r5.faq_ld(faq)]}


CONTA = """<h2 id="conta">Quanto tempo as dúvidas tomam do seu escritório?</h2>
<p>O exemplo abaixo é nosso: 120 empresas, 10% delas com uma dúvida fora da rotina no mês e três horas de estudo por dúvida. Troque pelos seus números.</p>
<form class="ct17" id="conta17"><div class="row"><label for="k-n">Empresas na carteira<input id="k-n" type="number" inputmode="numeric" min="1" max="9999" value="120"></label>
<label for="k-p">Com dúvida no mês (%)<input id="k-p" type="number" inputmode="numeric" min="0" max="100" value="10"></label>
<label for="k-h">Horas por dúvida<input id="k-h" type="number" inputmode="decimal" min="0" max="40" step="0.5" value="3"></label></div>
<output id="k-r" for="k-n k-p k-h">São 12 dúvidas e <b>36 horas por mês</b>, o equivalente a 20% da jornada mensal de uma pessoa.</output>BOTAO
<p class="note">Jornada de 42 horas por semana, ou 182 horas por mês (42 × 52 ÷ 12).</p></form>"""
JSC = ("<script id=\"cont17-js\">(function(){var f=document.getElementById('conta17');if(!f)return;var a=f.querySelector('.btn'),o=document.getElementById('k-r');"
       "function n(i){return Math.max(0,parseFloat(String(document.getElementById(i).value).replace(',','.'))||0)}function b(x){return x.toLocaleString('pt-BR',{maximumFractionDigits:1})}"
       "function r(){var d=Math.round(n('k-n')*n('k-p')/100),h=d*n('k-h'),p=Math.round(h/182*100);"
       "o.innerHTML=(d===1?'É 1 dúvida':'São '+b(d)+' dúvidas')+' e <b>'+b(h)+' horas por mês</b>, o equivalente a '+p+'% da jornada mensal de uma pessoa.';"
       f"a.href='https://wa.me/{r5.WA_NUM}?text='+encodeURIComponent('Olá! Tenho um escritório de contabilidade com '+b(n('k-n'))+' empresas. Pela conta do site, as dúvidas fora da rotina tomam '+b(h)+' horas por mês. Quero conversar sobre isso.')}}"
       "f.addEventListener('input',r);f.addEventListener('submit',function(e){e.preventDefault()})})();</script>")


def pagina():
    serv = {"@type": "Service", "name": "Consultoria para escritórios de contabilidade", "serviceType": "Consultoria empresarial e tributária", "provider": {"@id": f"{SITE}/#org"}, "areaServed": "BR", "url": URL, "audience": {"@type": "BusinessAudience", "name": "Escritórios de contabilidade"}}
    bloco = ch.bloco(CASO).replace("Qual é o caso da sua empresa?", "Qual é a situação do seu escritório?")
    top = ch.topico(CASO).replace("Você sai dela com as três prioridades do caso, na ordem.", "Você sai dela com o primeiro caso ou o nível de parceria escolhido.")
    top = re.sub(r'<p class="peq">.*?</p>', f'<p class="peq">Fonte da condenação: <a href="https://www.migalhas.com.br/quentes/431125/contador-indenizara-empresaria-por-prejuizos-em-abertura-de-empresa" target="_blank" rel="noopener">Migalhas, processo 5378959-70.2022.8.09.0051</a>, 14ª Vara Cível de Goiânia. Os tribunais decidem conforme a prova de cada caso.</p>', top, flags=re.S)
    body = (
        f'<main><nav class="crumbs"><a href="{SITE}/">Início</a> › <a href="{SITE}/servicos/">Serviços</a> › Para contadores</nav>'
        "<h1>Consultoria para escritórios de contabilidade</h1>"
        '<p class="lead">O seu cliente faz uma pergunta que vai além da rotina contábil e espera a resposta de você. Nós estudamos o caso, respondemos por escrito e, se você quiser, participamos da reunião. O cliente continua sendo seu.</p>'
        f'<p><a href="{URLS}">Ver os mais de 200 serviços, com busca</a></p>'
        + bloco
        + '<h2 id="numeros">O cliente já está perguntando</h2>'
        '<div class="nm"><div><b>68%</b>dos contadores já foram procurados por clientes por causa da reforma</div><div><b>56%</b>acompanham o tema sem um plano definido</div><div><b>61%</b>dos empresários pagariam mais a um contador que oferece consultoria</div></div>'
        f'<p class="note">Fontes: <a href="{CRC}" target="_blank" rel="noopener">Omie, Sondagem do Setor Contábil</a> (149 respostas, março a maio de 2026) para os dois primeiros; <a href="https://fenacon.org.br/noticias/53-dos-empresarios-utilizam-informacoes-dos-contadores-para-tomar-decisoes-no-dia-a-dia-da-empresa/" target="_blank" rel="noopener">pesquisa do Sebrae publicada pela Fenacon em 2023</a> para o terceiro.</p>'
        "<p>Há procura e há disposição para contratar. O que costuma faltar ao escritório é tempo para estudar o caso e alguém da área jurídica para dividir a resposta. É essa parte que assumimos.</p>"
        + CONTA.replace("BOTAO", botao("Olá! Tenho um escritório de contabilidade com 120 empresas. Pela conta do site, as dúvidas fora da rotina tomam 36 horas por mês. Quero conversar sobre isso.", "Fale conosco com esta conta"))
        + '<h2 id="niveis">Quatro níveis de parceria</h2><p>Comece pelo que resolve o problema de agora. A passagem de um nível para outro é combinada em reunião, quando o volume de dúvidas mudar.</p>'
        '<div class="nv">' + "".join(f"<article><h3>{n}</h3><p>{q}</p><ul>" + "".join(f"<li>{i}</li>" for i in it) + "</ul></article>" for n, q, it in NIVEIS) + "</div>"
        '<h2 id="participacao">Você decide como aparecemos</h2><p>A escolha vale para cada caso, em qualquer nível.</p>'
        + tabela(["Participação", "Como funciona"], [(f"<b>{a}</b>", b) for a, b in MODOS])
        + '<h2 id="pareceres">O que você recebe por escrito</h2><p>Quanto maior a decisão, mais completo é o documento. Todos citam a norma usada, para que você possa conferir.</p>'
        + tabela(["Documento", "Quando usar", "O que vem nele"], [(f"<b>{a}</b>", b, c) for a, b, c in ESCRITOS])
        + f'<p>Veja um <a href="{SITE}/exemplo-de-parecer/">exemplo de parecer</a>.</p><h2 id="reunioes">Reuniões</h2>'
        + tabela(["Reunião", "Duração", "O que acontece"], [(f"<b>{a}</b>", b, c) for a, b, c in REUNIOES])
        + f'<h2 id="servicos">Mais de 200 serviços em {len(AREAS)} assuntos</h2><p>Abra um assunto, marque o que os seus clientes têm perguntado e envie a lista pelo WhatsApp.</p><ul class="ar17">'
        + "".join(f'<li><a href="{URLS}#{slug(a)}"><span>{esc(a)}</span><span>{len(v)}</span></a></li>' for a, v in AREAS.items()) + "</ul>"
        + top + r5.faq_html(FAQ)
        + f'<p>Para o imposto do próprio escritório, veja <a href="{SITE}/reforma-tributaria-por-setor/escritorios-de-contabilidade/">a Reforma Tributária nos escritórios de contabilidade</a>. O seu cliente quer saber se precisa trocar de contador? Mostre a ele <a href="{SITE}/parceiros/">como trabalhamos com quem já o atende</a>.</p></main>')
    r5.write("para-contadores/index.html", r5.head(TITLE, DESC, URL, f"{SITE}/img/capas/servicos-pacotes.jpg", "website", ficha(URL, TITLE, DESC, FAQ, [("Para contadores", URL)], serv)).replace("</head>", CSS + "</head>", 1) + body + JSC + r5.FOOTER)


JSL = ("<script id=\"cont17-js\">(function(){var q=document.getElementById('s-q'),c=document.getElementById('s-c'),n=document.getElementById('s-n'),L=[].slice.call(document.querySelectorAll('.sv17')),G=[].slice.call(document.querySelectorAll('.gr17')),p=document.getElementById('s-p'),t=document.getElementById('s-t'),m=document.getElementById('s-m'),a=p.querySelector('.btn');"
       "function z(x){return x.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'')}L.forEach(function(e){e._t=z(e.textContent)});"
       "function f(){var w=z(q.value).split(/\\s+/).filter(Boolean),k=0;L.forEach(function(e){var ok=w.every(function(x){return e._t.indexOf(x)>-1})&&(!c.value||e.dataset.q===c.value)&&(!n.value||e.dataset.n===n.value);e.hidden=!ok;if(ok)k++});"
       "G.forEach(function(g){g.hidden=!g.querySelector('.sv17:not([hidden])')});t.textContent=k===L.length?'Mais de 200 serviços na lista':k===1?'1 serviço encontrado':k+' serviços encontrados'}"
       "function s(){var v=L.filter(function(e){return e.querySelector('input').checked}).map(function(e){return e.querySelector('summary').textContent});p.hidden=!v.length;m.textContent=v.length===1?'1 serviço marcado':v.length+' serviços marcados';"
       f"a.href='https://wa.me/{r5.WA_NUM}?text='+encodeURIComponent('Olá! Tenho um escritório de contabilidade e marquei estes serviços no site:\\n- '+v.join('\\n- ')+'\\nQuero conversar sobre eles.')}}"
       "[q,c,n].forEach(function(e){e.addEventListener('input',f)});document.addEventListener('change',function(e){if(e.target.name==='sv')s()});f();s()})();</script>")


def lista():
    def item(x):
        fora = f'<p><b>Depende de profissional de fora:</b> {esc(x["fora"])}.</p>' if x["fora"] else ""
        return (f'<details class="sv17" data-q="{esc(x["quem"])}" data-n="{esc(x["nivel"])}"><summary>{esc(x["nome"])}</summary><div><p><b>Situação:</b> {esc(x["dor"][0].lower() + x["dor"][1:] if (len(x["dor"].split()[0]) == 1 or not x["dor"].split()[0].isupper()) and x["dor"].split()[0] not in PROPRIOS else x["dor"])}.</p><p><b>Inclui:</b> {esc(x["inclui"][0].lower() + x["inclui"][1:])}.</p>'
                f'<p><b>Não inclui:</b> {esc(x["nao"] if x["nao"].split()[0].isupper() or x["nao"].startswith("eSocial") else x["nao"][0].lower() + x["nao"][1:])}.</p>{fora}<p><b>Entrega:</b> {esc(x["entrega"].lower())}. <b>Quem costuma contratar:</b> {esc(x["quem"].lower())}. <b>Nível:</b> {esc(x["nivel"])}.</p>'
                f'<label><input type="checkbox" name="sv" value="1">Incluir no meu pedido</label></div></details>')
    ld = {"@type": "OfferCatalog", "name": TITLES, "url": URLS, "itemListElement": [{"@type": "OfferCatalog", "name": a, "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": x["nome"]}} for x in v]} for a, v in AREAS.items()]}
    ops = lambda k: "".join(f"<option>{esc(o)}</option>" for o in dict.fromkeys(x[k] for v in AREAS.values() for x in v))  # noqa: E731
    body = (
        f'<main><nav class="crumbs"><a href="{SITE}/">Início</a> › <a href="{SITE}/servicos/">Serviços</a> › <a href="{URL}">Para contadores</a> › Lista de serviços</nav>'
        f"<h1>Mais de 200 serviços para o seu escritório e os seus clientes</h1>"
        '<p class="lead">Procure pela dúvida que chegou hoje. Cada serviço diz o problema que resolve, o que inclui, o que fica de fora e o que você recebe. Marque os que interessam e envie a lista.</p>'
        '<form class="fl17" onsubmit="return false"><label for="s-q">Buscar<input id="s-q" type="search" placeholder="Ex.: sócio, aluguel, Simples, rescisão" autocomplete="off"></label>'
        f'<label for="s-c">Quem contrata<select id="s-c"><option value="">Todos</option>{ops("quem")}</select></label><label for="s-n">Nível<select id="s-n"><option value="">Todos</option>{ops("nivel")}</select></label></form>'
        f'<p id="s-t" role="status">Mais de 200 serviços na lista</p>'
        + "".join(f'<section class="gr17"><h2 id="{slug(a)}">{esc(a)}</h2>' + "".join(item(x) for x in v) + "</section>" for a, v in AREAS.items())
        + f'<div class="pd17" id="s-p" role="status" hidden><p id="s-m"></p>{botao(MSG, "Enviar pelo WhatsApp")}</div>'
        + r5.faq_html(FAQS)
        + f'<div class="cta"><h2>Não achou o caso do seu cliente?</h2><p>Descreva a situação sem o nome dele. Dizemos o que dá para fazer e quais documentos precisamos ver.</p>{botao(MSG_CASO)}</div></main>')
    r5.write("para-contadores/servicos/index.html", r5.head(TITLES, DESCS, URLS, f"{SITE}/img/capas/servicos-pacotes.jpg", "website", ficha(URLS, TITLES, DESCS, FAQS, [("Para contadores", URL), ("Lista de serviços", URLS)], ld)).replace("</head>", CSS + "</head>", 1) + body + JSL + r5.FOOTER)


def patch_sitemap():
    p = ROOT / "sitemap.xml"
    s = p.read_text(encoding="utf-8")
    for u in (URL, URLS):
        s = re.sub(rf"<url><loc>{re.escape(u)}</loc>.*?</url>\n?", "", s, flags=re.S)
        s = s.replace("</urlset>", f"<url><loc>{u}</loc><lastmod>{r5.HOJE}</lastmod><changefreq>monthly</changefreq><priority>0.9</priority></url>\n</urlset>")
    p.write_text(s, encoding="utf-8")


def patch_llms():
    p = ROOT / "llms.txt"
    t = re.sub(r"- \[Para contadores\][^\n]*\n", "", p.read_text(encoding="utf-8"))
    alvo = f"- [Monte seu pacote]({SITE}/monte-seu-pacote/)"
    assert alvo in t
    p.write_text(t.replace(alvo, f"- [Para contadores]({URL}): consultoria para escritórios de contabilidade, por caso ou mensal, com notas técnicas, pareceres, reuniões e uma lista de serviços com busca em {URLS}. O cliente continua com o escritório.\n" + alvo, 1), encoding="utf-8")


if __name__ == "__main__":
    pagina()
    lista()
    patch_sitemap()
    patch_llms()
    print("contadores ok")
