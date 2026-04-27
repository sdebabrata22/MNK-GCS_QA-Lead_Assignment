import pytest
import allure
from faker import Faker

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.checkout_page import CheckoutPage

# Faker generates random realistic test data
fake = Faker()

# Helper function
def do_login(driver, config):
    login_page = LoginPage(driver)
    login_page.open(config["base_url"])
    login_page.login(config["username"], config["password"])

@allure.feature("Form Submission")
class TestFormSubmission:

    @allure.title("Checkout form with Faker-generated data")
    def test_checkout_with_faker_data(self, driver, config):
        do_login(driver, config)
        dashboard = DashboardPage(driver)
        checkout  = CheckoutPage(driver)

        # Generate random test data using Faker
        first_name  = fake.first_name()      # e.g. "Jessica"
        last_name   = fake.last_name()       # e.g. "Martinez"
        postal_code = fake.postcode()        # e.g. "94107"

        # Step 1: Add product to cart
        dashboard.add_first_product_to_cart()
        assert dashboard.get_cart_count() == "1", "Product was not added to cart"

        # Step 2: Go to cart and start checkout
        checkout.go_to_cart()
        checkout.click_checkout()

        # Step 3: Fill form with Faker data
        checkout.fill_form(first_name, last_name, postal_code)
        checkout.click_continue()

        # Step 4: Finish order
        checkout.click_finish()

        # Step 5: Verify success
        assert checkout.is_order_confirmed(), "Order confirmation not shown!"

    @allure.title("Cart badge updates when products are added (dynamic element test)")
    def test_cart_badge_is_dynamic(self, driver, config):
        do_login(driver, config)
        dashboard = DashboardPage(driver)

        # Cart should be empty at start — badge not visible
        assert dashboard.get_cart_count() == "0", "Cart should start empty"

        # Add first product
        dashboard.add_first_product_to_cart()
        assert dashboard.get_cart_count() == "1", "Cart count should be 1"

    @allure.title("Checkout form validation — empty form shows error")
    def test_checkout_empty_form_shows_error(self, driver, config):
        do_login(driver, config)
        dashboard = DashboardPage(driver)
        checkout  = CheckoutPage(driver)

        dashboard.add_first_product_to_cart()
        checkout.go_to_cart()
        checkout.click_checkout()

        # Don't fill form — just click continue
        checkout.click_continue()

        assert checkout.is_visible(checkout.FORM_ERROR), "Validation error not shown"
        assert "First Name is required" in checkout.get_form_error()

    @allure.title("Parameterized checkout with multiple data sets")
    @pytest.mark.parametrize("first, last, zip_code", [
        ("Alice",   "Smith",   "10001"),
        ("Bob",     "Jones",   "90210"),
        ("Charlie", "Brown",   "12345"),
    ])
    def test_checkout_multiple_users(self, driver, config, first, last, zip_code):
        """Runs checkout test 3 times with different name/zip combinations"""
        do_login(driver, config)
        dashboard = DashboardPage(driver)
        checkout  = CheckoutPage(driver)

        dashboard.add_first_product_to_cart()
        checkout.go_to_cart()
        checkout.click_checkout()
        checkout.fill_form(first, last, zip_code)
        checkout.click_continue()
        checkout.click_finish()

        assert checkout.is_order_confirmed(), \
            f"Order failed for {first} {last} with zip {zip_code}"