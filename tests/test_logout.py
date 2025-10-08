import pytest
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from helper import wait_for_element, wait_for_element_clickable, wait_for_url, wait_for_url_contains, login_user
from data import URLS, TIMEOUTS
from locators import *

class TestLogoutFromPersonalAccount:
    def test_logout_from_personal_account(self, driver: WebDriver, existing_user_credentials):
        """Выход из аккаунта через личный кабинет"""
        
        # Логинимся используя хелпер
        login_user(driver, existing_user_credentials["email"], existing_user_credentials["password"])
        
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
        assert "/login" in driver.current_url

        # 🔥 ОСНОВНАЯ ПРОВЕРКА: после выхода кнопка "Личный кабинет" ведет на страницу логина
        account_link_after_logout = wait_for_element_clickable(driver, PersonalAccountLocators.PERSONAL_ACCOUNT_LINK)
        account_link_after_logout.click()
        
        # Проверяем что остаемся на странице логина
        wait_for_url_contains(driver, "/login")
        assert "/login" in driver.current_url
        wait_for_element(driver, LoginLocators.LOGIN_TITLE)
        
        print("✅ Тест пройден: после выхода переход в ЛК через интерфейс редиректит на логин")
        