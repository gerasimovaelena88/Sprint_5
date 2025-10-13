import pytest
from selenium.webdriver.chrome.webdriver import WebDriver
from data import TestData
from helper import wait_for_element, wait_for_element_clickable, wait_for_url, fill_login_form
from locators import LoginLocators, MainPageLocators, RegistrationLocators, ForgotPasswordLocators

class TestLoginFromDifferentPages:
    def test_login_from_main_button(self, driver):
        """Вход через кнопку 'Войти в аккаунт' на главной"""
        driver.get(TestData.URLS.MAIN)
        
        login_button = wait_for_element_clickable(driver, MainPageLocators.LOGIN_BUTTON_MAIN)
        login_button.click()

        wait_for_element(driver, LoginLocators.LOGIN_TITLE)
        
        login_submit = fill_login_form(driver, TestData.USERS.EXISTING["email"], TestData.USERS.EXISTING["password"])
        login_submit.click()

        wait_for_url(driver, TestData.URLS.MAIN)
        assert driver.current_url == TestData.URLS.MAIN

    def test_login_from_personal_account_button(self, driver):
        """Вход через кнопку 'Личный кабинет'"""
        driver.get(TestData.URLS.MAIN)

        account_button = wait_for_element_clickable(driver, LoginLocators.PERSONAL_ACCOUNT_BUTTON)
        account_button.click()

        wait_for_element(driver, LoginLocators.LOGIN_TITLE)

        login_submit = fill_login_form(driver, TestData.USERS.EXISTING["email"], TestData.USERS.EXISTING["password"])
        login_submit.click()

        wait_for_url(driver, TestData.URLS.MAIN)
        assert driver.current_url == TestData.URLS.MAIN

    def test_login_from_registration_form(self, driver):
        """Вход через форму регистрации"""
        driver.get(TestData.URLS.REGISTER)

        wait_for_element(driver, RegistrationLocators.REGISTRATION_TITLE)

        login_link = wait_for_element_clickable(driver, LoginLocators.LOGIN_LINK_REGISTER)
        login_link.click()

        wait_for_element(driver, LoginLocators.LOGIN_TITLE)

        login_submit = fill_login_form(driver, TestData.USERS.EXISTING["email"], TestData.USERS.EXISTING["password"])
        login_submit.click()

        wait_for_url(driver, TestData.URLS.MAIN)
        assert driver.current_url == TestData.URLS.MAIN

    def test_login_from_password_recovery_form(self, driver):
        """Вход через форму восстановления пароля"""
        driver.get(TestData.URLS.FORGOT_PASSWORD)

        wait_for_element(driver, ForgotPasswordLocators.TITLE)

        login_link = wait_for_element_clickable(driver, LoginLocators.LOGIN_LINK_RECOVERY)
        login_link.click()

        wait_for_element(driver, LoginLocators.LOGIN_TITLE)

        login_submit = fill_login_form(driver, TestData.USERS.EXISTING["email"], TestData.USERS.EXISTING["password"])
        login_submit.click()

        wait_for_url(driver, TestData.URLS.MAIN)
        assert driver.current_url == TestData.URLS.MAIN
        