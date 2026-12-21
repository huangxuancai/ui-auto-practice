"""任务 1 · 你来写第一段 Playwright 代码（填 4 个空，再把 TODO 注释删掉）。

填完运行：
    ..\study_Python-Basics_20251108_v1.0\python-basics\venv\Scripts\python.exe labs\code_tasks\t01_first_script.py

预期输出（三行）：
    title = ShopLite · 商品列表
    cards = 3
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
    browser = p.chromium.launch(headless=None)               # TODO 1：None → True（无窗口）
    page = browser.new_page()
    page.goto("")                                             # TODO 2：填地址 → URL 这个变量
    print("title =", page.title)                             # TODO 3：title 是方法，补 ()
    print("cards =", page.locator(".product-card").count)    # TODO 4：count 是方法，补 ()
    browser.close()
