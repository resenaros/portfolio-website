<!-- chatbot-backend/README.md -->

# Portfolio Chatbot Backend

A local RAG API that answers questions about my projects, skills and experience.

**Stack:** FastAPI, LangChain, Chroma, HuggingFace embeddings (`all-MiniLM-L6-v2`), Ollama (`llama3.2:3b`)

## How it works

1. `scripts/ingest.py` chunks `data/*.md` and stores embeddings in Chroma (`chroma_db/`).
2. `POST /chat` retrieves the top 4 chunks for the question.
3. The chunks go to the LLM as context, and the answer is returned with its sources.

## Setup

```bash
cd chatbot-backend
cp .env.example .env
uv sync
```

## Run

1. Start Ollama and pull the model: `ollama pull llama3.2:3b`
2. Build the knowledge base: `uv run python scripts/ingest.py`
3. Start the API: `uv run uvicorn app.main:app --reload --port 8000`

Re-run ingest after editing anything in `data/`.

## Endpoints

- `GET /health` returns `{"status": "ok"}`
- `POST /chat` takes `{"message": "..."}` (max 500 characters) and returns `{"answer": "...", "sources": [...]}`. Rate limited to 10 requests per minute per IP.

## Environment Variables

See `.env.example`.

| Variable | Description |
|----------|-------------|
| `OLLAMA_MODEL` | Local model name |
| `OLLAMA_BASE_URL` | Ollama server URL |
| `EMBED_MODEL` | Embedding model |
| `CHATBOT_COLLECTION` | Chroma collection name |
| `ALLOWED_ORIGINS` | Comma-separated frontend origins for CORS |
| `APP_ENV` | `prod` disables `/docs`, `/redoc` and `/openapi.json` |

## Security Notes

- Errors return a generic message and are logged server-side.
- Secrets live in `.env`, which is gitignored.