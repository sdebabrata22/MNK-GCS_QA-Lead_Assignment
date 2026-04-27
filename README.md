# 🧪 Selenium Automation Framework — SauceDemo
### Automation Assignment | Python + Selenium + POM + Allure Reports

---

## 👤 About This Project

This project is a **professional Selenium automation framework** built as part of a QA Automation assignment.
It tests the demo e-commerce website (https://www.saucedemo.com/) using real-world
automation best practices including Page Object Model, explicit waits, dynamic data generation, and Allure reporting.

---

## 🎯 Assignment Objectives Covered

| # | Objective | Status |
|---|-----------|--------|
| 1 | Launch a browser and navigate to a website | ✅ Done |
| 2 | Perform login and validate the user is logged in | ✅ Done |
| 3 | Automate form submission | ✅ Done |
| 4 | Capture and handle dynamic elements | ✅ Done |
| 5 | Generate a test report | ✅ Done |

---

## 📋 Task-by-Task Explanation

---

### 🔹 Task 1: Setup and Project Structure

**What was done:**
- Used **Python 3.x** and **Selenium 4** for browser automation
- Created a **virtual environment** to isolate project dependencies
- Maintained a clean, professional folder structure separating config, pages, and tests
- All dependencies listed in `requirements.txt` for easy installation

**Project Structure:**
```
selenium_project/
│
├── config/
│   └── config.json              ← Website URL & login credentials (no hardcoding)
│
├── pages/                       ← Page Object Model (POM) classes
│   ├── base_page.py             ← Common Selenium actions reused by all pages
│   ├── login_page.py            ← Login page locators and actions
│   ├── dashboard_page.py        ← Products/Dashboard page after login
│   └── checkout_page.py         ← Checkout form page
│
├── tests/                       ← All pytest test cases
│   ├── test_login.py            ← Login tests (valid, invalid, logout)
│   └── test_form_submission.py  ← Form submission & dynamic element tests
│
├── reports/
│   ├── allure-results/          ← Raw Allure data (auto-generated on test run)
│   └── screenshots/             ← Auto-captured screenshots on test failure
│
├── conftest.py                  ← Browser setup, teardown, failure screenshot hook
├── pytest.ini                   ← pytest + Allure configuration
├── requirements.txt             ← All Python libraries needed
└── README.md                    ← Project documentation (this file)
```

---

### 🔹 Task 2: Automate Web Actions

#### ✅ Login Automation (`tests/test_login.py`)

**What was done:**
- Navigated to `https://www.saucedemo.com/`
- Credentials are loaded from `config/config.json` (not hardcoded in test)
- Entered username and password using Selenium `send_keys()`
- Clicked the Login button
- Verified successful login by checking:
  - The URL contains `"inventory"` (redirected to dashboard)
  - The `inventory_list` element is visible on the page
  - The page title shows `"Products"`

**Test cases written:**
| Test | Description |
|------|-------------|
| `test_valid_login` | Login with correct credentials → dashboard loads |
| `test_invalid_login` | Login with wrong credentials → error message shown |
| `test_login_parameterized` | Runs login test with 3 different users using `@pytest.mark.parametrize` |
| `test_logout` | Login → Logout → verify back on login page |

---

#### ✅ Form Submission (`tests/test_form_submission.py`)

**What was done:**
- After login, added a product to the cart
- Navigated to the Checkout page (Cart → Checkout)
- Filled in the form fields: First Name, Last Name, Postal Code
- Used **Faker library** to generate random realistic test data on every run
- Clicked Continue → Finish
- Verified the success message: `"Thank you for your order!"`

**Test cases written:**
| Test | Description |
|------|-------------|
| `test_checkout_with_faker_data` | Full checkout with Faker-generated random data |
| `test_cart_badge_is_dynamic` | Verify cart badge number updates dynamically |
| `test_checkout_empty_form_shows_error` | Submit empty form → validation error appears |
| `test_checkout_multiple_users` | Parameterized checkout with 3 different data sets |

---

### 🔹 Task 3: Handle Dynamic Elements & Assertions

**What was done:**

#### Explicit Waits (no `time.sleep` used anywhere)
```python
# Instead of time.sleep(3) ❌
# We use WebDriverWait ✅
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

wait = WebDriverWait(driver, 15)
wait.until(EC.visibility_of_element_located(locator))
wait.until(EC.element_to_be_clickable(locator))![img.png](img.png)
```
- `WebDriverWait` waits up to 15 seconds for an element — if it appears sooner, it moves on immediately
- This makes tests **faster and more stable** than fixed sleeps

#### Dynamic Element Handling
- The **cart badge** (item count) is a dynamic element — it only appears after adding a product
- Handled using a safe check: `is_visible()` returns `True/False` instead of throwing an error
```python
def get_cart_count(self):
    if self.is_visible(self.CART_BADGE):   # only read if badge exists
        return self.get_text(self.CART_BADGE)
    return "0"
```

#### Assertions Used
```python
assert dashboard.is_loaded(), "Dashboard did not load after valid login"
assert dashboard.get_page_title() == "Products", "Page title is not 'Products'"
assert "do not match" in login_page.get_error_message()
assert checkout.is_order_confirmed(), "Order confirmation not shown!"
```
- All assertions have **descriptive failure messages** — makes debugging easy

---

### 🔹 Task 4: Page Object Model (POM)

**What was done:**

POM is a design pattern where each web page has its own Python class. Tests call methods from these classes instead of writing raw Selenium code directly.

#### Why POM?
| Without POM ❌ | With POM ✅ |
|----------------|------------|
| Selenium code mixed in tests | Tests are clean and readable |
| If a locator changes, update every test | Update only the page class |
| Hard to reuse code | Methods are reusable across tests |

#### Page Classes Created:

**`base_page.py`** — Parent class with common actions:
- `click(locator)` — wait for element and click
- `type_text(locator, text)` — clear field and type
- `get_text(locator)` — get visible text
- `is_visible(locator)` — safely check if element exists

**`login_page.py`** — Login page:
- Locators: username field, password field, login button, error message
- Methods: `open()`, `login()`, `get_error_message()`, `is_error_shown()`

**`dashboard_page.py`** — Products page after login:
- Locators: page title, product list, cart badge, menu button
- Methods: `is_loaded()`, `add_first_product_to_cart()`, `get_cart_count()`, `logout()`

**`checkout_page.py`** — Checkout form page:
- Locators: form fields (first name, last name, postal code), buttons, success header
- Methods: `fill_form()`, `click_continue()`, `click_finish()`, `is_order_confirmed()`

---

### 🔹 Task 5: Generate Test Reports

**What was done:**
- Used **Allure Reports** — one of the most professional test reporting tools in the industry
- Every test run generates a rich HTML report with step-by-step details
- **Screenshots are automatically captured on any test failure** and saved to `reports/screenshots/`
- Report is generated via a pytest hook in `conftest.py`

**How reports are generated:**
```bash
pytest                              # runs tests, saves raw data to reports/allure-results/
allure serve reports/allure-results # opens interactive HTML report in browser
```

**What the Allure report shows:**
- ✅ Pass / ❌ Fail / ⚠️ Skip status for every test
- Step-by-step execution breakdown
- Failure screenshot attached automatically
- Test duration and history

---

### 🌟 Bonus Features Implemented

| Bonus | How |
|-------|-----|
| **Parameterized Tests** | `@pytest.mark.parametrize` in both test files — runs same test with multiple data sets |
| **Headless Mode** | Set `"headless": true` in `config.json` — browser runs invisibly (great for CI/CD) |
| **Faker Library** | Generates random first name, last name, postal code on every run — no static test data |
| **Auto Screenshot on Failure** | `pytest_runtest_makereport` hook in `conftest.py` captures screenshot when any test fails |
| **Password Manager Popup Suppressed** | Chrome options added to disable browser credential warnings during test |

---

## ⚙️ Setup Instructions

### Step 1: Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/selenium-automation.git
cd selenium-automation
```

### Step 2: Create Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate — Windows
venv\Scripts\activate

# Activate — macOS/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```
> ✅ `webdriver-manager` will **automatically download** the correct ChromeDriver — no manual setup needed!

### Step 4: Install Allure CLI
```bash
# macOS
brew install allure

# Windows (using Scoop)
scoop install allure

# Or download from: https://github.com/allure-framework/allure2/releases
```

---

## ▶️ How to Run Tests

### Run all tests
```bash
pytest
```

### Run only login tests
```bash
pytest tests/test_login.py
```

### Run only form submission tests
```bash
pytest tests/test_form_submission.py
```

### Run a specific test by name
```bash
pytest -k "test_valid_login"
pytest -k "test_checkout_with_faker_data"
```

### Run in visible browser mode
Set `"headless": false` in `config/config.json`, then run `pytest`

### Run in headless mode (no browser window)
Set `"headless": true` in `config/config.json`, then run `pytest`

---

## 📊 How to View Allure Report

```bash
### Run tests with allure output
pytest tests/ --alluredir=reports/allure-results -v
### check Allure report
allure serve reports/allure-results
```
This opens an **interactive HTML report** in your browser automatically.

---

## 🌐 Target Application Details

**Website:** [https://www.saucedemo.com/](https://www.saucedemo.com/)

**Test Credentials:**

| Username | Password | Type |
|----------|----------|------|
| standard_user | secret_sauce | ✅ Valid — used in most tests |
| locked_out_user | secret_sauce | ❌ Locked account — tests error handling |
| wrong_user | wrong_pass | ❌ Invalid — tests error message |

> ℹ️ These credentials are publicly provided by SauceDemo for testing purposes only.

---

## 🧰 Tech Stack

| Tool | Version | Purpose |
|------|---------|---------|
| Python | 3.x | Programming language |
| Selenium | 4.21.0 | Browser automation |
| pytest | 8.2.0 | Test runner and framework |
| allure-pytest | 2.13.5 | Beautiful HTML test reports |
| webdriver-manager | 4.0.1 | Auto ChromeDriver management |
| Faker | 25.2.0 | Dynamic random test data |

---

## 💡 Key Concepts Used

- **Page Object Model (POM)** — Separates page structure from test logic
- **Explicit Waits** — Smart waits using `WebDriverWait` instead of `time.sleep()`
- **Fixtures** — `conftest.py` handles browser setup/teardown for every test
- **Parameterized Testing** — Same test runs with multiple data inputs
- **Dynamic Test Data** — Faker generates new data on every test run
- **Automatic Screenshot on Failure** — Never miss what went wrong

---

## 📬 Submission

- 🔗 GitHub Repo: 
- 📦 Or submitted as ZIP file: `selenium_automation_project.zip`
