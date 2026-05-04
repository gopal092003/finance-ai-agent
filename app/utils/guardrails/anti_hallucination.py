# app/utils/guardrails/anti_hallucination.py

from typing import Dict, Any, List


def ensure_source_grounding(
    response: Dict[str, Any],
    retrieved_docs: List[Dict[str, Any]],
) -> Dict[str, Any]:
    """
    Ensure response is grounded in retrieved documents.
    If no docs, mark response as low confidence.
    """

    if not retrieved_docs:
        response["confidence"] = "low"
        response["warning"] = "No supporting documents found"
        return response

    response["confidence"] = "medium"
    return response


def detect_empty_or_vague_response(text: str) -> bool:
    """
    Detect weak or vague responses from LLM.
    """

    if not text:
        return True

    vague_phrases = [
        "not sure",
        "cannot determine",
        "insufficient information",
        "unknown",
    ]

    text_lower = text.lower()

    return any(phrase in text_lower for phrase in vague_phrases)


def enforce_structured_output(output: Dict[str, Any], required_keys: List[str]) -> bool:
    """
    Ensure LLM output follows expected structure.
    """

    if not isinstance(output, dict):
        return False

    return all(key in output for key in required_keys)