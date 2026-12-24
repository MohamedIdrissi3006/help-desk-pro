from datetime import datetime, timedelta, timezone

import jwt

from app.core.config import settings


class JwtHandler:
    def create_token(self, user_id: int) -> str:
        expires_at = datetime.now(timezone.utc) + timedelta(
            minutes=settings.access_token_expire_minutes
        )
        payload = {"sub": str(user_id), "exp": expires_at}
        return jwt.encode(payload, settings.secret_key, algorithm=settings.jwt_algorithm)

    def decode_token(self, token: str) -> int | None:
        try:
            payload = jwt.decode(
                token, settings.secret_key, algorithms=[settings.jwt_algorithm]
            )
            return int(payload["sub"])
        except (jwt.PyJWTError, KeyError, ValueError):
            return None