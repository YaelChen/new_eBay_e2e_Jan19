from playwright.sync_api import Page
from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage
from pages.item_page import ItemPage
from pages.cart_page import CartPage
from typing import List
import time


class ShoppingService:
    """
    Service Layer - business logic for shopping flow
    contains 4 main functions: login, search, add to cart, assert cart total
    """
    
    def __init__(self, page: Page):
        self.page = page
        #creation of Page Objects
        self.login_page = LoginPage(page)
        self.home_page = HomePage(page)
        self.search_page = SearchResultsPage(page)
        self.item_page = ItemPage(page)
        self.cart_page = CartPage(page)
    
    # -- function 1: Login ---
    def login_as_guest(self) -> None:
        """
        Login Stub - Guest mode
        eBay allows searching and adding to cart without logging in
        """
        print("\n=== Login: Guest Mode ===")
        self.home_page.open()
        print("✓ Navigated to eBay as guest")
    
    def login_with_credentials(self, email: str, password: str) -> bool:
        """
        Login with email and password (optional - requires user)
        
        Returns:
            True if successful, False if failed
        """
        print("\n=== Login: With Credentials ===")
        self.login_page.open()
        self.login_page.login(email, password)
        
        if self.login_page.is_logged_in():
            print("✓ Login successful")
            return True
        else:
            error = self.login_page.get_error_message()
            print(f"✗ Login failed: {error}")
            return False
    
    # --- function 2: Search Items Under Price ---
    def search_items_by_name_under_price(
        self, 
        query: str, 
        max_price: float,
        limit: int = 5
    ) -> List[str]:
        """
        main function - search items under price
        Args:
            query: search query string
            max_price: maximum price
            limit: maximum number of items (default 5)

        Returns:
            List[str]: list of item URLs (0-limit)

        Behavior:
            1. Search by query
            2. Apply price filter (0 - max_price)
            3. Collect limit items
            4. If not enough on page, go to next page (Pagination)
            5. Return array of URLs (0 is valid)
        """
        print(f"\n=== Searching: '{query}' under ${max_price} (limit: {limit}) ===")
        
        # 1. search
        self.home_page.search(query)

        # 2. Apply price filter
        self.search_page.apply_price_filter(max_price)

        # 3. Collect items with Pagination
        all_urls = []
        page_num = 1
        max_pages = 3  #3 pages max to avoid long runs
        
        while len(all_urls) < limit and page_num <= max_pages:
            print(f"\n📄 Page {page_num}:")
            
            # collect URLs from current page
            needed = limit - len(all_urls)
            urls = self.search_page.get_item_urls_under_price(max_price, needed)
            all_urls.extend(urls)
            
            print(f"   Collected: {len(urls)} items (Total: {len(all_urls)}/{limit})")
            
            #did we reach the limit?
            if len(all_urls) >= limit:
                break
            
            # is there a next page?
            if not self.search_page.has_next_page():
                print("   ℹ No next page available")
                break
            
            # go to next page
            print("   → Moving to next page...")
            self.search_page.go_to_next_page()
            page_num += 1
            time.sleep(1)
        
        print(f"\n✓ Search completed: Found {len(all_urls)} items")
        return all_urls[:limit]  # החזר עד limit בדיוק
    
    # --- function 3: Add Items to Cart ---
    def add_items_to_cart(self, urls: List[str]) -> None:
        """
        add multiple items to cart
        Args:
            urls: a list of item URLs to add to cart        
        Behavior:
            1. for each URL in urls
            2. open the item page
            3. select variants if any (first option)
            4. click 'Add to cart'
            5. save screenshot
        """
        print(f"\n=== Adding {len(urls)} items to cart ===")
        
        for idx, url in enumerate(urls, 1):
            print(f"\n🛒 Item {idx}/{len(urls)}:")
            print(f"   URL: {url[:60]}...")
            
            try:
                # Open item page
                self.page.goto(url)
                time.sleep(2)  # wait for load
                
                # add to cart (including variant selection)
                success = self.item_page.add_to_cart()
                
                if success:
                    print("   ✓ Added to cart")
                    # screenshot
                    screenshot_name = f"item_{idx}_added"
                    self.item_page.screenshot(screenshot_name)
                    print(f"   📸 Screenshot saved: {screenshot_name}.png")
                else:
                    print("   ⚠ Could not add to cart (might not support it)")
                
                # short wait
                time.sleep(1)
                
            except Exception as e:
                print(f"   ✗ Error: {e}")
                continue
        
        print(f"\n✓ Finished adding items")
    
    # --- פונקציה 4: Assert Cart Total ---    
    def assert_cart_total_not_exceeds(
        self, 
        budget_per_item: float, 
        items_count: int
    ) -> None:
        """
        verify cart total does not exceed budget
        Args:
            budget_per_item: the max price per item (max_price)
            items_count: how many items were added

        Behavior:
            1. Open the shopping cart
            2. Read the total amount
            3. Calculate threshold: budget_per_item * items_count
            4. Assert that the total does not exceed the threshold
            5. Save screenshot

        Raises:
            AssertionError: if the total exceeds the threshold
        """
        print(f"\n=== Verifying Cart Total ===")
        
        # Open the shopping cart
        self.cart_page.open()
        time.sleep(2)
        
        # Read the total amount
        actual_total = self.cart_page.get_subtotal()
        expected_max = budget_per_item * items_count
        
        print(f"   Items in cart: {items_count}")
        print(f"   Budget per item: ${budget_per_item}")
        print(f"   Expected max total: ${expected_max}")
        print(f"   Actual total: ${actual_total}")
        
        # screenshot
        self.cart_page.screenshot("cart_final")
        print(f"   📸 Screenshot saved: cart_final.png")
        
        # ⭐ Assertion
        assert actual_total <= expected_max, (
            f"Cart total (${actual_total}) exceeds budget (${expected_max})!"
        )
        
        print(f"   ✓ Assertion passed: ${actual_total} ≤ ${expected_max}")
