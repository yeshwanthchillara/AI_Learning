import os
import chromadb

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PERSIST_PATH = os.path.join(BASE_DIR, "chroma_db")

client = chromadb.PersistentClient(path=PERSIST_PATH)

print("DB Persist Path (Test):", PERSIST_PATH)
print("Collections:", client.list_collections())

collection = client.get_collection("general")
print("Count:", collection.count())