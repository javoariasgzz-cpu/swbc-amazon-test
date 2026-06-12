from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:

    def __init__(self, driver):
        self.driver = driver
        self.cart_price = (By.CSS_SELECTOR, "span.a-size-medium.a-color-base.sc-price.sc-white-space-nowrap")
        self.cart_items = (By.CSS_SELECTOR, "div.sc-buy-box-inner-box")

    def get_cart_price(self):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(self.cart_items)
            )
            price_element = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(self.cart_price)
            )
            price_text = price_element.text
            price_text = price_text.replace("$", "").replace(",", "").strip()
            return float(price_text)
        except:
            return None