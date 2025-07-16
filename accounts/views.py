from django.contrib.auth.mixins import AccessMixin
from django.views.generic.base import TemplateView
from functools import wraps


def login_not_required(view_func):
    """Mark a view function as not requiring authentication.

    This sets the login_required attribute to False, which is checked by
    Django's LoginRequiredMiddleware to determine whether authentication
    is required for a view.
    """
    @wraps(view_func)
    def wrapped_view(*args, **kwargs):
        return view_func(*args, **kwargs)

    # Set the attribute that is checked by LoginRequiredMiddleware
    wrapped_view.login_required = False
    return wrapped_view


class LoginNotRequiredMixin(AccessMixin):
    """Mixin that marks a view as not requiring authentication."""
    @login_not_required
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(request, *args, **kwargs)


class HomeView(LoginNotRequiredMixin, TemplateView):
    """Home page view that doesn't require authentication."""
    template_name = "home.html"
