import secrets
import urllib.parse

import httpx
from pydantic import BaseModel


class TokenResponse(BaseModel):
    id_token: str | None = None


class TokenInfoResponse(BaseModel):
    sub: str
    email: str
    email_verified: bool
    given_name: str | None = None
    family_name: str | None = None


class GoogleAuthService:
    _scope = "openid", "email", "profile"

    def __init__(self, client_id: str, client_secret: str) -> None:
        self._client_id = client_id
        self._client_secret = client_secret

    @staticmethod
    def generate_state() -> str:
        return secrets.token_urlsafe(32)

    def build_auth_url(self, state: str, redirect_uri: str) -> str:
        params = {
            "client_id": self._client_id,
            "redirect_uri": redirect_uri,
            "response_type": "code",
            "scope": " ".join(self._scope),
            "state": state,
            "prompt": "select_account",
        }
        url = "https://accounts.google.com/o/oauth2/v2/auth"
        return f"{url}?{urllib.parse.urlencode(params)}"

    def is_valid_state(self, state: str | None, session_state: str | None) -> bool:
        return bool(state) and bool(session_state) and secrets.compare_digest(state, session_state)

    def get_token(self, code: str, redirect_uri: str) -> TokenResponse:
        response = httpx.post(
            "https://oauth2.googleapis.com/token",
            data={
                "code": code,
                "client_id": self._client_id,
                "client_secret": self._client_secret,
                "redirect_uri": redirect_uri,
                "grant_type": "authorization_code",
            },
            timeout=10,
        )

        response.raise_for_status()

        return TokenResponse.model_validate_json(response.content)

    def get_token_info(self, id_token: str) -> TokenInfoResponse:
        response = httpx.get(
            "https://oauth2.googleapis.com/tokeninfo",
            params={"id_token": id_token},
            timeout=10,
        )

        response.raise_for_status()

        return TokenInfoResponse.model_validate_json(response.content)
