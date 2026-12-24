from fastapi import APIRouter, Depends

from app.dependencies.role_checker import get_auth_service, get_current_user
from app.models import User
from app.schemas.auth import LoginRequest
from app.schemas.token import TokenResponse
from app.schemas.user import UserResponse
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=TokenResponse)
def login(data: LoginRequest, auth_service: AuthService = Depends(get_auth_service)):
    token = auth_service.login(data.email, data.password)
    return TokenResponse(access_token=token)


@router.get("/me", response_model=UserResponse)
def me(current_user: User = Depends(get_current_user)):
    return current_user