import pytest
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from data import URLS
from helper import wait_for_element, wait_for_element_clickable, wait_for_url, wait_for_url_contains, login_user
from locators import PersonalAccountLocators, NavigationLocators, LoginLocators


class TestPersonalAccountNavigation:
    def test_navigate_to_personal_account_after_login(self, driver, existing_user_credentials):
        """Навигация в личный кабинет после входа"""
        # Логиним пользователя
        login_user(driver, existing_user_credentials["email"], existing_user_credentials["password"])

        # Переходим в личный кабинет
        account_link = wait_for_element_clickable(driver, PersonalAccountLocators.PERSONAL_ACCOUNT_LINK)
        account_link.click()

        # Проверяем переход на страницу профиля
        wait_for_url_contains(driver, "/account/profile")
        assert "/account/profile" in driver.current_url

        # Проверяем элементы личного кабинета
        wait_for_element(driver, PersonalAccountLocators.PROFILE_TITLE)
        wait_for_element(driver, PersonalAccountLocators.LOGOUT_BUTTON)
        wait_for_element(driver, PersonalAccountLocators.ORDER_HISTORY_TAB)
        wait_for_element(driver, PersonalAccountLocators.PROFILE_NAME_INPUT)

    def test_personal_account_navigation_from_different_pages(self, driver, existing_user_credentials):
        """Навигация в личный кабинет с разных страниц"""
        # Логиним пользователя
        login_user(driver, existing_user_credentials["email"], existing_user_credentials["password"])

        # Переходим в личный кабинет с главной страницы
        account_link = wait_for_element_clickable(driver, PersonalAccountLocators.PERSONAL_ACCOUNT_LINK)
        account_link.click()
        
        wait_for_url_contains(driver, "/account/profile")
        assert "/account/profile" in driver.current_url

        # Возвращаемся на главную через логотип
        logo = wait_for_element_clickable(driver, NavigationLocators.LOGO)
        logo.click()
        
        wait_for_url(driver, URLS["main"])
        assert driver.current_url == URLS["main"]

        # Снова переходим в личный кабинет
        account_link = wait_for_element_clickable(driver, PersonalAccountLocators.PERSONAL_ACCOUNT_LINK)
        account_link.click()
        
        wait_for_url_contains(driver, "/account/profile")
        assert "/account/profile" in driver.current_url
        