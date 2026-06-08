import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from rag.normalizer import normalize_query
from rag.domain_dict import extract_sql_hints

queries = [
    "show me data from palii village for sharmas",
    "give me data of all sunaars in borkera",
]

for q in queries:
    print(f"Original: {q}")
    norm = normalize_query(q)
    print(f"Normalized: {norm}")
    hints = extract_sql_hints(norm)
    print(f"Hints: {hints}\n")
