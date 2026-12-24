from fastapi import HTTPException, status

from app.models import User
from app.repositories.user_repository import UserRepository
from app.utils.jwt_handler import JwtHandler
from app.utils.password_hasher import PasswordHasher


class AuthService:
    def __init__(self, user_repository: UserRepository):
        self.users = user_repository
        self.hasher = PasswordHasher()
        self.jwt = JwtHandler()

    def login(self, email: str, password: str) -> str:
        user = self.users.find_by_email(email.lower())
        if (
            user is None
            or not user.is_active
            or not self.hasher.verify(password, user.password_hash)
        ):
            raise HTTPException(
                status.HTTP_401_UNAUTHORIZED, "Invalid email or password"
            )
        return self.jwt.create_token(user.id)

    def get_current_user(self, token: str) -> User:
        user_id = self.jwt.decode_token(token)
        user = self.users.find_by_id(user_id) if user_id is not None else None
        if user is None or not user.is_active:
            raise HTTPException(
                status.HTTP_401_UNAUTHORIZED, "Invalid or expired token"
            )
        return user