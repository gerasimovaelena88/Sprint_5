import pytest
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from helper import wait_for_element, wait_for_element_clickable, wait_for_url
from data import URLS
from locators import ConstructorLocators

class TestConstructorNavigation:
    def test_all_sections_present(self, driver: WebDriver):
        """Проверка наличия всех разделов конструктора"""
        driver.get(URLS["main"])
        
        sections = [
            ConstructorLocators.BUNS_SECTION,
            ConstructorLocators.SAUCES_SECTION,
            ConstructorLocators.TOPPINGS_SECTION
        ]

        for locator in sections:
            section = wait_for_element(driver, locator)
            assert section.is_displayed()
            assert section.is_enabled()

    def test_navigation_to_sauces_section(self, driver: WebDriver):
        """Переход в раздел 'Соусы'"""
        driver.get(URLS["main"])

        # Проверяем что изначально активны "Булки"
        active_buns_section = wait_for_element(driver, ConstructorLocators.ACTIVE_BUNS)
        assert active_buns_section.is_displayed()

        # Кликаем на "Соусы"
        sauces_section = wait_for_element_clickable(driver, ConstructorLocators.SAUCES_SECTION)
        sauces_section.click()

        # Проверяем что "Соусы" стали активными
        active_sauces_section = wait_for_element(driver, ConstructorLocators.ACTIVE_SAUCES)
        assert active_sauces_section.is_displayed()

        # Проверяем что отображаются соусы
        sauces_items = wait_for_element(driver, ConstructorLocators.SAUCES_TITLE)
        assert sauces_items.is_displayed()

    def test_navigation_to_toppings_section(self, driver: WebDriver):
        """Переход в раздел 'Начинки'"""
        driver.get(URLS["main"])

        # Кликаем на "Начинки"
        toppings_section = wait_for_element_clickable(driver, ConstructorLocators.TOPPINGS_SECTION)
        toppings_section.click()

        # Проверяем что "Начинки" стали активными
        active_toppings_section = wait_for_element(driver, ConstructorLocators.ACTIVE_TOPPINGS)
        assert active_toppings_section.is_displayed()

        # Проверяем что отображаются начинки
        toppings_items = wait_for_element(driver, ConstructorLocators.TOPPINGS_TITLE)
        assert toppings_items.is_displayed()

    def test_navigation_back_to_buns_section(self, driver: WebDriver):
        """Возврат в раздел 'Булки' после перехода в другой раздел"""
        driver.get(URLS["main"])

        # Переходим в "Соусы"
        sauces_section = wait_for_element_clickable(driver, ConstructorLocators.SAUCES_SECTION)
        sauces_section.click()
        wait_for_element(driver, ConstructorLocators.ACTIVE_SAUCES)

        # Возвращаемся в "Булки"
        buns_section = wait_for_element_clickable(driver, ConstructorLocators.BUNS_SECTION)
        buns_section.click()

        # Проверяем что "Булки" снова активны
        active_buns_section = wait_for_element(driver, ConstructorLocators.ACTIVE_BUNS)
        assert active_buns_section.is_displayed()

        # Проверяем что отображаются булки
        buns_items = wait_for_element(driver, ConstructorLocators.BUNS_TITLE)
        assert buns_items.is_displayed()

    def test_sequential_navigation_between_all_sections(self, driver: WebDriver):
        """Последовательный переход по всем разделам"""
        driver.get(URLS["main"])

        # Соусы → Начинки → Булки
        sauces_section = wait_for_element_clickable(driver, ConstructorLocators.SAUCES_SECTION)
        sauces_section.click()
        wait_for_element(driver, ConstructorLocators.ACTIVE_SAUCES)

        toppings_section = wait_for_element_clickable(driver, ConstructorLocators.TOPPINGS_SECTION)
        toppings_section.click()
        wait_for_element(driver, ConstructorLocators.ACTIVE_TOPPINGS)

        buns_section = wait_for_element_clickable(driver, ConstructorLocators.BUNS_SECTION)
        buns_section.click()
        wait_for_element(driver, ConstructorLocators.ACTIVE_BUNS)
        