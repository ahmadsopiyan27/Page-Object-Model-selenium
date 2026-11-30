from locaters.login import LoginLocators
from pages.base_page import BasePage

class LoginPage(BasePage):
    def input_username(self,username):
        self.type(LoginLocators.USERNAME_INPUT, username)

    def input_password(self,password):
        self.type(LoginLocators.PASSWORD_INPUT, password)

    def click_login_button(self):
        self.click(LoginLocators.LOGIN_BUTTON)
        
    def is_error_displayed(self):
        return self.is_visible(LoginLocators.ERROR_MESSAGE)

    def get_error_text(self):
        return self.text(LoginLocators.ERROR_MESSAGE)
