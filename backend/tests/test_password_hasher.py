from app.utils.password_hasher import PasswordHasher

hasher = PasswordHasher()


def test_hash_is_not_the_plain_password():
    assert hasher.hash("secret123") != "secret123"


def test_correct_password_verifies():
    password_hash = hasher.hash("secret123")
    assert hasher.verify("secret123", password_hash) is True


def test_wrong_password_fails():
    password_hash = hasher.hash("secret123")
    assert hasher.verify("wrong", password_hash) is False


def test_same_password_gives_different_hashes():
    assert hasher.hash("secret123") != hasher.hash("secret123")