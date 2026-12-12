import requests
from django.conf import settings

SYSTEM_PROMPT = (
    "You are a clinical assistant. Provide helpful, concise information and "
    "remind users that you do not replace professional medical judgment."
)


def chat(messages):
    """Send chat messages to the local Ollama server and return the reply text."""
    resp = requests.post(
        f"{settings.OLLAMA_URL}/api/chat",
        json={
            "model": settings.LLM_MODEL,
            "messages": [{"role": "system", "content": SYSTEM_PROMPT}, *messages],
            "stream": False,
        },
        timeout=300,
    )
    resp.raise_for_status()
    return resp.json()["message"]["content"]
