from src.vector_store import get_vector_store
from src.embeddings import generate_embedding
from src.config import TOP_K, DISTANCE_THRESHOLD, EMBEDDING_PROVIDER


def retrieve_documents(question):

    if not question or not question.strip():
        raise ValueError("Search question cannot be empty.")

    collection = get_vector_store()

    document_count = collection.count()

    if document_count == 0:
        return []

    try:
        query_embedding = generate_embedding(question)

        results = collection.query(
            query_embeddings=[query_embedding],
            n_results=min(TOP_K, document_count)
        )

        documents = results["documents"][0]
        metadatas = results["metadatas"][0]
        distances = results["distances"][0]

        retrieved_results = []

        for document, metadata, distance in zip(
            documents, metadatas, distances
        ):

            if (
                EMBEDDING_PROVIDER == "fastembed"
                or distance <= DISTANCE_THRESHOLD
            ):
                retrieved_results.append({
                    "content": document,
                    "section": metadata["section"],
                    "distance": distance
                })

        return retrieved_results

    except Exception as error:
        raise RuntimeError(
            "Unable to retrieve relevant documents from ChromaDB."
        ) from error