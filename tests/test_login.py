import pytest
import allure

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

@allure.feature("Login")
class TestLogin:

    @allure.title("Valid login should open dashboard")
    def test_valid_login(self, driver, config):
        login_page = LoginPage(driver)
        dashboard  = DashboardPage(driver)

        #Open login page
        login_page.open(config["base_url"])

        #Login with valid credentials from config
        login_page.login(config["username"], config["password"])

        #Verify dashboard loaded
        assert dashboard.is_loaded(), "Dashboard did not load after valid login"
        assert dashboard.get_page_title() == "Products", "Page title is not 'Products'"

    @allure.title("Invalid login should show error message")
    def test_invalid_login(self, driver, config):
        login_page = LoginPage(driver)

        login_page.open(config["base_url"])
        login_page.login("wrong_user", "wrong_pass")

        assert login_page.is_error_shown(), "Error message did not appear"
        assert "do not match" in login_page.get_error_message()

    @allure.title("Parameterized login test with multiple users")
    @pytest.mark.parametrize("username, password, should_pass", [
        ("standard_user",  "secret_sauce", True),   # valid user
        ("locked_out_user","secret_sauce", False),  # locked user
        ("wrong_user",     "wrong_pass",   False),  # invalid user
    ])

    #one test runs 3 times with different data to check multiple username & password
    def test_login_parameterized(self, driver, config, username, password, should_pass):
        login_page = LoginPage(driver)
        dashboard  = DashboardPage(driver)

        login_page.open(config["base_url"])
        login_page.login(username, password)

        if should_pass:
            assert dashboard.is_loaded(), f"Expected login success for '{username}'"
        else:
            assert login_page.is_error_shown(), f"Expected error for '{username}'"

    @allure.title("User can logout successfully")
    def test_logout(self, driver, config):
        login_page = LoginPage(driver)
        dashboard  = DashboardPage(driver)

        # Login first
        login_page.open(config["base_url"])
        login_page.login(config["username"], config["password"])
        assert dashboard.is_loaded()

        # Now logout
        dashboard.logout()

        # Verify back on login page
        assert login_page.is_visible(login_page.LOGIN_BUTTON), \
            "Login button not found — logout may have failed"