# W7 Day5 · 我自己写的 Playwright 截图 / 录屏 / trace 练习
# 规则：讲一句 → 你写一句 → 我看一句 → 再讲下一句。
from playwright.sync_api import sync_playwright,expect
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
URL = (ROOT / "mock_site" / "day4.html").as_uri()
OUT = ROOT / "artifacts" / "w7d5"
OUT.mkdir(parents=True,exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(
        record_video_dir=str(OUT/"videos"),
        record_video_size={"width":1280,"height":720},
    )
    context.tracing.start(screenshots=True,snapshots=True,sources=True)
    page = context.new_page()
    page.goto(URL)
    page.screenshot(path=str(OUT / "before.png"),full_page=True)
    page.get_by_role("button",name="加载数据").click()
    expect(page.locator("#status")).to_have_text("加载完成")
    page.screenshot(path=str(OUT/"after.png"),full_page=True)
    page.locator("#data-panel").screenshot(path=str(OUT/"panel.png"))
    context.tracing.stop(path=str(OUT/"trace.zip"))
    page.close()
    context.close()
    browser.close()