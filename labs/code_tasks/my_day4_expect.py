# W7 Day4 · 我自己写的 Playwright 断言与等待练习（expect / auto-wait）
# 规则：讲一句 → 你写一句 → 我看一句 → 再讲下一句。
from playwright.sync_api import sync_playwright,expect
from pathlib import Path

URL=Path("mock_site/day4.html").resolve().as_uri()

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto(URL)
    expect(page).to_have_title("ShopLite · 等待与断言")
    print("标题 OK")
    expect(page.locator("#status")).to_have_text("加载中...")
    expect(page.locator("#status")).to_have_attribute("data-state","waiting")
    expect(page.locator("#data-panel")).to_be_hidden()
    print("初始状态 OK")
    page.get_by_role("button",name="加载数据").click()
    expect(page.locator("#status")).to_have_text("加载完成")
    print("加载完成 OK")
    expect(page.locator("#data-panel")).to_be_visible()
    expect(page.locator("#status")).to_have_attribute("data-state","ready")
    expect(page.locator(".loaded-item")).to_have_count(3)
    expect(page.locator("#status")).to_contain_text("完成")
    print("后续断言 OK")
    browser.close()