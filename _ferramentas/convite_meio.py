# -*- coding: utf-8 -*-
"""Chamada de contato no meio do artigo, com a pergunta própria do tema (textos em _dados/convite_meio.py).

Uso: python3 _ferramentas/convite_meio.py <repo>. Idempotente: refaz o bloco entre <!--ctm--> e <!--/ctm-->.
Entra antes do subtítulo mais próximo de 30% do texto, longe de anúncio. Rodar depois do round13.
"""
import html, re, sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
sys.path.insert(0, str(ROOT / "_dados"))
from convite_meio import CONVITES, SETORES  # noqa: E402

FIM = re.compile(r'<h2 id="(?:como-podemos-ajudar|perguntas-frequentes|fontes-consultadas)"|<h2>Fontes|<(?:div|section|aside) class="cta')
BOTAO = re.compile(r'<a class="btn"[^>]*href="(https://wa\.me/[^"]+)"')
GERAL = quote("Gostaria de agendar um atendimento para a minha empresa.")


def poe(rel, txt, msg):
    p = ROOT / rel / "index.html"
    s = velho = p.read_text(encoding="utf-8")
    s = re.sub(r"<!--ctm-->.*?<!--/ctm-->", "", s, flags=re.S)
    a = s.index("<article")
    fim = FIM.search(s, a).start()
    link = f"https://wa.me/5543991560185?text={quote(msg)}" if msg else BOTAO.search(s, a)[1]
    alvo = a + (fim - a) * 0.3
    pos = [m.start() for m in re.finditer(r"<h2[ >]", s[a:fim])]
    # não encosta em anúncio, em outra chamada nem na caixa de resposta do início
    pos = [a + x for x in pos if not re.search(r'</aside>\s*$|class="(?:ad|ctam|resp|btn|baixar)"', s[a + x - 260:a + x])] or [a + x for x in pos[1:]]
    i = min(pos, key=lambda x: abs(x - alvo))
    s = s[:i] + f'<!--ctm--><div class="ctam"><p>{html.escape(txt, quote=False)}</p><a href="{link}" target="_blank" rel="noopener" data-ev="wa_meio">Fale conosco</a></div><!--/ctm-->' + s[i:]
    if msg:  # o botão do fim deixa de mandar a mensagem genérica
        s = re.sub(r'(<a class="btn"[^>]*href=")https://wa\.me/\d+\?text=[^"]*' + re.escape(GERAL) + '"', lambda m: m[1] + link + '"', s)
    if s != velho:
        p.write_text(s, encoding="utf-8")
    return round((i - a) / (fim - a) * 100)


r = [poe(f"artigos/{k}", *v) for k, v in CONVITES.items()] + [poe(f"reforma-tributaria-por-setor/{k}", v, None) for k, v in SETORES.items()]
print(f"convite_meio: {len(r)} páginas, entre {min(r)}% e {max(r)}% do texto")
