# Artigo escrito direto em espanhol

Um arquivo por artigo, com o nome igual ao slug. Modelo em `_dados/novos_en/`.

- `ARTIGO`: slug, data, area (rótulo do cartão), title (até 62), h1, desc (110 a 160), crumb, curta, corpo, refs, casos (3), venda, faq, leia (slugs em espanhol).
- `CAPA`: categoria e desenho, como em `_dados/novos/`. Gerar com `python3 _ferramentas/covers_r5.py img/capas <slug>`.
- No corpo valem `##`, `###`, listas, links `[texto](/caminho/)`, `TAB|título|fonte` e `GRAF|título|subtítulo|fonte`. A numeração "Tabla 1" y "Gráfico 1" é automática.
- Assinatura e linha sobre IA entram sozinhas.
