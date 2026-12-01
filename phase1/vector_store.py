import chromadb

from phase1.config import CHROMA_DB_PATH, COLLECTION_NAME
from phase1.embeddings import generate_embedding

client = chromadb.PersistentClient(path=CHROMA_DB_PATH)

collection = client.get_or_create_collection(
    name=COLLECTION_NAME
)

def store_chunks(chunks, filename):

    for i, chunk in enumerate(chunks):

        vector = generate_embedding(chunk)

        collection.add(
            ids=[f"{filename}_{i}"],
            documents=[chunk],
            embeddings=[vector],
            metadatas=[{
                "filename": filename,
                "chunk_number": i
            }]
        )

    return len(chunks)