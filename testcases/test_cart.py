from playwright.sync_api import expect

def login(page,config):
    page.goto(config["base_url"])
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button",name="Login").click()
    expect(page).to_have_url(config["base_url"] + "/inventory.html")

def test_cart_e2e(page,config):
    login(page,config)
    item=page.locator(".inventory_item").filter(has_text="Sauce Labs Backpack")
    item.get_by_role("button",name="Add to cart").click()
    expect(page.locator(".shopping_cart_badge")).to_have_text("1")
    page.locator(".shopping_cart_link").click()
    expect(page).to_have_url(config["base_url"]+"/cart.html")
    expect(page.locator(".title")).to_have_text("Your Cart")
    cart_item=page.locator(".cart_item")
    expect(cart_item).to_have_count(1)
    expect(cart_item.locator(".inventory_item_name")).to_have_text("Sauce Labs Backpack")
    expect(cart_item.locator(".cart_quantity")).to_have_text("1")
    expect(cart_item.locator(".inventory_item_price")).to_have_text("$29.99")