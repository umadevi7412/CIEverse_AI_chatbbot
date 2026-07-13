from flask import Flask, render_template, request, jsonify
import json
from pathlib import Path

app = Flask(__name__)
BASE_DIR = Path(__file__).resolve().parent
CHATS_FILE = BASE_DIR / "chats.json"


def load_chats():
    if CHATS_FILE.exists():
        with CHATS_FILE.open("r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_chats(chats):
    with CHATS_FILE.open("w", encoding="utf-8") as f:
        json.dump(chats, f, indent=2)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")

    chats = load_chats()
    chats.append({"role": "user", "content": user_message})
    chats.append({"role": "assistant", "content": "Hello! I am your Khub chatbot."})
    save_chats(chats)

    return jsonify({"reply": "Hello! I am your Khub chatbot."})


if __name__ == "__main__":
    app.run(debug=True)
