# utils/driver_setup.py
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def get_driver():
    chrome_options = Options()

    # Disable Chrome password manager + leak detection popups
    chrome_options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False
    })
    chrome_options.add_argument("--disable-save-password-bubble")
    chrome_options.add_argument("--disable-features=PasswordManagerOnboarding,PasswordLeakDetection")

    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()
    return driver
