"""实验 3：Browser → BrowserContext → Page 三层对象（打出来看类型）。"""

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TMP = ROOT / ".tmp"
TMP.mkdir(exist_ok=True)
os.environ["TEMP"] = str(TMP)
os.environ["TMP"] = str(TMP)

from playwright.sync_api import sync_playwright  # noqa: E402


def main() -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        print("browser:", type(browser).__name__)
        # print("context:", type(context).__name__)
        print("page:", type(page).__name__)
        browser.close()


if __name__ == "__main__":
    main()
