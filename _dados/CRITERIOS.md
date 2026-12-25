# Negócios em Dados: critérios editoriais

Ritmo: um artigo por dia útil, alternando as 14 áreas. O texto vai para a revisão do Marcos antes de publicar. Programação em `programacao_estudos.json`.

| Item | Critério |
|---|---|
| Tamanho | 850 a 1.300 palavras no corpo, mais perguntas frequentes |
| Tema | Estudo acadêmico, dado de país ou cidade, conceito de economia ou fato histórico com fonte. Sempre termina em decisão de empresa brasileira |
| Fonte | Estudo original aberto e conferido. Resumo de terceiros só quando o original não abre, e a página diz isso |
| Ficha do estudo | Autores, base ou método, resultado e limite. Associação nunca vira causa |
| Conta em reais | Pelo menos um exemplo calculado e identificado como nosso |
| Brasil | O que muda pela lei brasileira, conferido na norma |
| Números e datas | Alíquota, prazo ou data que se repete no site entra em `fatos_legais.py`, com fonte e dia de conferir de novo. `qa_numeros.py` com 0 achados |
| Imagens | Capa, 1 ou 2 gráficos e, quando houver pessoa, lugar ou fato histórico, foto em domínio público ou licença livre com crédito |
| Contato | Convite no meio e no fim, ligado ao problema do texto; link para a área; mensagem de WhatsApp própria |
| Linguagem | Guia de voz. Profissional, sem chamar a seção de curiosidades. Sem travessão, sem fecho que repete |
| Revisão | Prova de dados, de-ai, unslop e voz da marca, uma leitura para cada |
| SEO | Título até 62 caracteres, descrição de 110 a 165, resposta curta no alto, 3 perguntas, 3 leituras ligadas |
| Idiomas | Português primeiro. Inglês e espanhol depois da aprovação |
| Publicação | Gerador `estudos.py`, QA com 0 achados, sitemap no mesmo commit. Busca: IndexNow automático e Search Console pela rotina diária |

## Como explicar (vale para artigos, páginas de setor e todo texto do site)

Pedido do Marcos, 25/12/2026: "sempre algo que você apresentaria para um professor, que iria corrigir esperando a explicação, o raciocínio, a conexão e a conclusão". A página-modelo é `/reforma-tributaria-por-setor/comercio-de-veiculos-usados/` (texto em `explicacao_setor.py`).

1. **A explicação abre com a pergunta e as premissas.** O leitor sabe o que será demonstrado, em que regime, com que alíquota e o que ficou fora da conta.
2. **A regra vem com o motivo.** Citar o artigo não basta: diga que problema a regra resolve e o que aconteceria sem ela.
3. **Cada número mostra a origem.** Base, alíquota, operação e resultado, na ordem. O resultado de uma etapa é o ponto de partida da seguinte.
4. **A premissa principal é testada.** Mude a que mais pesa (preço que não sobe, fornecedor do Simples, falta de documento), refaça a conta e explique por que o resultado mudou.
5. **As exceções dizem qual premissa deixou de valer.** O que não foi localizado na norma é dito com clareza.
6. **A conclusão responde à pergunta inicial** a partir do que foi demonstrado, sem dado novo, e só então vem a recomendação.
7. **Todo parágrafo tem começo, meio e fim:** a ideia, a explicação e a consequência, ligadas por conectivos. Item de lista e célula de texto seguem a mesma regra, em frase completa.

Não usar: frase telegráfica ("Um carro."), ameaça no lugar de explicação ("mais do que a margem", "sai caro", "o Fisco vai"), conclusão sem demonstração, adjetivo no lugar de número. O convite para contato vem depois da explicação e decorre dela.
