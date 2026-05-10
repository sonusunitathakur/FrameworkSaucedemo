import time

from Pages.base import BasePage


class LoginPage(BasePage):
    Username_Input="Input[name='user-name']"
    Password_Input="Input[name='password']"
    LoginButton="Input[name='login-button']"

    def login(self,username,password):
        self.fill(self.Username_Input,username)
        time.sleep(3)

        self.fill(self.Password_Input,password)
        self.page.click(self.LoginButton)

