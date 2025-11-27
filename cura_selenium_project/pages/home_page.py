from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class HomePage(BasePage):

    MAKE_APPOINTMENT = (By.ID, "btn-make-appointment")

    def click_make_appointment(self):
        self.click(self.MAKE_APPOINTMENT)
