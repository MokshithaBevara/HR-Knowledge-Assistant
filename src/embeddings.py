import ollama
from functools import lru_cache
from fastembed import TextEmbedding

from src.config import (
    EMBEDDING_PROVIDER,
    EMBEDDING_MODEL,
    FASTEMBED_MODEL
)


@lru_cache(maxsize=1)
def get_fastembed_model():
    return TextEmbedding(model_name=FASTEMBED_MODEL)


def generate_embedding(text):

    try:
        if EMBEDDING_PROVIDER == "fastembed":
            model = get_fastembed_model()
            return next(model.embed([text])).tolist()

        response = ollama.embed(
            model=EMBEDDING_MODEL,
            input=text
        )

        return response["embeddings"][0]

    except Exception as error:
        raise RuntimeError(
            f"Unable to generate embeddings using {EMBEDDING_PROVIDER}."
        ) from error