
#Q8 - Create dashboard page object
#Q5 - Store locators as class variables
#Q16 - Add assertions using POM methods
#Q15 - Handle page navigation in POM
#Q28 - Optimize page methods

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class DashboardPage(BasePage):

    HEADER = (By.TAG_NAME, "h2")

    def get_header_text(self):
        return self.find(self.HEADER).text

    def is_loaded(self):
        self.wait_visible(self.HEADER)


    


    

   