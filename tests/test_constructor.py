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
        bun_tab = wait.until(
            EC.element_to_be_clickable(MainPageLocators.bun_btn)
        )
        bun_tab.click()

        assert 'tab_type_current' in bun_tab.get_attribute('class')

    def test_transition_to_sauces_success(self, driver):
        driver.get(URLS.MAIN_PAGE_URL)
        wait = WebDriverWait(driver, TIMEOUT)

        sauces_tab = wait.until(
            EC.element_to_be_clickable(MainPageLocators.sauces_btn)
        )
        sauces_tab.click()

        assert 'tab_type_current' in sauces_tab.get_attribute('class')

    def test_transition_to_toppings_success(self, driver):
        driver.get(URLS.MAIN_PAGE_URL)
        wait = WebDriverWait(driver, TIMEOUT)

        toppings_tab = wait.until(
            EC.element_to_be_clickable(MainPageLocators.toppings_btn)
        )
        toppings_tab.click()

        assert 'tab_type_current' in toppings_tab.get_attribute('class')