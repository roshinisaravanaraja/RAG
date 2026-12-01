from phase1.config import CHUNK_SIZE, CHUNK_OVERLAP

def split_text(text):

    chunks = []
    start = 0

    while start < len(text):

        end = start + CHUNK_SIZE

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += CHUNK_SIZE - CHUNK_OVERLAP

    return chunks