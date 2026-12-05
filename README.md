<!-- README.md -->

# Ariel Resendiz - Portfolio Website

Personal portfolio built with Next.js, showcasing my projects, skills and experience, with an AI assistant that answers questions about my work and background.

## Tech stack

- **Frontend:** Next.js (App Router), React, TypeScript, Tailwind CSS, shadcn/ui, TanStack Query
- **AI assistant:** floating chat widget backed by a FastAPI + LangChain + Chroma RAG API (see [chatbot-backend](./chatbot-backend))
- **Tooling:** Bun, ESLint, GitHub Actions (CI, CodeQL, Gitleaks), Dependabot

## Getting Started

```bash
bun install
cp .env.example .env.local
bun dev
```

Open [http://localhost:3000](http://localhost:3000).

### Chat widget

The widget calls the backend at `NEXT_PUBLIC_CHATBOT_URL`. In `.env.local`:

```
NEXT_PUBLIC_CHATBOT_URL=http://localhost:8000
```

Start the backend first (see [`chatbot-backend/README.md`](./chatbot-backend/README.md)).

## Scripts

| Command | Description |
|---------|-------------|
| `bun dev` | Start the dev server |
| `bun run lint` | Run ESLint |
| `bun run build` | Production build |
| `bun run scan:secrets` | Scan for secrets with Gitleaks |

## Deployment

The frontend deploys on Vercel. The chatbot API is hosted separately and is not yet deployed.
