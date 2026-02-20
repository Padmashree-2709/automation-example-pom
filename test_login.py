
#Q9 - Call page methods from test
#Q10 - Remove locators from test file
#Q13 - Convert normal script to POM
#Q17 - Refactor old tests to POM
#Q29 - Test POM based script

import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage


@pytest.fixture
def driver():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.get("https://the-internet.herokuapp.com/login")
    driver.maximize_window()
    yield driver
    driver.quit()


def test_valid_login(driver):
    login = LoginPage(driver)
    login.login("tomsmith", "SuperSecretPassword!")

    dashboard = DashboardPage(driver)

    # Q15 - Handle navigation (wait for page load)
    dashboard.is_loaded()

    # Q11 - Verify readability improvement
    # Q16 - Assertion using POM
    assert dashboard.get_header_text() == "Secure Area"
