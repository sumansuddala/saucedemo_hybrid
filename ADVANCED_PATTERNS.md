# Advanced Testing Patterns & Examples

This document contains advanced test patterns and examples for reference.

## 1. Parameterized Tests

Using multiple test data sets for a single test:

```python
import pytest
from config.settings import VALID_USER, VALID_PASSWORD

@pytest.mark.parametrize("username,password,expected_result", [
    (VALID_USER, VALID_PASSWORD, "success"),
    ("invalid_user", VALID_PASSWORD, "error"),
    (VALID_USER, "invalid_pass", "error"),
    ("", "", "error"),
])
def test_login_with_multiple_credentials(login_page, username, password, expected_result):
    """Test login with various credential combinations"""
    login_page.login(username, password)
    
    if expected_result == "success":
        assert "inventory.html" in login_page.page.url
    else:
        assert login_page.is_error_visible()
```

## 2. Fixtures with Parameters

Create flexible fixtures that accept parameters:

```python
@pytest.fixture
def logged_in_user(page, request):
    """Log in with different user types"""
    from pages.login_page import LoginPage
    from config.settings import BASE_URL
    
    user_type = getattr(request, "param", "standard_user")
    
    page.goto(BASE_URL)
    login = LoginPage(page)
    
    if user_type == "standard_user":
        login.login("standard_user", "secret_sauce")
    elif user_type == "problem_user":
        login.login("problem_user", "secret_sauce")
    
    yield page

# Usage
@pytest.mark.parametrize("logged_in_user", ["standard_user", "problem_user"], 
                        indirect=True)
def test_product_display(logged_in_user):
    products = ProductsPage(logged_in_user)
    assert len(products.get_all_product_names()) > 0
```

## 3. Setup and Teardown

Running code before and after tests:

```python
class TestCheckout:
    
    @pytest.fixture(autouse=True)
    def setup(self, products_page):
        """Setup runs before each test"""
        print("Setup: Adding items to cart")
        add_buttons = products_page.page.locator("[data-test='add-to-cart']").all()
        for i in range(2):
            add_buttons[i].click()
        yield
        print("Teardown: Complete")
    
    def test_checkout_with_setup(self, cart_page):
        """Test that uses setup fixture"""
        assert cart_page.get_cart_items_count() == 2
```

## 4. Custom Assertions

Creating reusable assertion methods:

```python
class TestAssertions:
    
    @staticmethod
    def assert_product_in_cart(cart_page, product_name):
        """Custom assertion for product in cart"""
        cart_items = cart_page.get_cart_item_names()
        assert product_name in cart_items, f"{product_name} not found in cart"
    
    @staticmethod
    def assert_price_format(price_text):
        """Custom assertion for price format"""
        assert "$" in price_text, f"Invalid price format: {price_text}"
        parts = price_text.split("$")
        assert len(parts) == 2, f"Invalid price format: {price_text}"
    
    def test_with_custom_assertions(self, cart_page):
        items = cart_page.get_cart_item_names()
        prices = cart_page.get_cart_item_prices()
        
        for price in prices:
            self.assert_price_format(price)
```

## 5. Data Driven Testing

Reading test data from external files:

```python
import json
import pytest

# test_data.json
"""
{
  "users": [
    {"username": "user1", "password": "pass1"},
    {"username": "user2", "password": "pass2"}
  ]
}
"""

@pytest.fixture
def test_data():
    """Load test data from JSON file"""
    with open("test_data.json", "r") as f:
        return json.load(f)

def test_multiple_users(login_page, test_data):
    """Test with data from JSON"""
    for user in test_data["users"]:
        login_page.login(user["username"], user["password"])
        assert "inventory.html" in login_page.page.url
```

## 6. Exception Testing

Testing that exceptions are raised correctly:

```python
import pytest

def test_element_not_found():
    """Test that proper error is raised"""
    with pytest.raises(Exception):
        page.locator("non-existent-selector").click(timeout=500)
```

## 7. Screenshot on Failure

Capturing screenshots when tests fail:

```python
@pytest.fixture
def screenshot_on_failure(page):
    """Take screenshot on test failure"""
    yield
    if hasattr(pytest, "current_test") and "failed" in str(pytest.current_test):
        screenshot_name = f"screenshots/{pytest.current_test}.png"
        page.screenshot(path=screenshot_name)
        print(f"Screenshot saved: {screenshot_name}")
```

## 8. Test Groups with Markers

Grouping tests with markers:

```python
import pytest

@pytest.mark.smoke
def test_login_smoke(login_page):
    """Smoke test for login"""
    login_page.login(VALID_USER, VALID_PASSWORD)
    assert "inventory.html" in login_page.page.url

@pytest.mark.regression
def test_empty_password(login_page):
    """Regression test for empty password"""
    login_page.login(VALID_USER, "")
    assert login_page.is_error_visible()

# Run only smoke tests
# pytest -m smoke

# Run all except smoke tests
# pytest -m "not smoke"
```

## 9. Retry Mechanism

Automatically retry failed tests:

```python
import pytest

@pytest.mark.flaky(reruns=3, reruns_delay=2)
def test_unstable_element(products_page):
    """Test that retries up to 3 times on failure"""
    # Install pytest-rerunfailures
    # pip install pytest-rerunfailures
    products_page.click_cart_icon()
    assert "cart.html" in products_page.page.url
```

## 10. Parallel Test Execution

Running tests in parallel:

```bash
# Install pytest-xdist
pip install pytest-xdist

# Run tests in parallel (auto-detect CPU cores)
pytest -n auto

# Run with specific number of workers
pytest -n 4
```

## 11. Test with Multiple Fixtures

Combining multiple fixtures:

```python
def test_complete_workflow(login_page, products_page, cart_page, checkout_page):
    """Test that combines multiple fixtures"""
    # Login is already done in login_page fixture
    
    # Add product
    add_buttons = login_page.page.locator("[data-test='add-to-cart']").all()
    add_buttons[0].click()
    
    # View cart
    login_page.page.locator("[data-test='shopping-cart-link']").click()
    
    # Checkout
    cart_page.click_checkout()
    checkout_page.fill_checkout_info("John", "Doe", "12345")
```

## 12. Conditional Test Skipping

Skip tests conditionally:

```python
import pytest
import sys

@pytest.mark.skipif(sys.platform == "win32", reason="Not compatible with Windows")
def test_linux_only():
    pass

@pytest.mark.skip(reason="Feature not yet implemented")
def test_future_feature():
    pass

# Skip if condition is met
@pytest.mark.skipif(condition=True, reason="Test condition met")
def test_conditional_skip():
    pass
```

## 13. Test Suite Organization

Organizing large test suites:

```python
# conftest.py in tests directory

def pytest_configure(config):
    """Register custom markers"""
    config.addinivalue_line(
        "markers", "smoke: smoke tests"
    )
    config.addinivalue_line(
        "markers", "regression: regression tests"
    )
    config.addinivalue_line(
        "markers", "e2e: end-to-end tests"
    )

# Run specific test suite
# pytest -m smoke
# pytest -m regression
# pytest -m e2e
```

## 14. Test Report Customization

Custom HTML report configuration:

```python
# pytest.ini
[pytest]
addopts = 
    --html=reports/report.html 
    --self-contained-html 
    -v
    --tb=short

# Run with custom report name and timestamp
pytest --html=reports/report_$(date +%s).html
```

## 15. Golden File Testing

Compare against expected results:

```python
def test_product_prices_golden_file(products_page):
    """Compare current prices against golden file"""
    import json
    
    current_prices = products_page.get_all_product_prices()
    
    # Read golden file
    with open("golden/prices.json", "r") as f:
        expected_prices = json.load(f)
    
    assert current_prices == expected_prices, "Prices have changed!"
```

## Best Practices Summary

1. **DRY Principle**: Don't repeat yourself - use fixtures and helper methods
2. **Clear Names**: Use descriptive test names that explain what is being tested
3. **Single Responsibility**: Each test should test one thing
4. **Arrange-Act-Assert**: Organize tests with Setup, Action, Verification
5. **Use Markers**: Group related tests with markers for better organization
6. **Parameterize**: Use parametrized tests for multiple data sets
7. **Fixtures**: Use fixtures for setup and teardown
8. **Logging**: Add logging to help with debugging
9. **Documentation**: Use docstrings to explain complex tests
10. **Maintenance**: Keep tests maintainable and easy to understand

---

Refer to these patterns when writing your advanced tests!
