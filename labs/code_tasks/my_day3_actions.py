# W7 Day3 · 我自己写的 Playwright 交互练习（click / fill / select / iframe / popup）
# 规则：讲一句 → 你写一句 → 我看一句 → 再讲下一句。
from playwright.sync_api import sync_playwright
from pathlib import Path

URL = Path("mock_site/day3.html").resolve().as_uri()

with sync_playwright() as p:
    browser=p.chromium.launch(headless=True)
    page=browser.new_page()
    page.goto(URL)
    page.get_by_role("button",name="展开提示").click()
    print(page.locator("#click-result").inner_text())
    page.get_by_label("搜索商品").fill("键盘")
    page.get_by_role("button",name="回显").click()
    print(page.locator("#echo-result").inner_text())
    page.get_by_label("分类").select_option("digital")
    print(page.locator("#select-result").inner_text())
    frame = page.frame_locator("#preview-frame")
    print(frame.locator("#frame-text").inner_text())
    frame.get_by_role("button",name="点我").click()
    print(frame.locator("#frame-text").inner_text())
    
    with page.expect_popup() as popup_info:
        page.get_by_role("link",name="在新窗口打开").click()

    popup=popup_info.value
    popup.wait_for_load_state()
    print(popup.title())