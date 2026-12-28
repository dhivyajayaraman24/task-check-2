from __future__ import annotations

import asyncio
import importlib.util
import json
import logging
from pathlib import Path

WORKER_PATH = Path(__file__).resolve().parents[1] / "worker.py"
WORKER_SPEC = importlib.util.spec_from_file_location("worker", WORKER_PATH)
assert WORKER_SPEC is not None
worker = importlib.util.module_from_spec(WORKER_SPEC)
assert WORKER_SPEC.loader is not None
WORKER_SPEC.loader.exec_module(worker)


def test_worker_json_formatter_includes_request_and_database() -> None:
    record = logging.LogRecord(
        name="buildiq.worker",
        level=logging.INFO,
        pathname=__file__,
        lineno=1,
        msg="durable job worker boundary ready",
        args=(),
        exc_info=None,
    )
    record.request_id = "req-1"
    record.database = "sqlite-fallback"

    payload = json.loads(worker.JsonFormatter().format(record))

    assert payload["level"] == "INFO"
    assert payload["request_id"] == "req-1"
    assert payload["message"] == "durable job worker boundary ready"
    assert payload["database"] == "sqlite-fallback"


def test_worker_run_once_uses_runtime_database_settings(monkeypatch, tmp_path) -> None:
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{tmp_path / 'worker.sqlite3'}")

    asyncio.run(worker.run_once())

    assert (tmp_path / "worker.sqlite3").exists()
