"""任务 5 · 你来写：count() == 0 与 strict mode（填 2 个空 + 回答 1 个问题）。

填完运行：
    ..\study_Python-Basics_20251108_v1.0\python-basics\venv\Scripts\python.exe labs\code_tasks\t05_count_strict.py

预期输出：
    not-exist: 0
    Exception: Error
    Locator.inner_text: Error: strict mode violation: locator(".product-name") resolved to 3 elements:
    fix: 机械键盘

问题（先自己想，再翻讲义 §4.3）：为什么 .not-exist 不报错，而 .product-name 的 inner_text() 会报错？
"""

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TMP = ROOT / ".tmp"
TMP.mkdir(exist_ok=True)
os.environ["TEMP"] = str(TMP)
os.environ["TMP"] = str(TMP)

from playwright.sync_api import sync_playwright  # noqa: E402

URL = (ROOT / "mock_site" / "index.html").as_uri()

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto(URL)

    print("not-exist:", page.locator(".not-exist").____1____())   # TODO 1：数个数 → count()

    try:
        page.locator(".product-name").inner_text()
    except Exception as e:
        print("Exception:", type(e).__name__)
        print(str(e).splitlines()[0])

    print("fix:", page.locator(".product-name").____2____.inner_text())  # TODO 2：取第 1 个 → first
    browser.close()
