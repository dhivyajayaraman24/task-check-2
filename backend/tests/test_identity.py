from __future__ import annotations

from urllib.parse import parse_qs, urlparse

import pytest
from fastapi.testclient import TestClient

import api.identity as identity
from api.main import create_app


def _configure_identity(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("OIDC_AUTHORIZATION_URL", "https://identity.example.test/authorize")
    monkeypatch.setenv("OIDC_TOKEN_URL", "https://identity.example.test/token")
    monkeypatch.setenv("OIDC_CLIENT_ID", "client-id")
    monkeypatch.setenv("OIDC_CLIENT_SECRET", "client-secret")
    monkeypatch.setenv("OIDC_REDIRECT_URI", "http://localhost/api/v1/auth/callback")


def test_ac_002_session_defaults_to_signed_out(monkeypatch, tmp_path):
    """
    feature_id=2d4a83920d6d49b8be0a4ef3d3d105a2
    run_id=2d4a83920d6d49b8be0a4ef3d3d105a2
    task_id=TASK-002 acceptance_criterion=AC-002
    Verifies the backend session response drives a signed-out account state.
    """
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{tmp_path / 'session.sqlite3'}")

    with TestClient(create_app()) as client:
        response = client.get("/api/v1/session")

    assert response.status_code == 200
    assert response.json() == {"signedIn": False, "actor": None, "scope": []}


def test_ac_002_login_redirect_uses_configured_provider(
    monkeypatch,
    tmp_path,
):
    """
    feature_id=2d4a83920d6d49b8be0a4ef3d3d105a2
    run_id=2d4a83920d6d49b8be0a4ef3d3d105a2
    task_id=TASK-002 acceptance_criterion=AC-002
    Verifies the relative login endpoint starts the server-side identity redirect.
    """
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{tmp_path / 'login.sqlite3'}")
    _configure_identity(monkeypatch)

    with TestClient(create_app()) as client:
        response = client.get("/api/v1/auth/login", follow_redirects=False)

    assert response.status_code == 302
    location = response.headers["location"]
    parsed = urlparse(location)
    query = parse_qs(parsed.query)
    assert f"{parsed.scheme}://{parsed.netloc}{parsed.path}" == "https://identity.example.test/authorize"
    assert query["client_id"] == ["client-id"]
    assert query["response_type"] == ["code"]
    assert query["code_challenge_method"] == ["S256"]


def test_ac_002_callback_stores_public_session(monkeypatch, tmp_path):
    """
    feature_id=2d4a83920d6d49b8be0a4ef3d3d105a2
    run_id=2d4a83920d6d49b8be0a4ef3d3d105a2
    task_id=TASK-002 acceptance_criterion=AC-002
    Verifies a successful callback exposes the authenticated session shape to the UI.
    """
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{tmp_path / 'callback.sqlite3'}")
    _configure_identity(monkeypatch)

    class FakeTokenResponse:
        def raise_for_status(self) -> None:
            return None

        def json(self) -> dict[str, str]:
            return {"sub": "manager-1", "name": "Riley Manager", "scope": "manager trainer"}

    class FakeAsyncClient:
        def __init__(self, timeout: float) -> None:
            self.timeout = timeout

        async def __aenter__(self) -> FakeAsyncClient:
            return self

        async def __aexit__(self, *_exc_info: object) -> None:
            return None

        async def post(self, *_args: object, **_kwargs: object) -> FakeTokenResponse:
            return FakeTokenResponse()

    monkeypatch.setattr(identity.httpx, "AsyncClient", FakeAsyncClient)

    with TestClient(create_app()) as client:
        login_response = client.get("/api/v1/auth/login", follow_redirects=False)
        state = parse_qs(urlparse(login_response.headers["location"]).query)["state"][0]
        callback_response = client.get(
            f"/api/v1/auth/callback?code=auth-code&state={state}",
            follow_redirects=False,
        )
        session_response = client.get("/api/v1/session")

    assert callback_response.status_code == 302
    assert callback_response.headers["location"] == "/"
    assert session_response.json() == {
        "signedIn": True,
        "actor": {
            "id": "manager-1",
            "kind": "managed_identity",
            "displayName": "Riley Manager",
        },
        "scope": ["manager", "trainer"],
    }


def test_ac_002_rejected_callback_and_logout_are_sanitized(monkeypatch, tmp_path):
    """
    feature_id=2d4a83920d6d49b8be0a4ef3d3d105a2
    run_id=2d4a83920d6d49b8be0a4ef3d3d105a2
    task_id=TASK-002 acceptance_criterion=AC-002
    Verifies rejected callbacks and logout expose sanitized identity outcomes.
    """
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{tmp_path / 'rejected.sqlite3'}")

    with TestClient(create_app()) as client:
        rejected = client.get("/api/v1/auth/callback?code=auth-code&state=bad-state")
        logout = client.post("/api/v1/auth/logout")

    assert rejected.status_code == 400
    assert rejected.json() == {"detail": "Authentication callback was rejected."}
    assert logout.status_code == 200
    assert logout.json() == {"signedOut": True}
