"""任务 2 · 你来写：Browser → BrowserContext → Page 三层（填 3 个空）。

填完运行：
    ..\study_Python-Basics_20251108_v1.0\python-basics\venv\Scripts\python.exe labs\code_tasks\t02_three_objects.py

预期输出：
    browser: Browser
    context: BrowserContext
    page: Page
"""

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TMP = ROOT / ".tmp"
TMP.mkdir(exist_ok=True)
os.environ["TEMP"] = str(TMP)
os.environ["TMP"] = str(TMP)

from playwright.sync_api import sync_playwright  # noqa: E402

with sync_playwright() as p:
    browser = p.chromium.____1____(headless=True)   # TODO 1：启动浏览器 → launch
    context = browser.____2____()                    # TODO 2：新独立会话 → new_context
    page = context.____3____()                       # TODO 3：新标签页 → new_page
    print("browser:", type(browser).__name__)
    print("context:", type(context).__name__)
    print("page:", type(page).__name__)
    browser.close()
