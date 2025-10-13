import pytest
from selenium.webdriver.chrome.webdriver import WebDriver
from helper import wait_for_element_clickable, wait_for_url, login_user, wait_for_url_contains
from data import TestData
from locators import PersonalAccountLocators, NavigationLocators

class TestNavigationFromPersonalAccount:
    def test_navigate_to_constructor_from_personal_account(self, driver):
        """Переход из ЛК в конструктор через кнопку 'Конструктор'"""
        # Логиним и переходим в ЛК
        login_user(driver, TestData.USERS.EXISTING["email"], TestData.USERS.EXISTING["password"])
        
        account_link = wait_for_element_clickable(driver, PersonalAccountLocators.PERSONAL_ACCOUNT_LINK)
        account_link.click()
        wait_for_url_contains(driver, "/account/profile")

        # Возвращаемся в конструктор
        constructor_link = wait_for_element_clickable(driver, NavigationLocators.CONSTRUCTOR_LINK)
        constructor_link.click()

        # Проверяем что на главной
        wait_for_url(driver, TestData.URLS.MAIN)
        assert driver.current_url == TestData.URLS.MAIN

    def test_navigate_to_constructor_via_logo_from_personal_account(self, driver):
        """Переход из ЛК в конструктор через логотип"""
        # Логиним и переходим в ЛК
        login_user(driver, TestData.USERS.EXISTING["email"], TestData.USERS.EXISTING["password"])
        
        account_link = wait_for_element_clickable(driver, PersonalAccountLocators.PERSONAL_ACCOUNT_LINK)
        account_link.click()
        wait_for_url_contains(driver, "/account/profile")

        # Возвращаемся через логотип
        logo = wait_for_element_clickable(driver, NavigationLocators.LOGO)
        logo.click()

        # Проверяем что на главной
        wait_for_url(driver, TestData.URLS.MAIN)
        assert driver.current_url == TestData.URLS.MAIN