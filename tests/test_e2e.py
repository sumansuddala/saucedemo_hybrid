import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from config.settings import VALID_USER, VALID_PASSWORD
from utils.logger import get_logger

logger = get_logger(__name__)

class TestEndToEnd:
    """End-to-End test cases for complete user workflows"""
    
    def test_complete_purchase_workflow(self, page):
        """
        Test complete purchase workflow from login to order completion
        
        Steps:
        1. Login with valid credentials
        2. Add products to cart
        3. View cart
        4. Proceed to checkout
        5. Complete purchase
        
        Expected: Order should be completed successfully
        """
        logger.info("Test: Complete purchase workflow")
        
        # Step 1: Login
        logger.info("Step 1: Login")
        from config.settings import BASE_URL
        page.goto(BASE_URL)
        login = LoginPage(page)
        login.login(VALID_USER, VALID_PASSWORD)
        page.wait_for_url(f"{BASE_URL}/inventory.html")
        
        # Step 2: Add products to cart
        logger.info("Step 2: Add products to cart")
        products = ProductsPage(page)
        add_buttons = page.locator("[data-test='add-to-cart']").all()
        add_buttons[0].click()  # Add first product
        add_buttons[1].click()  # Add second product
        
        badge = products.get_cart_badge()
        assert badge == "2"
        logger.info("Added 2 products to cart")
        
        # Step 3: View cart
        logger.info("Step 3: View cart")
        products.click_cart_icon()
        page.wait_for_url(f"{BASE_URL}/cart.html")
        
        cart = CartPage(page)
        items_count = cart.get_cart_items_count()
        assert items_count == 2
        logger.info("Cart contains 2 items")
        
        # Step 4: Proceed to checkout
        logger.info("Step 4: Proceed to checkout")
        cart.click_checkout()
        page.wait_for_url(f"{BASE_URL}/checkout-step-one.html")
        
        # Step 5: Complete purchase
        logger.info("Step 5: Complete purchase")
        checkout = CheckoutPage(page)
        checkout.fill_checkout_info("John", "Doe", "12345")
        checkout.click_continue()
        page.wait_for_url(f"{BASE_URL}/checkout-step-two.html")
        
        checkout.click_finish()
        
        # Verify order completed
        assert checkout.is_order_complete()
        message = checkout.get_order_complete_message()
        assert "Thank you" in message
        logger.info("Complete purchase workflow test passed")
    
    def test_add_multiple_products_and_checkout(self, page):
        """
        Test adding multiple products and completing checkout
        
        Expected: All products should be in cart and order should be completed
        """
        logger.info("Test: Add multiple products and checkout")
        
        from config.settings import BASE_URL
        page.goto(BASE_URL)
        login = LoginPage(page)
        login.login(VALID_USER, VALID_PASSWORD)
        page.wait_for_url(f"{BASE_URL}/inventory.html")
        
        # Add 3 products
        logger.info("Adding 3 products to cart")
        products = ProductsPage(page)
        add_buttons = page.locator("[data-test='add-to-cart']").all()
        for i in range(3):
            add_buttons[i].click()
        
        # Go to cart
        products.click_cart_icon()
        cart = CartPage(page)
        assert cart.get_cart_items_count() == 3
        
        # Checkout
        cart.click_checkout()
        checkout = CheckoutPage(page)
        checkout.fill_checkout_info("Jane", "Smith", "54321")
        checkout.click_continue()
        checkout.click_finish()
        
        assert checkout.is_order_complete()
        logger.info("Add multiple products and checkout test passed")
    
    def test_remove_product_and_checkout(self, page):
        """
        Test removing a product from cart and then checking out
        
        Expected: Only remaining products should be in cart
        """
        logger.info("Test: Remove product and checkout")
        
        from config.settings import BASE_URL
        page.goto(BASE_URL)
        login = LoginPage(page)
        login.login(VALID_USER, VALID_PASSWORD)
        page.wait_for_url(f"{BASE_URL}/inventory.html")
        
        # Add 3 products
        products = ProductsPage(page)
        add_buttons = page.locator("[data-test='add-to-cart']").all()
        for i in range(3):
            add_buttons[i].click()
        
        # Go to cart and remove one item
        products.click_cart_icon()
        cart = CartPage(page)
        item_names = cart.get_cart_item_names()
        cart.remove_item_from_cart(item_names[0])
        
        # Verify 2 items remain
        assert cart.get_cart_items_count() == 2
        
        # Checkout
        cart.click_checkout()
        checkout = CheckoutPage(page)
        checkout.fill_checkout_info("Mike", "Johnson", "99999")
        checkout.click_continue()
        checkout.click_finish()
        
        assert checkout.is_order_complete()
        logger.info("Remove product and checkout test passed")
    
    def test_sort_products_and_add_to_cart(self, page):
        """
        Test sorting products and adding to cart
        
        Expected: Products should be sorted and added to cart successfully
        """
        logger.info("Test: Sort products and add to cart")
        
        from config.settings import BASE_URL
        page.goto(BASE_URL)
        login = LoginPage(page)
        login.login(VALID_USER, VALID_PASSWORD)
        page.wait_for_url(f"{BASE_URL}/inventory.html")
        
        # Sort A-Z
        logger.info("Sorting products A-Z")
        products = ProductsPage(page)
        products.sort_products("az")
        product_names = products.get_all_product_names()
        sorted_names = sorted(product_names)
        assert product_names == sorted_names
        
        # Add first product to cart
        first_product = product_names[0]
        logger.info(f"Adding first product to cart: {first_product}")
        add_buttons = page.locator("[data-test='add-to-cart']").all()
        add_buttons[0].click()
        
        # Verify in cart
        products.click_cart_icon()
        cart = CartPage(page)
        cart_items = cart.get_cart_item_names()
        assert first_product in cart_items
        logger.info("Sort products and add to cart test passed")
