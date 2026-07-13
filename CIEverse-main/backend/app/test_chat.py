from app.rag.chatbot import ask_question

question = input("Ask: ")

answer = ask_question(question)

print("\nAnswer:\n")
print(answer)