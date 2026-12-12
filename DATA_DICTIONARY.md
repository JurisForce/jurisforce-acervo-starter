# Dicionário de Dados — Acervo Jurídico Brasileiro

Todos os arquivos de dados são **JSON Lines comprimidos com gzip** (`.jsonl.gz`), codificados em UTF-8, com um registro JSON por linha. Campos vazios ou nulos são omitidos. Datas seguem o padrão **ISO 8601 (`AAAA-MM-DD`)** e nunca são inventadas quando ausentes na fonte.

## Identificadores JurisForce (`id`)

Cada registro possui um identificador estável de 20 caracteres com prefixo por entidade:

| Prefixo | Entidade | Schema formal | Localização |
|---|---|---|---|
| `jfp-` | Precedente qualificado | [precedente.schema.json](schemas/precedente.schema.json) | `precedentes/<segmento>/<tribunal>/<tipo>.jsonl.gz` |
| `jfe-` | Enunciado jurídico | [enunciado.schema.json](schemas/enunciado.schema.json) | `enunciados/<órgão>/<coleção>.jsonl.gz` |
| `jfa-` | Decisão administrativa | [decisao-administrativa.schema.json](schemas/decisao-administrativa.schema.json) | `decisoes-administrativas/<órgão>/<coleção>.jsonl.gz` |
| `jfn-` | Norma / legislação | [norma.schema.json](schemas/norma.schema.json) | `legislacao/<esfera>/.../*.jsonl.gz` |
| `jfd-` | Decisão judicial | [decisao-judicial.schema.json](schemas/decisao-judicial.schema.json) | GitHub Releases (`<segmento>__<TRIBUNAL>__<período>.jsonl.gz`) |
| `jft-` | Taxonomia oficial (TPU CNJ) | [taxonomia-tpu.schema.json](schemas/taxonomia-tpu.schema.json) | `taxonomias/CNJ/<tabela>.jsonl.gz` |

## Semântica de Qualidade (`conteudo_status`)

Para evitar que pipelines de RAG, busca ou jurimetria tratem registros de metadados ou notas de retificação como texto integral:

| Entidade | Valor de `conteudo_status` | Significado |
|---|---|---|
| Precedentes (`jfp`) | `tese` | Contém `enunciado` (tese firmada ou texto de súmula/OJ) |
| Precedentes (`jfp`) | `questao_apenas` | Contém `questao` submetida a julgamento, mas ainda sem tese firmada |
| Precedentes (`jfp`) | `metadado_apenas` | Registro oficial sem tese nem questão extraída (ex.: ações de controle concentrado apenas com metadados/paradigma) |
| Legislação (`jfn`) | `completo` | Contém o corpo integral da norma conforme a fonte (`versao_texto` indica se `compilada` ou `original`) |
| Legislação (`jfn`) | `retificacao_somente` | Texto curto de retificação/republicação na fonte upstream — **não** equivale ao texto consolidado completo |
| Legislação (`jfn`) | `metadado_apenas` | Metadados + ementa + link oficial (ex.: normas muito recentes do Senado ainda sem corpo textual) |
| Decisões (`jfd`) | `completo` | Contém `ementa` (com ou sem `trecho_inteiro_teor`) |
| Decisões (`jfd`) | `trecho_apenas` | Sem `ementa`, mas contém `trecho_inteiro_teor` |
| Decisões (`jfd`) | `metadado_apenas` | Apenas metadados processuais, sem texto de decisão |

## Campos Principais por Entidade

### 1. Precedentes (`jfp`)
- `tribunal`, `tipo`, `classe`, `orgao`, `numero`, `identificacao`: identificação canônica do precedente.
- `enunciado`, `questao`, `texto_complementar`: texto literal da fonte oficial (apenas HTML limpo).
- `situacao`, `cancelado`: estado vigente/cancelado (com normalização consistente entre `situacao` e `cancelado`).
- `data_afetacao`, `data_julgamento`, `data_publicacao`: datas oficiais em ISO 8601.
- `processos_paradigma`: lista de números de processos representativos/paradigma.
- `ramo`, `assuntos`: classificação temática derivada pela JurisForce (não é dado oficial da fonte).
- `fontes`: lista de origens oficiais com `nome` e `url`.

### 2. Enunciados (`jfe`) e Decisões Administrativas (`jfa`)
- `orgao`, `colecao`, `numero`, `titulo`, `enunciado`, `excerto`, `ementa`, `objeto`.
- `area`, `tema`, `subtema`, `colegiado`, `autor_da_tese`, `acordao_numero`, `acordao_ano`, `processo`, `fase`.
- `referencias_legais`, `indexacao`: arrays JSON de strings (normalizados a partir da fonte oficial).
- `vigente`, `revogada`, `paradigmatico`, `data_sessao`, `data_julgamento`, `data_abertura`.
- `fonte`: objeto `{nome, url}` apontando para a fonte oficial / dataset aberto.

### 3. Legislação (`jfn`)
- `esfera` (`federal`, `estadual`, `municipal`, `internacional`), `uf`, `municipio`, `codigo_ibge`, `orgao`.
- `tipo`, `tipo_na_fonte`, `numero`, `ano`, `data`, `data_publicacao`, `publicacao`, `titulo`, `ementa`.
- `situacao`, `revogada`, `versao_texto`, `conteudo_status`, `urn` (padrão LexML quando disponível), `texto`.
- `fonte`: origem oficial (`url_original` e referência de rastreabilidade).

### 4. Decisões Judiciais nos Releases (`jfd`)
- `tribunal`, `segmento`, `tipo` (`acordao`, `monocratica`, `decisao_colegiada`, etc.), `conteudo_status`.
- `orgao_julgador`, `relator`, `classe`, `assuntos`, `numero_processo`, `numero_processo_na_fonte`.
- `data_julgamento`, `data_publicacao`, `ementa`, `trecho_inteiro_teor`, `url_oficial`, `licenca_da_fonte`.
