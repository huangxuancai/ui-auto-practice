"""实验 5：五种 CSS 选择器，各数一下命中几个。"""

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TMP = ROOT / ".tmp"
TMP.mkdir(exist_ok=True)
os.environ["TEMP"] = str(TMP)
os.environ["TMP"] = str(TMP)

from playwright.sync_api import sync_playwright  # noqa: E402

URL = (ROOT / "mock_site" / "index.html").resolve().as_uri()

SELECTORS = [
    "#product-list",
    ".product-card",
    "h3.product-name",
    '[data-testid="product-item"]',
    "#product-list .product-name",
]


def main() -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(URL)

        for sel in SELECTORS:
            print(f"{sel:<32} -> {page.locator(sel).count()}")

        browser.close()


if __name__ == "__main__":
    main()
