# SauceDemo Hybrid Testing Framework

A comprehensive, student-friendly hybrid testing framework for [SauceDemo](https://www.saucedemo.com/) website using Playwright, Python, Pytest, and Page Object Model design pattern.

## 📋 Features

- **Playwright**: Modern browser automation with support for Chromium, Firefox, and WebKit
- **Pytest**: Powerful Python testing framework
- **Page Object Model (POM)**: Organized and maintainable test code structure
- **Logging**: Comprehensive logging for debugging and monitoring
- **HTML Reports**: Beautiful HTML test reports with Pytest-HTML
- **Easy to Understand**: Designed with beginners and students in mind

## 📁 Project Structure

```
SauceDemo_Hybrid/
├── pages/                          # Page Objects
│   ├── __init__.py
│   ├── login_page.py              # Login page object
│   ├── products_page.py           # Products/Inventory page object
│   ├── cart_page.py               # Shopping cart page object
│   └── checkout_page.py           # Checkout page object
│
├── tests/                          # Test Cases
│   ├── __init__.py
│   ├── test_login.py              # Login functionality tests
│   ├── test_products.py           # Products/Inventory tests
│   ├── test_cart.py               # Shopping cart tests
│   ├── test_checkout.py           # Checkout tests
│   └── test_e2e.py                # End-to-End workflow tests
│
├── utils/                          # Utility Modules
│   ├── __init__.py
│   ├── logger.py                  # Logging configuration
│   └── base_page.py               # Base Page Object class
│
├── config/                         # Configuration
│   ├── __init__.py
│   └── settings.py                # Test settings and configurations
│
├── logs/                           # Log files (auto-created)
│   └── test.log
│
├── reports/                        # Test Reports (auto-created)
│   └── report.html
│
├── conftest.py                     # Pytest fixtures
├── pytest.ini                      # Pytest configuration
├── requirements.txt                # Python dependencies
└── README.md                       # This file
```

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. **Clone or download the project**
   ```bash
   cd SauceDemo_Hybrid
   ```

2. **Create and activate virtual environment** (Optional but recommended)
   ```bash
   # Windows
   python -m venv .venv
   .venv\Scripts\activate
   
   # macOS/Linux
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Install Playwright browsers**
   ```bash
   playwright install
   ```

## 📝 Configuration

Edit `config/settings.py` to customize test settings:

```python
BASE_URL = "https://www.saucedemo.com"
HEADLESS = True              # Run browser in headless mode
BROWSER = "chromium"         # Browser type: chromium, firefox, webkit
TIMEOUT = 5000              # 5 seconds
VALID_USER = "standard_user"
VALID_PASSWORD = "secret_sauce"
```

### Available Test Users

- `standard_user` / `secret_sauce` - Normal user
- `locked_out_user` / `secret_sauce` - Locked account
- `problem_user` / `secret_sauce` - User with UI issues

## 🧪 Running Tests

### Run All Tests
```bash
pytest
```

### Run Specific Test File
```bash
pytest tests/test_login.py
pytest tests/test_e2e.py
```

### Run Specific Test Class
```bash
pytest tests/test_login.py::TestLogin
```

### Run Specific Test Case
```bash
pytest tests/test_login.py::TestLogin::test_valid_login
```

### Run Tests with Different Options

```bash
# Verbose output
pytest -v

# Show print statements
pytest -s

# Stop on first failure
pytest -x

# Run tests in parallel (requires pytest-xdist)
pytest -n auto

# Headed mode (see browser window)
pytest --headed  # Note: Modify HEADLESS in settings.py to False
```

## 📊 Test Reports

After running tests, view the HTML report:

```bash
# Open in browser (Windows)
start reports/report.html

# Open in browser (macOS/Linux)
open reports/report.html
```

## 📂 Page Object Model (POM) Explanation

The Page Object Model is a design pattern that creates an object repository for web UI elements.

### Benefits:
- **Maintainability**: Changes to page UI only need to be updated in one place
- **Readability**: Tests read like natural language
- **Reusability**: Page objects can be used across multiple tests

### Example Usage:

```python
# Bad Practice (without POM)
def test_login():
    page.fill("input[name='user-name']", "standard_user")
    page.fill("input[name='password']", "secret_sauce")
    page.click("input[name='login-button']")

# Good Practice (with POM)
def test_login(login_page):
    login_page.login("standard_user", "secret_sauce")
```

## 📝 Writing New Tests

### Step 1: Create a Test File
Create a new file in `tests/` folder following the naming convention `test_*.py`

### Step 2: Import Required Modules
```python
import pytest
from pages.your_page import YourPage
from utils.logger import get_logger

logger = get_logger(__name__)
```

### Step 3: Write Test Class and Methods
```python
class TestYourFeature:
    def test_your_scenario(self, your_page):
        """
        Test description
        
        Expected: What should happen
        """
        logger.info("Test description")
        # Your test code
        assert True
```

## 🪵 Logging

Logs are automatically saved to `logs/test.log`

### Log Example:
```
2024-03-12 10:15:30 - LoginPage - INFO - Entering username: standard_user
2024-03-12 10:15:31 - LoginPage - INFO - Entering password
2024-03-12 10:15:32 - LoginPage - INFO - Clicking login button
```

### View Logs During Test Run:
```bash
pytest -s --log-cli-level=INFO
```

## 🎯 Test Coverage

Current test coverage includes:

| Module | Tests | Coverage |
|--------|-------|----------|
| Login | 6 tests | Login, validation, error handling |
| Products | 8 tests | Display, sorting, add to cart |
| Cart | 8 tests | Add items, remove items, checkout |
| Checkout | 5 tests | Form validation, order completion |
| End-to-End | 4 tests | Complete workflows |
| **Total** | **31 tests** | **Complete user journey** |

## 🔍 Understanding Key Files

### `conftest.py` - Pytest Fixtures
Fixtures are reusable test setup/teardown functions:
```python
@pytest.fixture(scope="function")
def login_page(page):
    """Fixture that navigates to login page"""
    page.goto(BASE_URL)
    return LoginPage(page)
```

### `utils/base_page.py` - Base Page Class
Contains common methods all page objects inherit:
```python
class BasePage:
    def click(self, locator: str):
        self.page.locator(locator).click()
    
    def fill(self, locator: str, text: str):
        self.page.locator(locator).fill(text)
```

### `config/settings.py` - Configuration
Centralized settings for the entire framework:
```python
BASE_URL = "https://www.saucedemo.com"
TIMEOUT = 5000
```

## 🛠️ Troubleshooting

### Playwright not finding elements
- Increase `TIMEOUT` in `config/settings.py`
- Add `wait_for_element()` call before interacting

### Tests failing intermittently
- Check internet connection
- Increase `NAVIGATION_TIMEOUT` in `config/settings.py`
- Run tests individually to isolate issues

### HTML Report not generating
- Ensure `reports/` folder exists
- Check write permissions in project directory

## 📚 Learning Resources

- [Playwright Documentation](https://playwright.dev/python/)
- [Pytest Documentation](https://docs.pytest.org/)
- [Page Object Model Pattern](https://www.selenium.dev/documentation/test_practices/encouraged/page_object_models/)

## 🤝 Best Practices

1. **Use Page Object Model** - Keep test code organized and maintainable
2. **Use Explicit Waits** - Avoid hard waits, use `wait_for_element()`
3. **Add Logging** - Log important steps for debugging
4. **Descriptive Test Names** - Test names should clearly describe what is being tested
5. **DRY Principle** - Don't Repeat Yourself, use fixtures and helper methods
6. **Assertion Messages** - Add clear messages to assertions for better failure reporting

## 📌 Example Test Scenarios

### Scenario 1: Valid Login
```python
def test_valid_login(self, login_page):
    login_page.login("standard_user", "secret_sauce")
    assert login_page.page.url == f"{BASE_URL}/inventory.html"
```

### Scenario 2: Add Product to Cart
```python
def test_add_to_cart(self, products_page):
    products_page.add_all_products_to_cart()
    assert products_page.get_cart_badge() == "6"
```

### Scenario 3: Complete Purchase
```python
def test_complete_purchase(self, page):
    # Login
    login = LoginPage(page)
    login.login("standard_user", "secret_sauce")
    
    # Add to cart
    products = ProductsPage(page)
    products.add_all_products_to_cart()
    
    # Checkout
    products.click_cart_icon()
    cart = CartPage(page)
    cart.click_checkout()
    
    # Fill checkout info
    checkout = CheckoutPage(page)
    checkout.fill_checkout_info("John", "Doe", "12345")
    checkout.click_continue()
    checkout.click_finish()
    
    # Verify
    assert checkout.is_order_complete()
```

## 🎓 Learning Outcomes

After studying this framework, students will understand:

✅ How to set up a test automation project  
✅ Page Object Model design pattern  
✅ Writing maintainable and reusable test code  
✅ Using Playwright for browser automation  
✅ Pytest fixtures and test organization  
✅ Implementing logging in tests  
✅ Generating and analyzing test reports  
✅ Best practices in test automation  

## 📄 License

This project is open source and available for educational purposes.

## 🎯 Next Steps

1. Run the existing tests to familiarize yourself with the framework
2. Analyze individual test cases to understand the patterns
3. Create new test cases for additional scenarios
4. Modify page objects to add more functionality
5. Experiment with different configurations

---

**Happy Testing! 🚀**

For questions or improvements, feel free to modify and experiment with the framework!
