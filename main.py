from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from pydantic import BaseModel
from sentence_transformers import SentenceTransformer

import httpx
import json
import re

from rag import addEmbeddings
from helpers import (
    chunkText,
    embedChunksWithOllama,
    embedTextWithOllama,
    constructRAGPrompt,
    constructRouterPrompt,
    callModel,
    constructToolPrompt,
    constructSynthesisPrompt,
    rule_based_router,
)
from rag import chroma_client, queryEmbeddings

# from services import router_llm, synthesis_llm

from tools import web_search

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

collection = chroma_client.get_or_create_collection("general")

app = FastAPI()

origins = [
    "http://localhost:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Define request body structure
class QuestionRequest(BaseModel):
    question: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ask")
async def ask_llm(request: QuestionRequest):
    try:
        print("Received question:", request.question)
        routerPrompt = constructRouterPrompt(request.question)

        # Router LLM (mistral)
        router_raw = await callModel(routerPrompt, {"temperature": 0})
        print("Router raw output:", router_raw)
        intent = router_raw.strip().lower()

        valid_intents = {"web_search", "code_analysis"}
        if intent not in valid_intents:
            intent = "direct_answer"

        # TOOL STEP
        tool_data = None

        if intent == "web_search":
            tool_data = await web_search(request.question)

        elif intent == "code_analysis":
            tool_data = "Static code analysis result..."

        print("Tool data:", tool_data)

        # BUILD FINAL PROMPT
        if tool_data:
            final_prompt = constructToolPrompt(tool_data, request.question)
        else:
            final_prompt = constructSynthesisPrompt(request.question)

        # CALL SYNTHESIS MODEL (mistral)
        response = await callModel(final_prompt, {"temperature": 0.2})

        return {"answer": response, "intent": intent}
    except Exception as e:
        print("Error in /ask endpoint:", e)
        return {"error": str(e)}


class EmbedRequest(BaseModel):
    text: str
    metaData: dict


@app.post("/add-embeddings")
async def embedToRag(request: EmbedRequest):
    try:
        if not request.text.strip():
            return {"error": "Empty text not allowed"}

        chunks = chunkText(request.text)

        vectors = await embedChunksWithOllama(chunks)
        # vectors = embedding_model.encode(chunks).tolist()

        if len(chunks) != len(vectors):
            raise ValueError("Embedding count mismatch")

        addEmbeddings(chunks, vectors, request.metaData)

        return {"status": "success", "chunks_indexed": len(chunks)}
    except Exception as e:
        return f"something went wrong {e}"
