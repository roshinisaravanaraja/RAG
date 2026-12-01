from google import genai

from phase1.config import GEMINI_API_KEY, GEMINI_MODEL


client = genai.Client(
    api_key=GEMINI_API_KEY
)


def generate_answer(query, context):

    prompt = f"""
    You are an AI assistant.

    Answer the user's question based
    only on the provided context.

    Instructions:

    1. Use the retrieved information.
    2. Do not generate false information.
    3. If the answer is not available
       in the context, say information
       was not found.
    4. Explain in simple English.

    CONTEXT:

    {context}

    USER QUESTION:

    {query}

    ANSWER:
    """

    response = client.models.generate_content(

        model=GEMINI_MODEL,

        contents=prompt

    )

    return response.text