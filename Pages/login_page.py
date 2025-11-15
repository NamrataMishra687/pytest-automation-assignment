import time
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.login_locators import LoginLocators

class LoginPage:
    URL = "https://www.saucedemo.com/"

    def __init__(self, driver):
        self.driver = driver

    def open_login_page(self):
        self.driver.get(self.URL)

    def enter_username(self, username):
        self.driver.find_element(*LoginLocators.USERNAME).send_keys(username)

    def enter_password(self, password):
        self.driver.find_element(*LoginLocators.PASSWORD).send_keys(password)

    def click_login(self):
        login_btn = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(LoginLocators.LOGIN_BUTTON)
        )
        login_btn.click()

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def get_error_message(self):
        return self.driver.find_element(*LoginLocators.ERROR_MSG).text

    def is_logo_present(self):
        try:
            return self.driver.find_element(*LoginLocators.APP_LOGO).is_displayed()
        except:
            return False
