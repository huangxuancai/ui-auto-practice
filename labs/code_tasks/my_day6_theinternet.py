# W7 Day6 · 真实网站脚本 2：the-internet.herokuapp.com（登录 + 退出）
# 规则：讲一句 → 你写一句 → 我看一句 → 再讲下一句。
from playwright.sync_api import sync_playwright,expect

URL="http://the-internet.herokuapp.com/login"

PROXY={"server":"http://127.0.0.1:7890"}

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True,proxy=PROXY)
    page = browser.new_page()
    page.goto(URL,wait_until="domcontentloaded")
    expect(page).to_have_title("The Internet")
    print("title ok")
    page.get_by_label("Username").fill("tomsmith")
    page.get_by_label("Password").fill("SuperSecretPassword!")
    page.get_by_role("button",name="Login").click()
    expect(page).to_have_url("http://the-internet.herokuapp.com/secure")
    expect(page.locator("#flash")).to_contain_text("You logged into a secure area!")
    print("login ok")
    page.get_by_role("link",name="Logout").click()
    expect(page).to_have_url(URL)
    expect(page.locator("#flash")).to_contain_text("You logged out of the secure area!")
    print("logout ok")
    browser.close()