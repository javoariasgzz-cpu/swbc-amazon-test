from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage


class TestAmazon:

    def test_add_tv_to_cart(self, driver):
        # Step 1 - Launch Amazon.com
        home = HomePage(driver)
        home.open()

        # Step 2 - Search for "TV"
        home.search_for("TV")

        # Step 3 - Select the third item and save its price
        results = SearchResultsPage(driver)
        saved_price = results.get_third_result_price()
        results.click_third_result()

        # Step 4 - Add the chosen TV to the cart
        product = ProductPage(driver)
        product.add_to_cart()
        product.go_to_cart()

        # Step 5 - Go to cart and confirm the saved price matches
        cart = CartPage(driver)
        cart_price = cart.get_cart_price()

        assert cart_price is not None, "Could not read price from cart"
        assert saved_price is not None, "Could not read price from search results"
        assert abs(cart_price - saved_price) < 0.01, \
            f"Price mismatch: search results showed {saved_price} but cart shows {cart_price}"