import pytest
from utils.logger import get_logger

logger = get_logger(__name__)

class TestCart:
    """Test cases for Cart page functionality"""
    
    def test_cart_page_load(self, cart_page):
        """
        Test that cart page loads successfully
        
        Expected: Cart header should be displayed
        """
        logger.info("Test: Cart page load")
        header = cart_page.get_cart_header()
        
        assert "Cart" in header
        logger.info("Cart page load test passed")
    
    def test_empty_cart(self, cart_page):
        """
        Test that empty cart shows no items
        
        Expected: Cart should be empty with 0 items
        """
        logger.info("Test: Empty cart")
        items_count = cart_page.get_cart_items_count()
        
        assert items_count == 0
        assert cart_page.is_cart_empty()
        logger.info("Empty cart test passed")
    
    def test_add_items_to_cart_and_verify(self, products_page, cart_page):
        """
        Test adding items to cart and verifying in cart page
        
        Expected: Items should appear in cart
        """
        logger.info("Test: Add items and verify in cart")
        
        # Add 2 products to cart
        add_buttons = products_page.page.locator("[data-test='add-to-cart']").all()
        add_buttons[0].click()
        add_buttons[1].click()
        
        # Navigate to cart
        products_page.click_cart_icon()
        
        # Verify items in cart
        items_count = cart_page.get_cart_items_count()
        assert items_count == 2
        logger.info("Add items to cart test passed")
    
    def test_cart_items_have_names_and_prices(self, products_page, cart_page):
        """
        Test that cart items have names and prices
        
        Expected: Each item should have name and price
        """
        logger.info("Test: Cart items have names and prices")
        
        # Add items to cart
        add_buttons = products_page.page.locator("[data-test='add-to-cart']").all()
        add_buttons[0].click()
        add_buttons[1].click()
        
        # Go to cart
        products_page.click_cart_icon()
        
        # Verify items have names and prices
        item_names = cart_page.get_cart_item_names()
        item_prices = cart_page.get_cart_item_prices()
        
        assert len(item_names) == 2
        assert len(item_prices) == 2
        assert all(name for name in item_names)
        assert all(price for price in item_prices)
        logger.info("Cart items names and prices test passed")
    
    def test_remove_item_from_cart(self, products_page, cart_page):
        """
        Test removing an item from cart
        
        Expected: Item should be removed from cart
        """
        logger.info("Test: Remove item from cart")
        
        # Add 2 products
        add_buttons = products_page.page.locator("[data-test='add-to-cart']").all()
        add_buttons[0].click()
        add_buttons[1].click()
        
        # Go to cart
        products_page.click_cart_icon()
        
        initial_count = cart_page.get_cart_items_count()
        
        # Get first item name and remove it
        item_names = cart_page.get_cart_item_names()
        cart_page.remove_item_from_cart(item_names[0])
        
        # Verify item is removed
        new_count = cart_page.get_cart_items_count()
        assert new_count == initial_count - 1
        logger.info("Remove item from cart test passed")
    
    def test_remove_all_items_from_cart(self, products_page, cart_page):
        """
        Test removing all items from cart
        
        Expected: Cart should be empty
        """
        logger.info("Test: Remove all items from cart")
        
        # Add 3 products
        add_buttons = products_page.page.locator("[data-test='add-to-cart']").all()
        for i in range(3):
            add_buttons[i].click()
        
        # Go to cart
        products_page.click_cart_icon()
        
        # Remove all items
        cart_page.remove_all_items()
        
        # Verify cart is empty
        assert cart_page.is_cart_empty()
        logger.info("Remove all items test passed")
    
    def test_continue_shopping_button(self, products_page, cart_page):
        """
        Test clicking continue shopping button
        
        Expected: User should be redirected to products page
        """
        logger.info("Test: Continue shopping button")
        
        # Add item and go to cart
        add_buttons = products_page.page.locator("[data-test='add-to-cart']").all()
        add_buttons[0].click()
        products_page.click_cart_icon()
        
        # Click continue shopping
        cart_page.click_continue_shopping()
        
        # Verify back on products page
        assert "inventory.html" in cart_page.page.url
        logger.info("Continue shopping button test passed")
    
    def test_checkout_button(self, products_page, cart_page):
        """
        Test checkout button navigates to checkout page
        
        Expected: User should be navigated to checkout page
        """
        logger.info("Test: Checkout button")
        
        # Add item and go to cart
        add_buttons = products_page.page.locator("[data-test='add-to-cart']").all()
        add_buttons[0].click()
        products_page.click_cart_icon()
        
        # Click checkout
        cart_page.click_checkout()
        
        # Verify on checkout page
        assert "checkout-step-one.html" in cart_page.page.url
        logger.info("Checkout button test passed")
