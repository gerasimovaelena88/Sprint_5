import pytest
from selenium.webdriver.chrome.webdriver import WebDriver
from helper import wait_for_element, wait_for_element_clickable
from data import TestData
from locators import ConstructorLocators

class TestConstructorNavigation:
    def test_navigation_to_sauces_section(self, driver: WebDriver):
        """Переход в раздел 'Соусы'"""
        driver.get(TestData.URLS.MAIN)

        # Кликаем на "Соусы"
        sauces_section = wait_for_element_clickable(driver, ConstructorLocators.SAUCES_SECTION)
        sauces_section.click()

        # Проверяем что "Соусы" стали активными
        active_sauces_section = wait_for_element(driver, ConstructorLocators.ACTIVE_SAUCES)
        assert active_sauces_section.is_displayed()

    def test_navigation_to_toppings_section(self, driver: WebDriver):
        """Переход в раздел 'Начинки'"""
        driver.get(TestData.URLS.MAIN)

        # Кликаем на "Начинки"
        toppings_section = wait_for_element_clickable(driver, ConstructorLocators.TOPPINGS_SECTION)
        toppings_section.click()

        # Проверяем что "Начинки" стали активными
        active_toppings_section = wait_for_element(driver, ConstructorLocators.ACTIVE_TOPPINGS)
        assert active_toppings_section.is_displayed()

    def test_navigation_back_to_buns_section(self, driver: WebDriver):
        """Возврат в раздел 'Булки' после перехода в другой раздел"""
        driver.get(TestData.URLS.MAIN)

        # Переходим в "Соусы"
        sauces_section = wait_for_element_clickable(driver, ConstructorLocators.SAUCES_SECTION)
        sauces_section.click()

        # Возвращаемся в "Булки"
        buns_section = wait_for_element_clickable(driver, ConstructorLocators.BUNS_SECTION)
        buns_section.click()

        # Проверяем что "Булки" снова активны
        active_buns_section = wait_for_element(driver, ConstructorLocators.ACTIVE_BUNS)
        assert active_buns_section.is_displayed()
