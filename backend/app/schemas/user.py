from pydantic import BaseModel, ConfigDict

from app.models import Role


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    full_name: str
    email: str
    phone_number: str | None
    role: Role
    department_id: int
    is_active: bool