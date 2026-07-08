# LLM-Powered Adversary Engineering Platform

Autonomous Red/Blue LLM agents simulating attack and defense inside an
isolated sandbox, coordinated by a Purple Team orchestrator that scores
detection performance and reconstructs an evidence timeline.

C3R Cybersecurity, AI Security & AI-Driven Security Project Development
Programme 2026, Chitkara University — Adversary Engineering Group.

## Tech stack

- Backend: FastAPI, LangGraph, SQLAlchemy, SQLite
- LLM: Gemini API
- Frontend: React (Vite) + Tailwind
- Target environment: Docker (DVWA, OWASP Juice Shop) — isolated, no external exposure
- CI: GitHub Actions

## Local setup (backend)

```bash
cd backend
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # then fill in your GEMINI_API_KEY
uvicorn app.main:app --reload
```

Visit `http://localhost:8000/health` to confirm it's running.

## Local setup (target environment)

```bash
docker compose -f target_env/docker-compose.yml up -d
```

- DVWA: http://localhost:8081
- Juice Shop: http://localhost:8082

Both are bound to `127.0.0.1` only — not reachable from outside this machine.

## Branch strategy

- `main` — always stable/demo-ready, protected
- `dev` — integration branch, features merge here first
- `feature/<short-name>` — one branch per task, e.g. `feature/red-agent-recon`

Workflow: branch off `dev` -> commit -> open PR into `dev` -> at least one
teammate reviews -> merge. `dev` merges into `main` only at week milestones.

## Team

| Name | GitHub |
|---|---|
| Animesh Soni | [@AnimeshSoni777](https://github.com/AnimeshSoni777) |
| Anish Kapar | [@Anish-Kapar](https://github.com/Anish-Kapar) |
| Ajay Kumar | [@AJAY-KUMAR-0](https://github.com/AJAY-KUMAR-0) |
| Aryan Lagwal | [@aryanlagwal09](https://github.com/aryanlagwal09) |