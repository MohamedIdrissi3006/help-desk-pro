import uuid

import pytest
from fastapi.testclient import TestClient

from app.core.database import SessionLocal
from app.main import app
from app.models import Department, Role, User
from app.utils.password_hasher import PasswordHasher

client = TestClient(app)


@pytest.fixture
def credentials():
    db = SessionLocal()
    dept = Department(name=f"dept-{uuid.uuid4()}")
    db.add(dept)
    db.commit()
    email = f"{uuid.uuid4()}@test.com"
    user = User(
        full_name="Test",
        email=email,
        password_hash=PasswordHasher().hash("secret123"),
        role=Role.EMPLOYEE,
        department_id=dept.id,
    )
    db.add(user)
    db.commit()
    yield email, "secret123"
    db.delete(user)
    db.flush()
    db.delete(dept)
    db.commit()
    db.close()


def test_login_returns_token(credentials):
    email, password = credentials
    response = client.post("/auth/login", json={"email": email, "password": password})
    assert response.status_code == 200
    assert response.json()["token_type"] == "bearer"


def test_login_wrong_password(credentials):
    email, _ = credentials
    response = client.post("/auth/login", json={"email": email, "password": "wrong"})
    assert response.status_code == 401


def test_me_with_token(credentials):
    email, password = credentials
    token = client.post(
        "/auth/login", json={"email": email, "password": password}
    ).json()["access_token"]
    response = client.get("/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert response.json()["email"] == email
    assert "password_hash" not in response.json()


def test_me_without_token():
    response = client.get("/auth/me")
    assert response.status_code in (401, 403)