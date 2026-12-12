<!-- docs/stack.md -->

# 💻 Consolidated Portfolio Stack (2026, Marketable)

> **Status:** The portfolio currently runs a local FastAPI + LangChain + Chroma + Ollama RAG backend (`chatbot-backend/`) with slowapi rate limiting, behind a Next.js chat widget. Deployment and a hosted-model migration are in progress. Items marked *(implemented)* below are built; everything else (Qdrant, vLLM, Redis, Prometheus/Grafana, AWS infrastructure, etc.) is a long-term reference architecture, not a build spec.

## ✅ Currently Implemented

| Area | What's in place |
|---|---|
| Frontend | Next.js, TypeScript, Tailwind, shadcn/ui, TanStack Query, floating chat widget |
| Chatbot API | FastAPI, LangChain, Chroma, HuggingFace, `all-MiniLM-L6-v2` embeddings, Ollama (`llama3.2:3b`) |
| API hardening | slowapi rate limiting (10/min), generic error responses, `/docs` disabled when `APP_ENV=prod`, restricted CORS |
| CI / security | GitHub Actions, CodeQL, Gitleaks (with `.gitleaks.toml` allowlist), Dependabot |

## Frontend
| Tool / Feature | Purpose / Why Marketable |
|---|---|
| Next.js + TypeScript | Modern React framework with SSR/SSG; maintainable, type-safe code. |
| Tailwind CSS | Utility-first responsive design; industry standard in React ecosystems. |
| ShadCN UI | Accessible, headless component library built on Tailwind; rapid, consistent UI. |
| Radix UI | Accessible, unstyled components for building high-quality design systems. |
| Framer Motion | High-quality animations, page transitions, and hover effects. |
| React Context API | Lightweight global UI state (theme toggles, modals, simple settings). |
| TanStack Query | Client–server state management; caching and synchronization for dynamic content (e.g., LLM responses). |
| Lucide Icons / React Icons | Lightweight, modern icon sets for consistent visual language. |

## Backend (API-Only) — *FastAPI service is implemented; the items below are the longer-term expansion*
| Tool / Feature | Purpose / Why Marketable |
|---|---|
| FastAPI *(implemented)* | Async-first Python API framework with automatic OpenAPI docs. |
| Pydantic *(implemented)* | Request validation and response serialization with strong typing. |
| SQLAlchemy | Industry-standard ORM for relational databases. |
| SQLite (dev) / PostgreSQL (prod) | Relational databases for portfolio data, chat logs, and analytics. |
| Redis | Caching LLM responses; backing store for rate limiting and ephemeral data. |
| Redis-based Rate Limiting | Protects APIs from brute-force attacks and abuse. |
| httpx | Async HTTP client for external API integrations. |
| FastAPI OpenAPI *(implemented, dev only)* | Automatically generated API documentation (OpenAPI/Swagger); disabled in production for security. |

## DevOps & Deployment
| Tool / Feature | Purpose / Why Marketable |
|---|---|
| Docker (+ Docker Scout) | Containerize apps for consistent environments; scan images for vulnerabilities. |
| Nginx | Reverse proxy, static asset serving, and SSL/TLS termination. |
| AWS | Cloud deployment target for backend, database, Redis, and supporting services (free tier permitting; fallback: Vercel, Render, Supabase). |
| GitHub Actions *(implemented)* | CI/CD to run tests, build Docker images, scan security, and deploy to cloud. |

## Observability & Monitoring
| Tool / Feature | Purpose / Why Marketable |
|---|---|
| Prometheus | Metrics collection (request rates, latency, Redis cache hits, LLM performance). |
| Grafana | Dashboard visualization for application and infrastructure metrics. |
| Sentry | Error monitoring and crash reporting for backend and LLM flows. |
| Health Checks *(implemented: `/health`)* | Uptime and health monitoring for backend, Redis, and LLM endpoints. |

## Testing
| Tool / Feature | Purpose / Why Marketable |
|---|---|
| pytest | Python backend unit tests. |
| pytest-asyncio | Testing async FastAPI endpoints and async logic. |
| pytest-mock | Mocking external APIs, LLM calls, and Redis interactions. |
| pytest-cov | Code coverage reporting and enforcement in CI. |
| Jest | Frontend unit tests for React/Next.js components. |
| React Testing Library | Component-level testing focused on user behavior. |
| Playwright | End-to-end browser testing for full workflows. |
| Postman | Manual API and integration testing (including LLM endpoints). |

## 🔐 Data Protection & Secrets Management

### Secrets
| Aspect | Purpose / Why Marketable |
|---|---|
| .env files (local) *(implemented)* | Store secrets in .env files; never commit them to version control. |
| Gitleaks *(implemented)* | Scan and enforce that no secrets are present in the repo or git history. |
| Env vars in Docker/ECS | Prefer environment variables for secrets in containerized deployments. |
| AWS SSM Parameter Store (standard tier, free) | Infra-level secret management in production. |

### Database Security
| Aspect | Purpose / Why Marketable |
|---|---|
| Strong credentials | Use strong passwords and non-default usernames for DB access. |
| Role-based access (Postgres) | Enforce least-privilege: application user with limited permissions. |

### Backups & Encryption
| Aspect | Purpose / Why Marketable |
|---|---|
| DB snapshots/backups | Ensure and document automated backups (e.g., AWS RDS snapshots). |
| Data-at-rest encryption | Encrypt data on disk (RDS-managed keys or encrypted volumes/disks). |

## 🛡️ Security Stack (OSS, No Lock-In)

### Validation & Access Control
| Tool / Feature | Purpose / Why Marketable |
|---|---|
| Pydantic models *(implemented)* | Strongly-typed request/response validation for all APIs. |

### Rate Limiting & Abuse Protection
| Tool / Feature | Purpose / Why Marketable |
|---|---|
| slowapi *(implemented)*; Redis backing (planned) | IP-based rate limiting for API endpoints (10/min on `/chat`). |

### Static & Dependency Security — *currently implemented, applies regardless of backend choice*
| Tool / Feature | Purpose / Why Marketable |
|---|---|
| Semgrep | Static application security testing (SAST), including OWASP Top 10 and custom rules. |
| Gitleaks | Secret scanning in repository and commit history. |
| Trivy | Container and filesystem vulnerability scanning. |
| CodeQL / Dependabot | GitHub-native code scanning and dependency alerts/updates. |

### Web / App Security Testing
| Tool / Feature | Purpose / Why Marketable |
|---|---|
| OWASP ZAP | Automated and manual DAST security scans against API and web app (local and/or CI). |

### Transport & Network Security
| Tool / Feature | Purpose / Why Marketable |
|---|---|
| Nginx + Let's Encrypt | TLS termination with HTTPS certificates and hardened security headers (HSTS, X-Content-Type-Options, X-Frame-Options, CSP). |
| AWS security groups / firewalling | Restrict DB and Redis from public internet; only expose HTTPS (443). |

### Monitoring & Logging
| Tool / Feature | Purpose / Why Marketable |
|---|---|
| Sentry | Error and performance monitoring (self-hosted or free SaaS tier). |
| Structured JSON logs | Capture security/audit events (auth, admin actions, rate-limit triggers). |
| Prometheus + Grafana (optional) | Metrics dashboards (latency, error rates, throughput, cache hits). |

### Secrets & Data
| Tool / Feature / Practice | Purpose / Why Marketable |
|---|---|
| .env + Gitleaks enforcement | Prevent secrets from being committed to version control. |
| Encrypted DB and disks | Infra-level encryption with a documented backup and recovery strategy. |

## 🤖 AI / ML Stack — *Current: FastAPI + LangChain + Chroma + Ollama; the rest is long-term*

### Core LLM & RAG
| Tool / Feature | Purpose / Why Marketable |
|---|---|
| Ollama *(implemented)* | Local/private LLM runtime for development (currently `llama3.2:3b`). |
| Hosted free-tier LLM (e.g., Groq) | Faster responses for production without self-hosting; key kept server-side. |
| vLLM or Hugging Face TGI | Dockerized LLM inference server for production-style deployments. |
| Chroma *(implemented)* | Embedded vector store for document embeddings and retrieval. |
| Qdrant | Open-source vector database for larger-scale retrieval (long-term replacement for Chroma). |
| SentenceTransformers *(implemented)* | OSS embedding models (currently all-MiniLM-L6-v2) for dense retrieval. |
| LangChain *(implemented)* | RAG orchestration, prompt templates, retrievers, and LLM tools/agents. |

### Data & Classic ML
| Tool / Feature | Purpose / Why Marketable |
|---|---|
| Python, pandas, numpy | General data manipulation and analysis. |
| scikit-learn | Classic ML (simple classifiers, intent detection, recommendations). |
| PDF / Markdown parsers *(Markdown implemented)* | Ingest portfolio docs (resume, project notes) into the RAG pipeline. |

### Guardrails & Observability for LLM
| Tool / Feature / Practice | Purpose / Why Marketable |
|---|---|
| Guardrails in FastAPI *(partly implemented)* | Scoped system prompt, refusal when context is missing, and source citations in answers. |
| Sentry (LLM/RAG routes) | Error and latency monitoring for LLM and RAG endpoints. |
| Structured JSON logging | Log sanitized user queries, retrieved document IDs/metadata, model used, and response latency. |
| Prometheus + Grafana (optional) | Metrics for LLM calls, retrieval performance, and error rates. |

### MLOps / CI/CD
| Tool / Feature | Purpose / Why Marketable |
|---|---|
| Docker + Docker Compose | Orchestrate FastAPI, Qdrant, LLM runtime (Ollama or vLLM/TGI), Redis, Nginx, and observability stack. |
| GitHub Actions | Run backend/frontend tests and linters; execute Semgrep, Gitleaks, and Trivy; build and push Docker images; deploy to AWS (ECS/Lightsail/EC2 or similar). |