"""Avisa Bing, Yandex, Seznam, Naver e Yep (protocolo IndexNow) sobre páginas novas ou alteradas.

Uso:
  python3 _ferramentas/indexnow.py --todas            todas as páginas do sitemap
  python3 _ferramentas/indexnow.py --desde <commit>   só o que mudou desde o commit
  acrescente --simular para listar sem enviar

A chave é pública por definição: fica no arquivo <chave>.txt na raiz do site.
O workflow .github/workflows/indexnow.yml roda este script a cada publicação.
"""
import argparse
import json
import re
import subprocess
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOST = "www.soleoconsultoria.com.br"
ENDPOINT = "https://api.indexnow.org/indexnow"


def chave():
    achadas = [p.stem for p in ROOT.glob("*.txt")
               if re.fullmatch(r"[0-9a-f]{32}", p.stem) and p.read_text().strip() == p.stem]
    if len(achadas) != 1:
        raise SystemExit(f"esperava 1 arquivo de chave na raiz, achei {len(achadas)}")
    return achadas[0]


def urls_do_sitemap():
    return re.findall(r"<loc>(.*?)</loc>", (ROOT / "sitemap.xml").read_text(encoding="utf-8"))


def urls_alteradas(desde):
    saida = subprocess.run(["git", "diff", "--name-only", desde, "HEAD"],
                           cwd=ROOT, capture_output=True, text=True, check=True).stdout
    mudou = {f"https://{HOST}/{f[:-len('index.html')]}"
             for f in saida.splitlines() if f.endswith("index.html")}
    return [u for u in urls_do_sitemap() if u in mudou]


def enviar(urls):
    k = chave()
    corpo = json.dumps({"host": HOST, "key": k,
                        "keyLocation": f"https://{HOST}/{k}.txt", "urlList": urls}).encode()
    req = urllib.request.Request(ENDPOINT, corpo,
                                 {"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(f"IndexNow: HTTP {r.status}, {len(urls)} páginas")
    except urllib.error.HTTPError as e:
        raise SystemExit(f"IndexNow recusou: HTTP {e.code} {e.read().decode()[:300]}")


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--todas", action="store_true")
    g.add_argument("--desde")
    ap.add_argument("--simular", action="store_true")
    a = ap.parse_args()
    urls = urls_do_sitemap() if a.todas else urls_alteradas(a.desde)
    if not urls:
        print("nenhuma página do sitemap mudou")
    elif a.simular:
        print("\n".join(urls))
    else:
        enviar(urls)


if __name__ == "__main__":
    main()
