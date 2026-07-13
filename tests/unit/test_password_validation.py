import pytest
from pydantic import ValidationError

from app.schemas.base import UserCreate


# ---------------------------------------------------------
# Helper: Base valid user data
# ---------------------------------------------------------

def valid_user_data(password="SecurePass123"):
    return {
        "first_name": "John",
        "last_name": "Doe",
        "email": "john@example.com",
        "username": "johndoe",
        "password": password,
    }


# ---------------------------------------------------------
# Missing Password
# ---------------------------------------------------------

def test_password_missing():
    data = valid_user_data()
    data.pop("password")

    with pytest.raises(TypeError):
        UserCreate(**data)


# ---------------------------------------------------------
# Too Short
# ---------------------------------------------------------

def test_password_too_short():
    data = valid_user_data(password="Ab1")
    with pytest.raises(ValueError):
        UserCreate(**data)


# ---------------------------------------------------------
# No Uppercase Letter
# ---------------------------------------------------------

def test_password_no_uppercase():
    data = valid_user_data(password="lowercase123")
    with pytest.raises(ValueError):
        UserCreate(**data)


# ---------------------------------------------------------
# No Lowercase Letter
# ---------------------------------------------------------

def test_password_no_lowercase():
    data = valid_user_data(password="UPPERCASE123")
    with pytest.raises(ValueError):
        UserCreate(**data)


# ---------------------------------------------------------
# No Digit
# ---------------------------------------------------------

def test_password_no_digit():
    data = valid_user_data(password="NoDigitsHere")
    with pytest.raises(ValueError):
        UserCreate(**data)


# ---------------------------------------------------------
# Valid Password
# ---------------------------------------------------------

def test_password_valid():
    data = valid_user_data(password="ValidPass123")
    user = UserCreate(**data)

    assert user.password == "ValidPass123"
