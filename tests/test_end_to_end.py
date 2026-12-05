---

import pytest
from pages.login_page import LoginPage


VALID_USER = "student"
VALID_PASS = "Password123"
BASE_URL    = "https://practicetestautomation.com"


def test_full_login_journey(page):
    lp = LoginPage(page)
    lp.open()
    assert "Login" in lp.get_page_title()
    assert lp.page.is_visible("#username")
    assert lp.page.is_visible("#password")
    assert lp.page.is_visible("#submit")
    lp.login(VALID_USER, VALID_PASS)
    assert lp.is_login_successful(), "Full login journey should succeed"


def test_failed_login_then_valid_login(page):
    lp = LoginPage(page)
    lp.open()
    lp.login("wronguser", "wrongpass")
    assert lp.is_error_visible(), "Error should show after failed login"
    lp.open()
    lp.login(VALID_USER, VALID_PASS)
    assert lp.is_login_successful(), "Login should succeed after retry"


def test_login_page_elements_present(page):
    lp = LoginPage(page)
    lp.open()
    assert lp.page.is_visible("#username")
    assert lp.page.is_visible("#password")
    assert lp.page.is_visible("#submit")
    assert not lp.is_error_visible(), "No error on fresh page load"


def test_multiple_failed_attempts(page):
    lp = LoginPage(page)
    invalid_credentials = [
        ("wrong1", "pass1"),
        ("wrong2", "pass2"),
        ("wrong3", "pass3"),
    ]
    for username, password in invalid_credentials:
        lp.open()
        lp.login(username, password)
        assert lp.is_error_visible(), \
            f"Error should show for credentials: {username}/{password}"


def test_login_and_verify_url(page):
    lp = LoginPage(page)
    lp.open()
    lp.login(VALID_USER, VALID_PASS)
    assert lp.is_login_successful()
    assert "logged-in-successfully" in lp.get_current_url()


def test_page_loads_within_time(page):
    import time
    lp = LoginPage(page)
    start = time.time()
    lp.open()
    elapsed = time.time() - start
    assert elapsed < 5, f"Page took too long to load: {elapsed}s"


def test_screenshot_captured_on_success(page):
    lp = LoginPage(page)
    lp.open()
    lp.login(VALID_USER, VALID_PASS)
    assert lp.is_login_successful()
    lp.take_screenshot("success_login.png")

---
