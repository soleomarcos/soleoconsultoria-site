# -*- coding: utf-8 -*-
"""Imagem própria de cada página que não é artigo: setores, áreas, temas, ferramentas e boletins.

Gera img/capas/ico/<nome>.webp (640x336) com ícones Phosphor duotone (licença MIT) no fundo da marca.
Fora da cadeia diária: só roda quando entra setor, área, tema ou ferramenta nova.

Uso: python3 _ferramentas/capas_icones.py . <pasta assets/duotone do pacote @phosphor-icons/core>
O caminho de cada página até a imagem fica em capa_de(), usada por round11.py e idiomas.py.
"""
import re
import sys
from pathlib import Path

SETOR = dict(x.split("=") for x in """
academias=barbell administradoras-de-imoveis-e-condominios=building-apartment agencias-de-viagem=airplane-tilt aquicultura-e-pesca=fish
arquitetura=compass-tool artigos-medicos-e-ortopedicos=wheelchair atacado-de-alimentos=package atacado-em-geral=warehouse autoescolas=steering-wheel
autopecas=engine bares=beer-stein call-center=headset cartorios=stamp clinicas-de-estetica=flower-lotus clinicas-medicas=stethoscope
clubes-e-associacoes-esportivas=soccer-ball comercio-de-veiculos-usados=car-profile comercio-exterior=shipping-container
compra-e-venda-de-imoveis-e-loteadoras=map-trifold concessionarias-de-veiculos=car confeccoes=t-shirt construtoras=crane-tower
consultoria-em-ti=desktop-tower consultoria-empresarial=strategy cooperativas-agro=farm correspondentes-e-fintechs=device-mobile
corretoras-de-seguros=umbrella coworking-e-escritorios=office-chair cursos-de-idiomas=translate cursos-livres-e-treinamentos=chalkboard-teacher
despachantes=identification-card distribuidoras-de-bebidas=beer-bottle distribuidoras-de-medicamentos=pill e-commerce=shopping-cart-simple
editoras-e-graficas=printer educacao-infantil=lego eletroeletronicos=television-simple energia-eletrica-e-gas=lightning energia-solar=solar-panel
engenharia=blueprint ensino-superior=graduation-cap escolas-particulares=backpack escritorios-de-advocacia=scales
escritorios-de-contabilidade=calculator estacionamentos=letter-circle-p eventos-e-feiras=confetti factoring-e-securitizadoras=invoice
farmacias=prescription fornecimento-de-refeicoes=cooking-pot fretamento-e-transporte-escolar=bus frigorificos=cow holdings=tree-structure
hospitais=hospital hoteis=bed imobiliarias-e-corretores=house-line incorporadoras=buildings industria-automotiva=car-simple
industria-de-alimentos=bread industria-de-bebidas=wine industria-de-calcados=sneaker industria-de-cimento-e-ceramica=wall
industria-de-plasticos=jar industria-farmaceutica=flask industria-quimica-e-cosmeticos=drop-half instalacoes-e-reformas=pipe-wrench
laboratorios-e-diagnostico=microscope lanchonetes=hamburger laticinios=cheese lavanderias=washing-machine limpeza-e-conservacao=broom
locacao-de-imoveis-proprios=key locadoras-de-veiculos=jeep logistica-e-armazenagem=barcode maquinas-e-equipamentos=gear
marketing-e-publicidade=megaphone material-de-construcao=paint-roller metalurgia=hammer mineracao=mountains motofrete-e-entregas=moped
obras-de-infraestrutura=bridge oficinas-mecanicas=wrench operadores-turisticos=island planos-de-saude=heartbeat postos-de-combustiveis=gas-pump
produtoras-audiovisuais=film-slate produtores-rurais-pj=tractor provedores-de-internet=wifi-high representantes-comerciais=suitcase
restaurantes=fork-knife saloes-de-beleza=hair-dryer saneamento-e-residuos=trash seguradoras=shield-check
servicos-de-engenharia-ambiental-e-laudos=tree software-e-saas=code supermercados=basket telecomunicacoes=cell-tower
terceirizacao-de-mao-de-obra=users-four traducao-e-servicos-administrativos=files transporte-de-cargas=truck-trailer vigilancia-e-seguranca=security-camera
""".split())
AREA = dict(x.split("=") for x in """
consultoria-tributaria=percent contabilidade-consultiva-e-financas=chart-line-up contratos-empresariais=file-text direito-rural-e-agronegocio=plant
gestao-administrativa-e-processos=list-checks holding-e-sucessao=users-three lgpd-e-compliance=lock-key licitacoes-e-contratos-publicos=bank
marcas-e-propriedade-intelectual=trademark-registered negocios-imobiliarios=building-office reestruturacao-e-credito=hand-coins
responsabilidade-civil=shield-warning societario-e-governanca=handshake trabalhista-preventivo=hard-hat
""".split())
TEMA = dict(x.split("=") for x in """
abrir-e-organizar=storefront caixa-credito-e-dividas=wallet clientes-e-responsabilidade=chats-circle contratos=signature credito-e-nota-fiscal=receipt
equipe-e-trabalho=identification-badge imoveis=house marca-software-e-dados=fingerprint preco-e-margem=tag prestadores-de-servicos=briefcase
grandes-empresarios=crown-simple processos-e-cobranca=gavel licitacoes=bank contabilidade-e-resultados=chart-line-up campo-e-agronegocio=plant comercio-exterior=boat setores-regulados=certificate economia-e-comportamento=chart-pie-slice reforma-tributaria-2027=calendar-check simples-nacional-e-regimes=arrows-split socios-e-sucessao=users
""".split())
PAGINA = dict(x.split("=") for x in """
aulas=presentation-chart diagnostico-empresarial=clipboard-text exemplo-de-parecer=article glossario-reforma-tributaria=book-open-text
monte-seu-pacote=puzzle-piece reforma-tributaria-por-setor=ranking servicos=briefcase-metal simulador-cbs-ibs=sliders-horizontal
artigos=newspaper areas-de-atuacao=squares-four boletim=envelope-open temas=signpost problemas-da-empresa=question mapa-do-site=map-pin-line
sobre=user-circle reforma-consultoria=chart-pie-slice empresas-estrangeiras=globe-hemisphere-west defesa-consumo=gavel representante=user-check
importacao=boat calculadora-custo-funcionario=calculator calendario-empresarial-2027=calendar-dots padrao=seal-check
""".split())
# boletim diário: a imagem sai do assunto no endereço da edição
BOLETIM = [
    ("jornada", "clock-user", r"escala|jornada|ferias|ponto-"),
    ("beneficio", "fork-knife", r"refeicao|alimentacao|beneficio"),
    ("trabalho", "hard-hat", r"trabalh|clt|fgts|nr-1|salario|empregad|sindic|estabilidade"),
    ("tributo", "percent", r"cbs|ibs|tribut|impost|icms|iss|simples|receita|pgfn|transacao|fiscal|nota"),
    ("contrato", "file-text", r"contrat|locac|alugu|clausula|franquia"),
    ("socios", "handshake", r"soci|holding|sucess|quota|dividend"),
    ("dados", "lock-key", r"lgpd|dados|anpd|marca|inpi|software"),
    ("consumo", "shield-warning", r"consum|indeniz|respons|seguro|dano"),
    ("semana", "calendar-dots", r"semana"),
    ("geral", "newspaper-clipping", r""),
]
# páginas em outros idiomas usam a imagem da página equivalente
OUTRAS = {
    "/en/brazil-tax-reform-consulting/": "pagina-reforma-consultoria", "/es/consultoria-reforma-tributaria-brasil/": "pagina-reforma-consultoria",
    "/en/cbs-ibs-simulator/": "pagina-simulador-cbs-ibs", "/es/simulador-cbs-ibs/": "pagina-simulador-cbs-ibs",
    "/en/foreign-companies-brazil/": "pagina-empresas-estrangeiras", "/en/consumer-litigation-defense-brazil/": "pagina-defesa-consumo",
    "/en/brazil-legal-representative/": "pagina-representante", "/en/brazil-import-customs-defense/": "pagina-importacao",
    "/servicos/adequacao-escala-5x2/": "boletim-jornada",
    "/en/insights/": "pagina-artigos", "/es/estudios/": "pagina-artigos",
}


def nome_de(u):
    if u in OUTRAS:
        return OUTRAS[u]
    p = u.strip("/").split("/")
    if len(p) == 3 and p[0] == "temas" and p[1] in TEMA:  # subassunto usa a imagem do tema
        return "tema-" + p[1]
    if len(p) == 2:
        for raiz, tab, pre in (("reforma-tributaria-por-setor", SETOR, "setor-"), ("areas-de-atuacao", AREA, "area-"), ("temas", TEMA, "tema-")):
            if p[0] == raiz and p[1] in tab:
                return pre + p[1]
        if p[0] == "boletim":
            return "boletim-" + next(n for n, _, r in BOLETIM if re.search(r, p[1]))
    return "pagina-" + (p[0] if len(p) == 1 and p[0] in PAGINA else "padrao")


def capa_de(u):
    if u.startswith("/materiais/"):  # páginas reais do material (capas geradas fora da cadeia)
        return f"/img/capas/{u.strip('/').split('/')[-1]}-640.webp"
    return f"/img/capas/ico/{nome_de(u)}.webp"


def todas():
    out = {}
    for tab, pre, fundo in ((SETOR, "setor-", "azul"), (AREA, "area-", "medio"), (TEMA, "tema-", "azul"), (PAGINA, "pagina-", "medio")):
        for k, i in tab.items():
            out[pre + k] = (i, fundo)
    for n, i, _ in BOLETIM:
        out["boletim-" + n] = (i, "noite")
    return out


def svg(corpo, fundo):
    a, b = {"azul": ("#0b1d40", "#132a55"), "medio": ("#132a55", "#0b1d40"), "noite": ("#0b1220", "#132a55")}[fundo]
    corpo = re.sub(r"<path ([^>]*?)opacity=\"0?\.2\"", r'<path \1fill="#f4ead6" opacity=".34"', corpo)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="640" height="336" viewBox="0 0 640 336"><defs>
<linearGradient id="f" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>
<radialGradient id="l" cx=".5" cy=".5" r=".5"><stop stop-color="#c89f54" stop-opacity=".38"/><stop offset="1" stop-color="#c89f54" stop-opacity="0"/></radialGradient>
<linearGradient id="o" x1="0" y1="0" x2="0" y2="256" gradientUnits="userSpaceOnUse"><stop stop-color="#f4ead6"/><stop offset=".55" stop-color="#d8b371"/><stop offset="1" stop-color="#c89f54"/></linearGradient></defs>
<rect width="640" height="336" fill="url(#f)"/><circle cx="320" cy="168" r="230" fill="url(#l)"/>
<circle cx="586" cy="34" r="100" fill="none" stroke="#c89f54" stroke-opacity=".25" stroke-width="1.5"/><circle cx="50" cy="312" r="84" fill="none" stroke="#cbd5e1" stroke-opacity=".18" stroke-width="1.5"/>
<g transform="translate(205 53) scale(.898)" fill="url(#o)">{corpo}</g></svg>"""


def main():
    import io

    from PIL import Image
    from playwright.sync_api import sync_playwright

    raiz, fonte = Path(sys.argv[1]).resolve(), Path(sys.argv[2])
    out = raiz / "img/capas/ico"
    out.mkdir(parents=True, exist_ok=True)
    faltam = [d.parent.name for d in (raiz / "reforma-tributaria-por-setor").glob("*/index.html") if d.parent.name not in SETOR]
    faltam += [d.parent.name for d in (raiz / "areas-de-atuacao").glob("*/index.html") if d.parent.name not in AREA]
    faltam += [d.parent.name for d in (raiz / "temas").glob("*/index.html") if d.parent.name not in TEMA]
    if faltam:
        sys.exit("sem ícone: " + ", ".join(faltam))
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = b.new_page(viewport={"width": 640, "height": 336})
        for nome, (ico, fundo) in todas().items():
            s = (fonte / f"{ico}-duotone.svg").read_text()
            corpo = re.search(r"<svg[^>]*>(.*)</svg>", s, re.S)[1]
            pg.set_content(f'<body style="margin:0">{svg(corpo, fundo)}</body>')
            Image.open(io.BytesIO(pg.screenshot())).convert("RGB").save(out / f"{nome}.webp", "WEBP", quality=82, method=6)
        b.close()
    print(len(todas()), "imagens")


if __name__ == "__main__":
    main()
