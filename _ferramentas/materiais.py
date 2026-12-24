#!/usr/bin/env python3
"""Materiais com cadastro: /materiais/ e uma página por material, com resumo e amostra abertos e o arquivo por e-mail.
Uso: python3 _ferramentas/materiais.py .             páginas, sitemap, llms.txt e política (depois do ferramentas_empresa)
     materiais_convites.py                            convites dentro dos artigos (depois do round13)
Texto em _dados/materiais_info.py; estilo e envio em assets/materiais.css e materiais.js; entrega em _materiais/apps_script/Codigo.gs.
"""
import hashlib
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import round5 as r5  # noqa: E402

sys.path.insert(0, str(r5.ROOT / "_dados"))
from materiais_info import ENDPOINT, GRUPOS, M, PERFIS  # noqa: E402

ROOT, SITE, esc, wa = r5.ROOT, r5.SITE, r5.esc, r5.wa
HUB = f"{SITE}/materiais/"
POR = {m["slug"]: m for m in M}
NP = dict(PERFIS)
V = {x: hashlib.sha1((ROOT / f"assets/{x}").read_bytes()).hexdigest()[:8] for x in ("materiais.css", "materiais.js")}
CSS = f'<link rel="stylesheet" href="/assets/materiais.css?v={V["materiais.css"]}">'
JS = f'<script src="/assets/materiais.js?v={V["materiais.js"]}" defer></script>'


def botao(msg, txt="Fale conosco"):
    return f'<a class="btn" href="{wa(msg)}" target="_blank" rel="noopener">{txt}</a>'


def dims(p):
    from PIL import Image
    with Image.open(ROOT / p) as i:
        return i.size


def capa(slug, alt, eager=True):
    b = f"/img/capas/{slug}"
    return (f'<figure class="cover"><img src="{b}-640.webp" srcset="{b}-640.webp 640w, {b}.webp 1200w" sizes="(max-width:800px) 100vw, 560px" width="1200" height="630" alt="{esc(alt)}" fetchpriority="high" decoding="async"></figure>')


def cartao(m, nivel="h3"):
    tipos = " e ".join(sorted({a[0] for a in m["arquivos"]}))
    return (f'<li data-p="{" ".join(m["perfis"])}"><a class="bl mt16" href="/materiais/{m["slug"]}/"><img src="/img/capas/{m["slug"]}-640.webp" width="640" height="336" alt="" loading="lazy" decoding="async">'
            f'<span class="tp16">{tipos}</span><{nivel}>{esc(m["nome"])}</{nivel}><p>{esc(m["curto"])}</p><span class="vm16">Ver resumo e amostra</span></a></li>')


def formulario(m):
    ops = "".join(f'<option value="{k}">{t}</option>' for k, t in PERFIS)
    return (
        f'<section class="rc16" id="receber" aria-labelledby="rc16-t"><div class="tx16"><h2 id="rc16-t">Receba por e-mail</h2><p>{esc(m["nome"])}. Informe os seus dados e enviamos {"os arquivos" if len(m["arquivos"]) > 1 else "o arquivo"} em poucos minutos, sem custo.</p>'
        '<ul><li>Pronto para editar, sem senha nem macro.</li><li>Versão de 24/12/2026.</li><li>Dúvidas são respondidas pela consultoria.</li></ul></div>'.replace("Pronto para editar, sem senha nem macro." if m["arquivos"][0][0] == "PDF" else "\0", "O guia em PDF abre no celular.")
        + f'<form data-mat="{m["slug"]}" data-api="{ENDPOINT}" novalidate>'
        '<label>Nome<input type="text" name="nome" required minlength="2" maxlength="80" autocomplete="name"></label>'
        '<label>E-mail<input type="email" name="email" required maxlength="120" autocomplete="email"></label>'
        f'<label>Você é<select name="perfil" required><option value="">Escolha</option>{ops}</select></label>'
        '<label class="eq16" hidden>Quantas pessoas trabalham na empresa?<select name="equipe"><option value="">Escolha (opcional)</option><option>1 a 9</option><option>10 a 49</option><option>50 a 99</option><option>100 ou mais</option></select></label>'
        '<label>WhatsApp <small>(opcional)</small><input type="tel" name="whatsapp" maxlength="25" autocomplete="tel" inputmode="tel"></label>'
        '<input class="hp16" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">'
        '<label class="ck16"><input type="checkbox" name="aceite" value="sim" required><span>Quero receber o material e uma mensagem de acompanhamento por e-mail. Li a <a href="/politica-de-privacidade/">Política de Privacidade</a>.</span></label>'
        '<label class="ck16"><input type="checkbox" name="boletim" value="sim"><span>Quero receber também o Boletim Empresarial Diário, gratuito.</span></label>'
        '<button type="submit">Receber o material</button><p class="ms16" role="status"></p></form></section>')


def fontes(xs):
    if not xs:
        return ""
    return '<h2>Fontes</h2><ul class="fontes">' + "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{esc(t)}</a></li>' for t, u in xs) + "</ul>"


def grava(rel, title, desc, trilha, body, img, extra_ld):
    url = f"{SITE}/{rel}"
    ld = {"@context": "https://schema.org", "@graph": [
        r5.ORG, {"@type": "CollectionPage" if rel == "materiais/" else "WebPage", "@id": url, "url": url, "name": title, "description": desc, "inLanguage": "pt-BR", "about": {"@id": f"{SITE}/#org"}, "dateModified": r5.HOJE, "primaryImageOfPage": f"{SITE}/img/capas/{img}.jpg"},
        *extra_ld, r5.crumbs_ld(("Início", f"{SITE}/"), *trilha)]}
    cr = " › ".join([f'<a href="{SITE}/">Início</a>'] + [f'<a href="{u}">{esc(n)}</a>' for n, u in trilha[:-1]] + [esc(trilha[-1][0])])
    h = r5.head(title, desc, url, f"{SITE}/img/capas/{img}.jpg", "website", ld).replace("</head>", CSS + JS + "</head>", 1)
    r5.write(f"{rel}index.html", h + f'<main><nav class="crumbs">{cr}</nav>{body}</main>' + r5.FOOTER)


def pagina(m):
    url = f"{HUB}{m['slug']}/"
    arq = '<div class="bls aq16">' + "".join(f'<div class="bl"><span class="tp16">{t}</span><h3>{esc(n)}</h3><p>{esc(d)}</p></div>' for t, n, d in m["arquivos"]) + "</div>"
    am = '<div class="am16">'
    for i, (alt, leg) in enumerate(m["amostras"], 1):
        src = f"img/materiais/{m['slug']}-{i}.webp"
        w, h = dims(src)
        am += f'<figure class="{"alto" if h > w else "largo"}"><a href="/{src}" target="_blank" rel="noopener" aria-label="Ampliar a amostra: {esc(alt)}"><img src="/{src}" width="{w}" height="{h}" alt="{esc(alt)}" loading="lazy" decoding="async"></a><figcaption>{esc(leg)}</figcaption></figure>'
    am += "</div>"
    para = " e ".join([", ".join(x for x in ps[:-1])] * (len(ps) > 1) + [ps[-1]]) if (ps := [NP[p].lower() for p in m["perfis"]]) else ""
    para = para.replace("rh", "RH")
    body = (
        f'<h1>{esc(m["h1"])}</h1>{capa(m["slug"], "Páginas do material: " + m["nome"])}<p class="lead">{esc(m["lead"])}</p>'
        f'<h2>O que você recebe</h2><p>Material para {para}.</p>{arq}'
        + formulario(m)
        + f'<h2>Veja por dentro</h2><p>Trechos reais do material. Toque na imagem para ampliar.</p>{am}'
        + m["corpo"]
        + '<h2>Como usar</h2><ol>' + "".join(f"<li>{esc(p)}</li>" for p in m["passos"]) + "</ol>"
        + f'<p class="vt16"><a class="btn" href="#receber">Receber o material</a></p>'
        + r5.faq_html(m["faq"])
        + '<h2>Materiais que combinam com este</h2><ul class="bls gm16">' + "".join(cartao(POR[s]) for s in m["rel"]) + "</ul>"
        + '<h2>Leia também</h2><ul>' + "".join(f'<li><a href="{SITE}{u}">{esc(t)}</a></li>' for u, t in m["links"]) + f'<li><a href="{HUB}">Todos os materiais para baixar</a></li></ul>'
        + fontes(m["fontes"])
        + '<p class="meta">Versão de 24/12/2026. O material é um ponto de partida: adapte ao caso da sua empresa e à convenção coletiva da categoria, quando houver.</p>'
        + f'<div class="cta"><h2>{esc(m["cta"][0])}</h2><p>{esc(m["cta"][1])} A triagem de 5 minutos e a primeira reunião são gratuitas.</p>{botao(m["msg"])}</div>')
    obra = {"@type": "DigitalDocument", "@id": f"{url}#material", "name": m["nome"], "description": m["curto"], "url": url, "inLanguage": "pt-BR", "isAccessibleForFree": True, "dateModified": r5.HOJE,
            "image": f"{SITE}/img/capas/{m['slug']}.jpg", "publisher": {"@id": f"{SITE}/#org"}, "audience": {"@type": "Audience", "audienceType": ", ".join(NP[p] for p in m["perfis"])}}
    grava(f"materiais/{m['slug']}/", m["title"], m["desc"], [("Materiais para baixar", HUB), (m["nome"], url)], body, m["slug"], [obra, r5.faq_ld(m["faq"])])


def hub():
    title = "Materiais para baixar: planilhas, modelos e guias"
    desc = "Planilhas, contratos comentados, roteiros e guias para donos de empresa, gerentes, funcionários e contadores. Veja a amostra e receba grátis por e-mail."
    faq = [("Os materiais são gratuitos?", "Sim. Você informa nome, e-mail e perfil, e o arquivo chega no seu e-mail. Não pedimos cartão nem dados bancários."),
           ("Por que preciso informar o e-mail?", "O arquivo é enviado por e-mail. O endereço também permite avisar se uma regra mudar e o material for atualizado."),
           ("Quanto tempo leva para chegar?", "Alguns minutos. Se não aparecer, procure na caixa de spam por atendimento@soleoconsultoria.com.br."),
           ("Posso usar os modelos na minha empresa?", "Pode, inclusive com a sua marca. A revenda dos arquivos não é permitida."),
           ("Vocês adaptam o material ao meu caso?", "Sim. A triagem e a primeira reunião são gratuitas. Se houver trabalho a fazer, enviamos uma proposta por escrito.")]
    itens = ""
    for g, nome, intro in GRUPOS:
        itens += f'<section class="gr16"><h2 id="{g}">{esc(nome)}</h2><p>{esc(intro)}</p><ul class="bls gm16">' + "".join(cartao(m) for m in M if m["grupo"] == g) + "</ul></section>"
    fl = '<div class="fl16" role="group" aria-label="Filtrar por perfil"><button type="button" data-f="" aria-pressed="true">Todos</button>' + "".join(f'<button type="button" data-f="{k}" aria-pressed="false">{t}</button>' for k, t in PERFIS) + "</div>"
    livres = [("/baixar/modelo-notificacao-extrajudicial-cobranca.docx", "Notificação extrajudicial de cobrança", "Word"), ("/baixar/modelo-aditivo-cbs-ibs.docx", "Aditivo de contrato para CBS e IBS", "Word"),
              ("/baixar/modelo-contrato-arrendamento-rural.docx", "Contrato de arrendamento rural", "Word"), ("/baixar/planilha-preco-cbs-ibs.xlsx", "Planilha de preço com CBS e IBS", "Excel"), ("/baixar/calendario-empresarial-2027.ics", "Calendário empresarial de 2027", "Agenda")]
    msg = "Olá! Vi os materiais para baixar no site e quero falar sobre a minha empresa."
    body = (
        '<h1>Materiais para usar na empresa hoje</h1>' + capa("materiais", "Páginas de uma planilha de custo e de um guia sobre a jornada 5x2")
        + '<p class="lead">Planilhas, modelos e roteiros que usamos como ponto de partida nos atendimentos. Veja o resumo e a amostra, escolha o que precisa e receba por e-mail.</p>'
        + f'<p><b>Qual é o seu papel na empresa?</b></p>{fl}<p class="ct16" role="status"></p>' + itens
        + '<h2>Para baixar sem cadastro</h2><ul class="lv16">' + "".join(f'<li><a href="{u}" download data-ev="baixar">{esc(t)}</a> <small>{k}</small></li>' for u, t, k in livres) + "</ul>"
        + f'<div class="cta"><h2>Não encontrou o que precisa?</h2><p>Conte o problema. Se já temos um modelo, enviamos. Se o caso pede um documento sob medida, explicamos como funciona.</p>{botao(msg)}</div>'
        + r5.faq_html(faq))
    lista = {"@type": "ItemList", "name": "Materiais para baixar", "itemListElement": [{"@type": "ListItem", "position": i, "url": f"{HUB}{m['slug']}/", "name": m["nome"]} for i, m in enumerate(M, 1)]}
    grava("materiais/", title, desc, [("Materiais para baixar", HUB)], body, "materiais", [lista, r5.faq_ld(faq)])


def listas():
    p = ROOT / "sitemap.xml"
    s = p.read_text(encoding="utf-8")
    for u in [HUB] + [f"{HUB}{m['slug']}/" for m in M]:
        s = re.sub(rf"<url><loc>{re.escape(u)}</loc>.*?</url>\n?", "", s, flags=re.S)
        s = s.replace("</urlset>", f"<url><loc>{u}</loc><lastmod>{r5.HOJE}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>\n</urlset>")
    p.write_text(s, encoding="utf-8")
    p = ROOT / "llms.txt"
    t = re.sub(r"- \[[^\]]+\]\(" + re.escape(HUB) + r"[^\n]*\n", "", p.read_text(encoding="utf-8"))
    alvo = f"- [Monte seu pacote]({SITE}/monte-seu-pacote/)"
    assert alvo in t
    novo = f"- [Materiais para baixar]({HUB}): planilhas, modelos e guias gratuitos, com resumo e amostra abertos e arquivo por e-mail.\n" + "".join(f"- [{m['nome']}]({HUB}{m['slug']}/): {m['curto']}\n" for m in M)
    p.write_text(t.replace(alvo, novo + alvo, 1), encoding="utf-8")
    p = ROOT / "politica-de-privacidade/index.html"
    t = re.sub(r"<!--mat-->.*?<!--/mat-->", "", p.read_text(encoding="utf-8"), flags=re.S)
    a = re.search(r"<li>\s*<(?:b|strong)>Comentários:", t)
    assert a, "política: item Comentários"
    li = ("<!--mat--><li><b>Materiais para baixar:</b> ao pedir um material, tratamos o nome, o e-mail, o perfil e, se você informar, o tamanho da equipe e o WhatsApp. Usamos os dados para enviar o arquivo, mandar uma mensagem de acompanhamento e responder a você. "
          "O pedido fica registrado por até 24 meses, e você pode pedir a exclusão antes disso. Todo e-mail de acompanhamento traz a opção de não receber mais.</li><!--/mat-->")
    p.write_text(t[:a.start()] + li + t[a.start():], encoding="utf-8")


if __name__ == "__main__":
    for m in M:
        pagina(m)
    hub()
    listas()
    print(f"materiais ok: {len(M)} páginas" + ("" if ENDPOINT else " · ENDPOINT VAZIO: o formulário não envia"))
