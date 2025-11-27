# pages/appointment_page.py
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

from pages.base_page import BasePage


class AppointmentPage(BasePage):

    # ----------- Locators -----------
    FACILITY = (By.ID, "combo_facility")
    READMISSION = (By.ID, "chk_hospotal_readmission")
    MEDICAID = (By.ID, "radio_program_medicaid")
    VISIT_DATE = (By.ID, "txt_visit_date")
    COMMENT = (By.ID, "txt_comment")
    BOOK_BUTTON = (By.ID, "btn-book-appointment")

    # Page / confirmation locators
    PAGE_HEADER = (By.XPATH, "//h2[text()='Make Appointment']")
    CONFIRM_FACILITY = (By.ID, "facility")
    CONFIRM_DATE = (By.ID, "visit_date")

    # ----------- Actions -----------
    def book_appointment(self, date, comment):
        # Ensure we are on the appointment page
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.PAGE_HEADER)
        )

        # Facility dropdown
        facility_el = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.FACILITY)
        )
        Select(facility_el).select_by_index(1)   # 2nd option

        # Check readmission & choose Medicaid radio
        self.click(self.READMISSION)
        self.click(self.MEDICAID)

        # ---- Visit Date ----
        date_input = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.VISIT_DATE)
        )
        date_input.click()
        # Select all and clear (in case something is there)
        date_input.send_keys(Keys.CONTROL, "a")
        date_input.send_keys(Keys.DELETE)
        # Type date in dd/mm/yyyy format (e.g. "22/09/2025")
        date_input.send_keys(date)
        # TAB out to close calendar & trigger validation
        date_input.send_keys(Keys.TAB)

        # ---- Comment (optional) ----
        comment_input = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.COMMENT)
        )
        comment_input.clear()
        if comment:
            comment_input.send_keys(comment)

        # ---- Book Appointment ----
        book_btn = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.BOOK_BUTTON)
        )
        # Scroll into view & click via JS in case something overlays it
        self.driver.execute_script("arguments[0].scrollIntoView(true);", book_btn)
        self.driver.execute_script("arguments[0].click();", book_btn)

        # Wait for summary page
        WebDriverWait(self.driver, 10).until(
            EC.url_contains("#summary")
        )
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.CONFIRM_FACILITY)
        )

    def get_confirmation_facility(self):
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.CONFIRM_FACILITY)
        )
        return self.get_text(self.CONFIRM_FACILITY)

    def get_confirmation_date(self):
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.CONFIRM_DATE)
        )
        return self.get_text(self.CONFIRM_DATE)
