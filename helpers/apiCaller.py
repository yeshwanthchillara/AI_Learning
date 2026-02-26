import httpx
import time


async def callModel(prompt: str, options: dict):
    start = time.time()
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "mistral:latest",
                "prompt": prompt,
                "stream": False,
                "options": options,
            },
        )
    print(f"Raw response from model mistral:latest:", response.json()["response"])
    return response.json()["response"]
