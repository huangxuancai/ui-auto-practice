"""实验 8：filter(has_text=...) —— 按文字过滤 locator。"""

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

        print("键盘:", page.locator(".product-card").filter(has_text="键盘").count())
        print("价格:", page.locator(".product-card").filter(has_text="键盘").locator(".price").inner_text())
        print("鼠标:", page.locator(".product-card").filter(has_text="鼠标").count())
        print("不存在:", page.locator(".product-card").filter(has_text="不存在").count())

        browser.close()


if __name__ == "__main__":
    main()
