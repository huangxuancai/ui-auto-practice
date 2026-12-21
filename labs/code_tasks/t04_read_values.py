"""任务 4 · 你来写：把文字和属性读出来（填 4 个空）。

填完运行：
    ..\study_Python-Basics_20251108_v1.0\python-basics\venv\Scripts\python.exe labs\code_tasks\t04_read_values.py

预期输出：
    all: ['机械键盘', '无线鼠标', '显示器']
    first: 机械键盘
    last: 显示器
    nth(1): 无线鼠标
    sku: SKU-001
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

    names = page.locator(".product-name")
    print("all:", names.____1____())                       # TODO 1：一次读全部 → all_inner_texts
    print("first:", names.____2____.inner_text())          # TODO 2：第 1 个 → first
    print("last:", names.last.inner_text())
    print("nth(1):", names.nth(1).inner_text())
    print("sku:", page.locator('[data-testid="product-item"]').first.____3____("data-sku"))  # TODO 3：读属性 → get_attribute

    browser.close()
