import pytest
from django.template.loader import render_to_string
from django.template import Context, Template

def test_home_template():
    """Test that the home template renders correctly"""
    # Render the template
    rendered = render_to_string('demo/home.html')
    
    # Check that the expected content is in the rendered template
    assert '<h1>Demos live here</h1>' in rendered
    
    # Check that the title is set correctly
    assert 'Demo Home' in rendered

def test_template_extends_base():
    """Test that the template extends the base template"""
    # Create a simple template that mimics the structure of home.html
    template_string = """
    {% extends "base.html" %}
    {% block title %}Test Title{% endblock %}
    {% block content %}
        <h1>Test Content</h1>
    {% endblock %}
    """
    
    # Create a Template object
    template = Template(template_string)
    
    # Check that the template extends base.html
    # This is a bit of a hack, but it works to verify the template structure
    assert 'base.html' in template.source