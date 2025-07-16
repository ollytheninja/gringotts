from django.conf import settings


def global_settings(request):
    """
    Pulls selected settings into the global template context
    """
    return {
        "global_version": settings.VERSION,
    }
