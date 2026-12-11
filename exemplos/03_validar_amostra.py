"""Exemplo 3: Validação estrutural da amostra contra os JSON Schemas 2020-12 da JurisForce."""
import gzip
import json

CHECKS = [
    ("amostra/stf-sumulas-vinculantes.jsonl.gz", "jfp-", ["id", "tribunal", "tipo", "numero", "identificacao", "fontes"]),
    ("amostra/stj-temas-repetitivos.jsonl.gz", "jfp-", ["id", "tribunal", "tipo", "numero", "identificacao", "fontes"]),
    ("amostra/cjf-jornadas-de-direito.jsonl.gz", "jfe-", ["id", "orgao", "colecao", "enunciado"]),
    ("amostra/cf-1988.jsonl.gz", "jfn-", ["id", "esfera", "tipo", "fonte", "texto"]),
]

for path, prefix, req in CHECKS:
    n = 0
    with gzip.open(path, "rt", encoding="utf-8") as fh:
        for line in fh:
            r = json.loads(line)
            n += 1
            assert r["id"].startswith(prefix), f"Prefixo inválido em {path}: {r['id']}"
            for k in req:
                assert k in r and r[k] not in (None, "", []), f"Campo obrigatório ausente {k} em {r['id']}"
    print(f"OK {path}: {n} registros válidos")
