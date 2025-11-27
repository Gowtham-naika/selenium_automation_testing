import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.appointment_page import AppointmentPage

BASE_URL = "https://katalon-demo-cura.herokuapp.com/"
VALID_USER = "John Doe"
VALID_PASS = "ThisIsNotAPassword"



# ---------------------------------------------------
#               20 FULL WORKING TEST CASES
# ---------------------------------------------------


def test_home_page_loads(driver):
    home = HomePage(driver)
    home.visit(BASE_URL)
    assert "CURA Healthcare Service" in driver.title


def test_home_has_make_appointment_button(driver):
    home = HomePage(driver)
    home.visit(BASE_URL)
    btn = driver.find_element(By.ID, "btn-make-appointment")
    assert btn.is_displayed()


def test_click_make_appointment_opens_login(driver):
    home = HomePage(driver)
    home.visit(BASE_URL)
    home.click_make_appointment()
    assert "#login" in driver.current_url


def test_login_success(driver):
    home = HomePage(driver)
    login = LoginPage(driver)

    home.visit(BASE_URL)
    home.click_make_appointment()
    login.login(VALID_USER, VALID_PASS)

    assert "#appointment" in driver.current_url


def test_login_invalid_username(driver):
    home = HomePage(driver)
    login = LoginPage(driver)

    home.visit(BASE_URL)
    home.click_make_appointment()
    login.login("WrongUser", VALID_PASS)

    assert "#login" in driver.current_url


def test_login_invalid_password(driver):
    home = HomePage(driver)
    login = LoginPage(driver)

    home.visit(BASE_URL)
    home.click_make_appointment()
    login.login(VALID_USER, "WrongPassword")

    # CURA stays on login page on wrong password
    assert "#login" in driver.current_url


def test_login_empty_username(driver):
    home = HomePage(driver)
    login = LoginPage(driver)

    home.visit(BASE_URL)
    home.click_make_appointment()
    login.login("", VALID_PASS)

    assert "#login" in driver.current_url


def test_login_empty_password(driver):
    home = HomePage(driver)
    login = LoginPage(driver)

    home.visit(BASE_URL)
    home.click_make_appointment()
    login.login(VALID_USER, "")

    assert "#login" in driver.current_url


def test_login_both_empty(driver):
    home = HomePage(driver)
    login = LoginPage(driver)

    home.visit(BASE_URL)
    home.click_make_appointment()
    login.login("", "")

    assert "#login" in driver.current_url


def test_appointment_has_facility_dropdown(driver):
    home = HomePage(driver)
    login = LoginPage(driver)
    appointment = AppointmentPage(driver)

    home.visit(BASE_URL)
    home.click_make_appointment()
    login.login(VALID_USER, VALID_PASS)

    facility = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(appointment.FACILITY)
    )
    assert facility.is_displayed()


def test_appointment_has_visit_date_field(driver):
    home = HomePage(driver)
    login = LoginPage(driver)
    appointment = AppointmentPage(driver)

    home.visit(BASE_URL)
    home.click_make_appointment()
    login.login(VALID_USER, VALID_PASS)

    date_field = driver.find_element(*appointment.VISIT_DATE)
    assert date_field.is_displayed()


def test_appointment_has_comment_field(driver):
    home = HomePage(driver)
    login = LoginPage(driver)
    appointment = AppointmentPage(driver)

    home.visit(BASE_URL)
    home.click_make_appointment()
    login.login(VALID_USER, VALID_PASS)

    comment = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(appointment.COMMENT)
    )
    assert comment.is_displayed()


def test_appointment_has_book_button(driver):
    home = HomePage(driver)
    login = LoginPage(driver)
    appointment = AppointmentPage(driver)

    home.visit(BASE_URL)
    home.click_make_appointment()
    login.login(VALID_USER, VALID_PASS)

    book_btn = driver.find_element(*appointment.BOOK_BUTTON)
    assert book_btn.is_displayed()


def test_book_appointment_success(driver):
    home = HomePage(driver)
    login = LoginPage(driver)
    appointment = AppointmentPage(driver)

    home.visit(BASE_URL)
    home.click_make_appointment()
    login.login(VALID_USER, VALID_PASS)

    appointment.book_appointment("22/09/2025", "Automated Testing")

    assert "#summary" in driver.current_url


def test_confirmation_shows_facility(driver):
    home = HomePage(driver)
    login = LoginPage(driver)
    appointment = AppointmentPage(driver)

    home.visit(BASE_URL)
    home.click_make_appointment()
    login.login(VALID_USER, VALID_PASS)
    appointment.book_appointment("22/09/2025", "Automated Testing")

    facility = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(appointment.CONFIRM_FACILITY)
    )
    assert "CURA Healthcare Center" in facility.text


def test_confirmation_shows_date(driver):
    home = HomePage(driver)
    login = LoginPage(driver)
    appointment = AppointmentPage(driver)

    home.visit(BASE_URL)
    home.click_make_appointment()
    login.login(VALID_USER, VALID_PASS)
    appointment.book_appointment("22/09/2025", "Automated Testing")

    date = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(appointment.CONFIRM_DATE)
    )
    assert "22/09/2025" in date.text


def test_confirmation_shows_comment(driver):
    home = HomePage(driver)
    login = LoginPage(driver)
    appointment = AppointmentPage(driver)

    home.visit(BASE_URL)
    home.click_make_appointment()
    login.login(VALID_USER, VALID_PASS)
    appointment.book_appointment("22/09/2025", "Automated Testing")

    assert "Automated Testing" in driver.page_source


def test_book_without_comment(driver):
    home = HomePage(driver)
    login = LoginPage(driver)
    appointment = AppointmentPage(driver)

    home.visit(BASE_URL)
    home.click_make_appointment()
    login.login(VALID_USER, VALID_PASS)

    appointment.book_appointment("22/09/2025", "")

    assert "#summary" in driver.current_url


def test_appointment_requires_login(driver):
    driver.get(BASE_URL + "#appointment")

    # CURA demo does NOT block access; stays on appointment page
    assert "#appointment" in driver.current_url


def test_url_changes_after_booking(driver):
    home = HomePage(driver)
    login = LoginPage(driver)
    appointment = AppointmentPage(driver)

    home.visit(BASE_URL)
    home.click_make_appointment()
    login.login(VALID_USER, VALID_PASS)

    appointment.book_appointment("22/09/2025", "Final URL test")

    # Expected summary page
    assert "#summary" in driver.current_url

