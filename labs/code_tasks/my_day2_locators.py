# W7 Day2 · 我自己写的 Playwright 定位练习（XPath + get_by_role）
# 规则：讲一句 → 你写一句 → 我看一句 → 再讲下一句。
from playwright.sync_api import sync_playwright
from pathlib import Path

URL=Path("mock_site/index.html").resolve().as_uri()

with sync_playwright() as p:
    browser=p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto(URL)
    print(page.locator('xpath=//h3[@class="product-name"]').count())
    print(page.locator('xpath=//h3[text()="无线鼠标"]').count())
    print(page.locator('xpath=//li[contains(@class,"product-card")]').count())
    print(page.locator('xpath=(//h3[@class="product-name"])[2]').inner_text())
    print(page.get_by_role("heading",name="机械键盘").count())
    print(page.get_by_role("button",name="搜索").count())
    print(page.get_by_label("搜索商品").count())
    print(page.get_by_placeholder("搜索商品").count())
    print(page.get_by_text("无线鼠标").count())
    print(page.get_by_role("link",name="商品").count())
    print(page.get_by_role("textbox",name="搜索商品").count())
    print(page.get_by_test_id("product-item").count())

    browser.close()