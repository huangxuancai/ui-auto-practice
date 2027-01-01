from playwright.sync_api import expect
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


def test_cart_e2e(page,config):
    login_page=LoginPage(page,config["base_url"])
    login_page.login("standard_user","secret_sauce")
    inventory_page = InventoryPage(page,config["base_url"])
    inventory_page.add_to_cart("Sauce Labs Backpack")

    expect(inventory_page.cart_badge).to_have_text("1")
    inventory_page.go_to_cart()
    
    expect(page).to_have_url(config["base_url"]+"/cart.html")
    cart_page=CartPage(page,config["base_url"])
    expect(cart_page.title).to_have_text("Your Cart")
    
    expect(cart_page.items).to_have_count(1)
    expect(cart_page.item_name(0)).to_have_text("Sauce Labs Backpack")
    expect(cart_page.item_quantity(0)).to_have_text("1")
    expect(cart_page.item_price(0)).to_have_text("$29.99")