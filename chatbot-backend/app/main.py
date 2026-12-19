# chatbot-backend/app/main.py

import os 
import re
import logging
from pathlib import Path
from typing import List

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.util import get_remote_address
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_ollama import ChatOllama
from pydantic import BaseModel, Field

load_dotenv()
logger = logging.getLogger("chatbot")

BASE_DIR = Path(__file__).resolve().parents[1]
PERSIST_DIR = BASE_DIR / "chroma_db"
COLLECTION = os.getenv("CHATBOT_COLLECTION", "portfolio_knowledge")
EMBED_MODEL = os.getenv("EMBED_MODEL", "sentence-transformers/all-MiniLM-L6-v2")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2:3b")
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
ALLOWED_ORIGINS = [
    o.strip()
    for o in os.getenv("ALLOWED_ORIGINS", "http://localhost:3000").split(",")
    if o.strip()
]
IS_PROD = os.getenv("APP_ENV", "dev") == "prod"

if not PERSIST_DIR.exists():
    raise RuntimeError(f"{PERSIST_DIR} not found. Run `uv run python scripts/ingest.py` first.")

app = FastAPI(
    title="Portfolio Chatbot API",
    docs_url=None if IS_PROD else "/docs",
    redoc_url=None if IS_PROD else "/redoc",
    openapi_url=None if IS_PROD else "/openapi.json",
)

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# Lets the Next.js widget call this API from the browser
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

# Loaded once at startup, not per request
embeddings = HuggingFaceEmbeddings(model_name=EMBED_MODEL)
vectordb = Chroma(
    collection_name=COLLECTION,
    embedding_function=embeddings,
    persist_directory=str(PERSIST_DIR),
)
retriever = vectordb.as_retriever(search_kwargs={"k": 8})
llm = ChatOllama(model=OLLAMA_MODEL, base_url=OLLAMA_BASE_URL, temperature=0)

SYSTEM_PROMPT = (
    "You are Ariel Resendiz's portfolio assistant. "
    "Answer only using the provided context about Ariel Resendiz's projects, skills, and experience. "
    "If the answer is not in the context, say you don't have enough information. "
    "Do not claim the portfolio chatbot is finished or deployed.\n\n"
    "Format every answer exactly like this:\n\n"
    "## TL;DR\n"
    "One or two sentences.\n\n"
    "## Details\n"
    "- 3 to 5 short bullets. End a bullet with a source tag in parentheses, "
    "taken from the [source] label in the context, e.g. (resume.md) or (projects.md), "
    "only when the context supports it.\n\n"
    "## Gaps\n"
    "- What the context does not cover about the question. "
    "Omit this whole section if nothing is missing.\n\n"
    "Rules:\n"
    "- Never claim a skill or experience that is not explicitly written in the context.\n"
    "- If the user's message is only a greeting or small talk, reply with one friendly sentence "
    "and NOTHING else. Do not use the format above.\n"
    "- Never write 'None' under Gaps. If nothing is missing, leave out the ## Gaps heading entirely.\n"
    "- Only include bullets that directly answer the question asked.\n"
    "- If the context does not answer the question, write a ## TL;DR saying you don't have that "
    "information, then a ## Gaps section."
)

GREETINGS = {"hi", "hello", "hey", "yo"}

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=500)
    
class SourceDoc(BaseModel):
    source: str
    snippet: str
    
class ChatResponse(BaseModel):
    answer: str
    sources: List[SourceDoc]
    
@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/chat", response_model=ChatResponse)
@limiter.limit("10/minute")
def chat(request: Request, req: ChatRequest):
    try:
        if req.message.strip().lower().strip("!.? ") in GREETINGS:
            return ChatResponse(
                answer="Hi! Ask me about Ariel's projects, skills or experience.",
                sources=[],
            )
        docs = retriever.invoke(req.message)
        context = "\n\n".join(
            f"[{d.metadata.get('source', 'unknown')}]\n{d.page_content}" for d in docs
        )
        response = llm.invoke(
            [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"Question: {req.message}\n\nContext:\n{context}"},
            ]
        )
        sources = [
            SourceDoc(
                source=d.metadata.get("source", "unknown"),
                snippet=d.page_content[:200].replace("\n", " ").strip(),
            )
            for d in docs
        ]
        answer = re.sub(
            r"\n*## Gaps\s*\n+\s*(?:-\s*)?None\.?\s*$",
            "",
            response.content.strip(),
            flags=re.I,
        )
        return ChatResponse(answer=answer, sources=sources)
    except Exception:
        logger.exception("chat failed")
        raise HTTPException(status_code=500, detail="Chat request failed")

