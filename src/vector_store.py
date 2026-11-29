import chromadb

from src.embeddings import generate_embedding
from src.config import EMBEDDING_PROVIDER


def get_vector_store():

    try:
        db_path = (
            "./chroma_db_cloud"
            if EMBEDDING_PROVIDER == "fastembed"
            else "./chroma_db"
        )

        client = chromadb.PersistentClient(path=db_path)

        collection = client.get_or_create_collection(
            name="hr_documents"
        )

        return collection

    except Exception as error:
        raise RuntimeError(
            "Unable to connect to the ChromaDB vector store."
        ) from error


def add_documents(chunks):

    if not chunks:
        raise ValueError("No documents provided for indexing.")

    collection = get_vector_store()

    try:
        # Generate all embeddings before modifying the database
        embeddings = []

        for chunk in chunks:
            embedding = generate_embedding(chunk["content"])
            embeddings.append(embedding)

        # Remove previously indexed documents
        existing = collection.get()

        if existing["ids"]:
            collection.delete(ids=existing["ids"])

        # Store documents, embeddings, and metadata
        collection.add(
            ids=[f"chunk_{i}" for i in range(len(chunks))],
            documents=[chunk["content"] for chunk in chunks],
            embeddings=embeddings,
            metadatas=[
                {"section": chunk["section"]}
                for chunk in chunks
            ]
        )

        return collection

    except Exception as error:
        raise RuntimeError(
            "Failed to store documents in ChromaDB."
        ) from error