from sentence_transformers import SentenceTransformer
import uuid

from .db import chroma_client

collection = chroma_client.get_or_create_collection("general")
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

def addChunkData(chunks, embeddings, metadata):
    try:
        metadata = metadata or {}
        doc_uuid = str(uuid.uuid4())
        metadatas = [
            {
                "doc_id": doc_uuid,
                "chunk_index": i,
                **metadata
            }
            for i in range(len(chunks))
        ]
        collection.add(
            documents=chunks,
            embeddings=embeddings,
            ids=[f"{doc_uuid}_{i}" for i in range(len(chunks))],
            metadatas=metadatas
        )
        print("Collection count after insert:", collection.count())
    except Exception as e:
        print(f"Unexpected Error Occurred: {e}")

def addEmbeddings(chunks, embeddings, metaData):
    metaData = metaData or {"country": "India", "type": "leave_policy"}
    addChunkData(chunks, embeddings, metaData)
