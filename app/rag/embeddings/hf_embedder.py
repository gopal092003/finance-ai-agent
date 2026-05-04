# app/rag/embeddings/hf_embedder.py

from typing import List
from sentence_transformers import SentenceTransformer


class HFEmbedder:
    def __init__(self, model_name: str):
        self.model = SentenceTransformer(model_name)

    def embed(self, texts: List[str]) -> List[List[float]]:
        return self.model.encode(texts, convert_to_numpy=True).tolist()