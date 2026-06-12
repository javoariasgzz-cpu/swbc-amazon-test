from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ProductPage:

    def __init__(self, driver):
        self.driver = driver
        self.add_to_cart_button = (By.NAME, "submit.add-to-cart")
        self.product_price = (By.CSS_SELECTOR, "span.a-price.aok-align-center span.a-offscreen")
        self.go_to_cart_button = (By.XPATH, "//a[contains(@href, '/cart') and not(contains(@class, 'nav'))]")

    def get_price(self):
        try:
            price_element = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(self.product_price)
            )
            price_text = price_element.get_attribute("innerHTML")
            price_text = price_text.replace("$", "").replace(",", "").strip()
            return float(price_text)
        except:
            return None

    def add_to_cart(self):
        button = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.add_to_cart_button)
        )
        # Scroll into view and click with JavaScript (works on both Chrome and Firefox)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", button)
        self.driver.execute_script("arguments[0].click();", button)

        # Dismiss warranty/protection popup using exact ID from Amazon's HTML
        try:
            WebDriverWait(self.driver, 5).until(
                EC.element_to_be_clickable((By.ID, "attachSiNoCoverage"))
            ).click()
        except:
            pass

    def go_to_cart(self):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'Ir al carrito')]"))
            ).click()
        except:
            WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'Go to Cart')]"))
            ).click()