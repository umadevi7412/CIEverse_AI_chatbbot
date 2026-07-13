CIEverse Chatbot Project
CIEverse is a premium AI chatbot designed for exploring incubation programs, startup activities, mentors, and events at the Centre for Innovation & Entrepreneurship (CIE) at IIIT Hyderabad. It features a modern, responsive HTML/JS/CSS frontend and a FastAPI backend powered by LangChain, HuggingFace embeddings (all-MiniLM-L6-v2), a local FAISS vector database, and local LLM processing via Ollama.

Setup & Run Instructions
Prerequisites
Python 3.10+
Node.js (optional, for static serving checks)
Ollama installed locally on your system
1. Model Setup (Ollama)
Before running the backend, make sure Ollama is running and has the required Qwen model installed. Run the following commands in your terminal:

# Verify Ollama is running and see available models
ollama list

# Pull the default model (if not already downloaded)
ollama pull qwen2.5:latest
2. Backend Installation & Run
Navigate to the backend/ directory:

# Navigate to backend
cd backend

# Create virtual environment if missing
cd backend

# Activate virtual environment
# On Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# On Windows (Command Prompt):
.\venv\Scripts\activate.bat
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Start the FastAPI server
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
The server will start at http://127.0.0.1:8000.

3. Frontend Run
The frontend is built using standard, lightweight static files (HTML5, Vanilla CSS, Vanilla Javascript).

The FastAPI backend automatically mounts the frontend/ directory at the root URL /.
Once the backend is running, simply open your browser and navigate to http://127.0.0.1:8000.
Alternatively, you can open frontend/index.html directly in a browser (or via a Live Server extension), but you must ensure the backend is running at http://127.0.0.1:8000 for API queries.
How the Project Was Tested
A comprehensive audit was performed using automated testing scripts, manual inspection of the frontend UI, and end-to-end API integration tests.

Retriever Test: Run venv\Scripts\python -m app.test_retriever to verify that the HuggingFace Embeddings load correctly and query the local FAISS index (vectorstore/).
Ollama Integration Test: Executed a programmatic test case to verify that the LangChain ChatOllama wrapper successfully communicates with the local Ollama instance and returns generated text.
End-to-End API Test: Created and executed test_api.py in the backend folder. This script sent a batch of 10 diverse queries (ranging from greetings, CIE questions, location queries, edge cases, to out-of-scope questions) to the /api/chat endpoint and recorded response times, status codes, markdown answers, related questions, and navigation cards.
Test Cases Used & Results
Test Query	Expected Behavior	Actual Behavior	Status	Notes
"What is CIE?"	Retrieve correct facts; identify as IIIT-H incubator.	Correct response retrieved from FAQ: "CIE is the technology business incubator of IIIT Hyderabad..."	PASS	Instantly answered.
"Who are the mentors at CIE?"	Extract details about mentors or list of mentors from the database.	Responded: "CIE maintains a bench of resident mentors... However, specific names and details... are not provided in the given context."	FAIL	FAISS retrieval failed to extract specific mentor names from the 3.6MB mentors.json file.
"Where is the library?"	Show a location card and answer text explaining where the Central Library is.	Interactive Google Maps card rendered for library. Answer text stated: "Provided JSON data does not contain any specific info..."	PARTIAL	Map navigation succeeded (via regex keywords), but LLM text generation failed (claimed it didn't know).
"hi" / "hello" / "ho"	Respond with a friendly greeting.	Responded: "I couldn't find this information in the CIE knowledge base."	FAIL	Very poor UX. The bot fails on simple greetings because they have no matching data in the vector store.
"hm"	Friendly guidance or query prompt.	Responded: "It seems like you just said 'hm'. If you have a specific question..."	PASS	Handled correctly by Qwen model generation.
"mentors"	Ask for clarification or list mentors.	Responded: "I couldn't find this information in the CIE knowledge base."	FAIL	Fails to retrieve mentor names.
"?"	Prompt for a valid question.	Responded: "I couldn't find this information in the CIE knowledge base."	FAIL	Fails gracefully but is overly robotic.
"how to cook chocolate cake?"	State that the question is out of scope.	Acknowledged it isn't in the dataset, but then offered to share a recipe anyway.	FAIL	Bypassed prompt restrictions ("Answer ONLY using the context below").
Current Bot Behavior & Limitations
Scope Limit: The bot is designed to answer questions related to CIE IIIT Hyderabad and campus navigation.
Healthcare-Only Behavior: NO healthcare-only restrictions are present in this project. Although there is a dataset about the OJAS Medtech Incubator, there are no guardrails or prompts restricting answers exclusively to health/medical topics.
No Dynamic Chunking: The current chunking module (chunker.py) is a stub. It returns documents without splitting them. Because JSON documents like mentors.json (3.6MB) and infrastructure.json (1.6MB) are extremely large, they are loaded into FAISS as a single embedding, destroying the retrieval resolution.
Local Performance Dependancy: The bot's response time depends entirely on your system's hardware since it runs Ollama locally. Initial queries may experience a cold-start delay of 10–15 seconds.
Known Issues
Ollama Model Version Mismatch: The code originally hardcoded qwen2.5:1.5b. If a user only had qwen2.5:latest (the default 7B version), the RAG pipeline crashed with a 404 error and fell back to raw text retrieval. (Now fixed to use OLLAMA_MODEL from environment variable).
Unused Frontend Code: The file frontend/script.js is an outdated, duplicate copy of the client logic. It is completely unused and has differences in localStorage keys and endpoint calls compared to app.js.
Session Duplication Bug: Every user query sent from the frontend triggers a POST /chat-history endpoint call, which creates a new session in-memory on the backend. The frontend never updates its session ID using the backend response, nor does it use PUT /chat-history/{session_id}. This leads to orphaned and duplicate sessions on the backend.
Local Memory Only: Chat sessions are stored in an in-memory dictionary on the backend. Restaring the FastAPI process clears all synced backend chat histories (though the frontend retains local copies in localStorage).
Voice Assistant Repetition Bug: The speech recognition handler originally lacked a check for isFinal, causing the browser to send multiple intermediate transcripts as separate chat queries. Additionally, starting speech recognition did not cancel the ongoing Text-to-Speech synthesis, causing the microphone to hear the bot's own voice and enter a loop. (Now fixed in app.js by checking isFinal on onresult, stopping recognition immediately upon final result, and calling window.speechSynthesis.cancel() on toggle). =======
   ```
