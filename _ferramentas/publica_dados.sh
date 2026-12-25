#!/usr/bin/env bash
# Publica no main os dados recém-coletados. Uso: bash _ferramentas/publica_dados.sh "mensagem do commit"
# As páginas são refeitas sobre o main mais novo, sem juntar HTML: se alguém publicou durante a coleta, não há conflito.
set -euo pipefail
novos=$(mktemp -d)
git ls-files -z --modified --others --exclude-standard dados | xargs -0 -r cp --parents -t "$novos"
if [ -z "$(ls -A "$novos")" ]; then echo "nada mudou"; exit 0; fi
git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
for i in 1 2 3 4 5; do
  git fetch -q --depth=1 origin main
  git reset -q --hard FETCH_HEAD
  cp -r "$novos"/. .
  python3 _ferramentas/indices.py . --dados
  git add dados indices-economicos/index.html oportunidades/index.html licitacoes-abertas/index.html
  if git diff --cached --quiet; then echo "nada mudou"; exit 0; fi
  git commit -qm "$1"
  if git push -q origin HEAD:main; then echo "publicado na tentativa $i"; exit 0; fi
  sleep 10
done
echo "não foi possível publicar"; exit 1
