# Boletim Empresarial Diário

Pasta não publicada (o Jekyll do GitHub Pages ignora pastas com `_`).

## Arquitetura (somente Google Workspace + GitHub Pages)

| Peça | Onde | Função |
|---|---|---|
| Edição (JSON) | `_boletim/edicoes/AAAA-MM-DD.json` | Fonte de cada edição |
| Gerador | `_ferramentas/boletim.py` | JSON → páginas, e-mail, feeds, sitemap |
| Página da newsletter | `/boletim/` | Inscrição + arquivo de edições |
| Edição no site | `/boletim/<slug>/` | Artigo do dia + radar dos tribunais |
| E-mail | `/boletim/email/<slug>.html` e `.txt` | Corpo enviado (placeholders `{{NOME}}`, `{{DESCADASTRO}}`); bloqueado no robots.txt |
| Feed | `/boletim/feed.json` (lido pelo Apps Script) e `/boletim/feed.xml` (RSS) | |
| Inscrição e envio | Apps Script "Boletim Empresarial Diário · inscrição e envio" na conta atendimento@ (código em `apps_script/Codigo.gs`) | Web app recebe inscrições (POST), confirma (dupla confirmação), descadastra; gatilho de 30 em 30 min envia a edição do dia aos inscritos ativos via Gmail de atendimento@ |
| Inscritos | Planilha "Boletim Empresarial Diário · Inscritos" (Drive de atendimento@) | abas `Inscritos` e `Envios` |

## Esquema da edição

```json
{
  "data": "AAAA-MM-DD",
  "slug": "AAAA-MM-DD-palavras-chave",
  "tema": "Área do artigo",
  "titulo": "Título do artigo do dia (até ~90 caracteres)",
  "descricao": "Meta description (até ~160 caracteres)",
  "assunto": "Assunto do e-mail (até ~60 caracteres)",
  "preheader": "Pré-visualização do e-mail",
  "artigo": {"lead": "Resumo de 2-3 frases", "secoes": [{"h2": "Subtítulo", "html": "<p>…</p>"}]},
  "noticias": [{"tribunal": "STF|STJ|TST|TRF-n|TJXX|TRT-n|CARF|CVM|CADE", "tema": "…", "data": "AAAA-MM-DD",
                "titulo": "…", "resumo": "…", "impacto": "…", "fonte": "https://…", "fonte_nome": "…"}],
  "fontes": [{"nome": "…", "url": "https://…"}]
}
```

## Segunda a sexta: noticiário econômico (desde 28/12/2026)

`"tipo": "noticiario"`, com o esquema acima e estes campos:

```json
{
  "tipo": "noticiario",
  "numeros": [{"nome": "Dólar", "valor": "R$ 5,65", "variacao": "-0,10% no dia", "data": "23/12/2026", "fonte_nome": "…"}],
  "artigo": {"titulo": "Análise do dia", "lead": "O dia em 3 frases (abre a página, o e-mail e o WhatsApp)", "secoes": [{"h2": "…", "html": "…"}]},
  "o_que_muda": ["Efeito prático da manchete para a empresa", "…", "…"],
  "noticias": [{"editoria": "brasil|mundo|mercados|energia|campo|imoveis|empresas|tribunais", "tribunal": "só em tribunais: STF, STJ…",
                "data": "AAAA-MM-DD", "titulo": "…", "resumo": "…", "impacto": "efeito para a empresa", "fonte": "https://…", "fonte_nome": "…"}],
  "opinioes": [{"nome": "…", "cargo": "economista do Banco X", "texto": "paráfrase", "fonte": "https://…", "fonte_nome": "…"}],
  "historia": {"rotulo": "História dos negócios | Hoje na história dos negócios", "titulo": "…", "html": "<p>…</p>", "fontes": [{"nome": "…", "url": "https://…"}]},
  "agenda": [{"quando": "28/12, segunda", "o_que": "…"}],
  "artigos_do_dia": [{"titulo": "…", "url": "/artigos/…/"}]
}
```

- `noticias`: de 6 a 10, em pelo menos 4 editorias, com brasil, mundo e tribunais. A primeira é a manchete.
- `o_que_muda`: três frases de até 160 caracteres com o efeito prático da manchete. Sai no topo da edição, no e-mail e na home ("O que muda para a sua empresa").
- `numeros`: `python3 _ferramentas/noticias.py . --numeros`. A edição guarda a cópia dos valores do dia.
- `opinioes` e `historia` são obrigatórios (não repetir o que está em `_dados/historias.json` nem em `_dados/programacao_estudos.json`); `agenda` e `artigos_do_dia` são opcionais. O sábado também aceita `numeros` e `historia`.
- O `--qa` barra o que fugir disso, inclusive notícia com mais de 4 dias.

Horários: site até as 8h; e-mail a partir das 10h (`JANELA_INICIO` no Apps Script, igual a `HORA` no boletim.py).

## Padrão acadêmico (todas as edições, desde 26/12/2026)

Todo texto passa pela skill `revisao-academica-soleo` em esforço alto. No JSON:

- `noticias[].resumo`: primeira frase da notícia, com o fato, quem decidiu e quando (vai também para o e-mail, a página inicial e a lateral, então tem de 25 a 50 palavras). `noticias[].texto`: HTML com o restante, em dois ou três parágrafos: o que valia antes e a quem interessa, termos explicados, ato citado em autor-data, número com origem ou exemplo em reais, e o que ainda pode mudar. `impacto`: a conclusão, o que a empresa faz. Os três somam de 180 a 300 palavras.
- `artigo.secoes`: a matéria principal, com as oito partes (o resumo é o `lead`; as referências são as da edição), de 900 a 1.200 palavras; até 2.000 no resumo de sábado. Inclui exemplo internacional, estudo citado e teste de premissa. Os nomes acadêmicos das partes (introdução, conceitos, fundamento, conclusão) são só da ficha interna: os subtítulos publicados são comerciais e falam do efeito na empresa do leitor.
- `artigo.tabelas`: `[{"titulo", "cabecalho": [], "linhas": [[]], "fonte"}]`, no texto como `[[tabela 1]]`. `artigo.graficos`: `[{"titulo", "unidade", "fonte", "barras": [["nome", 12.5, "R$ 12,50", true]]}]`, como `[[grafico 1]]` (o `true` destaca a barra).
- `referencias`: `[{"texto": "BRASIL. Lei nº …, em ABNT NBR 6023, sem marcação", "url", "acesso": "27 dez. 2026"}]`, só com o que foi citado. Substitui `fontes`.
- A ficha da edição, com os 30 itens, fica em `/mnt/project-files/revisao_academica/fichas/boletim-AAAA-MM-DD.md`, fora do repositório.

## Sábado: resumo da semana

De segunda a sexta sai a edição do dia. No sábado sai o resumo da semana, com `"tipo": "semana"` e o mesmo esquema. O `--qa` barra o que fugir disso.

- `artigo.lead`: a semana em 2 ou 3 frases (também é o texto do post no WhatsApp).
- `artigo.secoes`: o que mudou para a empresa, agrupado por assunto. Prazos e providências da semana seguinte ficam para o domingo.
- `noticias`: as 4 a 6 decisões ou normas da semana com mais efeito, com situação conferida de novo.
- `slug`: `AAAA-MM-DD-resumo-da-semana-palavras-chave`.
- `notas_semana` (opcional): `{"AAAA-MM-DD": "o que mudou"}` para a edição cuja informação foi superada na própria semana; o aviso sai ao lado do título dela.
- A lista das edições de segunda a sexta (página e e-mail) é montada pelo gerador; não escrever à mão.

## Domingo: a semana que começa (desde 27/12/2026)

`"tipo": "domingo"`, com os campos do noticiário. O sábado conta o que passou; o domingo trata só do que vem de segunda a domingo e não repete as notícias do resumo.

- `titulo`: a semana que começa, com o fato ou prazo principal. `artigo.lead`: a semana em 2 ou 3 frases.
- `o_que_muda`: três providências para a semana, cada uma com até 160 caracteres ("Para resolver nesta semana").
- `agenda`: pelo menos 5 linhas, dia a dia (prazos, divulgações, feriados). Abre a edição e o e-mail.
- `noticias`: 5 destaques do que vai acontecer, na ordem de importância, com `editoria`, `impacto` e fonte. `data` é a da publicação da fonte.
- `artigo`: texto curto para planejar a semana, com exemplo em reais (`titulo`, 2 seções).
- `historia`: leitura mais longa que a dos outros dias, de 200 palavras ou mais, sobre a criação de uma empresa ou de um produto.
- `numeros` e `opinioes`: opcionais.
- `slug`: `AAAA-MM-DD-semana-palavras-chave`.

## Rotina diária

1. `git clone https://github.com/soleomarcos/soleoconsultoria-site.git`
2. Escrever `_boletim/edicoes/<hoje>.json`.
3. `python3 _ferramentas/boletim.py <repo> --qa` (zero termos proibidos) e `python3 _ferramentas/boletim.py <repo>`.
4. Subir pela web do GitHub, nesta ordem (uma pasta por commit): `_boletim/edicoes`, `boletim/<slug>`, `boletim/email`, raiz (`sitemap.xml`), e por último `boletim` (`index.html`, `feed.json`, `feed.xml`) — o feed dispara o envio.
5. Conferir no ar (SHA-256 e render 390/1440 px). O Apps Script envia em até 30 min.

## Edição superada
Toda edição leva `"chamada": {"pergunta": "…?", "texto": "…"}`: uma pergunta sobre o assunto da matéria principal, com o que calculamos ou conferimos para a empresa (até 30 palavras no total). Sai logo depois da matéria, com o botão Fale conosco. Sem o campo, entra a pergunta padrão de `_dados/chamadas_boletim.py`.

Quando uma notícia posterior muda a orientação de uma edição, inclua no JSON dela o campo `"aviso"` (HTML curto, com link para a edição nova). A página mostra o aviso logo abaixo do lead.
