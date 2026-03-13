from playwright.sync_api import Page
from utils.logger import get_logger
from config.settings import TIMEOUT

logger = get_logger(__name__)

class BasePage:
    """
    Base page class that all page objects inherit from.
    Contains common methods and functionality.
    """
    
    def __init__(self, page: Page):
        """
        Initialize the base page
        
        Args:
            page: Playwright Page object
        """
        self.page = page
        self.logger = get_logger(self.__class__.__name__)
    
    def navigate_to(self, url: str):
        """
        Navigate to a URL
        
        Args:
            url: URL to navigate to
        """
        self.logger.info(f"Navigating to {url}")
        self.page.goto(url)
    
    def find_element(self, locator: str):
        """
        Find an element by locator
        
        Args:
            locator: CSS selector or XPath
            
        Returns:
            Locator object
        """
        self.logger.info(f"Finding element: {locator}")
        return self.page.locator(locator)
    
    def click(self, locator: str):
        """
        Click an element
        
        Args:
            locator: CSS selector or XPath
        """
        self.logger.info(f"Clicking element: {locator}")
        self.page.locator(locator).click(timeout=TIMEOUT)
    
    def fill(self, locator: str, text: str):
        """
        Fill input field with text
        
        Args:
            locator: CSS selector or XPath
            text: Text to fill
        """
        self.logger.info(f"Filling element: {locator} with text: {text}")
        self.page.locator(locator).fill(text, timeout=TIMEOUT)
    
    def get_text(self, locator: str) -> str:
        """
        Get text from an element
        
        Args:
            locator: CSS selector or XPath
            
        Returns:
            Text content
        """
        text = self.page.locator(locator).text_content(timeout=TIMEOUT)
        self.logger.info(f"Got text from {locator}: {text}")
        return text
    
    def is_visible(self, locator: str) -> bool:
        """
        Check if element is visible
        
        Args:
            locator: CSS selector or XPath
            
        Returns:
            True if visible, False otherwise
        """
        is_visible = self.page.locator(locator).is_visible(timeout=TIMEOUT)
        self.logger.info(f"Element {locator} visibility: {is_visible}")
        return is_visible
    
    def wait_for_element(self, locator: str):
        """
        Wait for element to be visible
        
        Args:
            locator: CSS selector or XPath
        """
        self.logger.info(f"Waiting for element: {locator}")
        self.page.locator(locator).wait_for(state="visible", timeout=TIMEOUT)
    
    def get_title(self) -> str:
        """
        Get page title
        
        Returns:
            Page title
        """
        title = self.page.title()
        self.logger.info(f"Page title: {title}")
        return title
    
    def get_url(self) -> str:
        """
        Get current URL
        
        Returns:
            Current URL
        """
        url = self.page.url
        self.logger.info(f"Current URL: {url}")
        return url
