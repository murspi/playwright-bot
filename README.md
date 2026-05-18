# Playwright Form Bot

A structured browser automation bot built with Playwright and Python.
Handles login, form filling, file downloads, and UI interaction across
multiple pages using the Page Object Model pattern.

## Project Structure

    playwright-bot/
    ├── pages/
    │   ├── login_page.py       # Login page interactions
    │   ├── form_page.py        # Form filling and file downloads
    │   └── checkboxes_page.py  # Checkbox interactions
    ├── utils/
    │   └── retry.py            # Retry logic for failed actions
    ├── downloads/              # Downloaded files land here
    ├── logs/                   # Runtime logs land here
    ├── config.py               # URLs, credentials, settings
    ├── bot.py                  # Entry point — wires everything together
    ├── requirements.txt        # Project dependencies
    └── .gitignore              # Files excluded from version control

## Requirements

- Python 3.10+
- Playwright 1.52.0

## Setup

**1. Clone the repository**

    git clone https://github.com/murspi/playwright-bot.git
    cd playwright-bot

**2. Create and activate a virtual environment**

    python -m venv venv
    venv\Scripts\activate

**3. Install dependencies**

    pip install -r requirements.txt

**4. Install the Playwright browser**

    playwright install chromium

**5. Run the bot**

    python bot.py

## What the Bot Does

1. Logs into a secure area using credentials from `config.py`
2. Fills a login form and captures the response message
3. Downloads two files from the downloads page
4. Checks all checkboxes on the checkboxes page

## Configuration

All settings live in `config.py`

| Setting      | Default                            | Description               |
|--------------|------------------------------------|---------------------------|
| BASE_URL     | https://the-internet.herokuapp.com | Target site               |
| TIMEOUT      | 10000                              | Element wait timeout (ms) |
| MAX_RETRIES  | 3                                  | Retry attempts per action |
| DOWNLOAD_DIR | downloads                          | Where files are saved     |
| LOG_FILE     | logs/bot.log                       | Log output path           |

## Logging

Every action is logged with a timestamp, severity level, and source module.
Logs are written simultaneously to the terminal and to `logs/bot.log`.

Example output:

    2026-05-17 13:30:21 [INFO] pages.login_page — Login successful
    2026-05-17 13:30:22 [INFO] utils.retry — [login] Succeeded on attempt 1

## Key Concepts Used

- **Page Object Model** — each page of the site has its own class
- **Retry logic** — every action retries up to MAX_RETRIES times on failure
- **Structured logging** — timestamped, levelled, dual output
- **Browser context** — controlled download interception via Playwright context