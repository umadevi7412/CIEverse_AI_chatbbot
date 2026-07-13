import requests
import json
import time

BASE_URL = "http://127.0.0.1:8000"

def test_chat_endpoint(message):
    url = f"{BASE_URL}/api/chat"
    payload = {"message": message}
    start = time.time()
    try:
        response = requests.post(url, json=payload, timeout=60)
        dur = time.time() - start
        print(f"\n==========================================")
        print(f"QUERY: '{message}' (took {dur:.2f}s)")
        print(f"STATUS CODE: {response.status_code}")
        if response.status_code == 200:
            res_data = response.json()
            print("RESPONSE:")
            print(res_data.get("response"))
            print("RELATED QUESTIONS:", res_data.get("related_questions"))
            print("NAVIGATION:", res_data.get("navigation"))
        else:
            print("ERROR:", response.text)
    except Exception as e:
        dur = time.time() - start
        print(f"\n==========================================")
        print(f"QUERY: '{message}' (FAILED after {dur:.2f}s)")
        print("REQUEST FAILED:", e)

# Test cases
test_queries = [
    "What is CIE?",                # Normal query
    "Who are the mentors at CIE?",  # Mentor query
    "Where is the library?",       # Location query
    "hi",                          # Very short input
    "hello",                       # Very short input
    "ho",                          # Edge case input
    "hm",                          # Edge case input
    "mentors",                     # Edge case input
    "?",                           # Special character edge case
    "how to cook chocolate cake?"  # Out of scope query
]

for q in test_queries:
    test_chat_endpoint(q)
