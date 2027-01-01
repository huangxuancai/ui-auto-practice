from pages.base_page import BasePage

class CartPage(BasePage):
    def __init__(self, page,base_url):
        super().__init__(page)
        self.base_url = base_url
        self.title = page.locator(".title")
        self.items=page.locator(".cart_item")

    def item_name(self,index):
        return self.items.nth(index).locator(".inventory_item_name")

    def item_quantity(self,index):
        return self.items.nth(index).locator(".cart_quantity")

    def item_price(self,index):
        return self.items.nth(index).locator(".inventory_item_price")    