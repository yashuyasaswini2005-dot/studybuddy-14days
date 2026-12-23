
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()

def get_llm():
    provider = os.getenv("LLM_PROVIDER", "groq").lower()

    if provider == "groq":
        return ChatGroq(
            model=os.getenv(
                "GROQ_MODEL_LARGE",
                "llama-3.3-70b-versatile"
            ),
            temperature=0
        )

    elif provider == "ollama":
        return ChatOllama(
            model=os.getenv("OLLAMA_MODEL", "llama3.2"),
            temperature=0
        )

    else:
        raise ValueError(
            "Invalid LLM_PROVIDER. Choose groq or ollama."
        )
