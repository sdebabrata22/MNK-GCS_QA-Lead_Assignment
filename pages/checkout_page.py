from selenium.webdriver.common.by import By
from pages.base_page import BasePage


#form submission test page
class CheckoutPage(BasePage):

    # Cart page
    CART_ICON        = (By.XPATH, "//a[@class='shopping_cart_link']")
    CHECKOUT_BUTTON  = (By.ID, "checkout")

    # Form page
    FIRST_NAME       = (By.ID, "first-name")
    LAST_NAME        = (By.ID, "last-name")
    POSTAL_CODE      = (By.ID, "postal-code")
    CONTINUE_BUTTON  = (By.ID, "continue")
    FORM_ERROR       = (By.CSS_SELECTOR, "[data-test='error']")

    # Overview page
    FINISH_BUTTON    = (By.ID, "finish")

    # Confirmation page
    SUCCESS_HEADER_thank_you   = (By.CLASS_NAME, "complete-header")

    def go_to_cart(self):
        self.click(self.CART_ICON)

    def click_checkout(self):
        self.click(self.CHECKOUT_BUTTON)

    def fill_form(self, first_name, last_name, postal_code):
        """Fill in all checkout form fields"""
        self.type_text(self.FIRST_NAME, first_name)
        self.type_text(self.LAST_NAME, last_name)
        self.type_text(self.POSTAL_CODE, postal_code)

    def click_continue(self):
        self.click(self.CONTINUE_BUTTON)

    def click_finish(self):
        self.click(self.FINISH_BUTTON)

    def is_order_confirmed(self):
        #Returns True if 'Thank you for your order!' message is display
        if self.is_visible(self.SUCCESS_HEADER_thank_you):
            return "Thank you for your order!" in self.get_text(self.SUCCESS_HEADER_thank_you)
        return False

    def get_form_error(self):
        return self.get_text(self.FORM_ERROR)