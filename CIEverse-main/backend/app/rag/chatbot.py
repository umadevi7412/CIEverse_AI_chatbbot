import os
from langchain_ollama import ChatOllama
from app.rag.retriever import get_vector_store

# Load Prompt Files

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROMPTS_DIR = os.path.join(BASE_DIR, "..", "prompts")

with open(os.path.join(PROMPTS_DIR, "system_prompt.txt"), "r", encoding="utf-8") as f:
    system_prompt = f.read()

with open(os.path.join(PROMPTS_DIR, "rag_prompt.txt"), "r", encoding="utf-8") as f:
    rag_prompt = f.read()

# Load Ollama Model


model_name = os.getenv("OLLAMA_MODEL", "qwen2.5:latest")

llm = ChatOllama(
    model=model_name,
    temperature=0
)


# Load FAISS Vector Store

db = get_vector_store()

# Main Chat Function

def ask_question(question):

    question = question.strip()

    # Handle greetings directly
    greetings = [
        "hi",
        "hello",
        "hey",
        "good morning",
        "good afternoon",
        "good evening",
        "thanks",
        "thank you",
        "bye"
    ]

    if question.lower() in greetings:
        return llm.invoke(question).content

    # Retrieve documents with similarity scores
    results = db.similarity_search_with_score(question, k=3)

    # If no documents found, let Qwen answer
    if not results:
        return llm.invoke(question).content

    # Lower score = better match
    best_score = results[0][1]

    # If similarity is poor, use Qwen directly
    if best_score > 1.2:
        return llm.invoke(question).content

    # Build retrieved context
    context = "\n\n".join(
        [doc.page_content for doc, score in results]
    )

    # Build final prompt
    prompt = (
        system_prompt
        + "\n\n"
        + rag_prompt.format(
            context=context,
            question=question
        )
    )

    # Generate answer
    response = llm.invoke(prompt)

    return response.content