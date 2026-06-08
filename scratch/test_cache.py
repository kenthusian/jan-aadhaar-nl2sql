import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from rag.cache import store, semantic_lookup

# Clear cache or just test new entries
store("give data of people with income under 8 lakh", "SELECT * WHERE INCOME < 800000")
print("Lookup 8 lakh:", semantic_lookup("give data of people with less than 8 lakh income"))
print("Lookup 4 lakh:", semantic_lookup("give data of people with less than 4 lakh income"))
