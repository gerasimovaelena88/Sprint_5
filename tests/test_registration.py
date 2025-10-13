import pytest
from selenium.webdriver.chrome.webdriver import WebDriver
from data import TestData
from helper import wait_for_element, wait_for_element_clickable, go_to_registration_page, fill_registration_form, generate_registration_data
from locators import RegistrationLocators, LoginLocators

class TestRegistrationWithNewCredentials:
    def test_successful_registration(self, driver, fake):
        go_to_registration_page(driver)
        
        email, password, name = generate_registration_data(fake)
        register_button = fill_registration_form(driver, name, email, password)
        register_button.click()

        # Проверяем редирект на страницу входа
        wait_for_element(driver, LoginLocators.LOGIN_TITLE)
        assert TestData.URLS.LOGIN in driver.current_url

class TestNegativeRegistration:
    def test_existing_email_registration(self, driver):
        """Регистрация с существующим email"""
        go_to_registration_page(driver)
        
        register_button = fill_registration_form(
            driver, 
            name="Test User", 
            email=TestData.USERS.EXISTING["email"], 
            password="NewPassword123"
        )
        register_button.click()
        
        # Проверяем сообщение об ошибке
        error_message = wait_for_element(driver, RegistrationLocators.ERROR_MESSAGE)
        assert TestData.TEXTS.USER_EXISTS_ERROR in error_message.text

    def test_registration_without_name(self, driver, fake):
        """Регистрация без имени"""
        go_to_registration_page(driver)
        
        register_button = fill_registration_form(
            driver, 
            name="", 
            email=fake.email(), 
            password=fake.password(length=8) + "1A!"
        )
        register_button.click()

        # Проверяем что остались на странице регистрации
        wait_for_element(driver, RegistrationLocators.REGISTRATION_TITLE)
        assert register_button.is_displayed()

    def test_registration_with_bad_password(self, driver, fake):
        """Регистрация с некорректным паролем"""
        go_to_registration_page(driver)
        
        register_button = fill_registration_form(
            driver, 
            name=fake.first_name(), 
            email=fake.email(), 
            password="short"
        )
        register_button.click()
        
        # Проверяем сообщение об ошибке
        error_message = wait_for_element(driver, RegistrationLocators.ERROR_MESSAGE)
        assert error_message.is_displayed()

    def test_registration_without_password(self, driver, fake):
        """Регистрация без пароля"""
        go_to_registration_page(driver)
        
        register_button = fill_registration_form(
            driver, 
            name=fake.first_name(), 
            email=fake.email(), 
            password=""
        )
        register_button.click()

        # Проверяем что остались на странице регистрации
        wait_for_element(driver, RegistrationLocators.REGISTRATION_TITLE)
        assert register_button.is_displayed()
        