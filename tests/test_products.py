import pytest
from utils.logger import get_logger

logger = get_logger(__name__)

class TestProducts:
    """Test cases for Products/Inventory page functionality"""
    
    def test_products_page_load(self, products_page):
        """
        Test that products page loads successfully
        
        Expected: Products header should be displayed
        """
        logger.info("Test: Products page load")
        header = products_page.get_products_header()
        
        assert "Products" in header
        logger.info("Products page load test passed")
    
    def test_products_are_displayed(self, products_page):
        """
        Test that products are displayed on the page
        
        Expected: Products list should contain items
        """
        logger.info("Test: Products are displayed")
        product_names = products_page.get_all_product_names()
        
        assert len(product_names) > 0
        assert len(product_names) == 6  # SauceDemo has 6 products
        logger.info(f"Found {len(product_names)} products")
        logger.info("Products display test passed")
    
    def test_products_have_prices(self, products_page):
        """
        Test that all products have prices
        
        Expected: All products should have prices displayed
        """
        logger.info("Test: Products have prices")
        prices = products_page.get_all_product_prices()
        
        assert len(prices) > 0
        assert len(prices) == 6
        # Verify prices are in correct format
        for price in prices:
            assert "$" in price or len(price) > 0
        logger.info("Products pricing test passed")
    
    def test_add_single_product_to_cart(self, products_page):
        """
        Test adding a single product to cart
        
        Expected: Product should be added to cart and badge should show count
        """
        logger.info("Test: Add single product to cart")
        
        # Click add to cart button
        add_buttons = products_page.page.locator("[data-test='add-to-cart']").all()
        add_buttons[0].click()
        
        # Verify cart badge shows 1
        assert products_page.is_cart_badge_visible()
        badge = products_page.get_cart_badge()
        assert badge == "1"
        logger.info("Add single product test passed")
    
    def test_add_multiple_products_to_cart(self, products_page):
        """
        Test adding multiple products to cart
        
        Expected: Cart badge should show correct count
        """
        logger.info("Test: Add multiple products to cart")
        
        # Add 3 products
        add_buttons = products_page.page.locator("[data-test='add-to-cart']").all()
        for i in range(3):
            add_buttons[i].click()
        
        # Verify cart badge shows 3
        badge = products_page.get_cart_badge()
        assert badge == "3"
        logger.info("Add multiple products test passed")
    
    def test_add_all_products_to_cart(self, products_page):
        """
        Test adding all products to cart
        
        Expected: Cart badge should show 6 (all products)
        """
        logger.info("Test: Add all products to cart")
        
        products_page.add_all_products_to_cart()
        
        # Verify cart badge shows 6
        badge = products_page.get_cart_badge()
        assert badge == "6"
        logger.info("Add all products test passed")
    
    def test_sort_products_az(self, products_page):
        """
        Test sorting products A-Z
        
        Expected: Products should be sorted alphabetically A-Z
        """
        logger.info("Test: Sort products A-Z")
        
        products_page.sort_products("az")
        product_names = products_page.get_all_product_names()
        
        # Verify products are sorted A-Z
        sorted_names = sorted(product_names)
        assert product_names == sorted_names
        logger.info("Sort A-Z test passed")
    
    def test_sort_products_za(self, products_page):
        """
        Test sorting products Z-A
        
        Expected: Products should be sorted alphabetically Z-A
        """
        logger.info("Test: Sort products Z-A")
        
        products_page.sort_products("za")
        product_names = products_page.get_all_product_names()
        
        # Verify products are sorted Z-A
        sorted_names = sorted(product_names, reverse=True)
        assert product_names == sorted_names
        logger.info("Sort Z-A test passed")
    
    def test_click_cart_icon(self, products_page):
        """
        Test clicking cart icon navigates to cart page
        
        Expected: User should be navigated to cart page
        """
        logger.info("Test: Click cart icon")
        
        products_page.click_cart_icon()
        
        # Verify navigation to cart page
        assert "cart.html" in products_page.page.url
        logger.info("Click cart icon test passed")
