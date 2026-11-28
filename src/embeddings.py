import ollama
from src.config import EMBEDDING_MODEL


def generate_embedding(text):

    try:
        response = ollama.embed(
            model=EMBEDDING_MODEL,
            input=text
        )

        return response["embeddings"][0]

    except Exception as error:
        print(f"Embedding generation error: {error}")

        raise RuntimeError(
            "Unable to generate embeddings. "
            "Please ensure Ollama is running and "
            f"the model '{EMBEDDING_MODEL}' is installed."
        ) from error