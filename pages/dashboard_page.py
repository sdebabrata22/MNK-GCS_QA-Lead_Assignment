from selenium.webdriver.common.by import By
from pages.base_page import BasePage

#dashboardPage
class DashboardPage(BasePage):

    # Locators
    PAGE_TITLE      = (By.CLASS_NAME, "title")
    PRODUCT_LIST    = (By.CLASS_NAME, "inventory_list")
    ADD_TO_CART_BTN = (By.CLASS_NAME, "btn_inventory")
    CART_BADGE      = (By.CLASS_NAME, "shopping_cart_badge")
    MENU_BUTTON     = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK     = (By.ID, "logout_sidebar_link")

    #Returns True if dashboard loaded successfully.
    def is_loaded(self):
        return self.is_visible(self.PRODUCT_LIST) and \
               "inventory" in self.driver.current_url

    #Pagetittle
    def get_page_title(self):
        return self.get_text(self.PAGE_TITLE)

    #addtocart
    def add_first_product_to_cart(self):
        buttons = self.driver.find_elements(*self.ADD_TO_CART_BTN)
        buttons[0].click()  # click first one

    #cart_count
    def get_cart_count(self):
        if self.is_visible(self.CART_BADGE):
            return self.get_text(self.CART_BADGE)
        return "0"

    #logout
    def logout(self):
        self.click(self.MENU_BUTTON)
        self.click(self.LOGOUT_LINK)