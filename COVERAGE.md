# Cobertura Real e Limitações Conhecidas (2026-12-11)

Este documento apresenta de forma transparente o que o **Acervo Jurídico Brasileiro** contém hoje, quais parcelas possuem texto integral/tese versus apenas metadados, e quais lacunas conhecidas ainda estão em expansão. Para leitura programática, use [catalog.json](catalog.json), [releases-index.json](releases-index.json) e [coverage_matrix.csv](coverage_matrix.csv).

## 1. Resumo Geral por Pilar

| Pilar | Registros | Observação honesta de cobertura |
|---|---:|---|
| Decisões judiciais (Releases) | 44.527.731 | 79 tribunais/órgãos em 1.599 assets (27.86 GiB); ver tabela por tribunal em `coverage_matrix.csv` |
| Legislação federal | 191.699 | Principais códigos e leis estruturantes (incl. CF/88, CC, CPC, CP, CPP, CLT, CTN, CDC, ECA, LGPD, Lei 14.133/2021 e LC 214/2025) compilados; maioria histórica em `versao_texto: original` |
| Legislação estadual | 698.420 | 27 UFs presentes, porém **PR (8)** e **RJ (1.335)** têm cobertura parcial na fonte |
| Legislação municipal | 38.623 | 911 de 5.570 municípios brasileiros; cobertura concentrada em municípios com SAPL público |
| Atos de órgãos federais | 272.669 | 90 órgãos/agências; RFB normalizada em 28 tipos de ato |
| Tratados internacionais | 1.720 | OIT, bitributação, direitos humanos e decretos promulgatórios federais (Mercosul, cooperação jurídica, comércio, clima e demais convenções) |
| Enunciados | 29.475 | CJF, ENFAM, TCU, **FONAJE** (Cíveis, Criminais e Fazenda Pública) e **PGFN** (Lei 14.133/21 e 8.666/93), saneados com arrays JSON reais e URL oficial |
| Precedentes qualificados | 17.325 | **15.733** com tese/enunciado, **1.535** apenas com questão jurídica e **57** apenas metadados (inclui STF Controle Concentrado enriquecido + Súmulas **CARF**, **AGU**, **TCDF**, **PGDF** e **CFOAB**) |
| Decisões administrativas | 595 | CVM (PAS); grandes volumes administrativos (CARF, TIT-SP, CVM, CADE) ficam nos Releases sob `orgaos-administrativos` |
| Taxonomias oficiais (TPU CNJ) | 8.844 | Classes, Assuntos, Movimentos e Documentos oficiais do CNJ com hierarquia reconstruída (`taxonomias/CNJ/`) |

## 2. Limitações Conhecidas e Fontes Bloqueadas (Transparência para Pesquisa, Jurimetria e IA)

1. **Cobertura desigual entre tribunais nas decisões (Releases):** a Justiça Eleitoral (TSE/TREs), parte dos TRTs (13 tribunais com 24–50 registros), TJRN, TJMSP e 25 TCEs estaduais ainda têm cobertura ausente ou inicial. Não trate a contagem do acervo como denominador oficial do Poder Judiciário sem consultar `coverage_matrix.csv`.
2. **Fontes oficialmente bloqueadas por WAF/403/401 (não contornamos barreiras técnicas):** Súmulas do TSE (`tse.jus.br`, HTTP 403), Regimento Interno do STF (`stf.jus.br`, HTTP 403) e do STJ/BDJur (`bdjur.stj.jus.br`, HTTP 403), API MRE Concórdia (`aplicacao.itamaraty.gov.br`, HTTP 401 — mitigada parcialmente pelos 1.559 decretos promulgatórios federais já presentes no acervo), além dos portais de decisões de TJSC/TJRS/TJTO/TSE/TREs sob anti-bot.
3. **Legislação estadual PR/RJ e municipal:** 27 UFs estão presentes, mas PR e RJ ainda dependem de portais estaduais legados com paginação restrita; na esfera municipal, São Paulo (Capital) foi reforçada com suas leis estruturantes (Lei Orgânica, ISS, Plano Diretor, Zoneamento, Obras e leis recentes), mas o total municipal ainda cobre uma fração dos 5.570 municípios.
4. **Registros `metadado_apenas` e `retificacao_somente`:** use o campo `conteudo_status` (ver [DATA_DICTIONARY.md](DATA_DICTIONARY.md)) para filtrar registros com texto completo em pipelines de RAG.
5. **Decisões de 1º grau:** varas, comarcas e juizados de 1º grau não entram nas decisões judiciais; turmas recursais de 2º grau dos juizados estão incluídas.
6. **Licença e uso comercial:** este acervo é disponibilizado em **acesso aberto não comercial (`CC BY-NC 4.0`)** — não é licença open-source OSI irrestrita para fins comerciais. Para uso comercial, consulte [jurisforce.com.br/contato](https://jurisforce.com.br/contato).

## 3. Top 20 Tribunais em Decisões (Releases)

| Tribunal | Segmento | Registros | Período | Sem data |
|---|---|---:|---|---:|
| TST | `tribunais-superiores` | 9.189.676 | 1994–2026 | 20 |
| TJPR | `justica-estadual` | 5.485.052 | 2004–2026 | 0 |
| STJ | `tribunais-superiores` | 5.165.091 | 1989–2026 | 2 |
| TRF4 | `justica-federal` | 2.428.756 | 2021–2026 | 0 |
| TJDFT | `justica-estadual` | 2.257.987 | 1989–2026 | 0 |
| TJBA | `justica-estadual` | 1.970.651 | 2008–2026 | 0 |
| TJMS | `justica-estadual` | 1.658.684 | 2001–2026 | 0 |
| TRF3 | `justica-federal` | 1.632.277 | 1953–2026 | 312 |
| TRF1 | `justica-federal` | 1.473.392 | 1981–2026 | 2.558 |
| TRF2 | `justica-federal` | 1.236.733 | 2018–2026 | 0 |
| TJPE | `justica-estadual` | 1.165.438 | 1979–2026 | 0 |
| STF | `tribunais-superiores` | 991.967 | 1971–2026 | 736 |
| TRF5 | `justica-federal` | 962.199 | 2005–2026 | 0 |
| TJES | `justica-estadual` | 789.953 | 1994–2026 | 261.226 |
| TJAL | `justica-estadual` | 740.933 | 2005–2026 | 0 |
| TJRO | `justica-estadual` | 676.152 | 2016–2026 | 0 |
| TJMT | `justica-estadual` | 629.291 | 2015–2026 | 0 |
| TJCE | `justica-estadual` | 628.181 | 2011–2026 | 0 |
| TJSP | `justica-estadual` | 620.492 | 2014–2026 | 0 |
| TCU | `tribunais-de-contas` | 612.827 | 1991–2026 | 745 |
