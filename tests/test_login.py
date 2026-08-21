import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from data import TIMEOUT
from helpers import create_registered_user, login_user
from locators import (
    MainPageLocators,
    RecoverPageLocators,
    RegistrationPageLocators,
)
from urls import URLS


class TestLogin:

    def test_login_in_login_btn_success(self, driver):
        user = create_registered_user(driver)
        driver.get(URLS.MAIN_PAGE_URL)
        wait = WebDriverWait(driver, TIMEOUT)

        wait.until(
            EC.element_to_be_clickable(
                MainPageLocators.login_account_btn
            )
        ).click()

        login_user(driver, user)
        wait.until(EC.url_to_be(URLS.MAIN_PAGE_URL))
        current_url = driver.current_url

        assert current_url == URLS.MAIN_PAGE_URL

    def test_login_in_personal_account_btn_success(self, driver):
        user = create_registered_user(driver)
        driver.get(URLS.MAIN_PAGE_URL)
        wait = WebDriverWait(driver, TIMEOUT)

        wait.until(
            EC.element_to_be_clickable(
                MainPageLocators.personal_account_btn
            )
        ).click()

        login_user(driver, user)
        wait.until(EC.url_to_be(URLS.MAIN_PAGE_URL))
        current_url = driver.current_url

        assert current_url == URLS.MAIN_PAGE_URL

    @pytest.mark.parametrize(
        'page_url, login_link',
        [
            (
                URLS.REG_PAGE_URL,
                RegistrationPageLocators.login_account_btn,
            ),
            (
                URLS.RECOVER_PAGE_URL,
                RecoverPageLocators.login_account_btn,
            ),
        ],
    )
    def test_login_from_auth_form_success(
        self,
        driver,
        page_url,
        login_link,
    ):
        user = create_registered_user(driver)
        driver.get(page_url)
        wait = WebDriverWait(driver, TIMEOUT)

        wait.until(
            EC.element_to_be_clickable(login_link)
        ).click()

        login_user(driver, user)
        wait.until(EC.url_to_be(URLS.MAIN_PAGE_URL))
        current_url = driver.current_url

        assert current_url == URLS.MAIN_PAGE_URL