
import os
from dotenv import load_dotenv
from langchain_ollama import ChatOllama

load_dotenv()

MODEL_NAME = os.getenv("OLLAMA_MODEL", "qwen2.5:1.5b")
OLLAMA_BASE_URL = os.getenv(
    "OLLAMA_BASE_URL",
    "http://localhost:11434"
)

llm = ChatOllama(
    model=MODEL_NAME,
    base_url=OLLAMA_BASE_URL,
    temperature=0,
    num_predict=250,
    num_ctx=2048
)


def get_langfuse_handler():
    public_key = os.getenv("LANGFUSE_PUBLIC_KEY")
    secret_key = os.getenv("LANGFUSE_SECRET_KEY")
    base_url = os.getenv("LANGFUSE_BASE_URL")

    if not all([public_key, secret_key, base_url]):
        print("Langfuse keys missing. Tracing disabled.")
        return None

    try:
        from langfuse.langchain import CallbackHandler

        handler = CallbackHandler()
        print("Langfuse tracing initialized successfully.")
        return handler

    except Exception as error:
        print(f"Langfuse initialization failed: {error}")
        return None
