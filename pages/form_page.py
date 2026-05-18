import logging
import os
from config import BASE_URL, TIMEOUT, DOWNLOAD_DIR

logger = logging.getLogger(__name__)

class FormPage:
    FORM_URL = f"{BASE_URL}/login"
    DOWNLOAD_URL = f"{BASE_URL}/download"

    def __init__(self, page):
        self.page = page

    def navigate_to_form(self):
        logger.info(f"Navigating to form: {self.FORM_URL}")
        self.page.goto(self.FORM_URL, timeout=TIMEOUT)

    def fill_form(self, username, password):
        logger.info(f"Filling form with username: {username}")
        self.page.fill("#username", username)
        self.page.fill("#password", password)
        self.page.click("button[type='submit']")
        self.page.wait_for_selector(".flash", timeout=TIMEOUT)
        flash_text = self.page.inner_text(".flash")
        logger.info(f"Form response: {flash_text}")
        return flash_text
    
    def navigate_to_download(self):
        logger.info(f"Navigating to downloads: {self.DOWNLOAD_URL}")
        self.page.goto(self.DOWNLOAD_URL, timeout=TIMEOUT)
    
    def download_file(self, filename):
        logger.info(f"Attempting to download: {filename}")
        os.makedirs(DOWNLOAD_DIR, exist_ok=True)

        with self.page.expect_download() as download_info:
            self.page.click(f"a:has-text('{filename}')")

        download = download_info.value
        save_path = os.path.join(DOWNLOAD_DIR, download.suggested_filename)
        download.save_as(save_path)

        logger.info(f"File saved to: {save_path}")
        return save_path