import logging
from config import BASE_URL, CREDENTIALS, TIMEOUT

logger = logging.getLogger(__name__)

class LoginPage:
    URL = f"{BASE_URL}/login"

    def __init__(self, page):
        self.page = page

    def navigate(self):
        logger.info(f"Navigating to {self.URL}")
        self.page.goto(self.URL, timeout=TIMEOUT)

    def login(self, username=None, password=None):
        username = username or CREDENTIALS["username"]
        password = password or CREDENTIALS["password"]

        logger.info(f"Logging in as '{username}'")

        self.page.fill("#username", username)
        self.page.fill("#password", password)
        self.page.click("button[type='submit']")

        self.page.wait_for_selector(".flash.success", timeout=TIMEOUT)
        logger.info("Login successful")

    def is_logged_in(self):
        return self.page.is_visible(".flash.success")