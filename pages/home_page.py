from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class HomePage:
    URL = "https://www.amazon.com.mx"

    def __init__(self, driver):
        self.driver = driver
        self.search_box = (By.ID, "twotabsearchtextbox")
        self.search_button = (By.ID, "nav-search-submit-button")

    def _dismiss_robot_check(self):
        try:
            WebDriverWait(self.driver, 5).until(
                EC.element_to_be_clickable(
                    (By.XPATH, "//input[@type='submit'] | //button[contains(text(), 'Continuar')] | //button[contains(text(), 'Continue')]")
                )
            ).click()
        except:
            pass

    def open(self):
        self.driver.get(self.URL)
        self._dismiss_robot_check()

    def search_for(self, term):
        self._dismiss_robot_check()
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.search_box)
        ).send_keys(term)
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.search_button)
        ).click()
        self._dismiss_robot_check()