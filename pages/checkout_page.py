from utils.base_page import BasePage
from playwright.sync_api import Page

class CheckoutPage(BasePage):
    """
    Checkout Page Object Model
    Contains all locators and methods for Checkout pages (Step One and Step Two)
    """
    
    # Step One Locators
    FIRST_NAME_INPUT = "input[data-test='firstName']"
    LAST_NAME_INPUT = "input[data-test='lastName']"
    POSTAL_CODE_INPUT = "input[data-test='postalCode']"
    CONTINUE_BUTTON = "input[data-test='continue']"
    ERROR_MESSAGE = "[data-test='error']"
    
    # Step Two Locators
    FINISH_BUTTON = "button[data-test='finish']"
    ITEM_TOTAL = "div[data-test='subtotal-label']"
    TAX_TOTAL = "div[data-test='tax-label']"
    TOTAL_PRICE = "div[data-test='total-label']"
    
    # Confirmation Locators
    ORDER_COMPLETE_MESSAGE = "h2[data-test='complete-header']"
    ORDER_COMPLETE_TEXT = "div[data-test='complete-text']"
    
    def __init__(self, page: Page):
        """Initialize Checkout Page"""
        super().__init__(page)
        self.logger.info("Checkout Page initialized")
    
    # Step One Methods
    def enter_first_name(self, first_name: str):
        """
        Enter first name
        
        Args:
            first_name: First name
        """
        self.logger.info(f"Entering first name: {first_name}")
        self.fill(self.FIRST_NAME_INPUT, first_name)
    
    def enter_last_name(self, last_name: str):
        """
        Enter last name
        
        Args:
            last_name: Last name
        """
        self.logger.info(f"Entering last name: {last_name}")
        self.fill(self.LAST_NAME_INPUT, last_name)
    
    def enter_postal_code(self, postal_code: str):
        """
        Enter postal code
        
        Args:
            postal_code: Postal code
        """
        self.logger.info(f"Entering postal code: {postal_code}")
        self.fill(self.POSTAL_CODE_INPUT, postal_code)
    
    def fill_checkout_info(self, first_name: str, last_name: str, postal_code: str):
        """
        Fill all checkout information
        
        Args:
            first_name: First name
            last_name: Last name
            postal_code: Postal code
        """
        self.logger.info("Filling checkout information")
        self.enter_first_name(first_name)
        self.enter_last_name(last_name)
        self.enter_postal_code(postal_code)
    
    def click_continue(self):
        """Click continue button"""
        self.logger.info("Clicking continue button")
        self.click(self.CONTINUE_BUTTON)
    
    def get_error_message(self) -> str:
        """
        Get error message if checkout fails
        
        Returns:
            Error message text
        """
        error_text = self.get_text(self.ERROR_MESSAGE)
        self.logger.info(f"Checkout error: {error_text}")
        return error_text
    
    def is_error_visible(self) -> bool:
        """
        Check if error message is visible
        
        Returns:
            True if error visible
        """
        return self.is_visible(self.ERROR_MESSAGE)
    
    # Step Two Methods
    def get_item_total(self) -> str:
        """
        Get item subtotal
        
        Returns:
            Item subtotal text
        """
        item_total = self.get_text(self.ITEM_TOTAL)
        self.logger.info(f"Item total: {item_total}")
        return item_total
    
    def get_tax_total(self) -> str:
        """
        Get tax total
        
        Returns:
            Tax total text
        """
        tax_total = self.get_text(self.TAX_TOTAL)
        self.logger.info(f"Tax total: {tax_total}")
        return tax_total
    
    def get_total_price(self) -> str:
        """
        Get total price
        
        Returns:
            Total price text
        """
        total = self.get_text(self.TOTAL_PRICE)
        self.logger.info(f"Total price: {total}")
        return total
    
    def click_finish(self):
        """Click finish button"""
        self.logger.info("Clicking finish button")
        self.click(self.FINISH_BUTTON)
    
    # Confirmation Methods
    def get_order_complete_message(self) -> str:
        """
        Get order complete message
        
        Returns:
            Order complete message
        """
        message = self.get_text(self.ORDER_COMPLETE_MESSAGE)
        self.logger.info(f"Order complete message: {message}")
        return message
    
    def is_order_complete(self) -> bool:
        """
        Check if order is complete
        
        Returns:
            True if order complete message visible
        """
        is_complete = self.is_visible(self.ORDER_COMPLETE_MESSAGE)
        self.logger.info(f"Is order complete: {is_complete}")
        return is_complete
