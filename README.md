# Clinical Assistant

Django (`backend/`) + React/Vite (`frontend/`) + local offline LLM ([Ollama](https://ollama.com), free).

## Setup

```sh
cp .env.example .env
# One-time, needs internet: download the model into a local Docker volume
docker compose --profile setup run --rm ollama-setup
# Afterwards everything runs offline
docker compose up --build
```

- Frontend: http://localhost:5173
- Backend API: http://localhost:8000/api/ (`health/`, `chat/`)

## Offline design

The `ollama` container is attached only to an `internal: true` Docker network, so it
has no internet access. Only the backend can reach it. The model is stored in the
`ollama_models` volume. Change `LLM_MODEL` in `.env` to use another model
(re-run the setup step after changing it).

Note: the backend and frontend containers are on the default network; the app itself
makes no external calls.
