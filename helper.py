from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from data import TestData
from locators import *

def wait_for_element(driver, locator, timeout=TestData.TIMEOUTS.DEFAULT):
    """Ожидание элемента"""
    return WebDriverWait(driver, timeout).until(
        EC.visibility_of_element_located(locator)
    )

def wait_for_element_clickable(driver, locator, timeout=TestData.TIMEOUTS.DEFAULT):
    """Ожидание кликабельного элемента"""
    return WebDriverWait(driver, timeout).until(
        EC.element_to_be_clickable(locator)
    )

def wait_for_url(driver, url, timeout=TestData.TIMEOUTS.DEFAULT):
    """Ожидание URL"""
    return WebDriverWait(driver, timeout).until(EC.url_to_be(url))

def wait_for_url_contains(driver, url_part, timeout=TestData.TIMEOUTS.DEFAULT):
    """Ожидание части URL"""
    return WebDriverWait(driver, timeout).until(EC.url_contains(url_part))

# Функции для регистрации
def go_to_registration_page(driver):
    """Переход на страницу регистрации"""
    driver.get(TestData.URLS.REGISTER)
    wait_for_element(driver, RegistrationLocators.REGISTRATION_TITLE)

def fill_registration_form(driver, name, email, password):
    """Заполнение формы регистрации"""
    name_input = wait_for_element(driver, RegistrationLocators.NAME_INPUT)
    email_input = wait_for_element(driver, RegistrationLocators.EMAIL_INPUT)
    password_input = wait_for_element(driver, RegistrationLocators.PASSWORD_INPUT)
    
    name_input.clear()
    name_input.send_keys(name)
    email_input.clear()
    email_input.send_keys(email)
    password_input.clear()
    password_input.send_keys(password)
    
    return wait_for_element_clickable(driver, RegistrationLocators.REGISTER_BUTTON)

# Функции для входа
def fill_login_form(driver, email, password):
    """Заполнение формы входа"""
    email_input = wait_for_element(driver, LoginLocators.LOGIN_EMAIL_INPUT)
    password_input = wait_for_element(driver, LoginLocators.LOGIN_PASSWORD_INPUT)
    
    email_input.clear()
    email_input.send_keys(email)
    password_input.clear()
    password_input.send_keys(password)
    
    return wait_for_element_clickable(driver, LoginLocators.LOGIN_SUBMIT_BUTTON)

def login_user(driver, email, password):
    """Полный процесс логина"""
    driver.get(TestData.URLS.LOGIN)
    wait_for_element(driver, LoginLocators.LOGIN_TITLE)
    login_button = fill_login_form(driver, email, password)
    login_button.click()
    wait_for_url(driver, TestData.URLS.MAIN)

def generate_registration_data(fake):
    """Генерация данных для регистрации"""
    return (
        f"test_{fake.unique.random_int(1000, 9999)}@example.com",
        "TestPassword123!",
        f"{fake.first_name()} {fake.last_name()}"
    )
