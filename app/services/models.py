from functools import lru_cache
from langchain_aws import ChatBedrock, BedrockEmbeddings
from app.config.settings import BEDROCK_MODEL, BEDROCK_EMBEDDING_MODEL

@lru_cache(maxsize=1)
def get_llm():
    return ChatBedrock(model=BEDROCK_MODEL)

@lru_cache(maxsize=1)
def get_embeddings():
    return BedrockEmbeddings(model_id=BEDROCK_EMBEDDING_MODEL)
