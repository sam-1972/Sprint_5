from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from data import RandomData, TIMEOUT
from locators import AuthPageLocators, RegistrationPageLocators
from urls import URLS


def generate_user():
    return RandomData.generate_user()


def register_user(driver, user):
    driver.get(URLS.REG_PAGE_URL)
    wait = WebDriverWait(driver, TIMEOUT)

    wait.until(
        EC.visibility_of_element_located(
            RegistrationPageLocators.name_input
        )
    ).send_keys(user['name'])

    driver.find_element(
        *RegistrationPageLocators.email_input
    ).send_keys(user['email'])

    driver.find_element(
        *RegistrationPageLocators.password_input
    ).send_keys(user['password'])

    driver.find_element(
        *RegistrationPageLocators.registration_btn
    ).click()


def create_registered_user(driver):
    user = generate_user()
    register_user(driver, user)

    WebDriverWait(driver, TIMEOUT).until(
        EC.url_to_be(URLS.AUTH_PAGE_URL)
    )

    return user


def login_user(driver, user):
    wait = WebDriverWait(driver, TIMEOUT)

    wait.until(
        EC.visibility_of_element_located(
            AuthPageLocators.email_input
        )
    ).send_keys(user['email'])

    driver.find_element(
        *AuthPageLocators.password_input
    ).send_keys(user['password'])

    driver.find_element(
        *AuthPageLocators.login_account_btn
    ).click()


def create_and_login_user(driver):
    user = create_registered_user(driver)
    login_user(driver, user)

    WebDriverWait(driver, TIMEOUT).until(
        EC.url_to_be(URLS.MAIN_PAGE_URL)
    )