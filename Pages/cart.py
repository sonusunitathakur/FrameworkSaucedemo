import time
import cart
from Pages.base import BasePage


class CartPage(BasePage):


    def __init__(self, page):
        super().__init__(page)
        self.cart_product=page.get_by_text("Sauce Labs Bike Light")



    def cart_product_name(self):
        time.sleep(2)
        return self.cart_product.text_content()






