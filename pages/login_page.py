from playwright.sync_api import expect
from pages.base_page import BasePage

class LoginPage(BasePage):
    def __init__(self, page,base_url):
        super().__init__(page)
        self.base_url=base_url
        self.username_input=page.get_by_placeholder("Username")
        self.password_input=page.get_by_placeholder("Password")
        self.login_button=page.get_by_role("button",name="Login")
        self.error_message=page.locator("[data-test='error']")

    def open(self):
        self.navigate(self.base_url)

    def submit(self,username,password):
        self.fill(self.username_input,username)
        self.fill(self.password_input,password)
        self.click(self.login_button)

    def login(self,username,password):
        self.open()
        self.submit(username,password)
        expect(self.page).to_have_url(self.base_url + "/inventory.html")
