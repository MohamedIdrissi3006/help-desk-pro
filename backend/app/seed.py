from sqlalchemy import select

from app.core.config import settings
from app.core.database import SessionLocal
from app.models import Department, Role, User
from app.utils.password_hasher import PasswordHasher


def seed() -> None:
    if not settings.first_admin_email or not settings.first_admin_password:
        raise SystemExit("Set FIRST_ADMIN_EMAIL and FIRST_ADMIN_PASSWORD first")

    with SessionLocal() as db:
        it = db.scalar(select(Department).where(Department.name == "IT"))
        if it is None:
            it = Department(name="IT", is_global=True)
            db.add(it)
            db.flush()

        admin = db.scalar(select(User).where(User.email == settings.first_admin_email))
        if admin is None:
            db.add(
                User(
                    full_name="Admin",
                    email=settings.first_admin_email,
                    password_hash=PasswordHasher().hash(settings.first_admin_password),
                    role=Role.ADMIN,
                    department_id=it.id,
                )
            )
        db.commit()


if __name__ == "__main__":
    seed()