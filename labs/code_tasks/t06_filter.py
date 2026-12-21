"""任务 6 · 你来写：filter(has_text=...) 按文字过滤（填 2 个空）。

填完运行：
    ..\study_Python-Basics_20251108_v1.0\python-basics\venv\Scripts\python.exe labs\code_tasks\t06_filter.py

预期输出：
    键盘: 1
    价格: ¥399
    显示器: 1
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

    print("键盘:", page.locator(".product-card").____1____(has_text="键盘").count())   # TODO 1：过滤 → filter
    print("价格:", page.locator(".product-card").filter(has_text="键盘").locator(".price").inner_text())
    print("显示器:", page.locator(".product-card").filter(has_text="____2____").count())  # TODO 2：填 显示器的文字

    browser.close()
