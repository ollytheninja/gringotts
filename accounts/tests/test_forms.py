import pytest
from django.contrib.auth import get_user_model
from accounts.forms import CustomUserCreationForm, CustomUserChangeForm

User = get_user_model()

@pytest.mark.django_db
def test_custom_user_creation_form_valid_data():
    """Test CustomUserCreationForm with valid data"""
    form = CustomUserCreationForm({
        'username': 'testuser',
        'email': 'test@example.com',
        'password1': 'testpass123',
        'password2': 'testpass123',
    })

    assert form.is_valid()
    user = form.save()
    assert user.username == 'testuser'
    assert user.email == 'test@example.com'
    assert user.check_password('testpass123')

@pytest.mark.django_db
def test_custom_user_creation_form_invalid_data():
    """Test CustomUserCreationForm with invalid data"""
    # Empty form
    form = CustomUserCreationForm({})
    assert not form.is_valid()

    # Passwords don't match
    form = CustomUserCreationForm({
        'username': 'testuser',
        'email': 'test@example.com',
        'password1': 'testpass123',
        'password2': 'differentpass',
    })
    assert not form.is_valid()
    assert 'password2' in form.errors

@pytest.mark.django_db
def test_custom_user_change_form():
    """Test CustomUserChangeForm"""
    # Create a user first
    user = User.objects.create_user(
        username='testuser',
        email='test@example.com',
        password='testpass123'
    )

    # Test valid form data
    form = CustomUserChangeForm({
        'username': 'updateduser',
        'email': 'updated@example.com',
    }, instance=user)

    assert form.is_valid()
    updated_user = form.save()
    assert updated_user.username == 'updateduser'
    assert updated_user.email == 'updated@example.com'

    # Test invalid form data
    form = CustomUserChangeForm({
        'username': '',  # Username is required
        'email': 'updated@example.com',
    }, instance=user)

    assert not form.is_valid()
    assert 'username' in form.errors
