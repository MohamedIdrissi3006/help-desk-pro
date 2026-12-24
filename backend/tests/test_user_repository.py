import uuid

from app.core.database import SessionLocal
from app.models import Department, Role, User
from app.repositories.user_repository import UserRepository


def test_save_and_find_user():
    db = SessionLocal()
    try:
        dept = Department(name=f"dept-{uuid.uuid4()}")
        db.add(dept)
        db.commit()

        email = f"{uuid.uuid4()}@test.com"
        repo = UserRepository(db)
        user = repo.save(
            User(full_name="Test", email=email, password_hash="x",
                 role=Role.EMPLOYEE, department_id=dept.id)
        )

        assert repo.find_by_email(email).id == user.id
        assert repo.find_by_id(user.id).email == email
        assert repo.find_by_email("missing@test.com") is None

        db.delete(user)
        db.flush()
        db.delete(dept)
        db.commit()
    finally:
        db.close()