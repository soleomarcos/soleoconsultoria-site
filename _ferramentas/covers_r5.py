#!/usr/bin/env python3
"""Capas da rodada 5 (Serviços, Aulas, guia de imóveis), no mesmo estilo de covers.py.
Usa o Chrome em modo headless pela linha de comando (não precisa de Playwright).
Uso: python3 covers_r5.py <pasta-saida> [slug ...]
"""

import subprocess
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace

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
S["escala-5x2-o-que-muda-na-empresa"] = ("consult", "", f"""
<g filter="url(#sh)"><rect x="200" y="170" width="560" height="330" rx="18" fill="url(#cream)"/><rect x="200" y="170" width="560" height="74" rx="18" fill="{GOLD}"/><rect x="200" y="215" width="560" height="29" fill="{GOLD}"/>
{''.join(f'<rect x="{228 + i*73}" y="{275 + j*68}" width="60" height="52" rx="8" ' + (f'fill="{GOLD}"' if i in ((5, 6), (1, 6), (3, 6))[j] else f'fill="{INK}" opacity=".78"') + '/>' for j in range(3) for i in range(7))}</g>
<g filter="url(#sh)"><circle cx="920" cy="335" r="128" fill="url(#cream)"/><circle cx="920" cy="335" r="112" fill="none" stroke="{GOLD}" stroke-width="12"/><path d="M920 335 V255 M920 335 L975 372" stroke="{INK}" stroke-width="14" stroke-linecap="round"/><circle cx="920" cy="335" r="12" fill="{INK}"/></g>""")
S["vazamento-de-dados-o-que-fazer-lgpd"] = ("tool", "", f"""
<g filter="url(#sh)"><path d="M350 300 V220 a90 90 0 0 1 180 0" fill="none" stroke="{CREAM}" stroke-width="34" stroke-linecap="round"/><rect x="310" y="290" width="300" height="230" rx="22" fill="url(#gold)"/><circle cx="460" cy="385" r="28" fill="{INK}"/><rect x="449" y="395" width="22" height="66" rx="8" fill="{INK}"/></g>
{''.join(f'<rect x="{650 + (i % 3)*46}" y="{300 + (i // 3)*52 + (i % 3)*10}" width="30" height="30" rx="5" fill="{CREAM}" opacity="{.95 - (i % 3)*.25}"/>' for i in range(9))}
{_cal(830, 180, "DIAS", "3")}""")
S["distrato-imovel-na-planta-quanto-devolver"] = ("preco", "", f"""
<g filter="url(#sh)"><rect x="270" y="150" width="230" height="370" rx="8" fill="url(#cream)"/>{''.join(f'<rect x="{298 + (i % 3)*62}" y="{185 + (i // 3)*62}" width="42" height="38" rx="4" fill="{INK}" opacity="{.7 if i < 9 else .18}"/>' for i in range(15))}
<path d="M565 520 V130 M480 175 H790 M565 130 L490 175 M565 130 L770 175 M745 175 V225" stroke="{GOLD}" stroke-width="14" fill="none" stroke-linecap="round"/></g>
<g filter="url(#sh)"><path d="M640 290 h190 l-24 60 l24 50 l-20 60 l14 60 H640 z" fill="#fff"/><path d="M850 290 h90 v230 H846 l-14 -60 l20 -60 l-24 -50 z" fill="#fff"/></g>
{coin(1010, 250, 84, "25%")}""")


S["sair-do-simples-nacional-2027-prazo"] = ("consult", "", f"""
{doc(220, 150, 270, 360, 8)}<g transform="rotate(-12 355 400)"><rect x="235" y="352" width="240" height="78" rx="10" fill="none" stroke="{INK}" stroke-width="8"/>{_txt(355, 407, "SIMPLES", 44)}</g>
{arrow(530, 330, 690, 330)}{_cal(760, 185, "DEZ 2026", "31")}""")
S["impostos-revenda-de-veiculos-usados"] = ("preco", "", f"""
<g filter="url(#sh)"><path d="M190 430 v-70 q0 -30 34 -36 l86 -16 l72 -84 q14 -16 38 -16 h170 q24 0 42 18 l74 82 l72 14 q32 8 32 40 v68 z" fill="url(#cream)"/>
<path d="M352 308 l54 -64 h84 v64 z M510 308 v-64 h72 l62 64 z" fill="{INK}" opacity=".8"/>
<circle cx="320" cy="432" r="54" fill="{INK}"/><circle cx="320" cy="432" r="24" fill="{GOLD}"/><circle cx="672" cy="432" r="54" fill="{INK}"/><circle cx="672" cy="432" r="24" fill="{GOLD}"/></g>
{coin(960, 300, 120, "%", fs=120)}""")
S["transacao-pgfn-divida-ativa-desconto"] = ("credito", "", f"""
{doc(240, 140, 320, 380, 8)}<g transform="rotate(-13 400 390)"><rect x="262" y="340" width="276" height="86" rx="10" fill="none" stroke="{INK}" stroke-width="9"/>{_txt(400, 401, "ACORDO", 54)}</g>
{_cal(660, 185, "JAN 2027", "29")}{coin(1010, 440, 96, "-50%", fs=52)}""")
S["tributacao-de-dividendos-acima-de-50-mil"] = ("consult", "", f"""
<g filter="url(#sh)">{_pilha(330, 500, 10, GOLD)}{_pilha(560, 500, 6, GOLD)}</g>{arrow(690, 380, 800, 380)}
{coin(940, 330, 125, "10%", fill="url(#cream)", fs=84)}""")
S["contrato-de-prestacao-de-servicos-modelo-e-clausulas"] = ("contratos", "", f"""
{doc(250, 130, 330, 400, 9)}<g fill="none" stroke="{INK}" stroke-width="7"><rect x="272" y="216" width="286" height="44" rx="8"/><rect x="272" y="330" width="286" height="44" rx="8"/></g>
<g transform="rotate(38 720 330)" filter="url(#sh)"><rect x="696" y="150" width="48" height="290" rx="10" fill="url(#gold)"/><path d="M696 440 h48 l-24 62 z" fill="url(#cream)"/><path d="M712 482 h16 l-8 20 z" fill="{INK}"/></g>{coin(980, 330, 104, "50%", fs=70)}""")
S["termo-de-exclusao-do-simples-nacional"] = ("consult", "", f"""
<g filter="url(#sh)"><path d="M210 210 h360 v250 h-360 z" fill="url(#cream)"/><path d="M210 210 l180 140 l180 -140" fill="none" stroke="{INK}" stroke-width="9"/></g><circle cx="570" cy="210" r="46" fill="url(#gold)"/>{_txt(570, 228, "!", 56)}
{arrow(630, 335, 740, 335)}{_cal(790, 185, "JAN 2027", "1º")}""")
S["divida-de-fgts-como-negociar"] = ("credito", "", f"""
{doc(210, 140, 310, 380, 7)}<g transform="rotate(-12 365 390)"><rect x="255" y="342" width="220" height="84" rx="10" fill="none" stroke="{INK}" stroke-width="9"/>{_txt(365, 402, "FGTS", 54)}</g>
{coin(640, 330, 84, "12x", fs=58)}{_cal(790, 185, "JAN 2027", "29")}""")
S["acordo-de-socios-o-que-incluir"] = ("contratos", "", f"""
<g transform="translate(330 330)" filter="url(#sh)"><path d="M0 0 L0 -160 A160 160 0 0 1 152 49 Z" fill="url(#gold)"/><path d="M-12 8 L140 57 A160 160 0 1 1 -12 -152 Z" fill="url(#cream)"/></g>
{arrow(530, 330, 640, 330)}{doc(690, 140, 300, 380, 6)}<path d="M730 465 q26 -46 50 0 t50 0" fill="none" stroke="{INK}" stroke-width="7"/><path d="M860 465 q26 -46 50 0 t40 0" fill="none" stroke="{INK}" stroke-width="7"/>""")

S["locacao-comercial-prazo-renovacao-multa"] = ("preco", "", f"""
{store(250, 200, 1.35)}{arrow(640, 330, 750, 330)}{_cal(800, 180, "ANOS", "5")}""")

S["contratar-pj-sem-vinculo-de-emprego"] = ("consult", "", f"""
{doc(210, 130, 310, 400, 8)}{arrow(560, 330, 670, 330)}<g transform="translate(800 370) scale(1.35)" filter="url(#sh)"><circle cx="0" cy="-70" r="46" fill="url(#cream)"/><path d="M-84 90 q0 -100 84 -100 q84 0 84 100 z" fill="url(#cream)"/></g>{coin(1010, 330, 96, "PJ", fs=74)}""")

S["recuperacao-de-creditos-tributarios-empresas"] = ("credito", "", f"""
{doc(240, 130, 310, 400, 8)}<path d="M610 250 h210 a70 70 0 0 1 0 150 h-150" fill="none" stroke="{GOLD}" stroke-width="14" stroke-linecap="round"/><path d="M690 360 l-62 40 l62 40 z" fill="{GOLD}"/>{coin(990, 325, 104, "R$", fs=74)}""")

S["itcmd-2027-doacao-de-quotas"] = ("consult", "", f"""
{store(200, 190, 1.4)}<path d="M610 330 h170" fill="none" stroke="{GOLD}" stroke-width="14" stroke-linecap="round"/><path d="M772 292 l66 38 l-66 38 z" fill="{GOLD}"/>{coin(960, 230, 78, "50%", fs=46)}{coin(960, 430, 78, "50%", fs=46)}""")

S["execucao-fiscal-quando-o-socio-responde"] = ("credito", "", f"""
{store(120, 250, 1.25)}{doc(500, 210, 210, 280)}<path d="M730 290 L850 200 M730 350 H850 M730 410 L850 520" fill="none" stroke="{GOLD}" stroke-width="10" stroke-linecap="round"/>{coin(930, 180, 66, "A", fs=54)}{coin(930, 350, 66, "B", fs=54)}{coin(930, 520, 66, "C", fs=54)}""")
S["conta-da-empresa-bloqueada-judicialmente"] = ("credito", "", f"""
{coin(230, 200, 74, "A", fs=60)}{coin(230, 370, 74, "B", fs=60)}{coin(230, 540, 74, "C", fs=60)}<path d="M330 200 L470 330 M330 370 H470 M330 540 L470 410" fill="none" stroke="{GOLD}" stroke-width="10" stroke-linecap="round"/><g filter="url(#sh)"><path d="M570 330 v-60 a70 70 0 0 1 140 0 v60" fill="none" stroke="{GOLD}" stroke-width="24"/><rect x="520" y="320" width="240" height="190" rx="22" fill="url(#cream)"/><circle cx="640" cy="400" r="22" fill="#0B1D40"/><rect x="630" y="405" width="20" height="54" rx="8" fill="#0B1D40"/></g>{_cal(890, 240, "DIAS", "5")}""")
S["como-calcular-o-valor-de-uma-empresa-para-venda"] = ("contratos", "", f"""
{store(200, 190, 1.4)}<path d="M610 330 h150" fill="none" stroke="{GOLD}" stroke-width="14" stroke-linecap="round"/><path d="M752 292 l66 38 l-66 38 z" fill="{GOLD}"/>{coin(960, 330, 118, "4x", fs=80)}""")
S["lucro-presumido-ou-lucro-real-2027"] = ("credito", "", f"""
{_pilha(270, 500, 9, GOLD)}{_pilha(570, 500, 5, GOLD)}<path d="M150 560 H690" stroke="#F3E9D6" stroke-width="8" stroke-linecap="round"/>{_cal(800, 170, "2027", "%")}""")

S["cbs-e-ibs-fora-do-das-simples-nacional"] = ("consult", "", f"""
{doc(170, 150, 230, 340, 7)}{doc(440, 210, 170, 260, 5)}{_cal(690, 185, "MAR 2027", "31")}{coin(1020, 440, 88, "%", fs=90)}""")
S["representacao-comercial-comissao-e-rescisao"] = ("contratos", "", f"""
{doc(230, 140, 300, 390, 9)}{_pilha(660, 500, 9, GOLD)}{coin(950, 330, 112, "1/12", fs=66)}""")
S["alteracao-do-contrato-social-prazo-e-registro"] = ("contratos", "", f"""
{doc(210, 140, 300, 390, 8)}<path d="M245 480 q26 -46 50 0 t50 0" fill="none" stroke="{INK}" stroke-width="7"/><path d="M380 480 q26 -46 50 0 t40 0" fill="none" stroke="{INK}" stroke-width="7"/>{arrow(560, 330, 690, 330)}{_cal(760, 185, "DIAS", "30")}""")
S["quanto-custa-demitir-um-funcionario"] = ("preco", "", f"""
{doc(200, 140, 290, 390, 8)}{_pilha(610, 500, 9, GOLD)}{_pilha(800, 500, 5, GOLD)}{coin(1010, 300, 88, "40%", fs=58)}""")
S["carro-comprado-de-pessoa-fisica-credito-cbs-ibs"] = ("credito", "", f"""
<g filter="url(#sh)"><path d="M190 430 v-70 q0 -30 34 -36 l86 -16 l72 -84 q14 -16 38 -16 h170 q24 0 42 18 l74 82 l72 14 q32 8 32 40 v68 z" fill="url(#cream)"/><path d="M352 308 l54 -64 h84 v64 z M510 308 v-64 h72 l62 64 z" fill="{INK}" opacity=".8"/><circle cx="320" cy="432" r="54" fill="{INK}"/><circle cx="320" cy="432" r="24" fill="{GOLD}"/><circle cx="672" cy="432" r="54" fill="{INK}"/><circle cx="672" cy="432" r="24" fill="{GOLD}"/></g>{coin(870, 240, 74, "R$", fs=54)}{doc(910, 300, 190, 250, 5)}""")
S["emolumento-de-cartorio-quem-paga-cbs-e-ibs"] = ("credito", "", f"""
{store(170, 190, 1.4)}{doc(630, 150, 260, 350, 7)}{coin(1000, 420, 96, "%", fs=96)}""")
S["locadora-de-veiculos-credito-frota-e-seminovos"] = ("preco", "", f"""
<g filter="url(#sh)"><path d="M190 430 v-70 q0 -30 34 -36 l86 -16 l72 -84 q14 -16 38 -16 h170 q24 0 42 18 l74 82 l72 14 q32 8 32 40 v68 z" fill="url(#cream)"/><path d="M352 308 l54 -64 h84 v64 z M510 308 v-64 h72 l62 64 z" fill="{INK}" opacity=".8"/><circle cx="320" cy="432" r="54" fill="{INK}"/><circle cx="320" cy="432" r="24" fill="{GOLD}"/><circle cx="672" cy="432" r="54" fill="{INK}"/><circle cx="672" cy="432" r="24" fill="{GOLD}"/></g>{_cal(840, 185, "MESES", "12")}""")
S["autopecas-estoque-monofasico-credito-2027"] = ("credito", "", f"""
<g filter="url(#sh)"><path d="M180 180 h400 v350 h-400 z" fill="none" stroke="url(#cream)" stroke-width="18"/><path d="M180 295 h400 M180 412 h400" stroke="url(#cream)" stroke-width="14"/><path d="M215 210 h80 v78 h-80 z M320 235 h100 v53 h-100 z M450 215 h90 v73 h-90 z M220 330 h110 v75 h-110 z M470 325 h70 v80 h-70 z M215 445 h90 v75 h-90 z M430 455 h110 v65 h-110 z" fill="url(#gold)"/><circle cx="400" cy="365" r="34" fill="none" stroke="{GOLD}" stroke-width="16"/><circle cx="365" cy="484" r="30" fill="none" stroke="{GOLD}" stroke-width="16"/></g>{_cal(720, 185, "DEZ 2026", "31")}{coin(1030, 450, 84, "9,25", fs=50)}""")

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

S["ataque-a-cuba-impactos-economia-brasileira"] = ("contratos", "", f"""
{_pilha(210, 500, 9, GOLD)}<g filter="url(#sh)"><path d="M350 430 h440 l-52 92 h-330 z" fill="url(#cream)"/><rect x="690" y="330" width="62" height="100" fill="url(#cream)"/><rect x="704" y="346" width="34" height="22" fill="{INK}"/>{"".join(f'<rect x="{402 + i % 4 * 68}" y="{378 - i // 4 * 52}" width="62" height="46" rx="4" fill="{GOLD if i % 3 else CREAM}"/>' for i in range(8))}</g><path d="M330 552 q40 -22 80 0 t80 0 t80 0 t80 0 t80 0 t80 0" fill="none" stroke="{GOLD}" stroke-width="9" stroke-linecap="round"/>{coin(990, 300, 100, "US$", fs=66)}""")

S["aval-e-fianca-o-que-o-socio-poe-em-risco"] = ("preco", "", f"""
{doc(170, 140, 300, 390, 9)}<path d="M205 485 q26 -46 50 0 t50 0" fill="none" stroke="{INK}" stroke-width="7"/><path d="M345 485 q26 -46 50 0 t40 0" fill="none" stroke="{INK}" stroke-width="7"/>{arrow(540, 340, 700, 340)}<g filter="url(#sh)"><path d="M760 350 l170 -130 l170 130 z" fill="url(#gold)"/><path d="M795 350 h270 v180 h-270 z" fill="url(#cream)"/><path d="M900 530 v-105 h60 v105 z M825 385 h48 v48 h-48 z M988 385 h48 v48 h-48 z" fill="{INK}" opacity=".85"/></g>""")
S["renegociar-divida-com-banco-como-ler-a-proposta"] = ("credito", "", f"""
{doc(180, 140, 290, 390, 8)}{_cal(540, 185, "MESES", "36")}{_pilha(930, 500, 9, GOLD)}{_pilha(1070, 500, 5, GOLD)}""")
S["multa-contratual-quanto-pode-cobrar"] = ("contratos", "", f"""
{doc(230, 140, 300, 390, 9)}{coin(740, 330, 118, "%", fs=120)}{_pilha(980, 500, 7, GOLD)}""")
S["empresa-que-vende-imovel-quanto-paga-de-imposto"] = ("preco", "", f"""
<g filter="url(#sh)"><path d="M190 140 h270 v390 h-270 z" fill="url(#cream)"/><path d="M225 180 h50 v50 h-50 z M300 180 h50 v50 h-50 z M375 180 h50 v50 h-50 z M225 260 h50 v50 h-50 z M300 260 h50 v50 h-50 z M375 260 h50 v50 h-50 z M225 340 h50 v50 h-50 z M300 340 h50 v50 h-50 z M375 340 h50 v50 h-50 z M295 440 h60 v90 h-60 z" fill="{INK}" opacity=".85"/></g>{doc(560, 180, 240, 320, 7)}{_pilha(900, 500, 9, GOLD)}{_pilha(1050, 500, 4, GOLD)}""")
S["usado-na-troca-pelo-novo-conta-da-concessionaria"] = ("credito", "", f"""
<g filter="url(#sh)" transform="translate(-40 120) scale(0.62)"><path d="M190 430 v-70 q0 -30 34 -36 l86 -16 l72 -84 q14 -16 38 -16 h170 q24 0 42 18 l74 82 l72 14 q32 8 32 40 v68 z" fill="url(#cream)"/><path d="M352 308 l54 -64 h84 v64 z M510 308 v-64 h72 l62 64 z" fill="{INK}" opacity=".8"/><circle cx="320" cy="432" r="54" fill="{INK}"/><circle cx="320" cy="432" r="24" fill="{GOLD}"/><circle cx="672" cy="432" r="54" fill="{INK}"/><circle cx="672" cy="432" r="24" fill="{GOLD}"/></g>{arrow(560, 330, 680, 330)}<g filter="url(#sh)" transform="translate(590 120) scale(0.62)"><path d="M190 430 v-70 q0 -30 34 -36 l86 -16 l72 -84 q14 -16 38 -16 h170 q24 0 42 18 l74 82 l72 14 q32 8 32 40 v68 z" fill="url(#cream)"/><path d="M352 308 l54 -64 h84 v64 z M510 308 v-64 h72 l62 64 z" fill="{INK}" opacity=".8"/><circle cx="320" cy="432" r="54" fill="{INK}"/><circle cx="320" cy="432" r="24" fill="{GOLD}"/><circle cx="672" cy="432" r="54" fill="{INK}"/><circle cx="672" cy="432" r="24" fill="{GOLD}"/></g>{doc(540, 390, 130, 160, 3)}""")
S["contrato-com-distribuidora-multa-galonagem-e-saida-do-posto"] = ("contratos", "", f"""
<g filter="url(#sh)"><path d="M210 160 q0 -24 24 -24 h170 q24 0 24 24 v370 h-218 z" fill="url(#cream)"/><path d="M245 175 h148 v95 h-148 z" fill="{INK}" opacity=".85"/><path d="M428 300 h34 q26 0 26 26 v120 q0 34 32 34 q32 0 32 -34 v-190 l-52 -56" fill="none" stroke="{GOLD}" stroke-width="16"/><circle cx="319" cy="390" r="44" fill="{GOLD}"/><path d="M190 530 h258 v18 h-258 z" fill="{INK}"/></g>{doc(620, 160, 230, 320, 7)}{_cal(910, 185, "MESES", "60")}""")
S["venda-de-carro-em-consignacao-contrato-nota-e-responsabilidade"] = ("contratos", "", f"""
<g filter="url(#sh)" transform="translate(0 0) scale(1)"><path d="M190 430 v-70 q0 -30 34 -36 l86 -16 l72 -84 q14 -16 38 -16 h170 q24 0 42 18 l74 82 l72 14 q32 8 32 40 v68 z" fill="url(#cream)"/><path d="M352 308 l54 -64 h84 v64 z M510 308 v-64 h72 l62 64 z" fill="{INK}" opacity=".8"/><circle cx="320" cy="432" r="54" fill="{INK}"/><circle cx="320" cy="432" r="24" fill="{GOLD}"/><circle cx="672" cy="432" r="54" fill="{INK}"/><circle cx="672" cy="432" r="24" fill="{GOLD}"/></g>{doc(850, 150, 240, 330, 7)}""")
S["emolumentos-de-cartorio-credito-para-a-empresa"] = ("credito", "", f"""
{store(170, 190, 1.4)}{arrow(600, 340, 700, 340)}{doc(740, 150, 240, 330, 7)}{coin(1040, 450, 84, "10,5", fs=54)}""")

# ---------- Negócios em Dados (estudos.py) ----------
def _bar(x, y, w, h, on=False, fill=None):
    return f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" rx="6" fill="{fill or ("url(#gold)" if on else "url(#cream)")}"/>'


def _barras(x, y, hs, on, w=78, gap=26):
    return '<g filter="url(#sh)">' + "".join(_bar(x + i * (w + gap), y, w, h, i in on) for i, h in enumerate(hs)) + "</g>"


def _pessoa(x, y, s=1.0, fill="url(#cream)"):
    return f'<g transform="translate({x} {y}) scale({s})" filter="url(#sh)"><circle cx="0" cy="-70" r="46" fill="{fill}"/><path d="M-84 90 q0 -100 84 -100 q84 0 84 100 z" fill="{fill}"/></g>'


S["imposto-das-janelas-limites-tributarios-empresa"] = ("consult", "", f"""
<g filter="url(#sh)"><rect x="230" y="110" width="480" height="420" rx="8" fill="url(#cream)"/><rect x="210" y="92" width="520" height="30" rx="6" fill="{GOLD}"/>
{''.join(f'<rect x="{272 + (i % 4)*106}" y="{158 + (i // 4)*122}" width="72" height="88" rx="4" fill="{"#86662c" if i in (2, 5, 8) else INK}" opacity="{.55 if i in (2, 5, 8) else .85}"/>' + (f'<path d="M{272 + (i % 4)*106} {187 + (i // 4)*122} h72 M{272 + (i % 4)*106} {217 + (i // 4)*122} h72 M{308 + (i % 4)*106} {158 + (i // 4)*122} v29 M{290 + (i % 4)*106} {187 + (i // 4)*122} v30 M{326 + (i % 4)*106} {187 + (i // 4)*122} v30 M{308 + (i % 4)*106} {217 + (i // 4)*122} v29" stroke="{CREAM}" stroke-width="4"/>' if i in (2, 5, 8) else "") for i in range(12))}</g>
{coin(900, 310, 118, "10ª", fs=74)}""")
S["preco-ou-volume-1-por-cento-lucro-operacional"] = ("preco", "", f"""
{_barras(250, 500, [330, 232, 100, 70], (0,), 100, 30)}
{coin(900, 250, 120, "+1%", fs=78)}<line x1="225" y1="502" x2="800" y2="502" stroke="{CREAM}" stroke-width="6" stroke-linecap="round"/>""")
S["tempo-para-cobrar-contrato-na-justica-por-estado"] = ("contratos", "", f"""
{doc(230, 140, 280, 370, 8)}{arrow(545, 325, 655, 325)}{_cal(700, 175, "DIAS", "538")}
{coin(1010, 440, 92, "1.516", fill="url(#cream)", fs=52)}""".replace('font-size="120"', 'font-size="96"'))
S["produtividade-agropecuaria-brasil-por-bioma"] = ("credito", "", f"""
<g filter="url(#sh)"><circle cx="860" cy="200" r="74" fill="{GOLD}"/></g>
<g filter="url(#sh)">{''.join(f'<path d="M{270 + i*130} 520 V{420 - i*62}" stroke="{CREAM}" stroke-width="12" stroke-linecap="round"/>' + ''.join(f'<ellipse cx="{270 + i*130 + d*24}" cy="{424 - i*62 + k*34}" rx="24" ry="11" transform="rotate({d*-35} {270 + i*130 + d*24} {424 - i*62 + k*34})" fill="{GOLD if i == 4 else CREAM}"/>' for k in range(3) for d in (-1, 1)) for i in range(5))}</g>
<path d="M170 522 H1030" stroke="{CREAM}" stroke-width="8" stroke-linecap="round"/>""")
S["pratica-de-gestao-produtividade-estudo-fabricas"] = ("tool", "", f"""
{ns["factory"](250, 215)}
<g filter="url(#sh)"><rect x="650" y="130" width="320" height="390" rx="14" fill="url(#cream)"/>{''.join(f'<rect x="690" y="{180 + i*78}" width="38" height="38" rx="6" fill="none" stroke="{INK}" stroke-width="6"/><rect x="752" y="{191 + i*78}" width="{170 - (i % 2)*46}" height="16" rx="8" fill="{INK}" opacity=".3"/><path d="M698 {199 + i*78} l10 11 l22 -26" fill="none" stroke="{GOLD}" stroke-width="9" stroke-linecap="round"/>' for i in range(4))}</g>
{coin(1000, 480, 78, "+17%", fs=46)}""")
S["sucessao-familiar-desempenho-da-empresa-estudo"] = ("consult", "", f"""
{_pessoa(330, 390, 1.5)}{_pessoa(860, 400, 1.35, "url(#gold)")}
<g filter="url(#sh)"><circle cx="545" cy="270" r="34" fill="none" stroke="{GOLD}" stroke-width="15"/><path d="M579 270 H690 M660 270 v30 M686 270 v24" stroke="{GOLD}" stroke-width="15" stroke-linecap="round" fill="none"/></g>""")
S["custo-de-vazamento-de-dados-brasil-2026"] = ("tool", "", f"""
<g filter="url(#sh)"><path d="M300 290 V215 a90 90 0 0 1 176 -26" fill="none" stroke="{CREAM}" stroke-width="34" stroke-linecap="round"/><rect x="260" y="285" width="310" height="235" rx="22" fill="url(#gold)"/><circle cx="415" cy="385" r="28" fill="{INK}"/><rect x="404" y="395" width="22" height="66" rx="8" fill="{INK}"/></g>
{arrow(600, 400, 700, 400)}{_pilha(810, 510, 9, GOLD)}{coin(1000, 300, 96, "R$")}""")
S["vender-para-o-governo-faz-empresa-crescer-estudo"] = ("rt", "", f"""
{ns["gov"](200, 190, 1.35)}{_barras(690, 500, [90, 150, 225, 320], (3,), 70, 22)}""")
S["primeira-marca-registrada-bass-valor-da-marca"] = ("contratos", "", f"""
<g filter="url(#sh)"><rect x="300" y="120" width="340" height="400" rx="16" fill="url(#cream)"/><polygon points="470,190 590,400 350,400" fill="#8a0e22"/><rect x="380" y="440" width="180" height="16" rx="8" fill="{INK}" opacity=".35"/><rect x="410" y="470" width="120" height="14" rx="7" fill="{INK}" opacity=".25"/></g>
{coin(850, 310, 130, "Nº 1", fs=76)}""")
S["controle-de-aluguel-sao-francisco-efeitos"] = ("preco", "", f"""
<g filter="url(#sh)">{''.join(f'<path d="M{190 + i*170} 520 V230 L{265 + i*170} 145 L{340 + i*170} 230 V520 Z" fill="{["url(#cream)", "url(#gold)", "#fff", "url(#cream)"][i]}"/><rect x="{222 + i*170}" y="270" width="36" height="58" rx="4" fill="{INK}" opacity=".7"/><rect x="{274 + i*170}" y="270" width="36" height="58" rx="4" fill="{INK}" opacity=".7"/><rect x="{246 + i*170}" y="420" width="42" height="100" rx="4" fill="{INK}" opacity=".85"/><rect x="{222 + i*170}" y="352" width="88" height="34" rx="4" fill="{INK}" opacity=".35"/>' for i in range(4))}</g>
{coin(985, 215, 92, "15%")}""")
S["lei-de-falencias-justica-lenta-custo-do-credito"] = ("credito", "", f"""
<g filter="url(#sh)"><rect x="442" y="130" width="16" height="370" rx="8" fill="url(#gold)"/><rect x="350" y="490" width="200" height="22" rx="11" fill="url(#gold)"/><rect x="210" y="165" width="480" height="16" rx="8" fill="url(#gold)"/>
<path d="M150 330 L215 175 L280 330 M620 330 L685 175 L750 330" stroke="{CREAM}" stroke-width="6" fill="none"/><path d="M140 330 h150 a75 60 0 0 1 -150 0 z M610 330 h150 a75 60 0 0 1 -150 0 z" fill="url(#cream)"/></g>
<g filter="url(#sh)"><path d="M850 170 h200 M850 500 h200" stroke="{GOLD}" stroke-width="24" stroke-linecap="round"/><path d="M870 182 h160 q0 100 -62 153 q62 53 62 153 h-160 q0 -100 62 -153 q-62 -53 -62 -153 z" fill="url(#cream)"/><path d="M900 250 h100 q-14 48 -50 78 q-36 -30 -50 -78 z M885 485 q8 -70 65 -80 q57 10 65 80 z" fill="{GOLD}"/></g>""")
S["assumir-o-erro-reduz-processos-estudo-michigan"] = ("contratos", "", f"""
{_pessoa(300, 420, 1.3)}{_pessoa(900, 420, 1.3, "url(#gold)")}
<g filter="url(#sh)"><path d="M440 130 h320 a24 24 0 0 1 24 24 v130 a24 24 0 0 1 -24 24 h-190 l-60 54 v-54 h-70 a24 24 0 0 1 -24 -24 v-130 a24 24 0 0 1 24 -24 z" fill="#fff"/><path d="M540 222 l40 40 l84 -92" fill="none" stroke="#1a7a43" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/></g>""")
S["origem-da-sociedade-limitada-ltda-no-brasil"] = ("consult", "", f"""
{doc(270, 110, 360, 420, 9)}<g transform="rotate(-10 450 400)">{_txt(450, 430, "Ltda.", 110)}</g>
{coin(850, 310, 135, "1919", fs=84)}""")
S["trabalho-hibrido-estudo-1612-funcionarios"] = ("rt", "", f"""
<g filter="url(#sh)"><rect x="220" y="150" width="220" height="370" rx="8" fill="url(#cream)"/>{''.join(f'<rect x="{248 + (i % 3)*60}" y="{185 + (i // 3)*64}" width="42" height="40" rx="4" fill="{INK}" opacity=".6"/>' for i in range(12))}<rect x="302" y="448" width="56" height="72" rx="4" fill="{INK}"/>
<polygon points="720,300 875,170 1030,300" fill="url(#gold)"/><rect x="750" y="296" width="250" height="224" rx="6" fill="url(#cream)"/><rect x="850" y="410" width="56" height="110" rx="4" fill="{INK}"/><rect x="775" y="330" width="52" height="48" rx="4" fill="{INK}" opacity=".35"/><rect x="926" y="330" width="52" height="48" rx="4" fill="{INK}" opacity=".35"/></g>
{arrow(490, 300, 680, 300)}{arrow(680, 390, 490, 390)}""")


# ferramentas do empresário (ferramentas_empresa.py)
S["calculadora-custo-funcionario"] = ("preco", "Crachá de funcionário, calculadora e moedas", f"""
<g filter="url(#sh)"><rect x="250" y="170" width="280" height="340" rx="18" fill="url(#cream)"/><rect x="350" y="150" width="80" height="34" rx="10" fill="{GOLD}"/>
<circle cx="390" cy="280" r="46" fill="{INK}"/><path d="M308 400 a82 72 0 0 1 164 0 z" fill="{INK}"/><rect x="310" y="430" width="160" height="14" rx="7" fill="{INK}" opacity=".35"/><rect x="340" y="458" width="100" height="12" rx="6" fill="{INK}" opacity=".25"/></g>
<g filter="url(#sh)"><rect x="620" y="190" width="230" height="320" rx="16" fill="#fff"/><rect x="644" y="214" width="182" height="62" rx="8" fill="{INK}"/>
{''.join(f'<rect x="{644 + (i % 3) * 64}" y="{298 + (i // 3) * 50}" width="54" height="38" rx="7" fill="{GOLD if i == 11 else INK}" opacity="{1 if i == 11 else .18}"/>' for i in range(12))}</g>
{coin(950, 270, 70, "13º")}{coin(1000, 420, 70, "1/3", fill="url(#cream)")}""")
S["calendario-empresarial-2027"] = ("rt", "Calendário de 2027 com datas marcadas e um sino de aviso", f"""
<g filter="url(#sh)"><rect x="300" y="160" width="480" height="360" rx="18" fill="#fff"/><rect x="300" y="160" width="480" height="84" rx="18" fill="{GOLD}"/><rect x="300" y="210" width="480" height="34" fill="{GOLD}"/>
<text x="540" y="222" text-anchor="middle" font-family="Georgia,serif" font-size="46" font-weight="700" fill="{INK}">2027</text>
<rect x="380" y="138" width="18" height="50" rx="9" fill="{INK}"/><rect x="682" y="138" width="18" height="50" rx="9" fill="{INK}"/>
{''.join(f'<rect x="{330 + (i % 7) * 62}" y="{270 + (i // 7) * 58}" width="46" height="40" rx="7" fill="{GOLD if i in (4, 15, 19) else INK}" opacity="{1 if i in (4, 15, 19) else .14}"/>' for i in range(28))}</g>
<g filter="url(#sh)"><circle cx="890" cy="340" r="84" fill="url(#cream)"/><path d="M850 370 q12 -14 12 -50 a28 28 0 0 1 56 0 q0 36 12 50 z" fill="{INK}"/><circle cx="890" cy="384" r="10" fill="{GOLD}"/></g>""")


# capas de _dados/novos/
sys.path.insert(0, str(AQUI.parent / "_dados"))
from novos_artigos import junta_capas  # noqa: E402

junta_capas(S, SimpleNamespace(**globals()))
from novos_idiomas import junta_capas as junta_capas_idiomas  # noqa: E402

junta_capas_idiomas(S, SimpleNamespace(**globals()))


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
