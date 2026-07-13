import os
import json
from langchain_core.documents import Document

DATA_FOLDER = "data"

def load_json_files():
    documents = []

    for root, _, files in os.walk(DATA_FOLDER):
        for file in files:
            if not file.endswith(".json"):
                continue

            path = os.path.join(root, file)

            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)

            # FAQ Dataset
            if "categories" in data:
                for category, items in data["categories"].items():
                    for item in items:
                        documents.append(
                            Document(
                                page_content=f"Question: {item['question']}\nAnswer: {item['answer']}",
                                metadata={
                                    "category": category,
                                    "source": file
                                }
                            )
                        )

            # Other JSON files
            else:
                documents.append(
                    Document(
                        page_content=json.dumps(data, ensure_ascii=False),
                        metadata={
                            "source": file
                        }
                    )
                )

    return documents