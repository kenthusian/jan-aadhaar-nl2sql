import duckdb
from pathlib import Path
conn = duckdb.connect()
csv_path = Path(__file__).resolve().parents[1] / 'Dummy_Data_Set.csv'
query = f"SELECT COUNT(DISTINCT VILL_NAME_ENG) FROM read_csv_auto('{csv_path}')"
print("Distinct villages:", conn.execute(query).fetchone()[0])
