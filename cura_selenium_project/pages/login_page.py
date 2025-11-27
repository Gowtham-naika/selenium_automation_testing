from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class LoginPage(BasePage):

    # ----------- Locators -----------
    USERNAME = (By.ID, "txt-username")
    PASSWORD = (By.ID, "txt-password")
    LOGIN_BUTTON = (By.ID, "btn-login")

    # Success page
    APPOINTMENT_HEADER = (By.XPATH, "//h2[contains(text(),'Make Appointment')]")

    # Login failed message (CURA demo shows this)
    LOGIN_ERROR = (By.XPATH, "//p[contains(@class,'lead') and contains(text(),'Login failed')]")

    # ----------- Methods -----------
    def login(self, username, password):

        # Enter credentials
        self.enter_text(self.USERNAME, username)
        self.enter_text(self.PASSWORD, password)

        # Click login
        self.click(self.LOGIN_BUTTON)

        # ---- Handle BOTH success and failure properly ----
        try:
            # If login succeeds → this appears
            WebDriverWait(self.driver, 3).until(
                EC.visibility_of_element_located(self.APPOINTMENT_HEADER)
            )
            return "success"

        except:
            # Otherwise login failed → this appears
            WebDriverWait(self.driver, 3).until(
                EC.visibility_of_element_located(self.LOGIN_ERROR)
            )
            return "error"
