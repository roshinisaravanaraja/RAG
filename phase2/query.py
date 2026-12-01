from phase2.retriever import retrieve_documents
from phase2.generator import generate_answer


def process_query(user_query):

    print("\nSearching vector database...")

    # STEP 1: Retrieve relevant documents
    retrieved_chunks = retrieve_documents(user_query)

    if not retrieved_chunks:
        return {
            "answer": "No relevant information found.",
            "sources": []
        }

    # STEP 2: Prepare context
    context = ""

    for i, chunk in enumerate(retrieved_chunks, start=1):

        context += f"\nChunk {i}:\n"
        context += chunk["text"]

    # STEP 3: Generate answer
    print("Generating answer using Gemini...")

    answer = generate_answer(user_query, context)

    # STEP 4: Collect sources
    sources = []

    for chunk in retrieved_chunks:
        sources.append(chunk["metadata"])

    return {
        "answer": answer,
        "sources": sources
    }