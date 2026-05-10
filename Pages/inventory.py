from Pages.base import BasePage


class InventoryPage(BasePage):
    Add_to_bag="#add-to-cart-sauce-labs-bike-light"
    header="h1"
    cart_icon=".shopping_cart_link"


    def get_InventoryPage(self):
        return self.get_text(self.header)

    def add_bag(self):
        self.click(self.Add_to_bag)

    def cart_add(self):
        self.click(self.cart_icon)