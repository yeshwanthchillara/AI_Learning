from langchain_community.llms import Ollama

router_llm = Ollama(
    model="phi3:mini",
    base_url="http://localhost:11434",
    temperature=0
)

synthesis_llm = Ollama(
    model="mistral:latest",
    base_url="http://localhost:11434",
    temperature=0.3 # Intent is to have more creative synthesis, hence higher temperature
)