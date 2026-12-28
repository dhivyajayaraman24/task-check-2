from __future__ import annotations

import logging
import os
import sqlite3
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict
from starlette.middleware.sessions import SessionMiddleware

from api.identity import router as identity_router

LOGGER = logging.getLogger("buildiq.api")
DEFAULT_SQLITE_PATH = Path(__file__).resolve().parents[1] / "local.sqlite3"


class DatabaseSettings(BaseModel):
    """Runtime database settings shared by the API and worker."""

    model_config = ConfigDict(frozen=True)

    url: str
    is_sqlite: bool

    @classmethod
    def from_environment(cls) -> DatabaseSettings:
        database_url = os.environ.get("DATABASE_URL", "").strip()
        if database_url:
            return cls(url=database_url, is_sqlite=database_url.startswith("sqlite"))
        return cls(url=f"sqlite:///{DEFAULT_SQLITE_PATH}", is_sqlite=True)


def _sqlite_path_from_url(database_url: str) -> Path:
    if not database_url.startswith("sqlite:///"):
        msg = "Only sqlite:/// URLs are supported by the local fallback adapter."
        raise ValueError(msg)
    return Path(database_url.removeprefix("sqlite:///"))


def run_migrations(settings: DatabaseSettings) -> None:
    """Create durable job and append-only audit extension points for local preview."""

    if not settings.is_sqlite:
        LOGGER.info("PostgreSQL configured; managed migrations are expected upstream.")
        return

    database_path = _sqlite_path_from_url(settings.url)
    database_path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(database_path)
    try:
        connection.execute("PRAGMA journal_mode=WAL")
        connection.execute("PRAGMA foreign_keys=ON")
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS audit_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                occurred_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
                actor_id TEXT NOT NULL,
                action TEXT NOT NULL,
                resource_type TEXT NOT NULL,
                resource_id TEXT NOT NULL,
                metadata_json TEXT NOT NULL DEFAULT '{}'
            )
            """
        )
        connection.execute(
            """
            CREATE TRIGGER IF NOT EXISTS audit_log_no_update
            BEFORE UPDATE ON audit_log
            BEGIN
                SELECT RAISE(ABORT, 'audit_log is append-only');
            END
            """
        )
        connection.execute(
            """
            CREATE TRIGGER IF NOT EXISTS audit_log_no_delete
            BEFORE DELETE ON audit_log
            BEGIN
                SELECT RAISE(ABORT, 'audit_log is append-only');
            END
            """
        )
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS durable_jobs (
                id TEXT PRIMARY KEY,
                kind TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'queued',
                payload_json TEXT NOT NULL DEFAULT '{}',
                run_after TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
                attempts INTEGER NOT NULL DEFAULT 0,
                locked_at TEXT,
                last_error TEXT,
                created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
                updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
            )
            """
        )
        connection.commit()
    finally:
        connection.close()


def create_app() -> FastAPI:
    settings = DatabaseSettings.from_environment()

    @asynccontextmanager
    async def lifespan(application: FastAPI) -> AsyncIterator[None]:
        run_migrations(settings)
        application.state.database_settings = settings
        yield

    application = FastAPI(
        title="BuildIQ Gym Management API",
        version="0.1.0",
        lifespan=lifespan,
        openapi_url="/api/openapi.json",
    )
    session_secret = os.environ.get("SESSION_SECRET") or os.urandom(32).hex()
    application.add_middleware(
        SessionMiddleware,
        secret_key=session_secret,
        https_only=os.environ.get("SESSION_COOKIE_SECURE", "false").lower() == "true",
        same_site="lax",
        max_age=60 * 60 * 8,
    )
    application.add_middleware(
        CORSMiddleware,
        allow_origins=[],
        allow_credentials=True,
        allow_methods=["GET", "POST"],
        allow_headers=["Content-Type", "X-Request-ID"],
    )
    application.include_router(identity_router)

    @application.get("/api/health")
    async def health(_request: Request) -> dict[str, str]:
        return {"status": "ok"}

    @application.get("/api/ready")
    async def ready(request: Request) -> dict[str, str]:
        configured_settings = getattr(request.app.state, "database_settings", None)
        database = "sqlite-fallback"
        if isinstance(configured_settings, DatabaseSettings) and not configured_settings.is_sqlite:
            database = "postgresql"
        return {"status": "ok", "database": database}

    return application


app = create_app()
