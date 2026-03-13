from utils.base_page import BasePage
from playwright.sync_api import Page

class CartPage(BasePage):
    """
    Cart Page Object Model
    Contains all locators and methods for Cart page
    """
    
    # Locators
    CART_HEADER = "span[data-test='title']"
    CART_ITEM = "div[data-test='cart-item']"
    CART_ITEM_NAME = "a[data-test='inventory-item-name']"
    CART_ITEM_PRICE = "div[data-test='inventory-item-price']"
    CART_QUANTITY = "div[data-test='cart-quantity']"
    REMOVE_BUTTON = "button[data-test='remove-from-cart']"
    CONTINUE_SHOPPING_BUTTON = "button[data-test='continue-shopping']"
    CHECKOUT_BUTTON = "button[data-test='checkout']"
    CART_EMPTY_MESSAGE = "text=Your Cart is empty"
    
    def __init__(self, page: Page):
        """Initialize Cart Page"""
        super().__init__(page)
        self.logger.info("Cart Page initialized")
    
    def get_cart_header(self) -> str:
        """
        Get cart page header
        
        Returns:
            Cart header text
        """
        header = self.get_text(self.CART_HEADER)
        self.logger.info(f"Cart header: {header}")
        return header
    
    def get_cart_items_count(self) -> int:
        """
        Get number of items in cart
        
        Returns:
            Number of items
        """
        items = self.page.locator(self.CART_ITEM).all()
        count = len(items)
        self.logger.info(f"Cart items count: {count}")
        return count
    
    def get_cart_item_names(self) -> list:
        """
        Get all item names in cart
        
        Returns:
            List of item names
        """
        self.logger.info("Getting cart item names")
        items = self.page.locator(self.CART_ITEM_NAME).all()
        item_names = [item.text_content() for item in items]
        self.logger.info(f"Cart items: {item_names}")
        return item_names
    
    def get_cart_item_prices(self) -> list:
        """
        Get all item prices in cart
        
        Returns:
            List of item prices
        """
        self.logger.info("Getting cart item prices")
        prices = self.page.locator(self.CART_ITEM_PRICE).all()
        price_list = [price.text_content() for price in prices]
        self.logger.info(f"Cart prices: {price_list}")
        return price_list
    
    def remove_item_from_cart(self, item_name: str):
        """
        Remove specific item from cart
        
        Args:
            item_name: Name of item to remove
        """
        self.logger.info(f"Removing item from cart: {item_name}")
        # Find the remove button for specific item
        items = self.page.locator(self.CART_ITEM).all()
        for item in items:
            if item_name in item.text_content():
                item.locator(self.REMOVE_BUTTON).click()
                break
    
    def remove_all_items(self):
        """Remove all items from cart"""
        self.logger.info("Removing all items from cart")
        remove_buttons = self.page.locator(self.REMOVE_BUTTON).all()
        for _ in remove_buttons:
            # Always click first button because list updates after each removal
            self.page.locator(self.REMOVE_BUTTON).first.click()
    
    def is_cart_empty(self) -> bool:
        """
        Check if cart is empty
        
        Returns:
            True if cart is empty
        """
        is_empty = self.get_cart_items_count() == 0
        self.logger.info(f"Is cart empty: {is_empty}")
        return is_empty
    
    def click_continue_shopping(self):
        """Click continue shopping button"""
        self.logger.info("Clicking continue shopping button")
        self.click(self.CONTINUE_SHOPPING_BUTTON)
    
    def click_checkout(self):
        """Click checkout button"""
        self.logger.info("Clicking checkout button")
        self.click(self.CHECKOUT_BUTTON)
