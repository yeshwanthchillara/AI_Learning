import httpx
import asyncio

OLLAMA_URL = "http://localhost:11434"

async def getEmbeddingWithOllama(text, client):
    response = await client.post(
        f"{OLLAMA_URL}/api/embeddings",
        json={
            "model": "nomic-embed-text",
            "prompt": text
        }
    )

    if response.status_code != 200:
        raise Exception(response.text)

    return response.json()["embedding"]


async def embedChunksWithOllama(chunks):
    async with httpx.AsyncClient(timeout=30.0) as client:
        tasks = [getEmbeddingWithOllama(chunk, client) for chunk in chunks]
        return await asyncio.gather(*tasks)


async def embedTextWithOllama(text):
    async with httpx.AsyncClient(timeout=30.0) as client:
        return await getEmbeddingWithOllama(text, client)