import ollama

EMBED_MODEL = "nomic-embed-text"

def create_embedding(text):

    response = ollama.embed(
        model=EMBED_MODEL,
        input=text
    )

    return response["embeddings"][0]