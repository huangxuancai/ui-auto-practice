from pages.base_page import BasePage

class InventoryPage(BasePage):
    def __init__(self, page,base_url):
        super().__init__(page)
        self.base_url=base_url
        self.title=page.locator(".title")
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.cart_link = page.locator(".shopping_cart_link")

    def add_to_cart(self,product_name):
        item = self.page.locator(".inventory_item").filter(has_text=product_name)
        item.get_by_role("button",name="Add to cart").click()

    def go_to_cart(self):
        self.click(self.cart_link)