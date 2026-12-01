import chromadb

from phase1.config import CHROMA_DB_PATH, COLLECTION_NAME
from phase1.embeddings import generate_embedding


# Connect to Phase 1 Vector Database

client = chromadb.PersistentClient(
    path=CHROMA_DB_PATH
)

collection = client.get_or_create_collection(
    name=COLLECTION_NAME
)


# Retrieve Relevant Documents

def retrieve_documents(query, top_k=5):

    # Step 1: Generate query embedding

    query_vector = generate_embedding(query)

    # Step 2: Check database

    total_documents = collection.count()

    if total_documents == 0:
        return []

    # Step 3: Similarity Search

    results = collection.query(

        query_embeddings=[query_vector],

        n_results=min(top_k, total_documents),

        include=[
            "documents",
            "metadatas",
            "distances"
        ]

    )

    # Step 4: Retrieve chunks

    retrieved_chunks = []

    for document, metadata, distance in zip(

        results["documents"][0],

        results["metadatas"][0],

        results["distances"][0]

    ):

        retrieved_chunks.append({

            "text": document,

            "metadata": metadata,

            "distance": distance

        })

    return retrieved_chunks