"""实验 4：locator.count() —— 匹配几个？找不到是 0，不报错。"""

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TMP = ROOT / ".tmp"
TMP.mkdir(exist_ok=True)
os.environ["TEMP"] = str(TMP)
os.environ["TMP"] = str(TMP)

from playwright.sync_api import sync_playwright  # noqa: E402

URL = (ROOT / "mock_site" / "index.html").resolve().as_uri()


def main() -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(URL)

        print("product-card:", page.locator(".product-card").count())
        print("product-list:", page.locator("#product-list").count())
        print("not-exist:", page.locator(".not-exist").count())

        browser.close()


if __name__ == "__main__":
    main()
