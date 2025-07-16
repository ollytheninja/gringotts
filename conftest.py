import os
import django
import pytest
from playwright.sync_api import Page, expect

# We need to configure Django before importing models
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'project.settings')
# Allow Django to run in async context for Playwright tests
os.environ.setdefault('DJANGO_ALLOW_ASYNC_UNSAFE', 'true')
django.setup()

# This file is empty because pytest-django will handle the database setup
# The presence of this file in the root directory helps pytest discover tests
# The configuration is in pytest.ini

@pytest.fixture
def page(browser):
    """Fixture to provide a page object for Playwright tests."""
    page = browser.new_page()
    yield page
    page.close()

@pytest.fixture
def browser(playwright):
    """Fixture to provide a browser object for Playwright tests."""
    browser = playwright.chromium.launch()
    yield browser
    browser.close()
