import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from curl import *
from faker import Faker

@pytest.fixture(scope="session")
def fake():
    return Faker()

@pytest.fixture(scope="session")
def existing_user_credentials():
    return {"email": "elena_gerasimova_26_555@yandex.ru", "password": "12345678A", "name": "Elena"}

@pytest.fixture(scope="function")
def generate_unique_email(fake):
    return fake.email()

@pytest.fixture
def generate_registration_data(fake):
    """Генерация полного набора данных для регистрации"""
    def _generate():
        return (
            f"test_{fake.unique.random_int(1000, 9999)}@example.com",  # email
            "TestPassword123!",  # password
            f"{fake.first_name()} {fake.last_name()}"  # name
        )
    return _generate

@pytest.fixture(scope="function")
def driver():
    chrome_options = Options()
    chrome_options.add_argument("--window-size=1200,600")

    driver = webdriver.Chrome(options=chrome_options)
    
    yield driver
    driver.quit()


