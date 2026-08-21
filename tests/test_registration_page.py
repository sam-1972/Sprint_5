from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from data import TIMEOUT
from helpers import generate_user, register_user
from locators import AuthPageLocators, RegistrationPageLocators


class TestRegistrationPage:

    def test_registration_success(self, driver):
        user = generate_user()
        register_user(driver, user)
        wait = WebDriverWait(driver, TIMEOUT)

        login_button = wait.until(
            EC.visibility_of_element_located(
                AuthPageLocators.login_account_btn
            )
        )

        assert login_button.is_displayed()

    def test_registration_incorrect_password_check_error(
        self,
        driver,
    ):
        user = generate_user()
        user['password'] = '12345'
        register_user(driver, user)
        wait = WebDriverWait(driver, TIMEOUT)

        password_error = wait.until(
            EC.visibility_of_element_located(
                RegistrationPageLocators.error_message_incorrect_password
            )
        )

        assert password_error.is_displayed()