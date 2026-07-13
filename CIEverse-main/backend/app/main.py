import os
from typing import Any
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from app.features import (
    autocomplete,
    clear_chat_sessions,
    detect_location,
    get_chat_sessions,
    get_config,
    list_locations,
    related_questions,
    save_chat_session,
    update_chat_session,
)
from app.rag.loader import load_json_files

app = FastAPI(title="CIEverse API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    question: str


class ApiChatRequest(BaseModel):
    message: str


class RelatedQuestionRequest(BaseModel):
    question: str
    answer: str = ""


class ChatHistoryRequest(BaseModel):
    title: str = ""
    messages: list[dict[str, Any]]


@app.get("/")
def home():
    index_path = os.path.join(frontend_path, "index.html")
    if os.path.exists(index_path):
        return FileResponse(index_path)

    data = load_json_files()
    return {"app": "CIEverse", "status": "ready", "total_json_files": len(data)}


@app.get("/ui/config")
def ui_config():
    return get_config()


@app.get("/autocomplete")
def autocomplete_endpoint(q: str, limit: int = 6):
    return {"suggestions": autocomplete(q, limit)}


@app.get("/api/search")
def api_search_endpoint(q: str, limit: int = 6):
    return {"suggestions": autocomplete(q, limit)}


@app.post("/related-questions")
def related_questions_endpoint(payload: RelatedQuestionRequest):
    return {"related_questions": related_questions(payload.question, payload.answer)}


@app.get("/locations")
def locations_endpoint(q: str = ""):
    return {"locations": list_locations(q)}


@app.post("/navigation")
def navigation_endpoint(payload: ChatRequest):
    return {"navigation_card": detect_location(payload.question)}


@app.post("/chat")
def chat(payload: ChatRequest):
    return _answer_question(payload.question)


@app.post("/api/chat")
def api_chat(payload: ApiChatRequest):
    result = _answer_question(payload.message)
    return {
        "response": result["answer"],
        "related_questions": result["related_questions"],
        "navigation": _navigation_for_frontend(result["navigation_card"]),
    }


@app.get("/chat-history")
def chat_history():
    return {"sessions": get_chat_sessions()}


@app.post("/chat-history")
def create_chat_history(payload: ChatHistoryRequest):
    return save_chat_session(payload.title, payload.messages)


@app.put("/chat-history/{session_id}")
def replace_chat_history(session_id: str, payload: ChatHistoryRequest):
    session = update_chat_session(session_id, payload.title, payload.messages)
    if not session:
        raise HTTPException(status_code=404, detail="Chat session not found")
    return session


@app.delete("/chat-history", status_code=204)
def delete_chat_history():
    clear_chat_sessions()


def _answer_question(raw_question: str):
    question = raw_question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="Question is required")

    answer = _rag_answer(question)
    return {
        "answer": answer,
        "related_questions": related_questions(question, answer),
        "navigation_card": detect_location(question),
    }


def _rag_answer(question: str) -> str:
    from app.rag.chatbot import ask_question
    from app.rag.retriever import get_vector_store

    try:
        return ask_question(question)
    except Exception as e:
        print(f"Ollama RAG failed: {e}. Falling back to similarity search.")
        try:
            db = get_vector_store()
            docs = db.similarity_search(question, k=2)
            if not docs:
                return "I couldn't find this information in the CIE knowledge base."

            response_text = docs[0].page_content
            if "Question:" in response_text and "Answer:" in response_text:
                response_text = response_text.split("Answer:", 1)[1].strip()
            return response_text
        except Exception as inner_e:
            print(f"Fallback FAISS retrieval failed: {inner_e}")
            return "I couldn't retrieve information because the local database search failed. Please make sure the FAISS vector database is loaded."


def _navigation_for_frontend(card: dict[str, Any] | None):
    if not card:
        return None

    return {
        "name": card["building_name"],
        "building_name": card["building_name"],
        "address": card["address"],
        "landmark": card["landmark"],
        "maps_url": card["maps_url"],
        "embed_url": card["embed_url"],
        "coordinates": _location_coordinates(card.get("key", "")),
    }


def _location_coordinates(location_key: str):
    coordinates = {
        "cie-building": [17.4455, 78.3498],
        "library": [17.4450, 78.3492],
        "hostel": [17.4471, 78.3485],
        "parking": [17.4443, 78.3502],
        "auditorium": [17.4458, 78.3490],
        "innovation-center": [17.4455, 78.3498],
    }
    return coordinates.get(location_key, [17.4455, 78.3498])


current_dir = os.path.dirname(os.path.abspath(__file__))
frontend_path = os.path.abspath(os.path.join(current_dir, "../../frontend"))

if os.path.exists(frontend_path):
    app.mount("/", StaticFiles(directory=frontend_path, html=True), name="static")
else:
    print(f"Warning: Static frontend directory not found at {frontend_path}")
