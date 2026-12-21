"""实验 6：取值 —— inner_text / get_attribute / first / last / nth / all_inner_texts。"""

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

        names = page.locator(".product-name")
        print("all:", names.all_inner_texts())
        print("first:", names.first.inner_text())
        print("last:", names.last.inner_text())
        print("nth(1):", names.nth(1).inner_text())
        print("sku:", page.locator('[data-testid="product-item"]').first.get_attribute("data-sku"))
        print("href:", page.locator(".nav-link").first.get_attribute("href"))

        browser.close()


if __name__ == "__main__":
    main()
