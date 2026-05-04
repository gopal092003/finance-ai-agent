# scripts/ingest/ingest_documents.py

import os

from app.rag.pipeline import ingest_texts
from app.config import get_settings


def load_raw_texts(path: str):
    texts = []

    if not os.path.exists(path):
        return texts

    for filename in os.listdir(path):
        file_path = os.path.join(path, filename)

        if not os.path.isfile(file_path):
            continue

        try:
            with open(file_path, "r", encoding="utf-8") as f:
                texts.append(f.read())
        except Exception:
            continue

    return texts


def main():
    settings = get_settings()
    raw_path = settings.RAW_DATA_PATH

    texts = load_raw_texts(raw_path)

    if not texts:
        print("No documents found for ingestion.")
        return

    ingest_texts(texts)
    print(f"Ingested {len(texts)} documents into vector store.")


if __name__ == "__main__":
    main()