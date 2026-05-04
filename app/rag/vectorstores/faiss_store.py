# app/rag/vectorstores/faiss_store.py

import os
import faiss
import pickle
import numpy as np
from typing import List

from app.rag.schemas import Document


class FAISSStore:
    def __init__(self, dim: int, index_path: str):
        self.index_path = index_path
        self.index_file = os.path.join(index_path, "index.faiss")
        self.meta_file = os.path.join(index_path, "metadata.pkl")

        os.makedirs(index_path, exist_ok=True)

        if os.path.exists(self.index_file):
            self.index = faiss.read_index(self.index_file)
            with open(self.meta_file, "rb") as f:
                self.documents = pickle.load(f)
        else:
            self.index = faiss.IndexFlatL2(dim)
            self.documents: List[Document] = []

    def add(self, embeddings: List[List[float]], docs: List[Document]) -> None:
        vectors = np.array(embeddings).astype("float32")
        self.index.add(vectors)
        self.documents.extend(docs)
        self._save()

    def search(self, query_embedding: List[float], k: int = 5) -> List[Document]:
        if self.index.ntotal == 0:
            return []

        query = np.array([query_embedding]).astype("float32")
        distances, indices = self.index.search(query, k)

        results = []
        for idx in indices[0]:
            if idx < len(self.documents):
                results.append(self.documents[idx])

        return results

    def _save(self):
        faiss.write_index(self.index, self.index_file)
        with open(self.meta_file, "wb") as f:
            pickle.dump(self.documents, f)