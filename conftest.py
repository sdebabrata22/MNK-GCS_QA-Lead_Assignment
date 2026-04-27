import pytest
import json
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


def load_config():
    """Load config.json file"""
    path = os.path.join(os.path.dirname(__file__), "config", "config.json")
    with open(path) as f:
        return json.load(f)


@pytest.fixture(scope="function")
def config():
    """Provides config data to every test"""
    return load_config()


@pytest.fixture(scope="function")
def driver(config):
    """
    Sets up Chrome browser before each test.
    Quits browser after each test (yield = teardown).
    """
    options = Options()

    # ✅ Disable Chrome password manager popup (e.g. "Change your password" warning)
    options.add_argument("--disable-save-password-bubble")
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False
    })

    # Run without opening browser window (set headless: true in config.json)
    if config.get("headless", False):
        options.add_argument("--headless=new")

    options.add_argument("--window-size=1920,1080")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    # Auto-downloads correct ChromeDriver version — no manual setup needed
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    yield driver  # test runs here

    driver.quit()  # this runs AFTER each test (teardown)


# ---- Auto Screenshot on Failure ----
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    This hook runs after every test.
    If a test FAILS, it automatically takes a screenshot and saves it.
    """
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            os.makedirs("reports/screenshots", exist_ok=True)
            screenshot_path = f"reports/screenshots/{item.name}.png"
            driver.save_screenshot(screenshot_path)
            print(f"\n📸 Screenshot saved: {screenshot_path}")