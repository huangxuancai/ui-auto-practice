# W7 Day1 · 我自己写的第一个 Playwright 脚本（一行一行写，空文件起步）
# 规则：我讲一句 → 你写一句 → 我看一句 → 再讲下一句。
from playwright.sync_api import sync_playwright
from pathlib import Path
URL=Path("mock_site/index.html").resolve().as_uri()
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True)
    context=browser.new_context()
    page=context.new_page()
    print(type(browser).__name__, type(context).__name__, type(page).__name__)
    page.goto(URL)
    print(page.title())
    print(page.locator(".product-card").count())
    print(page.locator("#product-list").count())
    print(page.locator("h3.product-name").count())
    print(page.locator('[data-testid="product-item"]').count())
    print(page.locator("#product-list .product-name").count())
    print(page.locator(".product-name").first.inner_text())
    print(page.locator(".product-name").last.inner_text())
    print(page.locator(".product-name").nth(1).inner_text())
    print(page.locator('[data-testid="product-item"]').first.get_attribute("data-sku"))
    print(page.locator(".product-name").all_inner_texts())
    print(page.locator(".product-card").filter(has_text="键盘").count())
    print(page.locator(".product-name").first.inner_text())
    browser.close()
    