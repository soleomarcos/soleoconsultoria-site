# -*- coding: utf-8 -*-
"""Conta estabelecimentos ATIVOS por CNAE fiscal na base CNPJ aberta da Receita Federal.

Uso: python3 nichos_receita.py <pasta_com_zips> <saida.json>
A pasta precisa ter Simples.zip e Estabelecimentos0..9.zip (release mensal).
Saída: {cnae: {ativos, matrizes, simples, mei, novos_3a, uf:{UF:n}}} só para os CNAEs usados em nichos.py.
"""

import sys, os, io, csv, json, zipfile, collections
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nichos import NICHOS

PASTA, SAIDA = sys.argv[1], sys.argv[2]
ALVO = {c for n in NICHOS for c in n["cnaes"]}
FLAGS = None  # bytearray indexado por cnpj_basico: bit 1 = Simples, bit 2 = MEI


def ler_simples():
    fl = bytearray(100_000_000)
    with zipfile.ZipFile(os.path.join(PASTA, "Simples.zip")) as z:
        with z.open(z.namelist()[0]) as f:
            for linha in io.TextIOWrapper(f, encoding="latin1"):
                p = linha.rstrip("\r\n").split(";")
                b = int(p[0].strip('"'))
                v = 0
                if p[1].strip('"') == "S" and p[3].strip('"') in ("", "00000000"):
                    v |= 1
                if p[4].strip('"') == "S" and p[6].strip('"') in ("", "00000000"):
                    v |= 2
                fl[b] = v
    return fl


def init(fl):
    global FLAGS
    FLAGS = fl


def contar(nome):
    r = {}
    with zipfile.ZipFile(os.path.join(PASTA, nome)) as z:
        with z.open(z.namelist()[0]) as f:
            for linha in io.TextIOWrapper(f, encoding="latin1"):
                p = linha.split('";"')
                if len(p) < 21 or p[5] != "02":  # ativa (linhas quebradas por quebra de linha no nome são ignoradas)
                    continue
                cnae = p[11]
                if cnae not in ALVO:
                    continue
                d = r.get(cnae)
                if d is None:
                    d = r[cnae] = dict(
                        ativos=0,
                        matrizes=0,
                        simples=0,
                        mei=0,
                        novos_3a=0,
                        uf=collections.Counter(),
                    )
                d["ativos"] += 1
                if p[3] == "1":
                    d["matrizes"] += 1
                    fl = FLAGS[int(p[0].lstrip('"'))]
                    if fl & 1:
                        d["simples"] += 1
                    if fl & 2:
                        d["mei"] += 1
                if p[10] >= "20240101":
                    d["novos_3a"] += 1
                d["uf"][p[19]] += 1
    return r


if __name__ == "__main__":
    fl = ler_simples()
    print("simples ok", flush=True)
    arqs = [f"Estabelecimentos{i}.zip" for i in range(10)]
    tot = {}
    with Pool(4, initializer=init, initargs=(fl,)) as pool:
        for r in pool.imap_unordered(contar, arqs):
            for c, d in r.items():
                t = tot.setdefault(
                    c,
                    dict(
                        ativos=0,
                        matrizes=0,
                        simples=0,
                        mei=0,
                        novos_3a=0,
                        uf=collections.Counter(),
                    ),
                )
                for k in ("ativos", "matrizes", "simples", "mei", "novos_3a"):
                    t[k] += d[k]
                t["uf"].update(d["uf"])
            print("arquivo ok", flush=True)
    for t in tot.values():
        t["uf"] = dict(t["uf"].most_common())
    json.dump(tot, open(SAIDA, "w"), ensure_ascii=False)
    print(len(tot), "cnaes")
