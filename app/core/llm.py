import os
from dotenv import load_dotenv
from langchain_ollama import ChatOllama

load_dotenv()

MODEL_NAME = os.getenv("OPENROUTER_MODEL", "nvidia/nemotron-3.5-lightning:free")
OPENROUTER_BASE_URL = os.getenv(
    "OPENROUTER_BASE_URL",
    "https://openrouter.ai/api/v1/responses"
)
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

def get_llm():
    if not OPENROUTER_API_KEY:
        raise ValueError("OPENROUTER_API_KEY is missing from .env")

    return ChatOllama(
        model=MODEL_NAME,
        base_url=OPENROUTER_BASE_URL,
        client_kwargs={
            "headers": {
                "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                "Content-Type": "application/json",
            }
        },
        temperature=0,
        num_predict=1024,
    )
