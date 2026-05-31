from datetime import datetime, timedelta, timezone
import os

import jwt
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="JWT FastAPI Demo")

SECRET_KEY = os.getenv("JWT_SECRET_KEY", "change-this-secret-key-at-least-32-bytes")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_SECONDS = 300
REFRESH_TOKEN_EXPIRE_SECONDS = 3600


class LoginRequest(BaseModel):
    username: str
    password: str


class RefreshRequest(BaseModel):
    refresh_token: str


def _create_token(subject: str, expires_in_seconds: int, token_type: str) -> str:
    now = datetime.now(timezone.utc)
    payload = {
        "sub": subject,
        "type": token_type,
        "iat": now,
        "exp": now + timedelta(seconds=expires_in_seconds),
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/token")
def token(body: LoginRequest) -> dict[str, str | int]:
    if body.username != "admin" or body.password != "admin123":
        raise HTTPException(status_code=401, detail="Invalid credentials")

    return {
        "access_token": _create_token("admin", ACCESS_TOKEN_EXPIRE_SECONDS, "access"),
        "refresh_token": _create_token("admin", REFRESH_TOKEN_EXPIRE_SECONDS, "refresh"),
        "token_type": "bearer",
        "expires_in": ACCESS_TOKEN_EXPIRE_SECONDS,
    }


@app.post("/refresh")
def refresh(body: RefreshRequest) -> dict[str, str | int]:
    try:
        payload = jwt.decode(body.refresh_token, SECRET_KEY, algorithms=[ALGORITHM])
    except jwt.InvalidTokenError as exc:
        raise HTTPException(status_code=401, detail="Invalid refresh token") from exc

    if payload.get("type") != "refresh" or payload.get("sub") != "admin":
        raise HTTPException(status_code=401, detail="Invalid refresh token")

    return {
        "access_token": _create_token("admin", ACCESS_TOKEN_EXPIRE_SECONDS, "access"),
        "token_type": "bearer",
        "expires_in": ACCESS_TOKEN_EXPIRE_SECONDS,
    }
