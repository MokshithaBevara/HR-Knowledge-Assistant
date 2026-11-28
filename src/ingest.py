from src.document_loader import load_document
from src.text_splitter import split_text
from src.vector_store import add_documents


def ingest_handbook():

    try:
        print("Loading HR handbook...")

        text = load_document()

        print("Splitting handbook into chunks...")

        chunks = split_text(text)

        if not chunks:
            raise ValueError("No document chunks were generated.")

        print(f"Created {len(chunks)} chunks.")

        print("Generating embeddings and storing documents...")

        collection = add_documents(chunks)

        if collection.count() == 0:
            raise RuntimeError("No documents were stored in ChromaDB.")

        print("HR handbook successfully indexed!")
        print(f"Total indexed chunks: {collection.count()}")

    except Exception as error:
        print(f"\nIngestion failed: {error}")
        raise


if __name__ == "__main__":
    ingest_handbook()