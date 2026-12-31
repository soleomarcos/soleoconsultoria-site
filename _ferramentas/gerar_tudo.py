# -*- coding: utf-8 -*-
"""Roda todos os geradores do site na ordem certa e para no primeiro erro.

Uso: python3 _ferramentas/gerar_tudo.py .             site inteiro
     python3 _ferramentas/gerar_tudo.py . --boletim   edição do dia: no fim, descarta as páginas que só mudaram de data
                                                      e repõe no sitemap a data anterior delas. Exige clone sem alterações
                                                      fora de _boletim/ e boletim/.
"""
import re, subprocess, sys
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
FERR = Path(__file__).resolve().parent
ORDEM = ("boletim round5 diagnostico parceiros contadores servico_5x2 ferramentas_empresa materiais pre_atendimento round6 round7 round8 cursos_gratuitos artigos_dados artigos_empresa estudos "
         "round13 materiais_convites convite_meio chamadas round9 round10 round11 round12 idiomas en_empresas estudos_idiomas indices noticias painel portal transparencia blocos tema paleta sem_anuncios qa_estatico qa_numeros").split()
# o que a edição do dia altera de verdade
DO_DIA = ("_boletim/", "_dados/historias.json", "boletim/", "index.html", "artigos/index.html", "decisoes-e-economia/", "mapa-do-site/", "assets/busca.json", "sitemap.xml")


def git(*a):
    return subprocess.run(["git", "-C", str(ROOT), "-c", "core.quotepath=off", *a], check=True, capture_output=True, text=True).stdout


def do_dia(f):
    return any(f == d or d.endswith("/") and f.startswith(d) for d in DO_DIA)


def roda(nome, *extra):
    r = subprocess.run([sys.executable, "-B", str(FERR / f"{nome}.py"), str(ROOT), *extra], capture_output=True, text=True, cwd=ROOT)
    print(f"{nome}: {(r.stdout.strip().splitlines() or ['ok'])[-1][:160]}")
    if r.returncode:
        sys.exit(f"parou em {nome}\n{r.stdout[-1500:]}\n{r.stderr[-1500:]}")


def datas(s):
    return dict(re.findall(r"<loc>([^<]+)</loc>\s*<lastmod>([^<]+)</lastmod>", s))


def main():
    dia = "--boletim" in sys.argv
    if dia:
        fora = [x for x in git("diff", "--name-only", "HEAD").split("\n") if x and not do_dia(x)]
        if fora:
            sys.exit("há alterações fora do boletim; use um clone limpo: " + ", ".join(fora[:5]))
    roda("boletim", "--qa")
    for n in ORDEM:
        if (FERR / f"{n}.py").exists():
            roda(n)
    if not dia:
        return
    mud = [x for x in git("diff", "--name-only", "HEAD").split("\n") if x and not do_dia(x)]
    if mud:
        git("checkout", "HEAD", "--", *mud)
    velho = datas(git("show", "HEAD:sitemap.xml"))
    base = "https://www.soleoconsultoria.com.br/"
    p = ROOT / "sitemap.xml"

    def repoe(m):
        rel = m[1].replace(base, "") + "index.html"
        return m[0].replace(m[2], velho[m[1]]) if m[1] in velho and not do_dia(rel) else m[0]

    p.write_text(re.sub(r"<loc>([^<]+)</loc>\s*<lastmod>([^<]+)</lastmod>", repoe, p.read_text(encoding="utf-8")), encoding="utf-8")
    roda("qa_estatico")
    roda("qa_numeros")
    print(f"descartadas {len(mud)} páginas sem mudança de conteúdo")


if __name__ == "__main__":
    main()
