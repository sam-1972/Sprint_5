import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from data import TIMEOUT
from helpers import create_and_login_user
from locators import (
    AuthPageLocators,
    MainPageLocators,
    PersonalAreaLocators,
)
from urls import URLS


class TestProfileArea:

    def test_transition_to_personal_area_from_main_page_success(
        self,
        driver,
    ):
        create_and_login_user(driver)
        wait = WebDriverWait(driver, TIMEOUT)

        wait.until(
            EC.element_to_be_clickable(
                MainPageLocators.personal_account_btn
            )
        ).click()

        wait.until(EC.url_to_be(URLS.PROFILE_PAGE_URL))
        current_url = driver.current_url

        assert current_url == URLS.PROFILE_PAGE_URL

    @pytest.mark.parametrize(
        'locator',
        [
            PersonalAreaLocators.constructor_btn,
            PersonalAreaLocators.logo_btn,
        ],
    )
    def test_transition_from_personal_area_to_constructor_success(
        self,
        driver,
        locator,
    ):
        create_and_login_user(driver)
        wait = WebDriverWait(driver, TIMEOUT)

        wait.until(
            EC.element_to_be_clickable(
                MainPageLocators.personal_account_btn
            )
        ).click()

        wait.until(
            EC.url_to_be(URLS.PROFILE_PAGE_URL)
        )

        wait.until(
            EC.element_to_be_clickable(locator)
        ).click()

        wait.until(EC.url_to_be(URLS.MAIN_PAGE_URL))
        current_url = driver.current_url

        assert current_url == URLS.MAIN_PAGE_URL

    def test_logout_from_personal_area_success(self, driver):
        create_and_login_user(driver)
        wait = WebDriverWait(driver, TIMEOUT)

        wait.until(
            EC.element_to_be_clickable(
                MainPageLocators.personal_account_btn
            )
        ).click()

        wait.until(
            EC.url_to_be(URLS.PROFILE_PAGE_URL)
        )

        wait.until(
            EC.element_to_be_clickable(
                PersonalAreaLocators.exit_btn
            )
        ).click()

        login_button = wait.until(
            EC.visibility_of_element_located(
                AuthPageLocators.login_account_btn
            )
        )

        assert login_button.is_displayed()