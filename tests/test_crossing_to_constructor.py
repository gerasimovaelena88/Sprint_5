import pytest
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from data import URLS
from helper import wait_for_element, wait_for_element_clickable, wait_for_url, login_user, wait_for_url_contains
from locators import PersonalAccountLocators, NavigationLocators, ConstructorLocators


class TestNavigationFromPersonalAccount:
    def test_navigate_to_constructor_from_personal_account(self, driver, existing_user_credentials):
        """Переход из ЛК в конструктор через кнопку 'Конструктор'"""
        # Логиним и переходим в ЛК
        login_user(driver, existing_user_credentials["email"], existing_user_credentials["password"])
        
        account_link = wait_for_element_clickable(driver, PersonalAccountLocators.PERSONAL_ACCOUNT_LINK)
        account_link.click()
        wait_for_url_contains(driver, "/account/profile")

        # Возвращаемся в конструктор
        constructor_link = wait_for_element_clickable(driver, NavigationLocators.CONSTRUCTOR_LINK)
        constructor_link.click()

        # Проверяем что на главной
        wait_for_url(driver, URLS["main"])
        assert driver.current_url == URLS["main"]
        
        # Проверяем элементы конструктора
        wait_for_element(driver, ConstructorLocators.BUNS_SECTION)
        wait_for_element(driver, NavigationLocators.ORDER_BUTTON)


    def test_navigate_to_constructor_via_logo_from_personal_account(self, driver, existing_user_credentials):
        """Переход из ЛК в конструктор через логотип"""
        # Логиним и переходим в ЛК
        login_user(driver, existing_user_credentials["email"], existing_user_credentials["password"])
        
        account_link = wait_for_element_clickable(driver, PersonalAccountLocators.PERSONAL_ACCOUNT_LINK)
        account_link.click()
        wait_for_url_contains(driver, "/account/profile")

        # Возвращаемся через логотип
        logo = wait_for_element_clickable(driver, NavigationLocators.LOGO)
        logo.click()

        # Проверяем что на главной
        wait_for_url(driver, URLS["main"])
        assert driver.current_url == URLS["main"]
        
        # Проверяем элементы конструктора
        wait_for_element(driver, ConstructorLocators.BUNS_SECTION)
        wait_for_element(driver, NavigationLocators.ORDER_BUTTON)
        