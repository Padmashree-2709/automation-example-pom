#Q3 - Create Page Object class
#Q7 - Create login page object
#Q5 - Store locators as class variables
#Q2 - Separate locators from test logic


from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):   # Q22 inheritance used

    # Q6 - Create action methods in page class
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    LOGIN_BTN = (By.CSS_SELECTOR, "button[type='submit']")

    # Q15 - Handle page navigation in POM
    def login(self, user, pwd):
        self.type(self.USERNAME, user)
        self.type(self.PASSWORD, pwd)
        self.click(self.LOGIN_BTN)

