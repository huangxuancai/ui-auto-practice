"""实验 7：strict mode —— 匹配到 3 个还直接 inner_text，会怎样？"""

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

        try:
            page.locator(".product-name").inner_text()
        except Exception as e:
            print("Exception:", type(e).__name__)
            print(str(e).splitlines()[0])

        print("fix:", page.locator(".product-name").first.inner_text())

        browser.close()


if __name__ == "__main__":
    main()
