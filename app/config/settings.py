import os
from dotenv import load_dotenv

load_dotenv()

AWS_ACCESS_KEY_ID = os.getenv("AWS_ACCESS_KEY_ID")
AWS_SECRET_ACCESS_KEY = os.getenv("AWS_SECRET_ACCESS_KEY")
AWS_DEFAULT_REGION = os.getenv("AWS_DEFAULT_REGION", "ap-south-1")

BEDROCK_MODEL = "global.anthropic.claude-haiku-4-5-20251001-v1:0"
BEDROCK_EMBEDDING_MODEL = "amazon.titan-embed-text-v2:0"

# Gemini fallback
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_LLM_MODEL = "gemini-3-flash-preview"
GEMINI_EMBEDDING_MODEL = "models/gemini-embedding-001"

PDF_DOCS_FOLDER = os.getenv("PDF_DOCS_FOLDER", "pdf_docs")
