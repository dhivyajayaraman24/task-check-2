from __future__ import annotations

import asyncio
import json
import logging
from datetime import UTC, datetime
from typing import Any

from api.main import DatabaseSettings, run_migrations

LOGGER = logging.getLogger("buildiq.worker")
DEFAULT_REQUEST_ID = "worker"


class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        payload: dict[str, Any] = {
            "level": record.levelname,
            "time": datetime.fromtimestamp(record.created, tz=UTC).isoformat(),
            "request_id": getattr(record, "request_id", DEFAULT_REQUEST_ID),
            "message": record.getMessage(),
        }
        database = getattr(record, "database", None)
        if database:
            payload["database"] = database
        return json.dumps(payload, separators=(",", ":"))


async def run_once() -> None:
    settings = DatabaseSettings.from_environment()
    run_migrations(settings)
    LOGGER.info(
        "durable job worker boundary ready",
        extra={"database": "sqlite-fallback" if settings.is_sqlite else "postgresql"},
    )


def main() -> None:
    handler = logging.StreamHandler()
    handler.setFormatter(JsonFormatter())
    logging.basicConfig(level=logging.INFO, handlers=[handler], force=True)
    asyncio.run(run_once())


if __name__ == "__main__":
    main()
