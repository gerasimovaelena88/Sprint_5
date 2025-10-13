import pytest
from selenium.webdriver.chrome.webdriver import WebDriver
from data import TestData
from helper import wait_for_element_clickable, wait_for_url_contains, login_user
from locators import PersonalAccountLocators

class TestPersonalAccountNavigation:
    def test_navigate_to_personal_account_after_login(self, driver):
        """Навигация в личный кабинет после входа"""
        # Логиним пользователя
        login_user(driver, TestData.USERS.EXISTING["email"], TestData.USERS.EXISTING["password"])

        # Переходим в личный кабинет
        account_link = wait_for_element_clickable(driver, PersonalAccountLocators.PERSONAL_ACCOUNT_LINK)
        account_link.click()

        # Проверяем переход на страницу профиля
        wait_for_url_contains(driver, "/account/profile")
        assert TestData.URLS.PROFILE in driver.current_url
        