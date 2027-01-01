# Protocolo de classificação dos artigos

Vale para todo artigo em `_dados/novos/`. O gerador confere: com data de publicação a partir de 06/01/2027, artigo sem `OUTROS_TEMAS` ou `SUBTEMA` para a geração. Nome fora da lista, repetido ou em excesso para em qualquer data.

## Os campos

```python
TEMA = "contratos"                          # um só: a seção onde o artigo mora
OUTROS_TEMAS = ["processos-e-cobranca"]     # de zero a dois; [] quando não houver
SUBTEMA = "multa-rescisao-e-reajuste"       # um só, da lista do TEMA principal
AREA = "contratos-empresariais"             # serviço do escritório que resolve o problema (sem mudança)
```

## Como escolher

1. **TEMA**: qual pergunta o leitor digitou no buscador? O tema é o assunto dessa pergunta, e não o da lei citada. Demissão com multa de FGTS é `equipe-e-trabalho`; parcelar FGTS atrasado é `caixa-credito-e-dividas`.
2. **OUTROS_TEMAS**: só entra o tema que tem uma parte inteira do artigo (um subtítulo) dedicada a ele. Citação de passagem não conta. Coloque primeiro o mais forte.
3. **SUBTEMA**: escolha pela pergunta do título. Na dúvida entre dois, fica o que tem mais artigos parecidos.
4. Artigo sobre um setor (rural, comércio exterior, saúde, ensino) tem o setor como TEMA quando só interessa a ele. Se serve a qualquer empresa, o setor não entra.
5. Tema ou subtema novo não se cria no arquivo do artigo. Se nada da lista servir, use o mais próximo e avise na entrega.

## O que cada campo muda no site

| Campo | Efeito |
|---|---|
| TEMA | Trilha no alto do artigo (Início › Artigos › Tema), página da seção e barra lateral |
| OUTROS_TEMAS | O artigo aparece também nessas seções, depois dos que são próprios delas, e uma das três leituras sugeridas vem do primeiro da lista |
| SUBTEMA | Página do subassunto, criada quando ele chega a quatro artigos, e prioridade nas leituras sugeridas |

O endereço do artigo continua `/artigos/<slug>/` e não muda se a classificação mudar. Tema novo ganha página com três artigos (Pessoas, com um). Até lá, o artigo aparece no tema mais próximo, sem nada a fazer.

## Seção Pessoas (grandes empresários)

```python
TEMA = "grandes-empresarios"
OUTROS_TEMAS = ["socios-e-sucessao"]        # o tema da principal lição do texto
SUBTEMA = "brasileiros"                     # ou "estrangeiros"
AREA = "societario-e-governanca"            # ou a área da principal lição
```

Em `ARTIGO`, o `chip` é `("consult", "Pessoas")`. O texto cobre contexto histórico, começo comercial, negociações, economia da época, grandes negócios e iniciativas e crescimento, com ao menos um gráfico, e segue a skill `revisao-academica-soleo` como os demais. O slug começa pelo nome da pessoa (`silvio-santos-...`). O item Pessoas aparece no menu sozinho quando o primeiro texto entra.

## Lista fechada

### Impostos

| TEMA | Nome na página | SUBTEMA |
|---|---|---|
| `reforma-tributaria-2027` | Reforma Tributária em 2027 | `setores-e-casos`, `datas-e-aliquotas` |
| `credito-e-nota-fiscal` | Crédito tributário e nota fiscal | `nota-fiscal`, `credito-de-imposto`, `fiscalizacao-e-defesa`, `icms-iss-e-outros` |
| `simples-nacional-e-regimes` | Simples Nacional e regime tributário | `simples-e-mei`, `lucro-presumido-e-real`, `planejamento` |

### Dinheiro da empresa

| TEMA | Nome na página | SUBTEMA |
|---|---|---|
| `preco-e-margem` | Preço, margem e lucro | `formar-preco`, `lucro-e-metas` |
| `caixa-credito-e-dividas` | Caixa, crédito e dívidas | `recuperacao-e-crise`, `divida-de-tributos`, `garantias-e-aval`, `banco-e-credito`, `caixa-e-negociacao` |
| `contabilidade-e-resultados` | Contabilidade e resultados | `balanco-e-demonstracoes`, `custos-e-estoque`, `caixa-e-controles`, `contador-e-auditoria`, `lucro-e-retirada` |

### Contratos e clientes

| TEMA | Nome na página | SUBTEMA |
|---|---|---|
| `contratos` | Contratos com clientes e fornecedores | `multa-rescisao-e-reajuste`, `validade-e-assinatura`, `clausulas`, `concorrencia`, `comercio-eletronico`, `tecnologia-e-marketing`, `fornecimento-e-representacao` |
| `clientes-e-responsabilidade` | Clientes, consumidor e responsabilidade | `troca-garantia-e-entrega`, `propaganda-preco-e-cobranca`, `seguros`, `acidentes-e-indenizacao` |
| `processos-e-cobranca` | Cobrança, acordos e processos | `arbitragem-e-acordo`, `cobrar-na-justica`, `defender-a-empresa` |
| `licitacoes` | Licitações e contratos públicos | `participar-e-vencer`, `contrato-com-o-governo` |

### Sócios e patrimônio

| TEMA | Nome na página | SUBTEMA |
|---|---|---|
| `socios-e-sucessao` | Sócios, holding e sucessão | `holding`, `heranca-e-doacao`, `compra-venda-e-investidor`, `lucros-e-pro-labore`, `entrada-e-saida-de-socio`, `contrato-social-e-administracao` |
| `imoveis` | Imóveis: aluguel, venda e construção | `aluguel-comercial`, `obra-e-incorporacao`, `condominio`, `compra-venda-e-registro` |
| `marca-software-e-dados` | Marca, software e dados | `dados-e-lgpd`, `conduta-e-integridade`, `ia-e-software`, `direito-autoral-e-patente`, `registro-de-marca` |

### Equipe e gestão

| TEMA | Nome na página | SUBTEMA |
|---|---|---|
| `equipe-e-trabalho` | Equipe e relações de trabalho | `demissao`, `jornada-e-ferias`, `saude-e-seguranca`, `salario-e-beneficios`, `contratar`, `processos-e-sindicato`, `ia-e-tecnologia-no-trabalho`, `lideranca-e-conduta` |
| `abrir-e-organizar` | Abrir, organizar e gerir a empresa | `projetos`, `abrir-e-encerrar`, `processos-e-gestao` |

### Setores

| TEMA | Nome na página | SUBTEMA |
|---|---|---|
| `prestadores-de-servicos` | Prestadores de serviços | não tem (omitir) |
| `campo-e-agronegocio` | Campo e agronegócio | `terra-e-contratos`, `credito-e-safra`, `impostos-e-nota-no-campo`, `familia-e-equipe-no-campo` |
| `comercio-exterior` | Comércio exterior | `porto-e-frete`, `importar`, `exportar-e-receber` |
| `setores-regulados` | Saúde, ensino, transporte e outros setores com regra própria | `saude`, `ensino`, `transporte`, `ambiente-e-energia`, `associacoes`, `turismo-e-eventos` |

### Dados, economia e pessoas

| TEMA | Nome na página | SUBTEMA |
|---|---|---|
| `economia-e-comportamento` | Economia e comportamento | `como-o-cliente-decide`, `como-a-empresa-decide`, `economia-e-numeros` |
| `grandes-empresarios` | Pessoas: grandes empresários | `brasileiros`, `estrangeiros` |

Fonte da lista: `_dados/arvore.py`. Quem mudar a árvore atualiza esta página no mesmo PR.
