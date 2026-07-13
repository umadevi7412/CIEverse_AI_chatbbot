from langchain_community.vectorstores import FAISS

from app.rag.embedder import embeddings


def get_vector_store():
    return FAISS.load_local(
        "vectorstore",
        embeddings,
        allow_dangerous_deserialization=True
    )