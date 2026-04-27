from selenium.webdriver.common.by import By
from pages.base_page import BasePage


#login
class LoginPage(BasePage):

    # Locators — what elements exist on this page
    USERNAME_FIELD  = (By.ID, "user-name")
    PASSWORD_FIELD  = (By.ID, "password")
    LOGIN_BUTTON    = (By.ID, "login-button")
    ERROR_MESSAGE   = (By.CSS_SELECTOR, "[data-test='error']")

    def open(self, url):
        self.driver.get(url)

    def enter_username(self, username):
        self.type_text(self.USERNAME_FIELD, username)

    def enter_password(self, password):
        self.type_text(self.PASSWORD_FIELD, password)

    def click_login(self):
        self.click(self.LOGIN_BUTTON)

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    #error_name
    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)

    #error_display
    def is_error_shown(self):
        return self.is_visible(self.ERROR_MESSAGE)