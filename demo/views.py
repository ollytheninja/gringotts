from django.template.response import TemplateResponse
from accounts.views import login_not_required


@login_not_required
def demo_home(request):
    """Demo home page view that doesn't require authentication."""
    return TemplateResponse(template="demo/home.html", request=request)
