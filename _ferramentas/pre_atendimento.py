#!/usr/bin/env python3
"""Pré-atendimento: /pre-atendimento/, formulário único para quem vai conversar com a consultoria. Nenhuma pergunta é obrigatória.
Uso: python3 _ferramentas/pre_atendimento.py .   página, sitemap, llms.txt e política (depois do materiais)
Estilo e envio em assets/preatendimento.css e preatendimento.js; recebimento em _materiais/apps_script/Atendimento.gs,
no mesmo app da Web dos materiais. Pergunta nova: incluir aqui e em AT_CAMPOS (Atendimento.gs), com o mesmo nome.
"""
import hashlib
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import round5 as r5  # noqa: E402

sys.path.insert(0, str(r5.ROOT / "_dados"))
from materiais_info import ENDPOINT  # noqa: E402

ROOT, SITE, esc = r5.ROOT, r5.SITE, r5.esc
URL = f"{SITE}/pre-atendimento/"
AGENDA = "https://calendar.app.google/mGPh5BEN2R7zxZkr6"
TITLE = "Pré-atendimento: adiante a sua reunião"
DESC = "Conte o que a sua empresa precisa antes da reunião. Nenhuma pergunta é obrigatória e você não precisa se identificar. Leva cerca de 5 minutos."

# assunto: código, nome, pergunta que abre quando a pessoa marca o assunto
ASSUNTOS = [
    ("impostos", "Impostos e reforma tributária", "O que preocupa você nos impostos hoje?"),
    ("contratos", "Contratos", "O contrato já foi assinado ou ainda está em negociação? Qual cláusula ou situação preocupa você?"),
    ("cobranca", "Clientes que não pagam", "Qual é o valor em aberto, desde quando, e existe contrato, nota ou boleto que comprove a dívida?"),
    ("dividas", "Dívidas da empresa", "As dívidas são com banco, fornecedor ou governo? Já existe ação, protesto ou bloqueio?"),
    ("funcionarios", "Funcionários", "O que aconteceu ou o que você quer organizar na equipe?"),
    ("socios", "Sócios, holding e sucessão", "Quantos sócios a empresa tem e o que vocês querem definir?"),
    ("reclamacao", "Reclamação ou indenização", "Quem reclamou, o que pede e em que data a empresa recebeu a reclamação?"),
    ("financas", "Finanças e gestão", "O que mais pesa hoje: falta de caixa, preço de venda, custos ou organização da rotina?"),
    ("marca", "Marca", "O nome já está em uso? Já existe pedido no INPI, seu ou de outra empresa?"),
    ("dados", "Proteção de dados", "A empresa quer se organizar ou já houve vazamento ou reclamação de algum cliente?"),
    ("licitacoes", "Licitações", "Você já tem o edital? Informe o número e a data da sessão."),
    ("outro", "Outro assunto", "Qual é o assunto?"),
    ("naosei", "Ainda não sei", None),
]


def ops(nome, xs, tipo="radio"):
    return '<div class="os17">' + "".join(f'<label><input type="{tipo}" name="{nome}" value="{esc(v)}"><span>{esc(v)}</span></label>' for v in xs) + "</div>"


def grupo(perg, nome, xs, tipo="radio", dica=""):
    d = f"<small>{esc(dica)}</small>" if dica else ""
    return f'<fieldset class="q17"><legend>{esc(perg)}{d}</legend>{ops(nome, xs, tipo)}</fieldset>'


def texto(perg, nome, linhas=0, dica="", mx=1500, extra=""):
    d = f"<small>{esc(dica)}</small>" if dica else ""
    c = f'<textarea name="{nome}" rows="{linhas}" maxlength="{mx}"></textarea>' if linhas else f'<input type="text" name="{nome}" maxlength="{mx}"{extra}>'
    return f'<label class="q17">{esc(perg)}{d}{c}</label>'


def parte(n, titulo, intro, corpo):
    return f'<section class="bl pt17" aria-labelledby="pt17-{n}"><h2 id="pt17-{n}"><span>{n}</span>{esc(titulo)}</h2><p>{esc(intro)}</p>{corpo}</section>'


def formulario():
    ass = '<fieldset class="q17"><legend>Sobre o que você quer conversar?<small>Marque quantos quiser.</small></legend><div class="os17">' + "".join(
        f'<label><input type="checkbox" name="assunto" value="{esc(n)}"{f" data-abre={k!r}".replace(chr(39), chr(34)) if p else ""}><span>{esc(n)}</span></label>' for k, n, p in ASSUNTOS) + "</div></fieldset>"
    ass += "".join(f'<div class="ab17" id="ab17-{k}" hidden>{texto(p, "d_" + k, 2, n)}</div>' for k, n, p in ASSUNTOS if p)
    p1 = parte(1, "O que você precisa resolver", "Se o tempo estiver curto, responda só esta parte e envie.",
               ass
               + texto("Conte com as suas palavras o que está acontecendo", "relato", 4, "Não cite nomes de clientes, funcionários ou outras pessoas.", 3000)
               + grupo("Existe algum prazo correndo?", "prazo", ["Não", "Sim, até 15 dias", "Sim, depois de 15 dias", "Não sei"])
               + '<div class="ab17" id="ab17-prazo" hidden>' + texto("Qual é a data e o que vence?", "prazo_data", 0, "", 200) + "</div>"
               + texto("O que você gostaria de sair da reunião sabendo?", "perguntas", 3)
               + '<p class="ja17"><button type="submit" class="sec17">Enviar só esta parte</button></p>')
    p2 = parte(2, "A sua empresa", "Com esses dados, já sabemos quais regras valem para o seu caso.",
               texto("O que a empresa faz?", "atividade", 2, "Ex.: vende autopeças para oficinas.", 500)
               + texto("Cidade e estado", "cidade", 0, "", 100)
               + grupo("Há quanto tempo a empresa existe?", "tempo", ["Ainda vou abrir", "Menos de 1 ano", "1 a 5 anos", "5 a 10 anos", "Mais de 10 anos"])
               + grupo("Quantas pessoas trabalham nela, contando você?", "pessoas", ["Só eu", "2 a 9", "10 a 49", "50 a 99", "100 ou mais"])
               + grupo("Qual é o regime de imposto?", "regime", ["MEI", "Simples Nacional", "Lucro Presumido", "Lucro Real", "Produtor rural pessoa física", "Ainda sem CNPJ", "Não sei"])
               + grupo("Qual é o faturamento anual aproximado?", "faturamento", ["Até R$ 81 mil", "R$ 81 mil a R$ 360 mil", "R$ 360 mil a R$ 1 milhão", "R$ 1 milhão a R$ 4,8 milhões", "Acima de R$ 4,8 milhões", "Prefiro não informar"])
               + grupo("Para quem a empresa vende?", "clientes", ["Consumidor final", "Outras empresas", "Órgãos públicos", "Exterior"], "checkbox", "Marque quantos quiser."))
    p3 = parte(3, "O que já existe", "Assim sabemos por onde começar e quais documentos pedir.",
               grupo("A empresa tem contador?", "contador", ["Sim, escritório externo", "Sim, na própria empresa", "Não", "Eu sou o contador"])
               + grupo("Os acordos com clientes e fornecedores estão em contrato escrito?", "contratos", ["Sim, quase todos", "Só alguns", "Não", "Não sei"])
               + grupo("Há contrato com mais de 12 meses ou com órgão público?", "longos", ["Sim, com mais de 12 meses", "Sim, com órgão público", "Os dois", "Não", "Não sei"])
               + grupo("Quais documentos sobre o caso você já tem?", "documentos", ["Contrato", "Notificação, intimação ou multa", "Notas fiscais ou boletos", "Planilhas ou balanço", "Contrato social", "Mensagens ou e-mails", "Nenhum"], "checkbox", "Não precisa enviar nada agora."))
    p4 = parte(4, "Se quiser se identificar", "Você pode deixar esta parte em branco. Ao enviar, aparece um código para informar na reunião.",
               texto("Como podemos chamar você?", "nome", 0, "", 80, ' autocomplete="name"')
               + texto("WhatsApp ou e-mail", "contato", 0, "", 120)
               + grupo("Você já escolheu um horário na agenda?", "agenda", ["Sim", "Ainda não"]))
    return (f'<form class="fm17" id="formulario" data-api="{ENDPOINT}" novalidate aria-label="Formulário de pré-atendimento">{p1}{p2}{p3}{p4}'
            '<input class="hp17" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">'
            '<div class="bl en17"><p>As respostas vão só para a Soléo Consultoria Empresarial e servem para preparar a conversa. Não informe CPF, CNPJ, senhas nem dados bancários. Veja a <a href="/politica-de-privacidade/">Política de Privacidade</a>.</p>'
            '<button type="submit">Enviar respostas</button><p class="ms17" role="status"></p></div></form>')


FAQ = [
    ("Preciso responder tudo?", "Não. Responda ao que quiser e deixe o resto em branco. Com uma única resposta já dá para enviar."),
    ("Preciso me identificar?", "Não. Se preferir ficar sem nome, informe na reunião o código que aparece depois do envio. É por ele que encontramos as suas respostas."),
    ("Enviar o formulário marca a reunião?", f'Não. O horário é escolhido na <a href="{AGENDA}" target="_blank" rel="noopener">agenda</a>, antes ou depois de responder.'),
    ("Preciso contratar alguma coisa?", "Não. A primeira reunião é gratuita. Se houver trabalho a fazer, enviamos uma proposta por escrito e você decide."),
]


def pagina():
    v = {x: hashlib.sha1((ROOT / f"assets/{x}").read_bytes()).hexdigest()[:8] for x in ("preatendimento.css", "preatendimento.js")}
    ld = {"@context": "https://schema.org", "@graph": [
        r5.ORG,
        {"@type": "ContactPage", "@id": URL, "url": URL, "name": TITLE, "description": DESC, "inLanguage": "pt-BR", "about": {"@id": f"{SITE}/#org"}, "dateModified": r5.HOJE},
        r5.crumbs_ld(("Início", f"{SITE}/"), ("Pré-atendimento", URL)),
        r5.faq_ld(FAQ)]}
    body = (
        f'<main><nav class="crumbs"><a href="{SITE}/">Início</a> › Pré-atendimento</nav>'
        "<h1>Conte o seu caso antes da reunião</h1>"
        '<p class="lead">Se você pretende conversar conosco, vale a pena responder. Lemos o caso antes e a reunião já começa pelo que precisa ser resolvido. Nenhuma pergunta é obrigatória e você não precisa se identificar.</p>'
        + formulario() + r5.faq_html(FAQ) + "</main>")
    h = r5.head(TITLE, DESC, URL, f"{SITE}/img/capas/servicos-pacotes.jpg", "website", ld).replace(
        "</head>", f'<link rel="stylesheet" href="/assets/preatendimento.css?v={v["preatendimento.css"]}"><script src="/assets/preatendimento.js?v={v["preatendimento.js"]}" defer></script></head>', 1)
    r5.write("pre-atendimento/index.html", h + body + r5.FOOTER)


def listas():
    p = ROOT / "sitemap.xml"
    s = re.sub(rf"<url><loc>{re.escape(URL)}</loc>.*?</url>\n?", "", p.read_text(encoding="utf-8"), flags=re.S)
    p.write_text(s.replace("</urlset>", f"<url><loc>{URL}</loc><lastmod>{r5.HOJE}</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>\n</urlset>"), encoding="utf-8")
    p = ROOT / "llms.txt"
    t = re.sub(r"- \[Pré-atendimento\][^\n]*\n", "", p.read_text(encoding="utf-8"))
    alvo = f"- [Monte seu pacote]({SITE}/monte-seu-pacote/)"
    assert alvo in t
    p.write_text(t.replace(alvo, f"- [Pré-atendimento]({URL}): formulário para contar o caso antes da reunião. Nenhuma pergunta é obrigatória e não é preciso se identificar.\n" + alvo, 1), encoding="utf-8")
    p = ROOT / "politica-de-privacidade/index.html"
    t = re.sub(r"<!--pre-->.*?<!--/pre-->", "", p.read_text(encoding="utf-8"), flags=re.S)
    a = re.search(r"<li>\s*<(?:b|strong)>Comentários:", t)
    assert a, "política: item Comentários"
    li = ("<!--pre--><li><b>Pré-atendimento:</b> o formulário não exige identificação. Tratamos as respostas que você decidir enviar sobre a empresa e o caso e, se você informar, o nome e o contato. Usamos os dados para preparar a reunião e responder a você. "
          "As respostas ficam registradas por até 24 meses, e você pode pedir a exclusão antes disso. Antes do envio, elas ficam só na aba do seu navegador.</li><!--/pre-->")
    p.write_text(t[:a.start()] + li + t[a.start():], encoding="utf-8")


if __name__ == "__main__":
    pagina()
    listas()
    print("pré-atendimento ok" + ("" if ENDPOINT else " · ENDPOINT VAZIO: o formulário não envia"))
