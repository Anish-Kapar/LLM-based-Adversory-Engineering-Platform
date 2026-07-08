from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.database import Base, engine
from app.logging_config import setup_logging
from app.api.routes import rounds, llm

setup_logging()


def create_app() -> FastAPI:
    """
    App factory pattern: building the app inside a function (instead of at
    module level) makes it easy to spin up isolated app instances for
    testing later, without import side-effects.
    """
    app = FastAPI(
        title="LLM-Powered Adversary Engineering Platform",
        version="0.1.0",
    )

    # Frontend (React on a different port) needs CORS enabled to call this API.
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:5173"],  # Vite's default dev port
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Day 2: auto-create tables on startup. Fine for a student project at
    # this stage - a real production app would use Alembic migrations
    # instead, so schema changes are tracked and reversible. We can add
    # that later if the schema grows more complex.
    Base.metadata.create_all(bind=engine)

    app.include_router(rounds.router)
    app.include_router(llm.router)

    @app.get("/health")
    def health_check():
        return {"status": "ok", "environment": settings.environment}

    return app


app = create_app()
