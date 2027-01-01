# Artigo novo: um arquivo por artigo

Crie só `_dados/novos/<slug>.py` e as três capas. Nenhum outro arquivo do site é editado à mão.

```python
ARTIGO = dict(slug="<slug>", data="2026-12-31", ...)   # mesmos campos de _dados/artigos_empresa3.py,
                                   # mais casos e venda, obrigatórios (ver _dados/chamadas.py)
TEMA = "contratos"                 # seção principal: lista e regras em _dados/PROTOCOLO-TEMAS.md
OUTROS_TEMAS = []                  # até dois temas secundários
SUBTEMA = "clausulas"              # subassunto do TEMA principal
AREA = "contratos-empresariais"    # slug em _dados/areas.py
ANCORA = "Texto do link na página da área"
CONVITE = ("Pergunta e oferta no meio do texto", None)   # como em _dados/convite_meio.py
CAPA = ("contratos", lambda c: f'{c.doc(230, 140, 300, 390, 9)}{c.coin(740, 330, 118, "%", fs=120)}')
```

`c` traz os desenhos de covers_r5.py: doc, coin, arrow, store, _pilha, _cal, _barras, _pessoa, INK, GOLD e CREAM.

Quem escreve:
1. `python3 _ferramentas/covers_r5.py img/capas <slug>`
2. `python3 _ferramentas/gerar_tudo.py .` para a prévia e a conferência.
3. Commit apenas de `_dados/novos/<slug>.py` e `img/capas/<slug>*`. Descarte o que o gerador mudou (`git checkout -- .` e `git clean -fd artigos`).

Em `leia`, cite só artigo que já está no ar ou que vai no mesmo bloco.

Quem publica (um tópico só):
1. Parte do main e traz os aprovados: `git checkout origin/<branch> -- _dados/novos/<slug>.py img/capas/<slug>*`.
2. Gera uma vez, confere, abre um PR com todos e publica.

Arquivo em `_dados/novos/` do main sem a página gerada quebra a próxima geração do boletim: não junte o branch de escrita direto no main.
