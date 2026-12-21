#!/usr/bin/env python3
"""Atualiza a CBS de 2027 de 11,3% (estimativa do TCU, 28/10/2026) para 10,5%
(alíquota de referência aprovada pelo Senado em 9/12/2026; cobrada a 10,4% em 2027).
Uso: python3 aliquota_2027.py <repo>
Idempotente: só troca textos antigos que ainda existam.
"""

import sys
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()

PT = [
    (
        "Uma estimativa do TCU divulgada em 28/10/2026 aponta CBS de referência de 11,3% para 2027, mas a fixação cabe ao Senado, por resolução. Trate esse número como estimativa, não como alíquota final.",
        "O Senado aprovou em 9/12/2026 a alíquota de referência da CBS de 10,5% para 2027, abaixo dos 11,3% estimados pelo TCU em outubro. Com o desconto de 0,1 ponto percentual, a CBS cobrada em 2027 fica em 10,4%.",
    ),
    (
        "Registre a estimativa do TCU (CBS de 11,3%, divulgada em 28/10/2026) como cenário-base, sem tratá-la como definitiva.",
        "Use a alíquota aprovada pelo Senado em 9/12/2026 (CBS de referência de 10,5%, cobrada a 10,4% em 2027) como cenário-base.",
    ),
    (
        "(alíquota de referência estimada pelo TCU)",
        "(alíquota de referência de 10,5% aprovada pelo Senado)",
    ),
    (
        "Usar a estimativa do TCU como se fosse a alíquota definitiva.",
        "Continuar usando a estimativa antiga do TCU (11,3%) no lugar da alíquota aprovada pelo Senado (10,5%).",
    ),
    (
        "A estimativa do TCU divulgada em 28 de outubro de 2026 aponta uma CBS de referência de 11,3%, mas o valor final cabe ao Senado. Trate o número como cenário.",
        "O Senado aprovou em 9 de dezembro de 2026 a CBS de referência de 10,5% para 2027, cobrada a 10,4% enquanto o IBS estiver em teste.",
    ),
    (
        "depende de resolução do Senado, a partir dos cálculos do TCU.",
        "CBS de 10,5% em 2027, aprovada pelo Senado em 9/12/2026 a partir dos cálculos do TCU.",
    ),
    (
        "Uma estimativa do TCU divulgada em 28/10/2026 aponta CBS de referência de 11,3%; o valor oficial ainda depende do Senado.",
        "Para 2027, o Senado aprovou em 9/12/2026 a CBS de referência de 10,5%, abaixo dos 11,3% estimados pelo TCU.",
    ),
    (
        "Por que a CBS de 2027 aparece como 11,2%?",
        "Por que a CBS de 2027 aparece como 10,4%?",
    ),
    (
        "A estimativa do TCU divulgada em 28/10/2026 aponta CBS de referência de 11,3%. Em 2027 a CBS é cobrada pela alíquota de referência menos 0,1 ponto percentual, o que resulta em 11,2%. O valor final depende de resolução do Senado.",
        "O Senado aprovou em 9/12/2026 a CBS de referência de 10,5% para 2027. Em 2027 a CBS é cobrada pela alíquota de referência menos 0,1 ponto percentual, o que resulta em 10,4%.",
    ),
    ("2027: estimativa (CBS 11,2% + IBS 0,1%)", "2027: CBS 10,4% + IBS 0,1%"),
    (
        "A CBS de 2027 usa a estimativa do TCU divulgada em 28/10/2026 (referência de 11,3%) menos 0,1 ponto percentual, ou seja, 11,2%;",
        "A CBS de 2027 usa a alíquota de referência de 10,5% aprovada pelo Senado em 9/12/2026, menos 0,1 ponto percentual, ou seja, 10,4%;",
    ),
    (" A alíquota final depende de resolução do Senado.", ""),
    ("e o número exato depende de resolução do Senado.", "e, para 2027, o Senado aprovou a CBS de referência de 10,5% em 9/12/2026."),
    ("O valor exato da alíquota de referência ainda depende de resolução do Senado.", "Para 2027, o Senado aprovou a alíquota de referência de 10,5% em 9/12/2026, o que dá uma CBS de 10,4%."),
]
ES = [
    (
        "¿Por qué la CBS de 2027 aparece como 11,2%?",
        "¿Por qué la CBS de 2027 aparece como 10,4%?",
    ),
    (
        "La estimación del TCU divulgada el 28/10/2026 indica una CBS de referencia de 11,3%. En 2027 la CBS se cobra por la alícuota de referencia menos 0,1 punto porcentual, lo que da 11,2%. El valor final depende de una resolución del Senado.",
        "El Senado aprobó el 9/12/2026 una CBS de referencia de 10,5% para 2027. En 2027 la CBS se cobra por la alícuota de referencia menos 0,1 punto porcentual, lo que da 10,4%.",
    ),
    ("2027: estimación (CBS 11,2% + IBS 0,1%)", "2027: CBS 10,4% + IBS 0,1%"),
    (
        "La CBS de 2027 usa la estimación del Tribunal de Cuentas de la Unión (TCU) divulgada el 28/10/2026 (referencia de 11,3%) menos 0,1 punto porcentual, es decir, 11,2%;",
        "La CBS de 2027 usa la alícuota de referencia de 10,5% aprobada por el Senado el 9/12/2026, menos 0,1 punto porcentual, es decir, 10,4%;",
    ),
    (" La alícuota final depende de una resolución del Senado.", ""),
    (
        "una estimación del TCU divulgada el 28/10/2026 indica una referencia de 11,3%, pero el valor final depende de una resolución del Senado.",
        "el Senado aprobó el 9/12/2026 una referencia de 10,5%, por lo que la CBS de 2027 es de 10,4%.",
    ),
    (
        "Una estimación del TCU divulgada el 28/10/2026 indica una CBS de referencia de 11,3%; la alícuota final depende de una resolución del Senado.",
        "El Senado aprobó el 9/12/2026 una CBS de referencia de 10,5% para 2027, por debajo del 11,3% estimado por el TCU.",
    ),
]
EN = [
    (
        "Why is the 2027 CBS rate shown as 11.2%?",
        "Why is the 2027 CBS rate shown as 10.4%?",
    ),
    (
        "The TCU estimate released on 28 Oct 2026 points to a CBS reference rate of 11.3%. In 2027 CBS is charged at the reference rate minus 0.1 percentage point, which gives 11.2%. The final figure depends on a Senate resolution.",
        "On 9 Dec 2026 the Senate approved a CBS reference rate of 10.5% for 2027. In 2027 CBS is charged at the reference rate minus 0.1 percentage point, which gives 10.4%.",
    ),
    ("2027: estimate (CBS 11.2% + IBS 0.1%)", "2027: CBS 10.4% + IBS 0.1%"),
    (" The final rate depends on a Senate resolution.", ""),
    (
        "uses the estimate released by Brazil&#x27;s Federal Court of Accounts (TCU) on 28 Oct 2026 (reference rate of 11.3%) minus 0.1 percentage point, i.e. 11.2%;",
        "uses the 10.5% reference rate approved by the Senate on 9 Dec 2026, minus 0.1 percentage point, i.e. 10.4%;",
    ),
    (
        "a TCU estimate released on Oct 28, 2026 points to a reference rate of 11.3%, but the final figure depends on a Senate resolution.",
        "the Senate approved a 10.5% reference rate on Dec 9, 2026, so the 2027 CBS rate is 10.4%.",
    ),
    (
        "A TCU estimate released on Oct 28, 2026 points to a CBS reference rate of 11.3%; the final rate depends on a Senate resolution.",
        "On Dec 9, 2026 the Senate approved a CBS reference rate of 10.5% for 2027, below the 11.3% estimated by the TCU.",
    ),
]
COMUM = [
    ('value="11.2"', 'value="10.4"'),
    ("'2027':[11.2,0.1]", "'2027':[10.4,0.1]"),
]

ARQ = {
    "artigos/aliquota-cbs-ibs-2026-2027/index.html": PT,
    "artigos/cbs-e-ibs-2026-ano-de-teste/index.html": PT,
    "artigos/cronograma-reforma-tributaria-2026-2033/index.html": PT,
    "glossario-reforma-tributaria/index.html": PT,
    "simulador-cbs-ibs/index.html": PT + COMUM,
    "es/simulador-cbs-ibs/index.html": ES + COMUM,
    "es/consultoria-reforma-tributaria-brasil/index.html": ES,
    "en/cbs-ibs-simulator/index.html": EN + COMUM,
    "en/brazil-tax-reform-consulting/index.html": EN,
}

for rel, pares in ARQ.items():
    p = ROOT / rel
    t = p.read_text(encoding="utf-8")
    n = 0
    for a, b in pares:
        c = t.count(a)
        if c:
            t = t.replace(a, b)
            n += c
    p.write_text(t, encoding="utf-8")
    print(f"{rel}: {n} trocas")
