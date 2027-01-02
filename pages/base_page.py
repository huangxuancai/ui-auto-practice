class BasePage:
    def __init__(self,page):
        self.page = page

    def navigate(self,url):
        self.page.goto(url, wait_until="domcontentloaded")

    def click(self,locator):
        locator.click()

    def fill(self,locator,value):
        locator.fill(value)

    def screenshot(self,path):
        self.page.screenshot(path=path)