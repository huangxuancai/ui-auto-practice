"""任务 3 · 你来写：5 个 CSS 选择器（每空填一个选择器，填完数出 1/3/3/3/3）。

填完运行：
    ..\study_Python-Basics_20251108_v1.0\python-basics\venv\Scripts\python.exe labs\code_tasks\t03_css_selectors.py

预期输出（每行最后的数字）：
    1 -> 1
    2 -> 3
    3 -> 3
    4 -> 3
    5 -> 3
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

SELECTORS = [
    "",   # TODO 1 -> id 选择器：选到 #product-list（count 1）
    "",   # TODO 2 -> class 选择器：选到 3 张商品卡
    "",   # TODO 3 -> 标签+类：3 个商品名
    "",   # TODO 4 -> 属性=值：3 个 data-testid="product-item"
    "",   # TODO 5 -> 后代：从 #product-list 里选 .product-name
]

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto(URL)

    for i, sel in enumerate(SELECTORS, 1):
        print(i, "->", page.locator(sel).count())

    browser.close()
