from utils.base_page import BasePage
from playwright.sync_api import Page

class ProductsPage(BasePage):
    """
    Products/Inventory Page Object Model
    Contains all locators and methods for Products page
    """
    
    # Locators
    PRODUCTS_HEADER = "span[data-test='title']"
    PRODUCTS_CONTAINER = "div[data-test='inventory-container']"
    PRODUCT_ITEM = "div[data-test='inventory-item']"
    PRODUCT_NAME = "a[data-test='inventory-item-name']"
    PRODUCT_PRICE = "div[data-test='inventory-item-price']"
    ADD_TO_CART_BUTTON = "[data-test='add-to-cart']"
    REMOVE_FROM_CART_BUTTON = "[data-test='remove']"
    CART_BADGE = "span[data-test='shopping-cart-badge']"
    CART_ICON = "a[data-test='shopping-cart-link']"
    SORT_DROPDOWN = "[data-test='product-sort-container']"
    
    def __init__(self, page: Page):
        """Initialize Products Page"""
        super().__init__(page)
        self.logger.info("Products Page initialized")
    
    def get_products_header(self) -> str:
        """
        Get the products page header text
        
        Returns:
            Header text
        """
        header = self.get_text(self.PRODUCTS_HEADER)
        self.logger.info(f"Products header: {header}")
        return header
    
    def get_all_product_names(self) -> list:
        """
        Get all product names from the page
        
        Returns:
            List of product names
        """
        self.logger.info("Getting all product names")
        products = self.page.locator(self.PRODUCT_NAME).all()
        product_names = [product.text_content() for product in products]
        self.logger.info(f"Found {len(product_names)} products")
        return product_names
    
    def get_all_product_prices(self) -> list:
        """
        Get all product prices from the page
        
        Returns:
            List of product prices
        """
        self.logger.info("Getting all product prices")
        prices = self.page.locator(self.PRODUCT_PRICE).all()
        price_list = [price.text_content() for price in prices]
        self.logger.info(f"Got prices: {price_list}")
        return price_list
    
    def add_product_to_cart(self, product_name: str):
        """
        Add a specific product to cart by name
        
        Args:
            product_name: Name of the product to add
        """
        self.logger.info(f"Adding product to cart: {product_name}")
        # Find product by name and click add to cart
        product_locator = f"text={product_name}"
        self.page.locator(product_locator).click()
        # Click add to cart button on the item
        self.page.locator(self.ADD_TO_CART_BUTTON).first.click()
    
    def add_all_products_to_cart(self):
        """Add all products to cart"""
        self.logger.info("Adding all products to cart")
        add_buttons = self.page.locator(self.ADD_TO_CART_BUTTON).all()
        for button in add_buttons:
            button.click()
    
    def remove_product_from_cart(self, product_name: str):
        """
        Remove a specific product from cart
        
        Args:
            product_name: Name of the product to remove
        """
        self.logger.info(f"Removing product from cart: {product_name}")
        self.page.locator(f"text={product_name}").click()
        self.page.locator(self.REMOVE_FROM_CART_BUTTON).first.click()
    
    def get_cart_badge(self) -> str:
        """
        Get cart item count from badge
        
        Returns:
            Number of items in cart
        """
        badge_text = self.get_text(self.CART_BADGE)
        self.logger.info(f"Cart badge: {badge_text}")
        return badge_text
    
    def is_cart_badge_visible(self) -> bool:
        """
        Check if cart badge is visible
        
        Returns:
            True if visible
        """
        return self.is_visible(self.CART_BADGE)
    
    def click_cart_icon(self):
        """Click shopping cart icon"""
        self.logger.info("Clicking cart icon")
        self.click(self.CART_ICON)
    
    def sort_products(self, sort_option: str):
        """
        Sort products by option
        
        Args:
            sort_option: Sort option (az, za, lohi, hilo)
        """
        self.logger.info(f"Sorting products by: {sort_option}")
        self.page.locator(self.SORT_DROPDOWN).select_option(sort_option)
