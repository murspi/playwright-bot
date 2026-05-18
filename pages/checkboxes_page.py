import logging
from config import BASE_URL, TIMEOUT

logger = logging.getLogger(__name__)

class CheckingBox:
    URL = f"{BASE_URL}/checkboxes"

    def __init__(self, page):
        self.page = page

    def navigate(self):
        logger.info(f"Navigating to {self.URL}")
        self.page.goto(self.URL, timeout=TIMEOUT)

    def check_all(self):
        logger.info("Checking all checkboxes")
        checkboxes = self.page.locator("input[type='checkbox']")
        count = checkboxes.count()
        logger.info(f"Found {count} checkboxes")

        for i in range(count):
            box = checkboxes.nth(i)
            if not box.is_checked():
                box.check()
                logger.info(f"Checkbox {i + 1} checked")
            else:
                logger.info(f"Checkbox {i + 1} was already checked")