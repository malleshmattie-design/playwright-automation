---

class LoginPage:

    URL = "https://practicetestautomation.com/practice-test-login"

    def __init__(self, page):
        self.page = page

    def open(self):
        self.page.goto(self.URL)

    def enter_username(self, username):
        self.page.fill("#username", username)

    def enter_password(self, password):
        self.page.fill("#password", password)

    def click_submit(self):
        self.page.click("#submit")

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_submit()

    def get_error_message(self):
        return self.page.inner_text("#error")

    def is_error_visible(self):
        return self.page.is_visible("#error")

    def is_login_successful(self):
        return self.page.is_visible(".post-title")

    def get_page_title(self):
        return self.page.title()

    def get_current_url(self):
        return self.page.url

    def take_screenshot(self, path="screenshot.png"):
        self.page.screenshot(path=path)

---
