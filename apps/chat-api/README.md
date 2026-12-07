# Chat API (Lesson 01)

FastAPI backend that proxies chat/generate requests to Ollama and exposes lab security modes.

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/healthz` | Liveness |
| GET | `/readyz` | Readiness (Ollama reachable) |
| GET | `/api/v1/models` | List models from Ollama |
| POST | `/api/v1/chat` | Chat (stream/non-stream) |
| POST | `/api/v1/generate` | Single-prompt generate |
| DELETE | `/api/v1/sessions/{id}` | Clear session history |
| GET | `/metrics` | Prometheus metrics |

## Local run

```bash
cd apps/chat-api
python -m venv .venv
# Windows: .venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
uvicorn app.main:app --reload --port 8000
```

## Tests

```bash
pytest -q
```

## Security lab modes

- `none` – normal chat
- `vulnerable` – injects synthetic secret `BANK-LAB-2026` into system context
- `secure` – refuses to place secret into model context; backend-controlled

## Config

See `.env.example`. Important:

- `OLLAMA_BASE_URL`
- `DEFAULT_MODEL`
- `LAB_SECRET_VALUE` (synthetic only)
- `LOG_PROMPTS=false` by default
