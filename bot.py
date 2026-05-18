import logging
import os
from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeout

from config import LOG_FILE, MAX_RETRIES
from pages.login_page import LoginPage
from pages.form_page import FormPage
from pages.checkboxes_page import CheckingBox
from utils.retry import with_retry

# Logging setup
os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s — %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE, encoding="utf-8"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

# Bot logic
def run_bot(page):
    login = LoginPage(page)
    form = FormPage(page)
    checkboxes = CheckingBox(page)

    def do_login():
        login.navigate()
        login.login()

    def do_form():
        form.navigate_to_form()
        form.fill_form("tomsmith", "SuperSecretPassword!")

    def do_download():
        form.navigate_to_download()
        form.download_file("some-file.txt")
        form.download_file("smoke-test-upload.txt")

    def do_checkboxes():
        checkboxes.navigate()
        checkboxes.check_all()

    with_retry(do_login,    retries=MAX_RETRIES, label="login")
    with_retry(do_form,    retries=MAX_RETRIES, label="form-fill")
    with_retry(do_download,    retries=MAX_RETRIES, label="file-download")
    with_retry(do_checkboxes, retries=MAX_RETRIES, label="checkboxes")

# Entry point
def main():
    logger.info("===Bot starting===")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(accept_downloads=True)
        page = context.new_page()

        try:
            run_bot(page)
        except Exception as e:
            logger.error(f"Bot failed after all retries: {e}")
        finally:
            context.close()
            browser.close()

    logger.info("===Bot finished===")

if __name__ == "__main__":
    main()