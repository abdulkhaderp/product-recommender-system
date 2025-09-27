import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
try:
    from langchain_mistralai import ChatMistralAI
except Exception:  # optional dependency
    ChatMistralAI = None

# Ensure environment variables are loaded when imported
load_dotenv()

def get_llm():
    """Return a LangChain-compatible chat LLM.

    Prefers Mistral when MISTRAL_API_KEY is set; otherwise falls back to OpenAI.
    Configurable via environment variables:
    - MISTRAL_API_KEY, MISTRAL_MODEL, MISTRAL_TEMPERATURE
    - OPENAI_API_KEY, OPENAI_MODEL, OPENAI_TEMPERATURE
    """
    temperature = float(os.getenv("OPENAI_TEMPERATURE", os.getenv("MISTRAL_TEMPERATURE", "0.7")))

    mistral_key = os.getenv("MISTRAL_API_KEY")
    if mistral_key:
        if ChatMistralAI is None:
            raise RuntimeError(
                "langchain-mistralai is not installed. Install with: pip install langchain-mistralai mistralai"
            )
        model = os.getenv("MISTRAL_MODEL", "mistral-large-latest")
        return ChatMistralAI(api_key=mistral_key, model=model, temperature=temperature)

    # Fallback to OpenAI
    openai_key = os.getenv("OPENAI_API_KEY")
    if not openai_key:
        raise RuntimeError("No API key found. Set MISTRAL_API_KEY or OPENAI_API_KEY in .env")
    model = os.getenv("OPENAI_MODEL", "gpt-4o")
    return ChatOpenAI(model=model, temperature=temperature, openai_api_key=openai_key)
