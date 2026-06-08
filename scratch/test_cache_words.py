import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from rag.cache import store, semantic_lookup

# Clear cache or just test new entries
store("give data of people with income under eight lakh", "SELECT * WHERE INCOME < 800000")
print("Lookup eight lakh:", semantic_lookup("give data of people with less than eight lakh income"))
print("Lookup four lakh:", semantic_lookup("give data of people with less than four lakh income"))
