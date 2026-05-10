import pytest
import pytest_playwright
from playwright.sync_api import sync_playwright

@pytest.fixture(autouse=True)
def page():
    with sync_playwright() as p:
        browser=p.chromium.launch(headless=False)
        context=browser.new_context()
        page=context.new_page()
        yield page
        page.close()
        browser.close()