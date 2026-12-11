"""Exemplo 2: Busca ancorada em fonte oficial (sem alucinação) sobre súmulas e temas."""
import gzip
import json
import sys

termo = (sys.argv[1] if len(sys.argv) > 1 else "tributário").lower()
for path in ("amostra/stf-sumulas-vinculantes.jsonl.gz", "amostra/stj-temas-repetitivos.jsonl.gz"):
    hits = 0
    with gzip.open(path, "rt", encoding="utf-8") as fh:
        for line in fh:
            r = json.loads(line)
            if r.get("conteudo_status") != "tese" or r.get("cancelado") is True:
                continue
            txt = (
                (r.get("enunciado") or "") + " " + (r.get("questao") or "") + " " + " ".join(r.get("assuntos") or [])
            ).lower()
            if termo in txt:
                url = (r.get("fontes") or [{}])[0].get("url", "")
                print(f"[{r['id']}] {r['identificacao']} | {r['enunciado'][:160]}... | Fonte: {url}")
                hits += 1
                if hits >= 5:
                    break
