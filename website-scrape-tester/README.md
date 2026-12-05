eval script to check whether site will be hard to scrape/evaluate for assignment. looking for easy to scrape sites without bot protection.
## Setup
    python3 -m venv .venv
    .venv/bin/pip install -r requirements.txt
    .venv/bin/playwright install chromium
    sudo .venv/bin/playwright install-deps chromium   # system libs, once

## Usage
    .venv/bin/python check_site.py https://example.com [--json] [--timeout 30] [--headed]

Exit code: 0 EASY, 1 MODERATE, 2 HARD.

### Download rendered HTML
    .venv/bin/python download_site.py https://example.com [-o out.html] [--no-scroll] [--no-base] [--headed]

Saves the post-JavaScript DOM to `downloads/<host_path>.html` by default.
