import shutil
from pathlib import Path
import chromadb
from config import CHROMA_DIR, CACHE_COLLECTION

CHROMA_DIR.mkdir(parents=True, exist_ok=True)
client = chromadb.PersistentClient(path=str(CHROMA_DIR))
emb_fn = chromadb.utils.embedding_functions.DefaultEmbeddingFunction()
collection = client.get_or_create_collection(name=CACHE_COLLECTION, embedding_function=emb_fn)
collection.count()

# Now simulate an external deletion (like what I did with client2)
client2 = chromadb.PersistentClient(path=str(CHROMA_DIR))
client2.delete_collection(CACHE_COLLECTION)

# Now, using the FIRST client (which simulates the FastAPI process)
try:
    collection.count()
except Exception as e:
    print("Caught error on count:", e)

print("Now trying to recreate with same client...")
try:
    # This is exactly what _get_collection does!
    new_client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    # new_client will be the same instance as client!
    new_collection = new_client.get_or_create_collection(name=CACHE_COLLECTION, embedding_function=emb_fn)
    print("Recreated:", new_collection.count())
except Exception as e:
    print("ERROR DURING RECREATE:", e)
    import traceback
    traceback.print_exc()
