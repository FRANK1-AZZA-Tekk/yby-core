"""Auth mínima para o orquestrador (token local / gateway)."""

from __future__ import annotations

from fastapi import Header, HTTPException

from app.settings import get_settings


async def require_api_token(
    x_api_token: str | None = Header(default=None, alias="X-API-Token"),
    authorization: str | None = Header(default=None),
) -> None:
    settings = get_settings()
    if not settings.yby_require_auth:
        return

    expected = settings.yby_api_token.strip()
    if not expected:
        raise HTTPException(
            status_code=503,
            detail="YBY_REQUIRE_AUTH=true mas YBY_API_TOKEN está vazio.",
        )

    bearer = None
    if authorization and authorization.lower().startswith("bearer "):
        bearer = authorization.split(" ", 1)[1].strip()

    provided = (x_api_token or bearer or "").strip()
    if provided != expected:
        raise HTTPException(status_code=401, detail="Token inválido.")
