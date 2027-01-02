# -*- coding: utf-8 -*-
"""Bloco "Qual é o caso da sua empresa?" e tópico comercial dos artigos (textos em _dados/chamadas.py
e, nos artigos novos, nos campos casos e venda de _dados/artigos_empresa*.py). Páginas de setor: _dados/chamadas_setores.py. Áreas e temas:
_dados/chamadas_areas.py (os temas entram pelo round11, que monta a página).

Uso: python3 _ferramentas/chamadas.py <repo> [--conferir]. Idempotente. Rodar depois do convite_meio e antes do round9.
O bloco dos casos entra antes do primeiro subtítulo; o tópico ocupa o lugar de "Como podemos ajudar"
(no setor, o da caixa com a pergunta do setor, antes das perguntas frequentes).
"""
import html, re, sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
sys.path.insert(0, str(ROOT / "_dados"))
from areas import AREAS  # noqa: E402
from artigos_empresa import ARTIGOS  # noqa: E402
from chamadas import CHAMADAS  # noqa: E402
from chamadas_areas import AREAS_CH, TEMAS_CH  # noqa: E402
from chamadas_setores import SETORES_CH  # noqa: E402
from novos_artigos import NOVOS  # noqa: E402

CHAMADAS = {**{a["slug"]: a for a in ARTIGOS if a.get("venda")}, **CHAMADAS}

FORA = re.compile(r"\ba gente\b|garantimos|garantid[oa]|gr[áa]tis|última chance|não perca|corra|urgente|imperdível|—|vale lembrar|é importante destacar|essencial|crucial|fundamental|jornada", re.I)
AJUDA = re.compile(r'(?:<!--vend-->.*?<!--/vend-->|<h2(?: id="como-podemos-ajudar")?>Como podemos ajudar</h2>.*?)(?=<section class="faq")', re.S)
CAIXA = re.compile(r'(?:<!--vend-->.*?<!--/vend-->|<section class="cta6">(?:(?!</section>).)*</section>)(?=<section class="faq")', re.S)
AULA = re.compile(r' ?<a class="alt" href="[^"]*/aulas/#.*?</a>', re.S)
SETOR = "reforma-tributaria-por-setor"
AREA = "areas-de-atuacao"
NOME = {a["slug"]: a["nome"] for a in AREAS}


def confere(k, c):
    e, v = [], c["venda"]
    n = lambda t: len(t.split())  # noqa: E731
    if len(c["casos"]) != 3 or len(v["faz"]) != 3:
        e.append("são três casos e três itens em 'faz'")
    for r, t, m in c["casos"]:
        if len(r) > 60 or not 20 <= n(t) <= 60:
            e.append(f"caso '{r[:30]}': rótulo até 60 letras, texto de 20 a 60 palavras ({n(t)})")
    if len(v["h"]) > 80:
        e.append("título até 80 letras")
    if not 25 <= n(v["abre"]) <= 75:
        e.append(f"'abre' de 25 a 75 palavras ({n(v['abre'])})")
    tudo = " ".join([v["h"], v["abre"], v["manda"], v["prazo"] or "", v["msg"], *v["faz"], *(x for y in c["casos"] for x in y)])
    e += [f"palavra fora do padrão: {x}" for x in sorted(set(FORA.findall(tudo)))]
    return [f"{k}: {x}" for x in e]


def t(x):
    return re.sub(r"R\$ (?=\d)", "R$\u00a0", html.escape(x, quote=False))


def wa(msg):
    return "https://wa.me/5543991560185?text=" + quote(msg)


def bloco(c):
    itens = "".join(
        f'<details name="caso"><summary>{t(r)}</summary><p>{t(x)}</p><a href="{wa(m)}" target="_blank" rel="noopener" data-ev="wa_caso">Fale conosco</a></details>' for r, x, m in c["casos"]
    )
    return f'<!--caso--><div class="caso"><p>Qual é o caso da sua empresa?</p>{itens}</div><!--/caso-->'


def topico(c, aula=""):
    v = c["venda"]
    li = "".join(f"<li>{t(x)}</li>" for x in v["faz"])
    return (
        f'<!--vend--><section class="vend"><h2 id="como-podemos-ajudar">{t(v["h"])}</h2><p>{t(v["abre"])}</p><ul>{li}</ul>'
        f'<h3>O que acontece quando você chama</h3><ol><li>{t(v["manda"])}</li><li>Fazemos uma triagem de 5 minutos pelo WhatsApp.</li>'
        "<li>Marcamos uma reunião online de 30 minutos, sem custo. Você sai dela com as três prioridades do caso, na ordem.</li></ol>"
        + (f'<p>{t(v["prazo"])}</p>' if v["prazo"] else "")
        + f'<div class="bt"><a class="btn" href="{wa(v["msg"])}" target="_blank" rel="noopener" data-ev="wa_topico">Fale conosco no WhatsApp</a>'
        '<a href="https://www.soleoconsultoria.com.br/pre-atendimento/">Prefiro escrever pelo formulário</a></div>'
        '<p class="peq">O parecer escrito é contratado por proposta e sai em até 3 dias úteis. É contador? '
        f'<a href="https://www.soleoconsultoria.com.br/para-contadores/">Conheça a área para escritórios de contabilidade</a>.{aula}</p></section><!--/vend-->'
    )


def saudada(c, nome):
    """As mensagens começam pelo nome da página de onde a pessoa veio."""
    oi = f"Olá! Li a página de {nome}. "
    return dict(casos=[(r, x, oi + m) for r, x, m in c["casos"]], venda={**c["venda"], "msg": oi + c["venda"]["msg"]})


def poe(k, c, pasta="artigos"):
    p = ROOT / pasta / k / "index.html"
    if not p.exists():
        return f"{k}: página não existe"
    s = velho = p.read_text(encoding="utf-8")
    s = re.sub(r"<!--caso-->.*?<!--/caso-->", "", s, flags=re.S)
    if pasta == SETOR:  # a mensagem começa pelo nome do setor, tirado dos dados estruturados da página
        c = saudada(c, re.search(r"Consultoria em Reforma Tributária para ([^\"]+)", s)[1])
    if pasta == AREA:
        c = saudada(c, NOME[k])
    a = s.index("<article")
    h = re.search(r"(?:<!--ctm-->.*?<!--/ctm-->)?<h2[ >]", s[a:], re.S)
    i = a + h.start()
    s = s[:i] + bloco(c) + s[i:]
    alvo = CAIXA if pasta in (SETOR, AREA) else AJUDA
    s, n = alvo.subn(lambda m: topico(c, (AULA.search(m[0]) or [""])[0] if pasta == SETOR else ""), s, count=1)
    if not n and pasta == "artigos" and s.count('<section class="faq"') == 1:  # artigo sem "Como podemos ajudar": entra antes das perguntas e sai a caixa repetida depois delas
        s = re.sub(r'(<section class="faq".*?</section>)<div class="cta"><h2>Quer aplicar isso.*?</div>', r"\1", s, count=1, flags=re.S)
        s, n = s.replace('<section class="faq"', topico(c) + '<section class="faq"', 1), 1
    if not n:
        return f"{k}: não achei o tópico 'Como podemos ajudar' antes das perguntas frequentes"
    # sumário já montado (o round11 refaz quando a cadeia roda inteira)
    s = re.sub(r'(<a href="#como-podemos-ajudar"[^>]*>)[^<]*', lambda m: m[1] + t(c["venda"]["h"]), s)
    if s != velho:
        p.write_text(s, encoding="utf-8")


def main():
    erros = [f"{d['ARTIGO']['slug']}: faltam casos ou venda" for d in NOVOS if not (d["ARTIGO"].get("casos") and d["ARTIGO"].get("venda"))]
    artigos = {k: c for k, c in CHAMADAS.items() if c.get("casos")}
    erros += [x for k, c in artigos.items() for x in confere(k, c)] + [x for g in (SETORES_CH, AREAS_CH, TEMAS_CH) for k, c in g.items() for x in confere(k, c)]
    if not erros and "--conferir" not in sys.argv:
        erros = [x for x in [poe(k, c) for k, c in artigos.items()] + [poe(k, c, SETOR) for k, c in SETORES_CH.items()] + [poe(k, c, AREA) for k, c in AREAS_CH.items()] if x]
    if erros:
        sys.exit("\n".join(erros))
    print(f"chamadas: {len(artigos)} artigos, {len(SETORES_CH)} setores, {len(AREAS_CH)} áreas e {len(TEMAS_CH)} temas")


if __name__ == "__main__":
    main()
