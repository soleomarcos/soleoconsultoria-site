# -*- coding: utf-8 -*-
"""Artigos novos, um arquivo por artigo em _dados/novos/<slug>.py (31/12/2026).

Cada arquivo traz tudo o que antes era gravado em cinco arquivos centrais. Blocos em paralelo não se
tocam, e publicar só os aprovados é deixar os outros arquivos fora do commit. Modelo: _dados/novos/LEIA-ME.md.
"""
import runpy
from pathlib import Path

PASTA = Path(__file__).resolve().parent / "novos"
POR_AREA = 12  # links de artigos novos na página de cada área; os demais ficam no tema e em /artigos/
NOVOS = []
for _p in sorted(PASTA.glob("[a-z0-9]*.py")):
    _d = runpy.run_path(str(_p))
    _falta = {"ARTIGO", "TEMA", "AREA", "ANCORA", "CAPA", "CONVITE"} - set(_d)
    assert not _falta, f"{_p.name}: falta {_falta}"
    assert _d["ARTIGO"]["slug"] == _p.stem, f"{_p.name}: o nome do arquivo precisa ser o slug"
    _d["ARTIGO"]["corpo"] = _d["ARTIGO"]["corpo"].replace("R$ ", "R$\u00a0")
    NOVOS.append(_d)
NOVOS.sort(key=lambda d: (d["ARTIGO"]["data"], d["ARTIGO"]["slug"]))


def junta_artigos(lista):
    antigos = {a["slug"] for a in lista}
    rep = [d["ARTIGO"]["slug"] for d in NOVOS if d["ARTIGO"]["slug"] in antigos]
    assert not rep, f"slug já existe: {rep}"
    lista += [d["ARTIGO"] for d in NOVOS]


def junta_temas(principal, temas):
    ok = {t["slug"] for t in temas}
    for d in NOVOS:
        assert d["TEMA"] in ok, (d["ARTIGO"]["slug"], d["TEMA"])
        principal[f"/artigos/{d['ARTIGO']['slug']}/"] = d["TEMA"]


def junta_areas(areas):
    por = {a["slug"]: a for a in areas}
    n = {}
    for d in reversed(NOVOS):  # mais recentes primeiro
        a = por[d["AREA"]]
        n[d["AREA"]] = n.get(d["AREA"], 0) + 1
        if n[d["AREA"]] <= POR_AREA:
            a["links"] = [*a["links"], (f"/artigos/{d['ARTIGO']['slug']}/", d["ANCORA"])]


def junta_convites(convites):
    convites.update({d["ARTIGO"]["slug"]: d["CONVITE"] for d in NOVOS})


def junta_capas(s, desenho):
    """CAPA = (categoria, função): a função recebe `desenho`, com doc, coin, arrow, _pilha, _cal, _barras, _pessoa e as cores de covers_r5."""
    for d in NOVOS:
        cat, corpo = d["CAPA"]
        s[d["ARTIGO"]["slug"]] = (cat, "", corpo(desenho) if callable(corpo) else corpo)
