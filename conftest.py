import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from faker import Faker

@pytest.fixture(scope="session")
def fake():
    """Фикстура для генерации тестовых данных"""
    return Faker()

@pytest.fixture(scope="function")
def driver():
    """Фикстура для управления браузером"""
    chrome_options = Options()
    chrome_options.add_argument("--window-size=1200,600")

    driver = webdriver.Chrome(options=chrome_options)
    
    yield driver
    driver.quit()
