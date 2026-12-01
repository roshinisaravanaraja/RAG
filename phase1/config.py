import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

EMBEDDING_MODEL = "gemini-embedding-001"
GEMINI_MODEL = "gemini-3.8-flash"

CHUNK_SIZE = 500
CHUNK_OVERLAP = 100

CHROMA_DB_PATH = "data/chroma_db"
COLLECTION_NAME = "rag_documents"