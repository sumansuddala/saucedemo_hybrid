import pytest
from config.settings import VALID_USER, VALID_PASSWORD, LOCKED_USER, BASE_URL
from utils.logger import get_logger

logger = get_logger(__name__)

class TestLogin:
    """Test cases for Login functionality"""
    
    def test_valid_login(self, login_page):
        """
        Test login with valid credentials
        
        Expected: User should be logged in successfully
        """
        logger.info("Test: Valid login")
        login_page.login(VALID_USER, VALID_PASSWORD)
        
        # Verify successful login
        assert login_page.page.url == f"{BASE_URL}/inventory.html"
        logger.info("Valid login test passed")
    
    def test_login_with_invalid_username(self, login_page):
        """
        Test login with invalid username
        
        Expected: Error message should be displayed
        """
        logger.info("Test: Invalid username login")
        login_page.login("invalid_user", VALID_PASSWORD)
        
        # Verify error message is shown
        assert login_page.is_error_visible()
        error_msg = login_page.get_error_message()
        assert "Username and password do not match" in error_msg
        logger.info("Invalid username test passed")
    
    def test_login_with_invalid_password(self, login_page):
        """
        Test login with invalid password
        
        Expected: Error message should be displayed
        """
        logger.info("Test: Invalid password login")
        login_page.login(VALID_USER, "invalid_password")
        
        # Verify error message is shown
        assert login_page.is_error_visible()
        error_msg = login_page.get_error_message()
        assert "Username and password do not match" in error_msg
        logger.info("Invalid password test passed")
    
    def test_locked_out_user_login(self, login_page):
        """
        Test login with locked out user
        
        Expected: Error message about locked account should be displayed
        """
        logger.info("Test: Locked out user login")
        login_page.login(LOCKED_USER, VALID_PASSWORD)
        
        # Verify error message is shown
        assert login_page.is_error_visible()
        error_msg = login_page.get_error_message()
        assert "Sorry, this user has been locked out" in error_msg
        logger.info("Locked out user test passed")
    
    def test_empty_username(self, login_page):
        """
        Test login with empty username
        
        Expected: Error message should be displayed
        """
        logger.info("Test: Empty username login")
        login_page.login("", VALID_PASSWORD)
        
        # Verify error message is shown
        assert login_page.is_error_visible()
        error_msg = login_page.get_error_message()
        assert "Username is required" in error_msg
        logger.info("Empty username test passed")
    
    def test_empty_password(self, login_page):
        """
        Test login with empty password
        
        Expected: Error message should be displayed
        """
        logger.info("Test: Empty password login")
        login_page.login(VALID_USER, "")
        
        # Verify error message is shown
        assert login_page.is_error_visible()
        error_msg = login_page.get_error_message()
        assert "Password is required" in error_msg
        logger.info("Empty password test passed")
