from __future__ import annotations

import base64
import hashlib
import os
import secrets
from typing import Any
from urllib.parse import urlencode

import httpx
from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import RedirectResponse
from pydantic import AnyHttpUrl, BaseModel, Field, ValidationError

router = APIRouter(prefix="/api/v1", tags=["identity"])


class IdentitySettings(BaseModel):
    authorization_url: AnyHttpUrl | None = None
    token_url: AnyHttpUrl | None = None
    client_id: str | None = None
    client_secret: str | None = None
    redirect_uri: str = "http://localhost:8000/api/v1/auth/callback"
    scopes: str = "openid profile email"
    timeout_seconds: float = Field(default=5.0, ge=1.0, le=15.0)

    @classmethod
    def from_environment(cls) -> IdentitySettings:
        return cls(
            authorization_url=os.environ.get("OIDC_AUTHORIZATION_URL") or None,
            token_url=os.environ.get("OIDC_TOKEN_URL") or None,
            client_id=os.environ.get("OIDC_CLIENT_ID") or None,
            client_secret=os.environ.get("OIDC_CLIENT_SECRET") or None,
            redirect_uri=os.environ.get(
                "OIDC_REDIRECT_URI",
                "http://localhost:8000/api/v1/auth/callback",
            ),
            scopes=os.environ.get("OIDC_SCOPES", "openid profile email"),
            timeout_seconds=float(os.environ.get("OIDC_TIMEOUT_SECONDS", "5")),
        )

    @property
    def configured(self) -> bool:
        return all(
            [
                self.authorization_url,
                self.token_url,
                self.client_id,
                self.client_secret,
            ],
        )


def _public_session(actor: dict[str, Any] | None) -> dict[str, Any]:
    if not actor:
        return {"signedIn": False, "actor": None, "scope": []}
    return {
        "signedIn": True,
        "actor": {
            "id": actor["id"],
            "kind": actor["kind"],
            "displayName": actor.get("displayName"),
        },
        "scope": actor.get("scope", []),
    }


def _state_token() -> str:
    return secrets.token_urlsafe(32)


def _pkce_verifier() -> str:
    return secrets.token_urlsafe(64)


def _pkce_challenge(verifier: str) -> str:
    digest = hashlib.sha256(verifier.encode("ascii")).digest()
    return base64.urlsafe_b64encode(digest).rstrip(b"=").decode("ascii")


def _resolve_actor(token_payload: dict[str, Any]) -> dict[str, Any]:
    subject = str(token_payload.get("sub") or "managed-identity")
    raw_scope = token_payload.get("scope") or token_payload.get("scp") or ""
    scopes = raw_scope.split() if isinstance(raw_scope, str) else []
    return {
        "id": subject,
        "kind": "managed_identity",
        "displayName": token_payload.get("name"),
        "scope": sorted(set(scopes)),
    }


@router.get("/session")
async def session(request: Request) -> dict[str, Any]:
    actor = request.session.get("actor")
    return _public_session(actor if isinstance(actor, dict) else None)


@router.get("/auth/login")
async def login(request: Request) -> RedirectResponse:
    try:
        settings = IdentitySettings.from_environment()
    except (TypeError, ValueError, ValidationError) as exc:
        raise HTTPException(status_code=503, detail="Identity provider is unavailable.") from exc

    if not settings.configured:
        raise HTTPException(status_code=503, detail="Identity provider is unavailable.")

    state = _state_token()
    verifier = _pkce_verifier()
    request.session["auth_state"] = state
    request.session["pkce_verifier"] = verifier

    query = urlencode(
        {
            "response_type": "code",
            "client_id": settings.client_id,
            "redirect_uri": settings.redirect_uri,
            "scope": settings.scopes,
            "state": state,
            "code_challenge": _pkce_challenge(verifier),
            "code_challenge_method": "S256",
        },
    )
    return RedirectResponse(f"{settings.authorization_url}?{query}", status_code=302)


@router.get("/auth/callback")
async def callback(request: Request, code: str, state: str) -> RedirectResponse:
    expected_state = request.session.pop("auth_state", None)
    verifier = request.session.pop("pkce_verifier", None)
    if not expected_state or not secrets.compare_digest(expected_state, state) or not verifier:
        raise HTTPException(status_code=400, detail="Authentication callback was rejected.")

    try:
        settings = IdentitySettings.from_environment()
    except (TypeError, ValueError, ValidationError) as exc:
        raise HTTPException(status_code=503, detail="Identity provider is unavailable.") from exc

    if not settings.configured:
        raise HTTPException(status_code=503, detail="Identity provider is unavailable.")

    try:
        async with httpx.AsyncClient(timeout=settings.timeout_seconds) as client:
            response = await client.post(
                str(settings.token_url),
                data={
                    "grant_type": "authorization_code",
                    "code": code,
                    "redirect_uri": settings.redirect_uri,
                    "client_id": settings.client_id,
                    "client_secret": settings.client_secret,
                    "code_verifier": verifier,
                },
                headers={"Accept": "application/json"},
            )
            response.raise_for_status()
            token_payload = response.json()
    except (httpx.HTTPError, ValueError) as exc:
        raise HTTPException(status_code=502, detail="Identity provider exchange failed.") from exc

    request.session["actor"] = _resolve_actor(token_payload)
    return RedirectResponse("/", status_code=302)


@router.post("/auth/logout")
async def logout(request: Request) -> dict[str, bool]:
    request.session.clear()
    return {"signedOut": True}
