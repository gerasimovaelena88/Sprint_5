from locators import *

BASE_URL = "https://stellarburgers.nomoreparties.site"

# URL страниц
URLS = {
    "main": BASE_URL + "/",
    "login": BASE_URL + "/login", 
    "register": BASE_URL + "/register",
    "forgot_password": BASE_URL + "/forgot-password",
    "profile": BASE_URL + "/account/profile",
    "order_history": BASE_URL + "/account/order-history"
}

# Тестовые пользователи
USERS = {
    "existing": {
        "name": "Елена", 
        "email": "elena_gerasimova_26_555@yandex.ru",
        "password": "123456"
    }
}

# Таймауты
TIMEOUTS = {
    "short": 5,
    "default": 10, 
    "long": 15,
    "very_long": 30
}

# Ожидаемые тексты
TEXTS = {
    "login_title": "Вход",
    "register_title": "Регистрация",
    "recovery_title": "Восстановление пароля", 
    "profile_title": "Профиль",
    "constructor_title": "Соберите бургер",
    "user_exists_error": "Такой пользователь уже существует"
}
