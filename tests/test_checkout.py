import pytest
from utils.logger import get_logger

logger = get_logger(__name__)

class TestCheckout:
    """Test cases for Checkout functionality"""
    
    def test_checkout_step_one_with_valid_info(self, checkout_page):
        """
        Test checkout step one with valid information
        
        Expected: User should proceed to step two
        """
        logger.info("Test: Checkout step one with valid info")
        
        # Fill checkout information
        checkout_page.fill_checkout_info("John", "Doe", "12345")
        checkout_page.click_continue()
        
        # Verify navigated to step two
        assert "checkout-step-two.html" in checkout_page.page.url
        logger.info("Checkout step one valid info test passed")
    
    def test_checkout_with_missing_first_name(self, checkout_page):
        """
        Test checkout with missing first name
        
        Expected: Error message should be displayed
        """
        logger.info("Test: Checkout with missing first name")
        
        # Fill only last name and postal code
        checkout_page.enter_last_name("Doe")
        checkout_page.enter_postal_code("12345")
        checkout_page.click_continue()
        
        # Verify error message
        assert checkout_page.is_error_visible()
        error_msg = checkout_page.get_error_message()
        assert "First Name is required" in error_msg
        logger.info("Missing first name test passed")
    
    def test_checkout_with_missing_last_name(self, checkout_page):
        """
        Test checkout with missing last name
        
        Expected: Error message should be displayed
        """
        logger.info("Test: Checkout with missing last name")
        
        # Fill only first name and postal code
        checkout_page.enter_first_name("John")
        checkout_page.enter_postal_code("12345")
        checkout_page.click_continue()
        
        # Verify error message
        assert checkout_page.is_error_visible()
        error_msg = checkout_page.get_error_message()
        assert "Last Name is required" in error_msg
        logger.info("Missing last name test passed")
    
    def test_checkout_with_missing_postal_code(self, checkout_page):
        """
        Test checkout with missing postal code
        
        Expected: Error message should be displayed
        """
        logger.info("Test: Checkout with missing postal code")
        
        # Fill only first and last name
        checkout_page.enter_first_name("John")
        checkout_page.enter_last_name("Doe")
        checkout_page.click_continue()
        
        # Verify error message
        assert checkout_page.is_error_visible()
        error_msg = checkout_page.get_error_message()
        assert "Postal Code is required" in error_msg
        logger.info("Missing postal code test passed")
    
    def test_checkout_step_two_displays_totals(self, logged_in_page):
        """
        Test that checkout step two displays price information
        
        Expected: Item total, tax, and total should be displayed
        """
        logger.info("Test: Checkout step two displays totals")
        
        from pages.products_page import ProductsPage
        from pages.cart_page import CartPage
        from pages.checkout_page import CheckoutPage
        
        # Add item to cart
        products = ProductsPage(logged_in_page)
        add_buttons = logged_in_page.locator("[data-test='add-to-cart']").all()
        add_buttons[0].click()
        
        # Go to cart
        products.click_cart_icon()
        cart = CartPage(logged_in_page)
        cart.click_checkout()
        
        # Fill checkout info
        checkout = CheckoutPage(logged_in_page)
        checkout.fill_checkout_info("John", "Doe", "12345")
        checkout.click_continue()
        
        # Verify totals are displayed
        item_total = checkout.get_item_total()
        tax_total = checkout.get_tax_total()
        total = checkout.get_total_price()
        
        assert "$" in item_total
        assert "$" in tax_total
        assert "$" in total
        logger.info("Checkout step two totals test passed")
    
    def test_complete_checkout_flow(self, logged_in_page):
        """
        Test complete checkout flow from products to order confirmation
        
        Expected: Order should be completed successfully
        """
        logger.info("Test: Complete checkout flow")
        
        from pages.products_page import ProductsPage
        from pages.cart_page import CartPage
        from pages.checkout_page import CheckoutPage
        
        # Add item to cart
        products = ProductsPage(logged_in_page)
        add_buttons = logged_in_page.locator("[data-test='add-to-cart']").all()
        add_buttons[0].click()
        
        # Go to cart
        products.click_cart_icon()
        cart = CartPage(logged_in_page)
        cart.click_checkout()
        
        # Fill checkout info step one
        checkout = CheckoutPage(logged_in_page)
        checkout.fill_checkout_info("John", "Doe", "12345")
        checkout.click_continue()
        
        # Click finish button
        checkout.click_finish()
        
        # Verify order complete
        assert checkout.is_order_complete()
        message = checkout.get_order_complete_message()
        assert "Thank you" in message
        logger.info("Complete checkout flow test passed")
