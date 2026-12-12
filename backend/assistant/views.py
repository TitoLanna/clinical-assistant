import json

import requests
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET, require_POST

from . import llm


@require_GET
def health(request):
    return JsonResponse({"status": "ok"})


@csrf_exempt
@require_POST
def chat(request):
    try:
        messages = json.loads(request.body).get("messages", [])
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON"}, status=400)
    if not messages:
        return JsonResponse({"error": "messages is required"}, status=400)
    try:
        reply = llm.chat(messages)
    except requests.RequestException:
        return JsonResponse({"error": "Local LLM unavailable"}, status=503)
    return JsonResponse({"reply": reply})
