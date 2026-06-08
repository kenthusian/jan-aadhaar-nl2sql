import duckdb
import os
import json

def extract_castes():
    conn = duckdb.connect()
    
    # Try parquet first
    parquet_path = 'data/aadhaar/**/*.parquet'
    query = f"SELECT DISTINCT CASTE FROM read_parquet('{parquet_path}') WHERE CASTE IS NOT NULL"
    
    try:
        df = conn.execute(query).df()
    except Exception as e:
        print("Falling back to CSV:", e)
        query = "SELECT DISTINCT CASTE FROM read_csv_auto('Dummy_Data_Set.csv') WHERE CASTE IS NOT NULL"
        df = conn.execute(query).df()
        
    castes = df['CASTE'].tolist()
    print(f"Total distinct castes: {len(castes)}")
    
    with open('scratch/distinct_castes.json', 'w', encoding='utf-8') as f:
        json.dump(castes, f, ensure_ascii=False, indent=2)
        
if __name__ == '__main__':
    extract_castes()
