import pytest
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import pytest
from data import URLS
from helper import wait_for_element, wait_for_element_clickable, go_to_registration_page, fill_registration_form
from locators import RegistrationLocators, LoginLocators

class TestRegistrationWithNewCredentials:
    def test_successful_registration(self, driver, generate_registration_data):
        go_to_registration_page(driver)
        
        email, password, name = generate_registration_data()
        register_button = fill_registration_form(driver, name, email, password)
        register_button.click()

        # Проверяем редирект на страницу входа
        wait_for_element(driver, LoginLocators.LOGIN_TITLE)
        assert "login" in driver.current_url

class TestNegativeRegistration:
    def test_existing_email_registration(self, driver, existing_user_credentials):
        """Регистрация с существующим email"""
        go_to_registration_page(driver)
        
        register_button = fill_registration_form(
            driver, 
            name="Test User", 
            email=existing_user_credentials["email"], 
            password="NewPassword123"
        )
        register_button.click()
        
        # Проверяем сообщение об ошибке
        error_message = wait_for_element(driver, RegistrationLocators.ERROR_MESSAGE)
        assert "Такой пользователь уже существует" in error_message.text

    def test_registration_without_name(self, driver, generate_unique_email, fake):
        """Регистрация без имени"""
        go_to_registration_page(driver)
        
        register_button = fill_registration_form(
            driver, 
            name="", 
            email=generate_unique_email, 
            password=fake.password(length=8) + "1A!"
        )
        register_button.click()

        # Проверяем что остались на странице регистрации
        wait_for_element(driver, RegistrationLocators.REGISTRATION_TITLE)
        assert register_button.is_displayed()

    def test_registration_with_bad_password(self, driver, generate_unique_email, fake):
        """Регистрация с некорректным паролем"""
        go_to_registration_page(driver)
        
        register_button = fill_registration_form(
            driver, 
            name=fake.first_name(), 
            email=generate_unique_email, 
            password="short"
        )
        register_button.click()
        
        # Проверяем сообщение об ошибке
        error_message = wait_for_element(driver, RegistrationLocators.ERROR_MESSAGE)
        assert error_message.is_displayed()
        
        # Проверяем что остались на странице регистрации
        title = wait_for_element(driver, RegistrationLocators.REGISTRATION_TITLE)
        assert "Регистрация" in title.text

    def test_registration_without_password(self, driver, generate_unique_email, fake):
        """Регистрация без пароля"""
        go_to_registration_page(driver)
        
        register_button = fill_registration_form(
            driver, 
            name=fake.first_name(), 
            email=generate_unique_email, 
            password=""
        )
        register_button.click()

        # Проверяем что остались на странице регистрации
        wait_for_element(driver, RegistrationLocators.REGISTRATION_TITLE)
        assert register_button.is_displayed()
