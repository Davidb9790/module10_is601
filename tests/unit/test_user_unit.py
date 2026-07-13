import uuid
from datetime import timedelta

from app.models.user import User


# ---------------------------------------------------------
# Password Hashing Tests
# ---------------------------------------------------------

def test_hash_password():
    raw_password = "SecurePass123"
    hashed = User.hash_password(raw_password)

    # Hash should not match raw password
    assert hashed != raw_password
    assert isinstance(hashed, str)

    # bcrypt hashes start with $2a$, $2b$, or $2y$
    assert hashed.startswith("$2")


def test_verify_password():
    raw_password = "SecurePass123"
    hashed = User.hash_password(raw_password)

    # Create a temporary user instance with hashed password
    user = User(password=hashed)

    assert user.verify_password(raw_password) is True
    assert user.verify_password("WrongPassword") is False


# ---------------------------------------------------------
# Token Creation Tests
# ---------------------------------------------------------

def test_create_access_token():
    token = User.create_access_token({"sub": "123"})
    assert isinstance(token, str)
    assert len(token) > 10  # basic sanity check


# ---------------------------------------------------------
# Token Verification Tests
# ---------------------------------------------------------

def test_verify_token_valid():
    user_id = str(uuid.uuid4())
    token = User.create_access_token({"sub": user_id})

    decoded = User.verify_token(token)
    assert decoded == uuid.UUID(user_id)


def test_verify_token_invalid():
    decoded = User.verify_token("not-a-real-token")
    assert decoded is None


def test_verify_token_expired():
    user_id = str(uuid.uuid4())

    # Create a token that is already expired
    expired_token = User.create_access_token(
        {"sub": user_id},
        expires_delta=timedelta(seconds=-1)
    )

    decoded = User.verify_token(expired_token)
    assert decoded is None
