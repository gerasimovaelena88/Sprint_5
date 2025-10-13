from locators import *

class Urls:
    """Класс для хранения URL страниц"""
    BASE_URL = "https://stellarburgers.education-services.ru"
    
    MAIN = BASE_URL + "/"
    LOGIN = BASE_URL + "/login"
    REGISTER = BASE_URL + "/register"
    FORGOT_PASSWORD = BASE_URL + "/forgot-password"
    PROFILE = BASE_URL + "/account/profile"
    ORDER_HISTORY = BASE_URL + "/account/order-history"


class Users:
    """Класс для хранения данных тестовых пользователей"""
    EXISTING = {
        "name": "Елена",
        "email": "elena_gerasimova_26_555@yandex.ru", 
        "password": "12345678A"
    }
    
    #Можно добавить других тестовых пользователей
    TEST_USER = {
        "name": "Тестовый Пользователь",
        "email": "test_user@yandex.ru",
        "password": "test123"
    }


class Timeouts:
    """Класс для хранения таймаутов"""
    SHORT = 5
    DEFAULT = 10
    LONG = 15
    VERY_LONG = 30


class Texts:
    """Класс для хранения ожидаемых текстов"""
    LOGIN_TITLE = "Вход"
    REGISTER_TITLE = "Регистрация"
    RECOVERY_TITLE = "Восстановление пароля"
    PROFILE_TITLE = "Профиль"
    CONSTRUCTOR_TITLE = "Соберите бургер"
    USER_EXISTS_ERROR = "Такой пользователь уже существует"


class TestData:
    """Основной класс для доступа ко всем данным"""
    URLS = Urls
    USERS = Users
    TIMEOUTS = Timeouts
    TEXTS = Texts
