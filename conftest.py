import os
import django
import pytest

# We need to configure Django before importing models
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'project.settings')
django.setup()

# This file is empty because pytest-django will handle the database setup
# The presence of this file in the root directory helps pytest discover tests
# The configuration is in pytest.ini
