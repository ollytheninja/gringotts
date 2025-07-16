import pytest
from playwright.sync_api import Page, expect

@pytest.mark.playwright
def test_home_page_loads(page: Page, live_server):
    """Test that the home page loads correctly."""
    # Navigate to the home page
    page.goto(f"{live_server.url}/")
    
    # Check that the page title is correct
    expect(page).to_have_title("Gringotts")
    
    # Check that the navigation bar is visible
    nav = page.locator("header.navbar")
    expect(nav).to_be_visible()
    
    # Check that the Gringotts brand is visible in the navigation bar
    brand = page.locator("a.navbar-brand:has-text('Gringotts')")
    expect(brand).to_be_visible()
    
    # Check that the main content area is visible
    content = page.locator("main#content")
    expect(content).to_be_visible()

@pytest.mark.playwright
def test_demo_page_loads(page: Page, live_server):
    """Test that the demo page loads correctly."""
    # Navigate to the demo page
    page.goto(f"{live_server.url}/demo/")
    
    # Check that the page title is correct
    expect(page).to_have_title("Demo Home")
    
    # Check that the navigation bar is visible
    nav = page.locator("header.navbar")
    expect(nav).to_be_visible()
    
    # Check that the Gringotts brand is visible in the navigation bar
    brand = page.locator("a.navbar-brand:has-text('Gringotts')")
    expect(brand).to_be_visible()
    
    # Check that the main content area is visible
    content = page.locator("main#content")
    expect(content).to_be_visible()
    
    # Check that the demo page heading is visible
    heading = page.locator("h1:has-text('Demos live here')")
    expect(heading).to_be_visible()