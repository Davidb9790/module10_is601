import pytest
from sqlalchemy.exc import IntegrityError

from app.models.user import User


# ---------------------------------------------------------
# Register() Tests
# ---------------------------------------------------------

def test_register_success(db_session):
    user_data = {
        "first_name": "John",
        "last_name": "Doe",
        "email": "john@example.com",
        "username": "johndoe",
        "password": "SecurePass123"
    }

    user = User.register(db_session, user_data)

    assert user.id is not None
    assert user.email == "john@example.com"
    assert user.username == "johndoe"
    assert user.verify_password("SecurePass123") is True


def test_register_duplicate_email(db_session):
    user1 = {
        "first_name": "John",
        "last_name": "Doe",
        "email": "dup@example.com",
        "username": "user1",
        "password": "SecurePass123"
    }
    User.register(db_session, user1)

    user2 = {
        "first_name": "Jane",
        "last_name": "Smith",
        "email": "dup@example.com",  # duplicate
        "username": "user2",
        "password": "SecurePass123"
    }

    with pytest.raises(ValueError):
        User.register(db_session, user2)


def test_register_duplicate_username(db_session):
    user1 = {
        "first_name": "John",
        "last_name": "Doe",
        "email": "unique1@example.com",
        "username": "sameuser",
        "password": "SecurePass123"
    }
    User.register(db_session, user1)

    user2 = {
        "first_name": "Jane",
        "last_name": "Smith",
        "email": "unique2@example.com",
        "username": "sameuser",  # duplicate
        "password": "SecurePass123"
    }

    with pytest.raises(ValueError):
        User.register(db_session, user2)


# ---------------------------------------------------------
# Authenticate() Tests
# ---------------------------------------------------------

def test_authenticate_success(db_session):
    user_data = {
        "first_name": "John",
        "last_name": "Doe",
        "email": "auth@example.com",
        "username": "authuser",
        "password": "SecurePass123"
    }
    User.register(db_session, user_data)

    authenticated = User.authenticate(
        db_session,
        username="authuser",
        password="SecurePass123"
    )

    assert authenticated is not None
    assert authenticated["user"]["email"] == "auth@example.com"
    assert authenticated["user"]["username"] == "authuser"
    assert "access_token" in authenticated


def test_authenticate_by_email(db_session):
    user_data = {
        "first_name": "John",
        "last_name": "Doe",
        "email": "login@example.com",
        "username": "loginuser",
        "password": "SecurePass123"
    }
    User.register(db_session, user_data)

    authenticated = User.authenticate(
        db_session,
        username="login@example.com",  # email works too
        password="SecurePass123"
    )

    assert authenticated is not None
    assert authenticated["user"]["email"] == "login@example.com"


def test_authenticate_wrong_password(db_session):
    user_data = {
        "first_name": "John",
        "last_name": "Doe",
        "email": "wrongpass@example.com",
        "username": "wrongpassuser",
        "password": "SecurePass123"
    }
    User.register(db_session, user_data)

    result = User.authenticate(
        db_session,
        username="wrongpassuser",
        password="NotThePassword"
    )

    assert result is None


def test_authenticate_nonexistent_user(db_session):
    result = User.authenticate(
        db_session,
        username="doesnotexist",
        password="anything"
    )

    assert result is None
