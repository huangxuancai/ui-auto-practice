r"""W7 Day1 · 第一个 Playwright 脚本：打开本地 mock 页，打印标题和定位结果。

运行：
    cd C:\\Users\\-\\Desktop\\project_UI-Auto-Practice_20251221_v1.0
    ..\\study_Python-Basics_20251108_v1.0\\python-basics\\venv\\Scripts\\python.exe first_playwright.py

预期输出：
    title  = ShopLite · 商品列表
    cards  = 3
    first  = 机械键盘
"""

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TMP_DIR = ROOT / ".tmp"
TMP_DIR.mkdir(exist_ok=True)
os.environ["TEMP"] = str(TMP_DIR)
os.environ["TMP"] = str(TMP_DIR)

from playwright.sync_api import sync_playwright  # noqa: E402


def main() -> None:
    url = (ROOT / "mock_site" / "index.html").resolve().as_uri()
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url)

        print("title  =", page.title())
        print("url    =", page.url)
        print(page.content()[:20])
        print("cards  =", page.locator(".product-card").count())
        print("first  =", page.locator(".product-name").first.inner_text())

        browser.close()


if __name__ == "__main__":
    main()
