
from Pages.cart import CartPage
from Pages.inventory import InventoryPage
from Pages.login_pages import LoginPage
from utils.config import BASEURL,username,password


def test_cart_product_name(page):
    login=LoginPage(page)
    inventory=InventoryPage(page)
    cart=CartPage(page)

    login.navigate(BASEURL)
    login.login(username,password)
    inventory.add_bag()
    inventory.cart_add()
    cart_item= cart.cart_product_name()
    assert cart_item=="Sauce Labs Bike Light", f"Expected 'Sauce Labs Bike Light' in cart, but got '{cart_item}'"
