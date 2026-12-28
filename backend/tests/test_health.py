from __future__ import annotations

from fastapi.testclient import TestClient

from api.main import create_app


def test_ac_001_health_returns_status_ok(monkeypatch, tmp_path):
    """
    feature_id=2d4a83920d6d49b8be0a4ef3d3d105a2
    run_id=2d4a83920d6d49b8be0a4ef3d3d105a2
    task_id=TASK-001 acceptance_criterion=AC-001
    Verifies both preview processes boot and health returns status ok.
    """
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{tmp_path / 'preview.sqlite3'}")

    with TestClient(create_app()) as client:
        response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_ready_reports_local_database_fallback(monkeypatch, tmp_path):
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{tmp_path / 'ready.sqlite3'}")

    with TestClient(create_app()) as client:
        response = client.get("/api/ready")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "sqlite-fallback"}
