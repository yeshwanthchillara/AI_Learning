from .db import chroma_client
collection = chroma_client.get_or_create_collection("general")

def queryEmbeddings(queryVector, top_k=3):
    results = collection.query(
        query_embeddings=[queryVector],
        n_results=top_k,
        include=["documents", "distances", "metadatas"]
    )

    print("results:::", results)

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]

    return {
        "documents": documents,
        "metadatas": metadatas,
        "distances": distances,
        "count": len(documents)
    }