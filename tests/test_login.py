from Pages.login_pages import LoginPage
from utils.config import BASEURL,username,password


def test_validlogin(page):

    login_pages=LoginPage(page)
    login_pages.navigate(BASEURL)
    login_pages.login(username, password)

    assert "inventory.html" in page.url, "Login failed,not in inventory page"