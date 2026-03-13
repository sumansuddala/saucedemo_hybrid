from utils.base_page import BasePage
from playwright.sync_api import Page

class LoginPage(BasePage):
    """
    Login Page Object Model
    Contains all locators and methods for Login page
    """
    
    # Locators
    USERNAME_INPUT = "input[name='user-name']"
    PASSWORD_INPUT = "input[name='password']"
    LOGIN_BUTTON = "input[name='login-button']"
    ERROR_MESSAGE = "[data-test='error']"
    
    def __init__(self, page: Page):
        """Initialize Login Page"""
        super().__init__(page)
        self.logger.info("Login Page initialized")
    
    def enter_username(self, username: str):
        """
        Enter username in the username field
        
        Args:
            username: Username to enter
        """
        self.logger.info(f"Entering username: {username}")
        self.fill(self.USERNAME_INPUT, username)
    
    def enter_password(self, password: str):
        """
        Enter password in the password field
        
        Args:
            password: Password to enter
        """
        self.logger.info("Entering password")
        self.fill(self.PASSWORD_INPUT, password)
    
    def click_login(self):
        """Click the login button"""
        self.logger.info("Clicking login button")
        self.click(self.LOGIN_BUTTON)
    
    def login(self, username: str, password: str):
        """
        Perform login with username and password
        
        Args:
            username: Username
            password: Password
        """
        self.logger.info(f"Performing login with username: {username}")
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
    
    def get_error_message(self) -> str:
        """
        Get error message if login fails
        
        Returns:
            Error message text
        """
        error_text = self.get_text(self.ERROR_MESSAGE)
        self.logger.info(f"Error message: {error_text}")
        return error_text
    
    def is_error_visible(self) -> bool:
        """
        Check if error message is displayed
        
        Returns:
            True if error is visible
        """
        return self.is_visible(self.ERROR_MESSAGE)
