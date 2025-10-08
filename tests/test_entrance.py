import pytest
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from data import URLS
from helper import wait_for_element, wait_for_element_clickable, wait_for_url, fill_login_form
from locators import LoginLocators, MainPageLocators, RegistrationLocators, ForgotPasswordLocators

class TestLoginFromDifferentPages:
    def test_login_from_main_button(self, driver, existing_user_credentials):
        """Вход через кнопку 'Войти в аккаунт' на главной"""
        driver.get(URLS["main"])
        
        login_button = wait_for_element_clickable(driver, MainPageLocators.LOGIN_BUTTON_MAIN)
        login_button.click()

        wait_for_element(driver, LoginLocators.LOGIN_TITLE)
        
        login_submit = fill_login_form(driver, existing_user_credentials["email"], existing_user_credentials["password"])
        login_submit.click()

        wait_for_url(driver, URLS["main"])
        assert driver.current_url == URLS["main"]


    def test_login_from_personal_account_button(self, driver, existing_user_credentials):
        """Вход через кнопку 'Личный кабинет'"""
        driver.get(URLS["main"])

        account_button = wait_for_element_clickable(driver, LoginLocators.PERSONAL_ACCOUNT_BUTTON)
        account_button.click()

        wait_for_element(driver, LoginLocators.LOGIN_TITLE)

        login_submit = fill_login_form(driver, existing_user_credentials["email"], existing_user_credentials["password"])
        login_submit.click()

        wait_for_url(driver, URLS["main"])
        assert driver.current_url == URLS["main"]


    def test_login_from_registration_form(self, driver, existing_user_credentials):
        """Вход через форму регистрации"""
        driver.get(URLS["register"])

        wait_for_element(driver, RegistrationLocators.REGISTRATION_TITLE)

        login_link = wait_for_element_clickable(driver, LoginLocators.LOGIN_LINK_REGISTER)
        login_link.click()

        wait_for_element(driver, LoginLocators.LOGIN_TITLE)

        login_submit = fill_login_form(driver, existing_user_credentials["email"], existing_user_credentials["password"])
        login_submit.click()

        wait_for_url(driver, URLS["main"])
        assert driver.current_url == URLS["main"]


    def test_login_from_password_recovery_form(self, driver, existing_user_credentials):
        """Вход через форму восстановления пароля"""
        driver.get(URLS["forgot_password"])

        wait_for_element(driver, ForgotPasswordLocators.TITLE)

        login_link = wait_for_element_clickable(driver, LoginLocators.LOGIN_LINK_RECOVERY)
        login_link.click()

        wait_for_element(driver, LoginLocators.LOGIN_TITLE)

        login_submit = fill_login_form(driver, existing_user_credentials["email"], existing_user_credentials["password"])
        login_submit.click()

        wait_for_url(driver, URLS["main"])
        assert driver.current_url == URLS["main"]
