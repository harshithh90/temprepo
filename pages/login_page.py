from selenium.webdriver.common.by import By
import time

class LoginPage:
    def __init__(self, driver):
        print("============= Page Object Model Concept =============")
        self.driver = driver
        self.username_input = (By.NAME, "username")
        self.password_input = (By.CSS_SELECTOR, "[placeholder='Password']")
        self.login_button = (By.TAG_NAME, "button")
        self.user_dropdown = (By.CSS_SELECTOR, ".oxd-userdropdown-name")
        self.logout_button = (By.PARTIAL_LINK_TEXT, "Logo")

    def enter_username(self, username="Default_admin"):
        self.driver.find_element(*self.username_input).send_keys(username)

    def enter_password(self, password):
        self.driver.find_element(*self.password_input).send_keys(password)

    def click_login_button(self):
        self.driver.find_element(*self.login_button).click()

    def verify_application_title(self, expected_title):
        time.sleep(5)
        assert expected_title in self.driver.title, f"Expected '{expected_title}' in title, got '{self.driver.title}'"

    def click_user_dropdown(self):
        self.driver.find_element(*self.user_dropdown).click()

    def click_logout(self):
        time.sleep(3)
        self.driver.find_element(*self.logout_button).click()

    def click_element_by_locator(self, locator):
        element = self.driver.find_element(*locator)
        if element.is_enabled():
            element.click()

    def click_element(self, element):
        if element.is_enabled():
            element.click()

    def click_login_button_generic(self):
        self.click_element_by_locator(self.login_button)

    def is_login_button_enabled(self):
        return self.driver.find_element(*self.login_button).is_enabled()