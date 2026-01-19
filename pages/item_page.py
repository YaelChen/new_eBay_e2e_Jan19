from pages.base_page import BasePage
from playwright.sync_api import Page


class ItemPage(BasePage):
    """single Item Page"""
    
    ADD_TO_CART_BTN = "a[href*='AddToCart'], a:has-text('Add to cart')"
    VARIANT_SELECT = "select[aria-label*='Select']"
    ITEM_PRICE = "div.x-price-primary span.ux-textspans"
    
    def __init__(self, page: Page):
        super().__init__(page)
    
    def select_first_variant_if_exists(self) -> None:
        """select first variant if exists"""
        selects = self.page.locator(self.VARIANT_SELECT).all()
        for select in selects:
            try:
                # select first option (not the default)
                select.select_option(index=1)
            except:
                pass
    
    def add_to_cart(self) -> bool:
        """add to cart"""
        try:
            # select variants if any
            self.select_first_variant_if_exists()

            # click Add to Cart
            if self.is_visible(self.ADD_TO_CART_BTN):
                self.click(self.ADD_TO_CART_BTN)
                self.wait_for_load()
                return True
        except Exception as e:
            print(f"✗ Could not add to cart: {e}")
        
        return False
    
    def get_price(self) -> float:
        """get price"""
        try:
            price_text = self.get_text(self.ITEM_PRICE)
            import re
            clean = re.sub(r'[^\d.]', '', price_text)
            return float(clean)
        except:
            return 0.0