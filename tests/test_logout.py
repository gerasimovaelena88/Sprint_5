import pytest
from selenium.webdriver.chrome.webdriver import WebDriver
from helper import wait_for_element, wait_for_element_clickable, wait_for_url_contains, login_user
from data import TestData
from locators import PersonalAccountLocators, LoginLocators

class TestLogoutFromPersonalAccount:
    def test_logout_from_personal_account(self, driver: WebDriver):
        """Выход из аккаунта через личный кабинет"""
        
        # Логинимся используя хелпер
        login_user(driver, TestData.USERS.EXISTING["email"], TestData.USERS.EXISTING["password"])
        
        # Переходим в личный кабинет
        account_link = wait_for_element_clickable(driver, PersonalAccountLocators.PERSONAL_ACCOUNT_LINK)
        account_link.click()
        wait_for_url_contains(driver, "/account/profile")

        # Выходим из аккаунта
        logout_button = wait_for_element_clickable(driver, PersonalAccountLocators.LOGOUT_BUTTON)
        logout_button.click()

        # Проверяем редирект на страницу входа
        wait_for_url_contains(driver, "/login")
        wait_for_element(driver, LoginLocators.LOGIN_TITLE)
        assert TestData.URLS.LOGIN in driver.current_url
        