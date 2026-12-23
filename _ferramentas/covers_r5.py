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
frame, coin, doc, arrow, store = ns["frame"], ns["coin"], ns["doc"], ns["arrow"], ns["store"]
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


S["contador-ou-advogado-tributarista-qual-a-diferenca"] = (
    "consult",
    "Balança com uma calculadora de um lado e um documento do outro",
    f"""
<g filter="url(#sh)"><rect x="592" y="120" width="16" height="370" rx="8" fill="url(#gold)"/><rect x="490" y="480" width="220" height="22" rx="11" fill="url(#gold)"/>
<rect x="300" y="150" width="600" height="16" rx="8" fill="url(#gold)"/><circle cx="600" cy="130" r="24" fill="url(#gold)"/>
<rect x="215" y="420" width="190" height="16" rx="8" fill="url(#gold)"/><rect x="795" y="420" width="190" height="16" rx="8" fill="url(#gold)"/>
<path d="M310 160 L225 420 M310 160 L395 420 M890 160 L805 420 M890 160 L975 420" stroke="{GOLD}" stroke-width="5" fill="none"/></g>
<g filter="url(#sh)"><rect x="245" y="235" width="130" height="185" rx="12" fill="url(#cream)"/><rect x="262" y="252" width="96" height="36" rx="5" fill="{INK}" opacity=".85"/>
{''.join(f'<rect x="{262 + (i % 3)*35}" y="{304 + (i // 3)*36}" width="26" height="26" rx="5" fill="{INK}" opacity=".3"/>' for i in range(9))}</g>
{doc(825, 235, 130, 185, 3)}""",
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

S["holding-familiar-o-que-e-como-funciona"] = (
    "consult",
    "Casa e prédio dentro de um escudo dourado, com quotas passando para a próxima geração",
    f"""
<g filter="url(#sh)"><path d="M510 120 L760 190 V330 Q760 470 510 540 Q260 470 260 330 V190 Z" fill="url(#cream)"/>
<polygon points="350,330 430,265 510,330" fill="url(#gold)"/><rect x="368" y="328" width="124" height="110" rx="4" fill="#fff"/><rect x="415" y="378" width="30" height="60" fill="{INK}" opacity=".8"/>
<rect x="545" y="230" width="120" height="208" rx="4" fill="{INK}" opacity=".9"/>
<g fill="{CREAM}"><rect x="565" y="255" width="26" height="24"/><rect x="619" y="255" width="26" height="24"/><rect x="565" y="300" width="26" height="24"/><rect x="619" y="300" width="26" height="24"/><rect x="565" y="345" width="26" height="24"/><rect x="619" y="345" width="26" height="24"/></g></g>
{coin(900, 300, 95, "%")}""",
)


S["registro-de-marca-no-inpi-passo-a-passo"] = (
    "contratos",
    "Selo de marca registrada sobre um certificado com carimbo",
    f"""
{doc(300, 150, 330, 380, 7)}
<g filter="url(#sh)"><circle cx="690" cy="300" r="150" fill="url(#gold)"/><circle cx="690" cy="300" r="118" fill="none" stroke="{INK}" stroke-width="10"/>
<text x="690" y="352" text-anchor="middle" font-family="Georgia,serif" font-size="150" font-weight="700" fill="{INK}">R</text></g>""",
)


S["reforma-tributaria-2027-o-que-muda"] = (
    "rt",
    "Linha do tempo de 2027 com março em destaque",
    f"""
<line x1="220" y1="330" x2="1000" y2="330" stroke="{CREAM}" stroke-width="10" stroke-linecap="round"/>
<g filter="url(#sh)"><circle cx="280" cy="330" r="34" fill="#fff"/><circle cx="460" cy="330" r="62" fill="url(#gold)"/><circle cx="660" cy="330" r="34" fill="#fff"/><circle cx="860" cy="330" r="34" fill="#fff"/></g>
<text x="460" y="348" text-anchor="middle" font-family="Georgia,serif" font-size="46" font-weight="700" fill="{INK}">MAR</text>
<text x="610" y="210" text-anchor="middle" font-family="Georgia,serif" font-size="120" font-weight="700" fill="{CREAM}">2027</text>""",
)


S["planejamento-tributario-2027-empresas"] = (
    "consult",
    "Prancheta com lista de verificação e calculadora",
    f"""
{doc(300, 140, 340, 400, 0)}
<g stroke="{GOLD}" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M340 230 l20 20 l36 -40"/><path d="M340 320 l20 20 l36 -40"/><path d="M340 410 l20 20 l36 -40"/></g>
<g fill="{INK}" opacity=".35"><rect x="420" y="225" width="180" height="16" rx="8"/><rect x="420" y="315" width="180" height="16" rx="8"/><rect x="420" y="405" width="180" height="16" rx="8"/></g>
<g filter="url(#sh)"><rect x="690" y="220" width="220" height="290" rx="18" fill="#fff"/><rect x="715" y="245" width="170" height="60" rx="8" fill="{INK}"/>
<g fill="url(#gold)"><rect x="715" y="325" width="46" height="40" rx="6"/><rect x="777" y="325" width="46" height="40" rx="6"/><rect x="839" y="325" width="46" height="40" rx="6"/><rect x="715" y="380" width="46" height="40" rx="6"/><rect x="777" y="380" width="46" height="40" rx="6"/><rect x="839" y="380" width="46" height="95" rx="6"/><rect x="715" y="435" width="108" height="40" rx="6"/></g></g>""",
)


S["pix-reforma-tributaria-2026-taxado"] = (
    "preco",
    "Celular com pagamento instantâneo e moeda dividida em duas partes",
    f"""
<g filter="url(#sh)"><rect x="330" y="120" width="230" height="420" rx="30" fill="#fff"/><rect x="350" y="160" width="190" height="320" rx="10" fill="{INK}"/>
<g transform="translate(445 320) rotate(45)" fill="none" stroke="{CREAM}" stroke-width="14"><rect x="-45" y="-45" width="90" height="90" rx="18"/></g></g>
{arrow(590, 330, 680, 330)}
<g filter="url(#sh)"><path d="M820 200 A130 130 0 0 0 820 460 Z" fill="url(#gold)"/><path d="M840 200 A130 130 0 0 1 840 460 Z" fill="url(#cream)"/></g>""",
)



# ---- rodada 13: artigos de direito empresarial ----
_txt = lambda x, y, s, fs, fill=INK: f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Georgia,serif" font-size="{fs}" font-weight="700" fill="{fill}">{s}</text>'
_cal = lambda x, y, topo, num: f"""<g filter="url(#sh)"><rect x="{x}" y="{y}" width="260" height="290" rx="16" fill="#fff"/><rect x="{x}" y="{y}" width="260" height="84" rx="16" fill="{GOLD}"/><rect x="{x}" y="{y+54}" width="260" height="30" fill="{GOLD}"/>{_txt(x+130, y+58, topo, 38)}{_txt(x+130, y+225, num, 120)}</g>"""
_pilha = lambda x, base, n, cor: "".join(f'<ellipse cx="{x}" cy="{base - i*30}" rx="95" ry="26" fill="{cor}" stroke="{INK}" stroke-opacity=".35" stroke-width="4"/>' for i in range(n))
_check = lambda x, y, r: f'<g filter="url(#sh)"><circle cx="{x}" cy="{y}" r="{r}" fill="url(#gold)"/><path d="M{x-r*.45} {y} l{r*.33} {r*.33} l{r*.62} {-r*.7}" fill="none" stroke="{INK}" stroke-width="{r*.2}" stroke-linecap="round" stroke-linejoin="round"/></g>'

S["pro-labore-o-que-e-como-calcular"] = ("consult", "", f"""
<g filter="url(#sh)">{_pilha(400, 470, 6, CREAM)}{_pilha(760, 470, 10, GOLD)}</g>
<line x1="580" y1="140" x2="580" y2="520" stroke="{CREAM}" stroke-width="6" stroke-dasharray="18 14"/>
{coin(400, 215, 62, "R$", fill="url(#cream)")}{coin(985, 235, 80, "10%")}""")
S["recuperacao-judicial-o-que-e-como-funciona"] = ("credito", "", f"""
<g filter="url(#sh)"><rect x="220" y="140" width="520" height="370" rx="16" fill="url(#cream)"/>
<polyline points="265,220 350,265 430,350 520,440 600,380 690,245" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/><circle cx="520" cy="440" r="20" fill="{GOLD}" stroke="{INK}" stroke-width="6"/></g>
{_cal(790, 180, "DIAS", "180")}""")
S["como-dar-baixa-no-cnpj-encerrar-empresa"] = ("tool", "", f"""
<g filter="url(#sh)"><rect x="260" y="150" width="280" height="370" rx="10" fill="url(#gold)"/><rect x="290" y="180" width="220" height="310" rx="6" fill="{INK}" opacity=".85"/>
<rect x="315" y="270" width="170" height="76" rx="8" fill="#fff"/>{_txt(400, 322, "FECHADO", 30)}<path d="M400 215 L330 270 M400 215 L470 270" stroke="{CREAM}" stroke-width="6"/></g>
{doc(620, 130, 270, 380, 8)}{_check(935, 420, 82)}""")
S["como-participar-de-licitacao-mei-pequena-empresa"] = ("tool", "", f"""
{ns["gov"](260, 180, 1.5)}
<g filter="url(#sh)"><rect x="690" y="230" width="310" height="210" rx="12" fill="url(#cream)"/><path d="M690 242 L845 355 L1000 242" fill="none" stroke="{INK}" stroke-width="10" stroke-linejoin="round" opacity=".6"/></g>
{_check(985, 430, 74)}""")
S["contrato-de-arrendamento-rural-modelo-e-regras"] = ("credito", "", f"""
<g filter="url(#sh)"><circle cx="350" cy="225" r="62" fill="{GOLD}"/><path d="M210 520 V400 Q400 320 640 400 V520 Z" fill="url(#cream)"/>
{''.join(f'<path d="M{425 + (i-3)*14} 368 L{425 + (i-3)*75} 520" stroke="{INK}" stroke-width="8" opacity=".35"/>' for i in range(7))}</g>
{doc(700, 130, 270, 380, 7, fill="#fff")}
<g filter="url(#sh)"><circle cx="945" cy="455" r="38" fill="none" stroke="{GOLD}" stroke-width="16"/><path d="M983 455 H1090 M1060 455 v30 M1084 455 v24" stroke="{GOLD}" stroke-width="15" stroke-linecap="round" fill="none"/></g>""")
S["saida-de-socio-como-calcular-haveres"] = ("contratos", "", f"""
<g filter="url(#sh)"><rect x="300" y="150" width="170" height="170" rx="14" fill="url(#cream)"/><rect x="300" y="340" width="170" height="170" rx="14" fill="url(#cream)"/><rect x="490" y="340" width="170" height="170" rx="14" fill="url(#cream)"/>
<rect x="640" y="120" width="170" height="170" rx="14" fill="url(#gold)" transform="rotate(10 725 205)"/></g>
{arrow(830, 230, 950, 260)}{_txt(725, 224, "25%", 54)}{coin(1010, 340, 86, "R$")}""")
S["cliente-nao-pagou-como-cobrar-notificacao-extrajudicial"] = ("credito", "", f"""
{doc(270, 130, 330, 390, 8)}
<g transform="rotate(-14 450 390)"><rect x="315" y="345" width="280" height="84" rx="10" fill="none" stroke="{INK}" stroke-width="9"/>{_txt(455, 405, "VENCIDO", 50)}</g>
{arrow(640, 330, 760, 330)}{_cal(800, 180, "PRAZO", "15")}""")
S["produto-com-defeito-quem-responde-loja-ou-fabricante"] = ("contratos", "", f"""
{store(230, 230, 1.15)}{ns["factory"](850, 235)}
<g filter="url(#sh)"><rect x="565" y="260" width="200" height="190" rx="10" fill="url(#gold)"/><path d="M665 260 L640 320 L690 360 L655 450" fill="none" stroke="{INK}" stroke-width="11" stroke-linejoin="round"/><rect x="565" y="236" width="200" height="34" rx="6" fill="{CREAM}"/></g>
{_txt(665, 200, "?", 110, CREAM)}""")
S["nr-1-riscos-psicossociais-o-que-a-empresa-precisa-fazer"] = ("consult", "", f"""
<g filter="url(#sh)"><rect x="270" y="150" width="340" height="380" rx="16" fill="url(#cream)"/><rect x="375" y="125" width="130" height="50" rx="12" fill="{GOLD}"/>
{''.join(f'<rect x="310" y="{215 + i*72}" width="36" height="36" rx="6" fill="none" stroke="{INK}" stroke-width="6"/><rect x="370" y="{225 + i*72}" width="{190 - (i % 2)*50}" height="16" rx="8" fill="{INK}" opacity=".3"/>' + (f'<path d="M316 {233 + i*72} l10 10 l20 -24" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>' if i < 3 else '') for i in range(4))}</g>
{_cal(740, 185, "MAR 2027", "NR-1")}""".replace('font-size="120"', 'font-size="78"'))
S["vazamento-de-dados-o-que-fazer-lgpd"] = ("tool", "", f"""
<g filter="url(#sh)"><path d="M350 300 V220 a90 90 0 0 1 180 0" fill="none" stroke="{CREAM}" stroke-width="34" stroke-linecap="round"/><rect x="310" y="290" width="300" height="230" rx="22" fill="url(#gold)"/><circle cx="460" cy="385" r="28" fill="{INK}"/><rect x="449" y="395" width="22" height="66" rx="8" fill="{INK}"/></g>
{''.join(f'<rect x="{650 + (i % 3)*46}" y="{300 + (i // 3)*52 + (i % 3)*10}" width="30" height="30" rx="5" fill="{CREAM}" opacity="{.95 - (i % 3)*.25}"/>' for i in range(9))}
{_cal(830, 180, "DIAS", "3")}""")
S["distrato-imovel-na-planta-quanto-devolver"] = ("preco", "", f"""
<g filter="url(#sh)"><rect x="270" y="150" width="230" height="370" rx="8" fill="url(#cream)"/>{''.join(f'<rect x="{298 + (i % 3)*62}" y="{185 + (i // 3)*62}" width="42" height="38" rx="4" fill="{INK}" opacity="{.7 if i < 9 else .18}"/>' for i in range(15))}
<path d="M565 520 V130 M480 175 H790 M565 130 L490 175 M565 130 L770 175 M745 175 V225" stroke="{GOLD}" stroke-width="14" fill="none" stroke-linecap="round"/></g>
<g filter="url(#sh)"><path d="M640 290 h190 l-24 60 l24 50 l-20 60 l14 60 H640 z" fill="#fff"/><path d="M850 290 h90 v230 H846 l-14 -60 l20 -60 l-24 -50 z" fill="#fff"/></g>
{coin(1010, 250, 84, "25%")}""")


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
