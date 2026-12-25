# -*- coding: utf-8 -*-
"""Confere números, contas e datas do site.
Uso: python3 _ferramentas/qa_numeros.py .   (sai com erro se achar problema; fato a conferir de novo é só aviso)

1. Compra do exemplo de setor com a redução que a lei manda (aluguel 70%; obra, corretagem e administração 50%)
2. Conta publicada: valor x alíquota = imposto em cada linha, e o saldo igual ao calculado agora
3. Artigo da LC 214/2025 que não existe
4. Frase ou data vencida (_dados/fatos_legais.py)
5. Fatos com data de conferência vencida (aviso)
"""
import html, re, sys
from datetime import date
from pathlib import Path

R = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
sys.dont_write_bytecode = True
sys.path[:0] = [str(R / "_dados"), str(R / "_ferramentas")]
from fatos_legais import FATOS, VENCIDAS  # noqa: E402
from setores import S  # noqa: E402
from texto_setor import TEXTO  # noqa: E402

ULTIMO = 544  # último artigo da LC 214/2025
REDUCAO = [  # (rótulo da compra, redução que a lei dá)
    (re.compile(r"alugue|aluguéis|coworking|locação de (?:imóve|sala|loja|galp)|arrendamento de imóve", re.I), .7),
    (re.compile(r"\bobras?\b|subempreit|construtora|corretagem|corretores de imóve|administração de imóve|administradora de imóve", re.I), .5),
]


def dinheiro(s):
    return float(s.replace("R$", "").replace("\xa0", "").replace(".", "").replace(",", ".").strip())


def setores():
    err = []
    for slug, d in S.items():
        ex = d["ex"]
        for rot, _, red in ex["compras"]:
            for rx, certo in REDUCAO:
                if rx.search(rot) and abs(red - certo) > 1e-9:
                    err.append(f"_dados/setores.py {slug}: compra '{rot}' com redução de {red:.0%}; a lei dá {certo:.0%}")
        if ex.get("fora") and ex["fora"][0] > sum(v for _, v, _ in ex["itens"]):
            err.append(f"_dados/setores.py {slug}: 'fora' maior que as vendas")
        p = R / "reforma-tributaria-por-setor" / slug / "index.html"
        if not p.exists():
            err.append(f"{slug}: página do setor não existe")
            continue
        t = html.unescape(p.read_text(encoding="utf-8"))
        tab = TEXTO.get(slug, {}).get("tabela")
        if isinstance(tab, dict):  # tabela escrita em texto_setor.py: débito menos créditos, coluna a coluna, e o saldo da conta
            for c in range(1, len(tab["cab"])):
                soma = sum(dinheiro(l[c]) * (1 if l[0].startswith("Débito") else -1) for l in tab["linhas"] if l[0].startswith(("Débito", "Crédito")))
                rec = next(dinheiro(l[c]) for l in tab["linhas"] if l[0].startswith("Imposto a recolher"))
                if abs(soma - rec) > 1.5:
                    err.append(f"{slug}: na coluna '{tab['cab'][c]}', débito menos crédito dá {soma:.0f}; a tabela traz {rec:.0f}")
            if any(html.escape(v, quote=False) not in p.read_text(encoding="utf-8") for l in tab["linhas"] for v in l):
                err.append(f"{slug}: a tabela publicada não é a de texto_setor.py")
            continue
        lin = re.findall(r'<td class="n">(R\$[^<]+)</td><td class="n">([\d,]+)%</td><td class="n">(R\$[^<]+)</td>', t)
        if len(lin) != len(ex["itens"]) + len(ex["compras"]):
            err.append(f"{slug}: tabela publicada com {len(lin)} linhas; a fonte tem {len(ex['itens']) + len(ex['compras'])}")
        for (v, a, i), (rot, fv, fr) in zip(lin, ex["itens"] + ex["compras"]):
            if abs(dinheiro(v) - fv) > .5 or abs(dinheiro(i) - dinheiro(v) * float(a.replace(",", ".")) / 100) > 1 or abs(float(a.replace(",", ".")) - 10.5 * (1 - fr)) > .006:
                err.append(f"{slug}: linha '{rot}' publicada com {v} x {a}% = {i}")
        f = lambda L: sum(v * .105 * (1 - r) for _, v, r in L)  # noqa: E731
        saldo = abs(f(ex["itens"]) - f(ex["compras"]))
        m = re.search(r"(?:Imposto a recolher no mês|Crédito que sobra no mês)\D*?(R\$\s?[\d.,]+)", re.sub(r"<[^>]+>", " ", t))
        if not m or abs(dinheiro(m[1].rstrip(".,")) - saldo) > 1:
            err.append(f"{slug}: saldo publicado {m and m[1]}; a conta dá {saldo:.2f}")
    return err


def textos():
    err = []
    for p in sorted(R.rglob("index.html")):
        rel = p.relative_to(R).as_posix()
        if rel.startswith(("boletim/", "_", ".")):
            continue
        t = html.unescape(p.read_text(encoding="utf-8"))
        for m in re.finditer(r"(?:LC|Lei Complementar)(?: nº)? 214(?:/2025)?, arts?\. ([^).;<]{1,80})", t):
            trecho = re.split(r"\b(?:LC|Lei|da|do)\b", m[1])[0]
            trecho = re.sub(r"§+ ?\d+\S*(?: (?:e|a) \d+º)*|anexos?.*", " ", trecho, flags=re.I)
            err += [f"{rel}: LC 214/2025 não tem art. {n}" for n in re.findall(r"\b\d{3,4}\b", trecho) if int(n) > ULTIMO and not 2020 <= int(n) <= 2040]
        for rx, exc, certo in VENCIDAS:
            for m in re.finditer(rx, t, re.I):
                vol = t[max(0, m.start() - 160):m.end() + 160]
                if not (exc and re.search(exc, vol, re.I)):
                    err.append(f"{rel}: '{m[0][:90]}' ({certo})")
    return sorted(set(err))


def main():
    err = setores() + textos()
    hoje = date.today().isoformat()
    rever = [f"{a} (hoje no site: {v}; fonte: {f}; era para conferir em {r})" for a, v, f, _, r in FATOS if r <= hoje]
    for x in err:
        print(x)
    for x in rever:
        print("::warning::Conferir de novo:", x)
    print(f"{len(S)} setores e {len(FATOS)} fatos conferidos; {len(err)} achados; {len(rever)} fatos para conferir de novo" + (": " + "; ".join(x.split(" (")[0] for x in rever) if rever else ""))
    sys.exit(bool(err))


if __name__ == "__main__":
    main()
