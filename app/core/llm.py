import os
from dotenv import load_dotenv
from langchain_openrouter import ChatOpenRouter
import requests

load_dotenv()

MODEL_NAME = os.getenv("OPENROUTER_MODEL", "nemotron-3.5-super-vl:free")
OPENROUTER_BASE_URL = os.getenv(
    "OPENROUTER_BASE_URL",
    "https://openrouter.ai/api/v1/responses"
)
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

def get_llm():
    api_key = os.getenv("OPENROUTER_API_KEY")

    model_name = os.getenv(
        "OPENROUTER_MODEL",
        "nemotron-3.5-super-vl:free"
    )

    if not api_key:
        raise ValueError("OPENROUTER_API_KEY is missing from .env")

    return ChatOpenRouter(
        model=model_name,
        api_key=api_key,
        temperature=0,
        max_tokens=10240,
        max_retries=2,
        app_title="AI Research Agent"
    )
