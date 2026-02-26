import os
import chromadb
from chromadb.config import Settings

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PERSIST_PATH = os.path.join(BASE_DIR, "chroma_db")

print("DB Persist Path (API):", PERSIST_PATH)

chroma_client = chromadb.PersistentClient(
    path=PERSIST_PATH
)