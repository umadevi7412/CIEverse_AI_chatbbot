from datetime import datetime, timezone
from typing import Any
from uuid import uuid4


SUGGESTED_QUESTIONS = [
    {"label": "🚀 What is CIE?", "query": "What is CIE?"},
    {"label": "💡 Startup Programs", "query": "What startup programs does CIE offer?"},
    {"label": "Where is cCIE located", "query": "Where is CIE located?"},
    {"label": "🏢 Incubation Process", "query": "What is the incubation process at CIE?"},
    {"label": "👨‍🏫 Mentors", "query": "Who are the mentors at CIE?"},
]

AUTOCOMPLETE_SUGGESTIONS = [
    "Incubation Process",
    "Incubation Eligibility",
    "Incubation Timeline",
    "Startup Programs",
    "CIE mentors",
    "CIE location",
    "Funding support",
    "Avishkar accelerator",
    "Deeptech incubation",
    "Medtech incubation",
    "Research connect",
    "Corporate innovation",
    "CIE events",
    "CIE portfolio startups",
    "Innovation Center",
    "Auditorium location",
]

RELATED_QUESTIONS = {
    "incubation": [
        "What is the incubation eligibility?",
        "How long does incubation take?",
        "What support does CIE provide to incubated startups?",
    ],
    "program": [
        "Which CIE program fits an idea-stage startup?",
        "What is Avishkar?",
        "Are there programs for deeptech startups?",
    ],
    "mentor": [
        "How can a startup connect with mentors?",
        "Who are the resident mentors?",
        "Does CIE offer domain-specific mentoring?",
    ],
    "fund": [
        "Does CIE provide seed funding?",
        "What funding schemes are available?",
        "What are the funding eligibility criteria?",
    ],
    "location": [
        "How do I reach the CIE Building?",
        "Where is parking near CIE?",
        "What landmark should I use for directions?",
    ],
    "startup": [
        "Which startups are in the CIE portfolio?",
        "How does CIE support early-stage founders?",
        "Can student startups apply to CIE?",
    ],
    "default": [
        "What programs does CIE run?",
        "How can I apply to CIE?",
        "Where is the CIE Building located?",
    ],
}

LOCATIONS = {
    "cie-building": {
        "aliases": ["cie", "cie building", "centre for innovation", "center for innovation", "ccie"],
        "building_name": "CIE Building",
        "address": "CIE, IIIT Hyderabad, Gachibowli, Hyderabad, Telangana 500032",
        "landmark": "Inside the IIIT Hyderabad campus, near the innovation and startup incubation area.",
        "maps_url": "https://www.google.com/maps/search/?api=1&query=CIE%20IIIT%20Hyderabad",
        "embed_url": "https://www.google.com/maps?q=CIE%20IIIT%20Hyderabad&output=embed",
    },
    "library": {
        "aliases": ["library", "iiit library", "central library"],
        "building_name": "IIIT Hyderabad Library",
        "address": "IIIT Hyderabad, Gachibowli, Hyderabad, Telangana 500032",
        "landmark": "Academic zone of the IIIT Hyderabad campus.",
        "maps_url": "https://www.google.com/maps/search/?api=1&query=IIIT%20Hyderabad%20Library",
        "embed_url": "https://www.google.com/maps?q=IIIT%20Hyderabad%20Library&output=embed",
    },
    "hostel": {
        "aliases": ["hostel", "hostels", "student hostel"],
        "building_name": "IIIT Hyderabad Hostels",
        "address": "IIIT Hyderabad, Gachibowli, Hyderabad, Telangana 500032",
        "landmark": "Residential zone inside the IIIT Hyderabad campus.",
        "maps_url": "https://www.google.com/maps/search/?api=1&query=IIIT%20Hyderabad%20Hostel",
        "embed_url": "https://www.google.com/maps?q=IIIT%20Hyderabad%20Hostel&output=embed",
    },
    "parking": {
        "aliases": ["parking", "car parking", "vehicle parking"],
        "building_name": "IIIT Hyderabad Parking",
        "address": "IIIT Hyderabad, Gachibowli, Hyderabad, Telangana 500032",
        "landmark": "Use the campus entry gate and follow visitor parking directions.",
        "maps_url": "https://www.google.com/maps/search/?api=1&query=IIIT%20Hyderabad%20Parking",
        "embed_url": "https://www.google.com/maps?q=IIIT%20Hyderabad%20Parking&output=embed",
    },
    "auditorium": {
        "aliases": ["auditorium", "seminar hall", "main auditorium"],
        "building_name": "IIIT Hyderabad Auditorium",
        "address": "IIIT Hyderabad, Gachibowli, Hyderabad, Telangana 500032",
        "landmark": "Event and lecture venue inside the campus academic area.",
        "maps_url": "https://www.google.com/maps/search/?api=1&query=IIIT%20Hyderabad%20Auditorium",
        "embed_url": "https://www.google.com/maps?q=IIIT%20Hyderabad%20Auditorium&output=embed",
    },
    "innovation-center": {
        "aliases": ["innovation center", "innovation centre", "innovation"],
        "building_name": "Innovation Center",
        "address": "IIIT Hyderabad, Gachibowli, Hyderabad, Telangana 500032",
        "landmark": "Innovation and entrepreneurship zone connected to startup activity on campus.",
        "maps_url": "https://www.google.com/maps/search/?api=1&query=Innovation%20Center%20IIIT%20Hyderabad",
        "embed_url": "https://www.google.com/maps?q=Innovation%20Center%20IIIT%20Hyderabad&output=embed",
    },
}

_chat_sessions: dict[str, dict[str, Any]] = {}


def get_config() -> dict[str, Any]:
    return {
        "app_name": "CIEverse",
        "tagline": "Ask Anything About CIE, Get Instant Answers",
        "suggested_questions": SUGGESTED_QUESTIONS,
        "locations": [
            {"key": key, "building_name": value["building_name"]}
            for key, value in LOCATIONS.items()
        ],
    }


def autocomplete(query: str, limit: int = 6) -> list[str]:
    normalized = query.strip().lower()
    if not normalized:
        return []

    starts = [
        item for item in AUTOCOMPLETE_SUGGESTIONS
        if item.lower().startswith(normalized)
    ]
    contains = [
        item for item in AUTOCOMPLETE_SUGGESTIONS
        if normalized in item.lower() and item not in starts
    ]
    return (starts + contains)[:limit]


def related_questions(question: str, answer: str = "") -> list[str]:
    text = f"{question} {answer}".lower()
    topic_map = {
        "incubation": ["incubat", "eligibility", "timeline"],
        "program": ["program", "avishkar", "accelerator", "bootcamp"],
        "mentor": ["mentor", "faculty", "advisor"],
        "fund": ["fund", "seed", "grant", "investment"],
        "location": ["where", "location", "located", "reach", "map", "address"],
        "startup": ["startup", "founder", "portfolio"],
    }

    for topic, keywords in topic_map.items():
        if any(keyword in text for keyword in keywords):
            return RELATED_QUESTIONS[topic]
    return RELATED_QUESTIONS["default"]


def detect_location(query: str) -> dict[str, Any] | None:
    text = query.strip().lower()
    location_intent = any(
        word in text
        for word in ["where", "located", "location", "reach", "direction", "map", "address", "navigate"]
    )
    if not location_intent:
        return None

    for key, location in LOCATIONS.items():
        if any(alias in text for alias in location["aliases"]):
            return {"key": key, **_public_location(location)}
    return None


def list_locations(query: str = "") -> list[dict[str, Any]]:
    text = query.strip().lower()
    if not text:
        return [{"key": key, **_public_location(location)} for key, location in LOCATIONS.items()]

    matches = []
    for key, location in LOCATIONS.items():
        searchable = " ".join([location["building_name"], *location["aliases"]]).lower()
        if text in searchable:
            matches.append({"key": key, **_public_location(location)})
    return matches


def save_chat_session(title: str, messages: list[dict[str, Any]]) -> dict[str, Any]:
    session_id = str(uuid4())
    now = datetime.now(timezone.utc).isoformat()
    session = {
        "id": session_id,
        "title": title or _title_from_messages(messages),
        "messages": messages,
        "created_at": now,
        "updated_at": now,
    }
    _chat_sessions[session_id] = session
    return session


def update_chat_session(session_id: str, title: str, messages: list[dict[str, Any]]) -> dict[str, Any] | None:
    session = _chat_sessions.get(session_id)
    if not session:
        return None
    session["title"] = title or _title_from_messages(messages)
    session["messages"] = messages
    session["updated_at"] = datetime.now(timezone.utc).isoformat()
    return session


def get_chat_sessions() -> list[dict[str, Any]]:
    return sorted(_chat_sessions.values(), key=lambda item: item["updated_at"], reverse=True)


def clear_chat_sessions() -> None:
    _chat_sessions.clear()


def _public_location(location: dict[str, Any]) -> dict[str, Any]:
    return {
        "building_name": location["building_name"],
        "address": location["address"],
        "landmark": location["landmark"],
        "maps_url": location["maps_url"],
        "embed_url": location["embed_url"],
    }


def _title_from_messages(messages: list[dict[str, Any]]) -> str:
    for message in messages:
        if message.get("role") == "user" and message.get("content"):
            return str(message["content"])[:56]
    return "Untitled Chat"
