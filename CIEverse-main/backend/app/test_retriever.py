from app.rag.retriever import get_vector_store

db = get_vector_store()

query = "What is CIE?"

results = db.similarity_search(query, k=3)

for i, doc in enumerate(results, 1):
    print(f"\n----- Result {i} -----")
    print(doc.page_content)