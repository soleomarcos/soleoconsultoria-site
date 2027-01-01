# Ferramentas de manutenção do site

Pasta não publicada: o GitHub Pages (Jekyll) ignora pastas que começam com `_`.

Os HTML publicados são a fonte de verdade. Estes scripts aplicam patches sobre eles. Todos são idempotentes: cada um procura o próprio marcador e não aplica de novo o que já existe. Se alguma página for regenerada por outro gerador, basta rodar de novo, nesta ordem:

| Ordem | Script | O que faz | Marcador no HTML |
|---|---|---|---|
| 1 | `uxfix.py <repo>` | Homes (4 idiomas): menu mobile, contraste AA, CTAs, rodapé em colunas, H1 fixo | `<style id="ux-fix">` |
| 2 | `covers.py <pasta>` | Gera as 16 capas (SVG → WebP 1200/640 + JPG) e `alts.tsv`. Requer Playwright e Chrome | — |
| 3 | `pages.py <repo> <pasta-capas>` | Capas e cards nos artigos e em /artigos/, og:image, cards na seção Guias das homes, contraste e toque nas internas | `<style id="cards-img">`, `<style id="gcards">` |
| 4 | `round3.py <repo>` | Home compacta no celular (carrosséis, 4 guias), idioma dos cards EN/ES, capas no sitemap | `<style id="mob-compact">` |
| 5 | `round4.py <repo>` | Auditoria SearchFit: titles das homes, h4→h3 no rodapé, links contextuais, links entre idiomas, ordem e lastmod do sitemap, dateModified, favicon (.ico + PNG 48/96/192, gerados de `brasao.png`) | `class="see"`, `favicon-192.png` |
| 6 | `round5.py <repo>` | Páginas /servicos/, /aulas/ (agenda com Event), /monte-seu-pacote/ e o guia de imóveis; menu, faixa da próxima aula na home, sitemap e llms.txt. **A agenda fica na lista `AULAS`**: acrescente a aula e rode de novo | `data-r5`, `<style id="r5">` |
| — | `diagnostico.py <repo>` | Página /diagnostico-empresarial/ (16 perguntas, lista `FRENTES`), sitemap e llms.txt. Rodar depois do round5 e antes do round8 | `id="diag"` |
| — | `parceiros.py <repo>` | Página /parceiros/ (trabalho com o contador do cliente e parceiros), sitemap e llms.txt. Rodar depois do diagnostico e antes do round6 | `id="contadores"` |
| — | `contadores.py <repo>` | Páginas /para-contadores/ e /para-contadores/servicos/ (lista com busca, a partir de `_dados/servicos_contadores.json`), sitemap e llms.txt. Sem preço. Rodar depois do parceiros e antes do round6 | `id="cont17-js"` |
| — | `ferramentas_empresa.py <repo>` | Páginas /calculadora-custo-funcionario/ (conta em `assets/r13.js`, função `clt`) e /calendario-empresarial-2027/, com o arquivo `.ics` em `/baixar/`, sitemap e llms.txt. Datas por regra; conferir quando sair a agenda oficial da Receita. Rodar depois do parceiros e antes do round6 | `id="cal27"` |
| — | `materiais.py <repo>` | Página /materiais/ e as páginas dos materiais com cadastro (textos em `_dados/materiais_info.py`, entrega em `_materiais/`), sitemap, llms.txt e item da Política de Privacidade | `<!--mat-->` |
| — | `pre_atendimento.py <repo>` | Página /pre-atendimento/ (formulário antes da reunião, sem pergunta obrigatória), sitemap, llms.txt e item da Política de Privacidade. Recebimento em `_materiais/apps_script/Atendimento.gs`. Rodar depois do materiais | `<!--pre-->` |
| — | `cursos_gratuitos.py <repo>` | Artigo dos 10 cursos gratuitos (lista `CURSOS`), card, sitemap e llms.txt. Rodar depois do round8 e antes do round9 (comentários) | `<style id="cursos">` |
| — | `covers_r5.py <pasta>` | Capas das páginas da rodada 5 (Chrome headless, sem Playwright) | — |
| — | `aliquota_2027.py <repo>` | CBS 2027: troca a estimativa do TCU (11,3%) pela alíquota aprovada pelo Senado (10,5%, cobrada a 10,4%) em PT, EN e ES, inclusive no simulador | — |
| — | `indexnow.py` | Avisa Bing e outros buscadores (IndexNow) das páginas novas ou alteradas. Roda sozinho a cada publicação (`.github/workflows/indexnow.yml`). Não apagar o `.txt` de 32 caracteres da raiz: é a chave | — |
| — | `audit_local.py` | Auditoria de todas as páginas em 390px e 1440px: contraste AA, alvos de toque, erros de JS, imagens quebradas, rolagem lateral | — |
| — | `aprofundar.py <repo>` | Revisão de conteúdo de 23/12/2026 (17 páginas): correções, tabelas e exemplos. Pontual; não precisa rodar de novo | — |
| último | `round11.py <repo>` | Permanência: menu lateral, índice no celular, "Continue lendo" por tema, central /problemas-da-empresa/, /temas/, /mapa-do-site/ com busca, 404, botão do WhatsApp com balão, convite do boletim, filtros e textos justificados (`assets/r11.css` e `r11.js`). Conteúdo em `_dados/problemas.py` e `_dados/temas_site.py` | `<!--r11-->` |
| idiomas | `idiomas.py <repo>` | Páginas em EN, ES e PT-PT: correções de tradução, calendário da reforma nas quatro homes, menu, menu lateral, "Keep reading", hreflang e formulário no idioma (`assets/r12.css` e `r12.js`). Textos em `_dados/idiomas.py`; página nova em EN ou ES entra em `PAGINAS` | `<!--r12-->` |
| após en_empresas | `indices.py <repo>` | Painel econômico: faixa e bloco nas homes (entre `<!--indices-->` e `<!--/indices-->`), lateral das páginas internas, `/indices-economicos/` e `/oportunidades/`. Textos e fontes em `_dados/indices_info.py`; `assets/indices.css` e `indices.js`. Com `--dados`, refaz só as duas páginas | `<!--ix-->` |
| automático | `coleta_licitacoes.py <repo>` | Lê os pregões e concorrências abertos no PNCP e grava `dados/licitacoes.json` e um arquivo por setor. Roda uma vez por dia em `.github/workflows/licitacoes.yml`. Setores e palavras-chave em `_dados/licitacoes_setores.py` | — |
| manual | `_dados/agenda_info.py` | Agenda econômica (Copom, Fed e FGV; o IBGE entra sozinho) e números da Serasa. Atualizar uma vez por mês | — |
| automático | `coleta_indices.py <repo>` | Coleta os números oficiais (Banco Central, ANP, Conab, Ipeadata, FIPE, PNCP) em `dados/indices.json` e `dados/leiloes.json`. Roda em `.github/workflows/indices.yml`. Se uma fonte falhar, mantém o último valor (pede openpyxl) | — |
| após en_empresas | `noticias.py <repo>` | Notícias do dia: bloco da home em português (entre `<!--noticias-->` e `<!--/noticias-->`), lateral das páginas internas (`assets/noticias.js` lê `boletim/noticias.json`). Com `--numeros`, imprime o bloco "numeros" da edição a partir de `dados/indices.json` | `<!--nt-->` |
| — | `en_empresas.py <repo>` | Páginas em inglês para empresas estrangeiras (/en/foreign-companies-brazil/ e três serviços, dicionário `PAGES`), chamada na home em inglês, sitemap e llms.txt. Rodar depois do round11 | `<!--enx-->`, `<style id="enx">` |
| após round11 | `round12.py <repo>` | Caixa "Resposta curta" nos artigos (textos em `_dados/respostas.py`), trilha estruturada nas homes de idioma e na política, tempo de leitura dos cards | `<div class="resp">` |
| após artigos_dados | `artigos_empresa.py <repo>` | 11 artigos de direito empresarial, com texto em `_dados/artigos_empresa.py` e `artigos_empresa2.py` (marcação simples: `##`, `- `, `1. **passo**`, tabelas com `|`, `AD`, `BAIXAR|url|nome|nota`) | página do artigo |
| após artigos_empresa | `estudos.py <repo>` | Negócios em Dados: artigos com base em estudos (texto em `_dados/estudos.py`, fotos em `_dados/fotos_estudos.py`, critérios em `_dados/CRITERIOS.md`), a página da seção e `/decisoes-e-economia/`, montada com as notícias de tribunais das edições do boletim | artigos, `/negocios-em-dados/`, `/decisoes-e-economia/` |
| após artigos_empresa | `round13.py <repo>` | Calculadoras, arquivos para baixar e exemplos nos artigos antigos; estilo em `assets/r13.css` e `r13.js` | `<!--r13:nome-->` |
| após round13 | `materiais_convites.py <repo>` | Convite para o material nos artigos do mesmo assunto | `.baixar` |
| após materiais_convites | `convite_meio.py <repo>` | Chamada de contato no meio dos artigos e das páginas de setor revisadas, com a pergunta do tema (textos em `_dados/convite_meio.py`). Artigo novo entra na lista | `<!--ctm-->` |
| só quando mudar texto ou alíquota | `modelos.py <repo>` | Modelos em Word e planilha de preço em `/baixar/` (pede python-docx, openpyxl e LibreOffice) | não se aplica |
| só quando entrar setor, área, tema ou ferramenta | `capas_icones.py <repo> <pasta duotone>` | Imagem de cada página que não é artigo, em `img/capas/ico/` (ícones Phosphor, licença MIT; pede Playwright e Pillow) | não se aplica |
| após portal | `transparencia.py <repo>` | Autoria e uso de IA nas publicações (artigos, setores, áreas, boletim, Insights e Estudios): "Escrito e revisado por" na assinatura e a linha pequena sobre ferramentas de IA no fim das fontes. No boletim, publicado sem revisão prévia, a assinatura segue "Quem escreve". Vale sozinho para página nova; aparência em `p.ia17`, em `assets/blocos.css` | `<!--ia17-->` |
| último | `paleta.py <repo>` | Padrão único de cores: 26 cores oficiais (`PALETA`), troca as quase iguais (`MAPA`). `--fontes` ajusta também os geradores. Página nova usa só essas cores; o `qa_estatico.py` acusa qualquer outra | — |
| depois da paleta | `sem_anuncios.py <repo>` | Tira a biblioteca do AdSense das páginas sem conteúdo editorial (erro, formulários, navegação, política, downloads). Página nova desse tipo entra em `PAGINAS` ou `PASTAS` | — |
| — | `qa_numeros.py <repo>` | Contas dos 100 setores (alíquota, redução de aluguel e obra, saldo), artigo da LC 214 que não existe e data ou frase vencida. Fatos, fontes e dia de conferir de novo em `_dados/fatos_legais.py`. Tem de terminar com 0 achados; fato a conferir sai como aviso | — |
| — | `qa_estatico.py <repo>` | Cores fora da paleta, links, âncoras, ids, JSON-LD, title, description, canonical, h1 e sitemap. Tem de terminar com 0 achados antes de publicar | — |

Ordem completa: `boletim → round5 → diagnostico → parceiros → contadores → ferramentas_empresa → materiais → pre_atendimento → round6 → round7 → round8 → cursos_gratuitos → artigos_dados → artigos_empresa → round13 → materiais_convites → convite_meio → chamadas → round9 → round10 → round11 → round12 → idiomas → en_empresas → indices → noticias → portal → transparencia → paleta → sem_anuncios → qa_estatico → qa_numeros`. `python3 _ferramentas/gerar_tudo.py .` roda todos os que existirem, nessa ordem, e para no primeiro erro; com `--boletim`, descarta depois o que não faz parte da edição do dia. Setores: o conteúdo próprio de cada um fica em `_dados/setores.py`; ao mudar, atualize `REV` em `round6.py`. Artigo novo: incluir o slug em `PRINCIPAL`, em `_dados/temas_site.py`, para entrar no tema certo.

Capas publicadas: `/img/capas/<slug>.webp`, `<slug>-640.webp`, `<slug>.jpg`.

## Publicação
- Uma sessão de publicação por vez. Antes de subir um arquivo, compare o remoto com a sua base: `git fetch origin main && git diff <base> origin/main -- <arquivo>`. Se mudou, refaça o patch em cima da versão nova.
- Depois de publicar, confira o hash do site no ar contra o do repositório.

## Base de temas
`_dados/temas_build.py` gera `keywords.csv`, `temas.csv` e `temas.json` (Ubersuggest, Google Brasil). O ranking de oportunidade orienta a ordem dos temas em /monte-seu-pacote/ e os temas propostos em /aulas/.

## Negócios em Dados em inglês e espanhol

`estudos_idiomas.py` gera `/en/insights/` e `/es/estudios/` a partir de `_dados/estudos_en.py` e `_dados/estudos_es.py`. O campo `pt` aponta o artigo original, de onde saem capa, data e fontes (rótulos em `_dados/fontes_idiomas.json`). Todo artigo novo em português entra nos dois arquivos.

## Dados estruturados

`jsonld.py` confere o JSON-LD de todas as páginas dentro do `qa_estatico` (propriedade repetida, campos que o Google exige, datas, trilha, perguntas visíveis, endereços). O workflow `conferir.yml` roda o `qa_estatico` a cada publicação e pull request. As páginas iniciais têm JSON-LD editado à mão: rodar o `qa_estatico` depois de mexer nelas.

## Título das páginas de setor no Google

O `<title>` e a descrição usam o nome do setor como as pessoas digitam no Google, em `_dados/busca_setor.py` ("reforma tributária para ..."). Setor novo precisa de uma linha ali, com título final de até 62 caracteres.

## Menus com fotos

Grupos, itens e fotos em `_dados/menu.py`. O `portal.py` põe a faixa de menus no topo (a partir de 1.000 px), o menu lateral e a barra do celular em todas as páginas em português. Foto nova: acrescentar o número do Pexels em `FOTOS` e rodar `python3 _ferramentas/fotos_menu.py .` (fora da cadeia). Cliques vão ao Google Analytics no evento `menu_clique` (`menu_grupo`, `menu_item`, `menu_origem`).

## Página inicial em português: painel do dia

`painel.py` (depois de `noticias` e antes de `portal`) preenche os marcadores `pn16` do `index.html`: empresa, setor, notícias e prazos, problemas, pergunta do dia, ferramentas e leitura. Setores, perguntas, fotos das notícias e artigos ficam em `_dados/painel_dados.py`; as respostas saem de `_dados/problemas.py`. Aparência em `assets/painel.css`, comportamento em `assets/painel.js`. A seção `#economia` muda com a edição do boletim. As páginas iniciais em inglês, espanhol e PT-PT seguem com a estrutura própria. Mudam sozinhos pela data, no navegador: pergunta do dia (63), dúvidas de "O que você precisa resolver" (seis por área) e "Para ler com calma" (12 textos, três por dia). Eventos no Google Analytics: `setor_escolha`, `contato_setor`, `pergunta_dia`, `pagina_inicial` (abriu as instruções), `pagina_inicial_copiou` (copiou o endereço) e `visita_pagina_inicial` (abriu o site pela página inicial do navegador ou pelo ícone, uma vez por dia; o endereço das instruções traz `?inicio=1`).

## Chamadas dos artigos

Modelo aprovado em 31/12/2026. Todo artigo tem três chamadas: a pergunta "Qual é o caso da sua empresa?" antes do primeiro subtítulo, a pergunta do tema no meio (`_dados/convite_meio.py`) e o tópico comercial antes das perguntas frequentes, no lugar de "Como podemos ajudar". Os textos ficam nos campos `casos` e `venda` do artigo, em `_dados/artigos_empresa*.py`, ou em `_dados/chamadas.py` para os publicados antes disso. `python3 _ferramentas/chamadas.py . --conferir` aponta o que está fora do padrão. Páginas de setor usam os mesmos campos em `_dados/chamadas_setores.py`, com `meio` no lugar do convite_meio; a mensagem do WhatsApp recebe sozinha o começo com o nome do setor.

- Rótulo do caso: a situação como o empresário a descreve, até 60 letras. Texto de 20 a 60 palavras: a regra que muda no caso dele, já explicada no artigo, e o que fazemos.
- `venda.h`: um número ou fato do exemplo do próprio artigo, até 80 letras. `abre`: 25 a 75 palavras, com a perda medida, sem ameaça.
- `prazo`: só data de lei, edital ou contrato. Nada de promessa de resultado. "Nós", nunca "a gente". Só a triagem e a primeira reunião são sem custo.
- Medição no Google Analytics: evento `chamada`, com `method` (contato, agenda, simulador, material, caso) e `section` (caso, topico, meio, convite, lateral, topo, texto, fixo).

## Assuntos, seções e classificação
Árvore em `_dados/arvore.py` (editoria > tema > subassunto) e textos dos temas em `_dados/temas_site.py` e `_dados/temas_novos.py`. Regras para classificar artigo: `_dados/PROTOCOLO-TEMAS.md`. O `round11.py` monta `/temas/`, a página de cada tema e a de cada subassunto. Lista longa: pôr `data-mais="6"` no contêiner; o botão "Mostrar mais" sai de `assets/r11.js`.
