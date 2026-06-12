from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class SearchResultsPage:

    def __init__(self, driver):
        self.driver = driver
        self.search_results = (By.CSS_SELECTOR, "div.s-result-item[data-component-type='s-search-result']")

    def get_third_result(self):
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_all_elements_located(self.search_results)
        )
        results = self.driver.find_elements(*self.search_results)
        return results[2]

    def get_third_result_price(self):
        results = self.driver.find_elements(*self.search_results)
        third = results[2]
        try:
            whole = third.find_element(By.CSS_SELECTOR, "span.a-price-whole").text
            fraction = third.find_element(By.CSS_SELECTOR, "span.a-price-fraction").text
            # Clean whole number and combine with fraction properly
            whole_clean = whole.replace(",", "").replace(".", "").strip()
            fraction_clean = fraction.strip()
            return float(f"{whole_clean}.{fraction_clean}")
        except:
            return None

    def click_third_result(self):
        # Get index position of third result
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_all_elements_located(self.search_results)
        )
        # Scroll to third result position then re-fetch to avoid stale reference
        results = self.driver.find_elements(*self.search_results)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", results[2])

        # Re-fetch after scroll to avoid stale element in Firefox
        results = self.driver.find_elements(*self.search_results)
        third = results[2]
        try:
            link = third.find_element(By.CSS_SELECTOR, "a.a-link-normal.s-no-outline")
            self.driver.execute_script("arguments[0].click();", link)
        except:
            link = third.find_element(By.CSS_SELECTOR, "a.a-link-normal")
            self.driver.execute_script("arguments[0].click();", link)