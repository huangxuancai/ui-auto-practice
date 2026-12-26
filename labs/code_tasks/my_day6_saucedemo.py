# W7 Day6 · 真实网站脚本 1：saucedemo.com（登录 + 加购物车 + 断言）
# 规则：讲一句 → 你写一句 → 我看一句 → 再讲下一句。
from playwright.sync_api import sync_playwright,expect
from pathlib import Path

URL = "https://www.saucedemo.com/"
PROXY = {"server":"http://127.0.0.1:7890","bypass":"*.saucedemo.com"}

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True,proxy=PROXY)
    page = browser.new_page()
    page.goto(URL,wait_until="domcontentloaded")
    expect(page).to_have_title("Swag Labs")
    print("标题 OK")
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button",name="Login").click()
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    print("跳转 OK")
    expect(page.locator(".title")).to_have_text("Products")
    print("标题 OK")
    page.get_by_role("button",name="Add to cart").first.click()
    expect(page.locator(".shopping_cart_badge")).to_have_text("1")
    print("购物车 OK")
    browser.close()