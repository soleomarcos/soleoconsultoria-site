#!/usr/bin/env python3
"""Capas da rodada 5 (Serviços, Aulas, guia de imóveis), no mesmo estilo de covers.py.
Usa o Chrome em modo headless pela linha de comando (não precisa de Playwright).
Uso: python3 covers_r5.py <pasta-saida> [slug ...]
"""

import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

AQUI = Path(__file__).resolve().parent
OUT = Path(sys.argv[1]).resolve()
OUT.mkdir(parents=True, exist_ok=True)

# reaproveita frame(), coin(), doc() e as cores de covers.py, sem renderizar as capas antigas
src = (
    (AQUI / "covers.py")
    .read_text(encoding="utf-8")
    .replace("asyncio.run(render())", "")
)
ns = {"__name__": "covers", "__file__": str(AQUI / "covers.py")}
argv, sys.argv = sys.argv, [sys.argv[0], str(OUT)]
exec(compile(src, "covers.py", "exec"), ns)
sys.argv = argv
frame, coin, doc, arrow = ns["frame"], ns["coin"], ns["doc"], ns["arrow"]
W, H, GOLD, CREAM, INK = ns["W"], ns["H"], ns["GOLD"], ns["CREAM"], ns["INK"]

S = {}

S["reforma-tributaria-aluguel-venda-imoveis"] = (
    "preco",
    "Casa com chave e selos de redutor de 50% e 70%",
    f"""
<g filter="url(#sh)"><polygon points="300,300 470,170 640,300" fill="url(#gold)"/>
<rect x="330" y="295" width="280" height="220" rx="6" fill="url(#cream)"/>
<rect x="440" y="400" width="60" height="115" rx="4" fill="{INK}" opacity=".85"/>
<rect x="360" y="330" width="56" height="50" rx="4" fill="{INK}" opacity=".25"/><rect x="524" y="330" width="56" height="50" rx="4" fill="{INK}" opacity=".25"/></g>
<g filter="url(#sh)"><circle cx="700" cy="470" r="34" fill="none" stroke="{GOLD}" stroke-width="14"/>
<line x1="734" y1="470" x2="860" y2="470" stroke="{GOLD}" stroke-width="14" stroke-linecap="round"/>
<line x1="830" y1="470" x2="830" y2="500" stroke="{GOLD}" stroke-width="12" stroke-linecap="round"/>
<line x1="805" y1="470" x2="805" y2="495" stroke="{GOLD}" stroke-width="12" stroke-linecap="round"/></g>
{coin(800, 235, 92, "50%")}
{coin(960, 340, 92, "70%", fill="url(#cream)")}""",
)

S["aulas"] = (
    "rt",
    "Tela de aula online com calendário e marcador de data",
    f"""
<g filter="url(#sh)"><rect x="220" y="150" width="520" height="320" rx="16" fill="url(#cream)"/>
<rect x="245" y="175" width="470" height="240" rx="8" fill="{INK}" opacity=".9"/>
<polygon points="450,245 450,345 535,295" fill="{GOLD}"/>
<rect x="420" y="470" width="120" height="30" fill="url(#cream)"/><rect x="360" y="498" width="240" height="18" rx="9" fill="url(#cream)"/></g>
<g filter="url(#sh)"><rect x="790" y="210" width="230" height="250" rx="14" fill="#fff"/>
<rect x="790" y="210" width="230" height="64" rx="14" fill="{GOLD}"/><rect x="790" y="250" width="230" height="24" fill="{GOLD}"/>
{''.join(f'<rect x="{815 + (i % 4)*50}" y="{300 + (i // 4)*48}" width="32" height="30" rx="5" fill="{INK}" opacity="{0.85 if i == 6 else 0.14}"/>' for i in range(12))}
<rect x="830" y="190" width="14" height="44" rx="7" fill="{INK}"/><rect x="966" y="190" width="14" height="44" rx="7" fill="{INK}"/></g>""",
)

S["servicos-pacotes"] = (
    "consult",
    "Três pastas de serviços empilhadas com selo de verificação",
    f"""
{doc(260, 170, 260, 330, 7)}
{doc(420, 140, 260, 330, 7, fill="#fff")}
{doc(580, 110, 260, 330, 7)}
<g filter="url(#sh)"><circle cx="880" cy="420" r="96" fill="url(#gold)"/>
<path d="M835 420 l32 32 l62 -70" fill="none" stroke="{INK}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/></g>""",
)


S["reforma-tributaria-por-setor"] = (
    "rt",
    "Ranking em barras dos setores mais afetados, com selo de 100",
    f"""
<g filter="url(#sh)"><rect x="230" y="140" width="600" height="380" rx="16" fill="url(#cream)"/>
{''.join(f'<rect x="270" y="{175 + i*48}" width="{500 - i*62}" height="30" rx="6" fill="{GOLD if i < 3 else INK}" opacity="{1 if i < 3 else 0.35}"/>' for i in range(7))}
</g>
{coin(930, 250, 110, "100")}""",
)

S["adiamento-reforma-tributaria-cbs-ibs-marco-2027"] = (
    "rt",
    "Calendário de março de 2027 com a data 1º em destaque e seta saindo de janeiro",
    f"""
<g filter="url(#sh)" opacity=".55"><rect x="230" y="190" width="260" height="280" rx="14" fill="url(#cream)"/>
<rect x="230" y="190" width="260" height="78" rx="14" fill="{INK}"/><rect x="230" y="240" width="260" height="28" fill="{INK}"/>
<text x="360" y="244" text-anchor="middle" font-family="Georgia,serif" font-size="38" fill="{CREAM}">JAN</text>
<line x1="290" y1="310" x2="430" y2="430" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><line x1="430" y1="310" x2="290" y2="430" stroke="{INK}" stroke-width="16" stroke-linecap="round"/></g>
{arrow(515, 330, 630, 330)}
<g filter="url(#sh)"><rect x="670" y="130" width="330" height="370" rx="16" fill="#fff"/>
<rect x="670" y="130" width="330" height="98" rx="16" fill="{GOLD}"/><rect x="670" y="190" width="330" height="38" fill="{GOLD}"/>
<text x="835" y="198" text-anchor="middle" font-family="Georgia,serif" font-size="50" font-weight="700" fill="{INK}">MAR 2027</text>
<text x="835" y="430" text-anchor="middle" font-family="Georgia,serif" font-size="190" font-weight="700" fill="{INK}">1º</text></g>""",
)


S["cursos-gratuitos-reforma-tributaria-gestao"] = (
    "tool",
    "Capelo de formatura sobre livros, com selo de 10 cursos gratuitos",
    f"""
<g filter="url(#sh)"><rect x="270" y="455" width="480" height="62" rx="8" fill="url(#gold)"/><rect x="300" y="393" width="430" height="62" rx="8" fill="url(#cream)"/>
<rect x="330" y="455" width="14" height="62" fill="{INK}" opacity=".3"/><rect x="360" y="393" width="14" height="62" fill="{INK}" opacity=".3"/></g>
<g filter="url(#sh)"><path d="M400 270 v80 q110 60 220 0 v-80 z" fill="{CREAM}"/><polygon points="510,130 760,235 510,340 260,235" fill="#fff"/>
<path d="M510 235 L700 262 V352" fill="none" stroke="{GOLD}" stroke-width="9" stroke-linejoin="round"/><circle cx="700" cy="366" r="17" fill="{GOLD}"/></g>
{coin(915, 315, 125, "10")}""",
)


S["nota-fiscal-produtor-rural-2027"] = (
    "credito",
    "Nota fiscal com ramo de soja e selo de 2027",
    f"""
{doc(300, 120, 320, 400, 7, fill="#fff")}
<g filter="url(#sh)" transform="translate(700 180)"><path d="M70 330 C70 220 80 130 130 20" fill="none" stroke="{GOLD}" stroke-width="14" stroke-linecap="round"/>
{''.join(f'<ellipse cx="{x}" cy="{y}" rx="62" ry="27" transform="rotate({r} {x} {y})" fill="url(#gold)"/>' for x, y, r in [(18, 250, 28), (136, 215, -32), (28, 150, 28), (156, 118, -32), (130, 16, -62)])}</g>
{coin(985, 400, 100, "2027", fill="url(#cream)")}""",
)

S["cnpj-produtor-rural-2027"] = (
    "credito",
    "Celeiro e silo ao lado de um cartão de CNPJ",
    f"""
<g filter="url(#sh)"><polygon points="210,290 270,200 370,155 470,200 530,290" fill="url(#gold)"/><rect x="230" y="288" width="280" height="222" fill="url(#cream)"/>
<rect x="315" y="350" width="110" height="160" fill="{INK}" opacity=".85"/><path d="M315 350 L425 510 M425 350 L315 510" stroke="{CREAM}" stroke-width="7"/>
<path d="M550 250 a60 60 0 0 1 120 0 z" fill="{GOLD}"/><rect x="550" y="250" width="120" height="260" fill="url(#cream)"/>{''.join(f'<rect x="550" y="{y}" width="120" height="5" fill="{INK}" opacity=".2"/>' for y in (300, 350, 400, 450))}</g>
<g filter="url(#sh)"><rect x="725" y="215" width="330" height="205" rx="16" fill="#fff"/><rect x="725" y="215" width="330" height="62" rx="16" fill="{GOLD}"/><rect x="725" y="255" width="330" height="22" fill="{GOLD}"/>
<text x="890" y="260" text-anchor="middle" font-size="36" font-weight="800" fill="{INK}">CNPJ</text>
<rect x="755" y="306" width="270" height="18" rx="9" fill="{INK}" opacity=".75"/><rect x="755" y="342" width="200" height="14" rx="7" fill="{INK}" opacity=".25"/><rect x="755" y="374" width="235" height="14" rx="7" fill="{INK}" opacity=".25"/></g>""",
)

def main():
    with tempfile.TemporaryDirectory() as tmp:
        for slug, (cat, alt, body) in S.items():
            if len(sys.argv) > 2 and slug not in sys.argv[2:]:
                continue
            svg = frame(cat, body)
            page = Path(tmp) / f"{slug}.html"
            page.write_text(
                f'<html><body style="margin:0;overflow:hidden">{svg}</body></html>',
                encoding="utf-8",
            )
            png = Path(tmp) / f"{slug}.png"
            subprocess.run(
                [
                    "google-chrome",
                    "--headless=new",
                    "--no-sandbox",
                    "--disable-gpu",
                    "--hide-scrollbars",
                    f"--window-size={W},{H}",
                    f"--screenshot={png}",
                    page.as_uri(),
                ],
                check=True,
                capture_output=True,
            )
            im = Image.open(png).convert("RGB").crop((0, 0, W, H))
            im.save(OUT / f"{slug}.webp", "WEBP", quality=82, method=6)
            im.save(OUT / f"{slug}.jpg", "JPEG", quality=84, progressive=True)
            im.resize((640, 336), Image.LANCZOS).save(
                OUT / f"{slug}-640.webp", "WEBP", quality=80, method=6
            )
            print("capa", slug)


main()
