# W7 Day6 · 真实网站脚本 3：automationexercise.com（商品搜索）
# 规则：讲一句 → 你写一句 → 我看一句 → 再讲下一句。
from playwright.sync_api import sync_playwright,expect

URL = "https://automationexercise.com/products"
PROXY={"server":"http://127.0.0.1:7890"}

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True,proxy=PROXY)
    page = browser.new_page()
    page.goto(URL,wait_until="domcontentloaded")
    expect(page).to_have_title("Automation Exercise - All Products")
    print("title ok")
    page.locator("#search_product").fill("Blue Top")
    page.locator("#submit_search").click()
    expect(page.get_by_role("heading",name="Searched Products")).to_be_visible()
    expect(page.locator(".productinfo p").first).to_have_text("Blue Top")
    print("搜索结果 OK")
    browser.close()