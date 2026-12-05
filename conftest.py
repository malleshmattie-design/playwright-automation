
---

Create file conftest.py:

1. Click "Add file" → "Create new file"
2. For filename type: conftest.py
3. Paste this code:

---

import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="function")
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            viewport={"width": 1920, "height": 1080}
        )
        page = context.new_page()
        yield page
        context.close()
        browser.close()


@pytest.fixture(scope="function")
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        yield context
        browser.close()


@pytest.fixture(scope="function")
def api_request():
    with sync_playwright() as p:
        request = p.request.new_context(
            base_url="https://jsonplaceholder.typicode.com"
        )
        yield request
        request.dispose()

---
