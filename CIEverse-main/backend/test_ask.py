import sys
from app.rag.chatbot import ask_question

try:
    print("Sending query to Ollama RAG...")
    ans = ask_question("What is CIE?")
    print("SUCCESS!")
    print(ans)
except Exception as e:
    print("FAILED with error:", e)
