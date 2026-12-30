import pytest
from django.contrib.auth import get_user_model

User = get_user_model()

@pytest.mark.django_db
def test_create_user():
    """Test creating a new user"""
    username = "testuser"
    email = "test@example.com"
    password = "testpass123"
    user = User.objects.create_user(
        username=username,
        email=email,
        password=password
    )

    assert user.username == username
    assert user.email == email
    assert user.check_password(password)
    assert not user.is_staff
    assert not user.is_superuser

@pytest.mark.django_db
def test_create_superuser():
    """Test creating a new superuser"""
    username = "testsuperuser"
    email = "superuser@example.com"
    password = "testpass123"
    user = User.objects.create_superuser(
        username=username,
        email=email,
        password=password
    )

    assert user.username == username
    assert user.email == email
    assert user.check_password(password)
    assert user.is_staff
    assert user.is_superuser

@pytest.mark.django_db
def test_user_str():
    """Test the user string representation"""
    username = "testuser"
    user = User.objects.create_user(
        username=username,
        email="test@example.com",
        password="testpass123"
    )

    assert str(user) == username
