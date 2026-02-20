#Q21 - Create base page concept
#Q22 - Use inheritance in page objects
#Q23 - Add utility method to page
#Q20 - Implement single responsibility (common actions centralized)

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:

    # Q4 - Create __init__ method in page class
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # Q1 - Identify repetitive Selenium code (moved here)
    def find(self, locator):
        return self.driver.find_element(*locator)

    # Q14 - Reuse page object methods
    def click(self, locator):
        self.find(locator).click()

    def type(self, locator, text):
        self.find(locator).send_keys(text)

    # Q28 - Optimize page methods
    def wait_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))
