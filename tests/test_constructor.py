from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from data import TIMEOUT
from locators import MainPageLocators
from urls import URLS


class TestConstructorPage:

    def test_transition_to_buns_success(self, driver):
        driver.get(URLS.MAIN_PAGE_URL)
        wait = WebDriverWait(driver, TIMEOUT)

        wait.until(
            EC.element_to_be_clickable(MainPageLocators.sauces_btn)
        ).click()
        wait.until(
            EC.element_to_be_clickable(MainPageLocators.bun_btn)
        ).click()

        assert wait.until(
            lambda browser: (
                'tab_type_current'
                in browser.find_element(
                    *MainPageLocators.bun_btn
                ).get_attribute('class')
            )
        )

    def test_transition_to_sauces_success(self, driver):
        driver.get(URLS.MAIN_PAGE_URL)
        wait = WebDriverWait(driver, TIMEOUT)

        wait.until(
            EC.element_to_be_clickable(MainPageLocators.sauces_btn)
        ).click()

        assert wait.until(
            lambda browser: (
                'tab_type_current'
                in browser.find_element(
                    *MainPageLocators.sauces_btn
                ).get_attribute('class')
            )
        )

    def test_transition_to_toppings_success(self, driver):
        driver.get(URLS.MAIN_PAGE_URL)
        wait = WebDriverWait(driver, TIMEOUT)

        wait.until(
            EC.element_to_be_clickable(MainPageLocators.toppings_btn)
        ).click()

        assert wait.until(
            lambda browser: (
                'tab_type_current'
                in browser.find_element(
                    *MainPageLocators.toppings_btn
                ).get_attribute('class')
            )
        )