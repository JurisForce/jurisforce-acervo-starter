"""Exemplo 1: Análise rápida com DuckDB sobre o Acervo Jurídico Brasileiro (JurisForce).
Requer: pip install duckdb
"""
import duckdb

con = duckdb.connect()
print("=== Precedentes na amostra por tipo e status ===")
print(con.sql("""
    SELECT tribunal, tipo, conteudo_status, COUNT(*) AS total
    FROM read_json_auto('amostra/st*.jsonl.gz', union_by_name=true)
    GROUP BY 1, 2, 3
    ORDER BY total DESC
""").fetchall())

print("\n=== Top 10 tribunais nos Releases (via releases-index.json) ===")
print(con.sql("""
    SELECT a.tribunal, a.segmento, SUM(a.registros) AS decisoes, COUNT(*) AS arquivos
    FROM (SELECT unnest(assets) AS a FROM read_json_auto('releases-index.json'))
    GROUP BY 1, 2
    ORDER BY decisoes DESC
    LIMIT 10
""").fetchall())
