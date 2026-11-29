import os

EMBEDDING_PROVIDER = os.getenv("EMBEDDING_PROVIDER", "ollama")

EMBEDDING_MODEL = "nomic-embed-text"

FASTEMBED_MODEL = "BAAI/bge-small-en-v1.5"

LLM_MODEL = "openai/gpt-oss-20b"

TOP_K = 3

DISTANCE_THRESHOLD = 0.8