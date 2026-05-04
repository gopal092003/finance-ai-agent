# app/llm/providers/huggingface.py

import requests
from typing import Optional

from app.llm.base import BaseLLM
from app.config import get_settings


class HuggingFaceLLM(BaseLLM):
    def __init__(self):
        settings = get_settings()
        self.api_key = settings.HF_API_KEY
        self.model = "gpt2"  # fallback free model

        self.url = f"https://api-inference.huggingface.co/models/{self.model}"

    def generate(
        self,
        prompt: str,
        temperature: float = 0.2,
        max_tokens: int = 512,
    ) -> str:
        headers = {}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"

        payload = {
            "inputs": prompt,
            "parameters": {
                "temperature": temperature,
                "max_new_tokens": max_tokens,
            },
        }

        try:
            response = requests.post(self.url, headers=headers, json=payload, timeout=60)
            response.raise_for_status()
            data = response.json()

            if isinstance(data, list) and "generated_text" in data[0]:
                return data[0]["generated_text"].strip()

            return ""
        except Exception:
            return ""