# JurisForce Legal Benchmark BR (Especificação v0.1)

Benchmark aberto para avaliar **IAs jurídicas, sistemas de RAG e pipelines de jurimetria** sobre fontes oficiais brasileiras do [Acervo Jurídico Brasileiro](https://github.com/JurisForce/acervo-juridico-brasileiro).

## Como funciona

Cada tarefa do benchmark é um objeto JSONL em `tasks_sample.jsonl` ancorado em **IDs reais (`jfp-`, `jfe-`, `jfn-`, `jfd-`) e fontes oficiais verificáveis**, dividido em 3 trilhas:

1. **Trilha A — Citação & Vigência (Advocacia):** dado um caso/pergunta jurídica, recuperar a norma vigente exata (ou súmula/tema vinculante), rejeitando súmulas canceladas e normas revogadas.
   - *Métricas:* Precisão da citação oficial (`Exact ID Match`), `Hallucination Rate = 0%`, detecção de revogação/cancelamento.
2. **Trilha B — Recuperação Jurídica (RAG / IR):** dada uma consulta em linguagem natural, ranquear os documentos oficiais relevantes (estilo BEIR/qrels).
   - *Métricas:* `Recall@10`, `MRR@10`, `nDCG@10`.
3. **Trilha C — Jurimetria Reproduzível (Dados):** dada uma pergunta quantitativa com snapshot fixo (ex.: contagem de temas repetitivos vigentes por tribunal ou distribuição por ano), reproduzir o número exato via DuckDB/SQL sem confundir amostra com universo oficial.
   - *Métricas:* Exatidão numérica + declaração correta de denominador/limitações.

Veja exemplos iniciais verificados em [tasks_sample.jsonl](tasks_sample.jsonl).
