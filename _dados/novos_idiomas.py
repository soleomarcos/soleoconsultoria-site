# -*- coding: utf-8 -*-
"""Artigos escritos direto em inglês ou espanhol, sem original em português (31/12/2026).

Um arquivo por artigo: _dados/novos_en/<slug>.py ou _dados/novos_es/<slug>.py. As páginas saem em /en/insights/<slug>/
e /es/estudios/<slug>/, geradas por _ferramentas/estudos_idiomas.py. Modelo: _dados/novos_en/LEIA-ME.md.
"""
import runpy
from pathlib import Path

CAMPOS = {"slug", "data", "area", "title", "h1", "desc", "crumb", "curta", "corpo", "refs", "casos", "venda", "faq", "leia"}
ORIG, CAPAS = {}, {}
for _lang in ("en", "es"):
    ORIG[_lang] = []
    for _p in sorted((Path(__file__).resolve().parent / f"novos_{_lang}").glob("[a-z0-9]*.py")):
        _d = runpy.run_path(str(_p))
        _a = _d["ARTIGO"]
        assert not CAMPOS - set(_a), f"{_p.name}: falta {CAMPOS - set(_a)}"
        assert _a["slug"] == _p.stem, f"{_p.name}: o nome do arquivo precisa ser o slug"
        assert len(_a["casos"]) == 3 and len(_a["venda"]["faz"]) == 3, f"{_p.name}: são três casos e três itens em 'faz'"
        _a.update(pt=_a["slug"], corpo=_a["corpo"].replace("R$ ", "R$\u00a0"))  # "pt" é a chave da capa
        CAPAS[_a["slug"]] = _d["CAPA"]
        ORIG[_lang].append(_a)
    ORIG[_lang].sort(key=lambda a: (a["data"], a["slug"]), reverse=True)


def junta_capas(s, desenho):
    for k, (cat, corpo) in CAPAS.items():
        s[k] = (cat, "", corpo(desenho) if callable(corpo) else corpo)
