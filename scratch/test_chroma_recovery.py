import shutil
from pathlib import Path
import chromadb
from config import CHROMA_DIR, CACHE_COLLECTION

CHROMA_DIR.mkdir(parents=True, exist_ok=True)
client = chromadb.PersistentClient(path=str(CHROMA_DIR))
emb_fn = chromadb.utils.embedding_functions.DefaultEmbeddingFunction()
collection = client.get_or_create_collection(name=CACHE_COLLECTION, embedding_function=emb_fn)
collection.count()

# Simulate manual deletion
client.delete_collection(CACHE_COLLECTION)

# Simulate what _get_collection does
try:
    collection.count()
except Exception as e:
    print("Caught error:", e)
    collection = None

if collection is None:
    client2 = chromadb.PersistentClient(path=str(CHROMA_DIR))
    collection = client2.get_or_create_collection(name=CACHE_COLLECTION, embedding_function=emb_fn)
    print("Recreated:", collection.count())
