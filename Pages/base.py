class BasePage:
    def __init__(self,page ):
        self.page = page

    def navigate(self,url):
        self.page.goto(url)

    def fill(self,locator,text):
        self.page.fill(locator,text)

    def click(self,locator):
        self.page.click(locator)

    def get_text(self,locator):
        self.page.text_content(locator)

