r"""conftest.py —— W7 Day1 的共用夹具。

两件事：
1. TEMP/TMP 指到仓库里的 .tmp（本机 AppData\Local\Temp 对 Playwright 的 driver 是 EPERM，
   不指过来 browser.launch 会报 mkdtemp EPERM）。
2. home 夹具：用 pytest-playwright 提供的 page 打开 mock_site/index.html（file:// 地址）。
"""

import os
from datetime import datetime
from pathlib import Path

import pytest
import yaml
from playwright.sync_api import expect

ROOT = Path(__file__).resolve().parent
SCREENSHOTS = ROOT / "screenshots"
SCREENSHOTS.mkdir(exist_ok=True)
TMP_DIR = ROOT / ".tmp"
TMP_DIR.mkdir(exist_ok=True)
os.environ["TEMP"] = str(TMP_DIR)
os.environ["TMP"] = str(TMP_DIR)

HOME_URL = (ROOT / "mock_site" / "index.html").resolve().as_uri()


@pytest.fixture
def home(page):
    """打开本地 ShopLite 商品列表页，返回 page 对象。"""
    page.goto(HOME_URL)
    return page

@pytest.fixture(scope="session")
def config():
    with open(ROOT / "config" / "config.yaml", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    # 把配置里的 timeout（毫秒）设为 expect 断言的等待上限，外部练习站慢时避免 5s 假失败
    expect.set_options(timeout=cfg["timeout"])
    return cfg

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item,call):
    outcome=yield
    report = outcome.get_result()
    if report.when  == "call" and report.failed is True:
        page = item.funcargs.get("page")
        if page:
            safe_name=item.name.replace("[","_").replace("]","").replace("/","_")
            stamp=datetime.now().strftime("%Y%m%d-%H%M%S")
            shot_path = SCREENSHOTS / f"{safe_name}_{stamp}.png"
            page.screenshot(path=str(shot_path))