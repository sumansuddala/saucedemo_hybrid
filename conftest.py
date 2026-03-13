import pytest
from playwright.sync_api import sync_playwright
from config.settings import BASE_URL, HEADLESS, BROWSER, NAVIGATION_TIMEOUT
from utils.logger import get_logger

logger = get_logger(__name__)

@pytest.fixture(scope="function")
def browser():
    """
    Fixture to create a Playwright browser instance
    
    Yields:
        Browser instance
    """
    logger.info(f"Launching {BROWSER} browser")
    playwright = sync_playwright().start()
    
    if BROWSER == "chromium":
        browser_instance = playwright.chromium.launch(headless=HEADLESS)
    elif BROWSER == "firefox":
        browser_instance = playwright.firefox.launch(headless=HEADLESS)
    elif BROWSER == "webkit":
        browser_instance = playwright.webkit.launch(headless=HEADLESS)
    else:
        browser_instance = playwright.chromium.launch(headless=HEADLESS)
    
    yield browser_instance
    
    logger.info("Closing browser")
    browser_instance.close()
    playwright.stop()

@pytest.fixture(scope="function")
def page(browser):
    """
    Fixture to create a Playwright page instance
    
    Args:
        browser: Browser fixture
        
    Yields:
        Page instance
    """
    logger.info("Creating new page")
    context = browser.new_context()
    page_instance = context.new_page()
    page_instance.set_default_navigation_timeout(NAVIGATION_TIMEOUT)
    
    yield page_instance
    
    logger.info("Closing page and context")
    context.close()

@pytest.fixture(scope="function")
def login_page(page):
    """
    Fixture to create and navigate to login page
    
    Args:
        page: Page fixture
        
    Yields:
        LoginPage instance
    """
    from pages.login_page import LoginPage
    
    logger.info(f"Navigating to {BASE_URL}")
    page.goto(BASE_URL)
    yield LoginPage(page)

@pytest.fixture(scope="function")
def logged_in_page(page):
    """
    Fixture to create an authenticated session
    
    Args:
        page: Page fixture
        
    Yields:
        Authenticated page instance
    """
    from pages.login_page import LoginPage
    from config.settings import VALID_USER, VALID_PASSWORD
    
    logger.info(f"Navigating to {BASE_URL}")
    page.goto(BASE_URL)
    
    login = LoginPage(page)
    login.login(VALID_USER, VALID_PASSWORD)
    page.wait_for_url(f"{BASE_URL}/inventory.html")
    
    yield page

@pytest.fixture(scope="function")
def products_page(logged_in_page):
    """
    Fixture to get ProductsPage instance for authenticated user
    
    Args:
        logged_in_page: Authenticated page fixture
        
    Yields:
        ProductsPage instance
    """
    from pages.products_page import ProductsPage
    
    yield ProductsPage(logged_in_page)

@pytest.fixture(scope="function")
def cart_page(logged_in_page):
    """
    Fixture to get CartPage instance for authenticated user
    
    Args:
        logged_in_page: Authenticated page fixture
        
    Yields:
        CartPage instance
    """
    from pages.cart_page import CartPage
    
    yield CartPage(logged_in_page)

@pytest.fixture(scope="function")
def checkout_page(logged_in_page):
    """
    Fixture to get CheckoutPage instance for authenticated user
    
    Args:
        logged_in_page: Authenticated page fixture
        
    Yields:
        CheckoutPage instance
    """
    from pages.checkout_page import CheckoutPage
    
    yield CheckoutPage(logged_in_page)
