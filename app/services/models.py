import os
from functools import lru_cache
from langchain_aws import ChatBedrock, BedrockEmbeddings
from app.config.settings import (
    BEDROCK_MODEL, BEDROCK_EMBEDDING_MODEL,
    GEMINI_API_KEY, GEMINI_LLM_MODEL, GEMINI_EMBEDDING_MODEL
)

def _set_gemini_key():
    if GEMINI_API_KEY:
        os.environ["GOOGLE_API_KEY"] = GEMINI_API_KEY

@lru_cache(maxsize=1)
def get_llm():
    try:
        llm = ChatBedrock(model=BEDROCK_MODEL)
        llm.invoke("ping")  # probe
        return llm
    except Exception:
        from langchain_google_genai import ChatGoogleGenerativeAI
        _set_gemini_key()
        return ChatGoogleGenerativeAI(model=GEMINI_LLM_MODEL)

@lru_cache(maxsize=1)
def get_embeddings():
    try:
        emb = BedrockEmbeddings(model_id=BEDROCK_EMBEDDING_MODEL)
        emb.embed_query("ping")  # probe
        return emb
    except Exception:
        from langchain_google_genai import GoogleGenerativeAIEmbeddings
        _set_gemini_key()
        return GoogleGenerativeAIEmbeddings(model=GEMINI_EMBEDDING_MODEL)
