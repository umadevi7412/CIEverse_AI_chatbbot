from langchain_community.vectorstores import FAISS

from app.rag.loader import load_json_files
from app.rag.chunker import split_documents
from app.rag.embedder import embeddings


def create_vector_store():
    print("Loading documents...")
    documents = load_json_files()

    print(f"Documents: {len(documents)}")

    chunks = split_documents(documents)

    print(f"Chunks: {len(chunks)}")

    print("Creating FAISS index...")

    vector_db = FAISS.from_documents(
        chunks,
        embeddings
    )

    print("Saving FAISS index...")

    vector_db.save_local("vectorstore")

    print("Done ✅")