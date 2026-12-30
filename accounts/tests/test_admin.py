import pytest
from django.contrib.admin.sites import AdminSite
from django.contrib.auth import get_user_model
from accounts.admin import CustomUserAdmin
from accounts.models import CustomUser

User = get_user_model()

class MockRequest:
    def __init__(self):
        from django.http import QueryDict
        self.GET = QueryDict('')
        self.POST = QueryDict('')
        # Add a user attribute with permissions for admin actions
        self.user = User.objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='password'
        )
        # Add a resolver_match attribute
        from django.urls.resolvers import ResolverMatch
        self.resolver_match = ResolverMatch(None, None, None, app_names=['accounts'], namespaces=['admin'])

@pytest.mark.django_db
def test_custom_user_admin():
    """Test the CustomUserAdmin class"""
    # Create a site
    site = AdminSite()

    # Create an admin instance
    admin_instance = CustomUserAdmin(CustomUser, site)

    # Check that the add_form, form, and model are set correctly
    from accounts.forms import CustomUserCreationForm, CustomUserChangeForm
    assert admin_instance.add_form == CustomUserCreationForm
    assert admin_instance.form == CustomUserChangeForm
    assert admin_instance.model == CustomUser

    # Check that list_display includes email and username
    assert 'email' in admin_instance.list_display
    assert 'username' in admin_instance.list_display

@pytest.mark.django_db
def test_custom_user_admin_list_display():
    """Test that the list_display fields work correctly"""
    # Create a user
    user = User.objects.create_user(
        username='testuser',
        email='test@example.com',
        password='testpass123'
    )

    # Create a site and admin instance
    site = AdminSite()
    admin_instance = CustomUserAdmin(CustomUser, site)

    # Create a mock request
    request = MockRequest()

    # Get the changelist
    changelist = admin_instance.get_changelist_instance(request)

    # Check that the user appears in the changelist
    queryset = changelist.get_queryset(request)
    assert user in queryset
