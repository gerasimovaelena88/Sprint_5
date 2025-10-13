from selenium.webdriver.common.by import By

class RegistrationLocators:
    """Локаторы для тестов регистрации"""
    # Главная страница -> Регистрация
    LOGIN_BUTTON_MAIN = (By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]") #Кнопка "Войти в аккаунт" на главной странице (ведет на страницу логина)
    REGISTER_LINK = (By.XPATH, "//a[contains(text(), 'Зарегистрироваться')]") #Ссылка "Зарегистрироваться" на странице логина
    
    # Форма регистрации
    REGISTRATION_TITLE = (By.XPATH, "//h2[contains(text(), 'Регистрация')]") #Заголовок "Регистрация" на странице регистрации
    NAME_INPUT = (By.XPATH, "//label[contains(text(), 'Имя')]/following-sibling::input") #Поле ввода для имени пользователя
    EMAIL_INPUT = (By.XPATH, "//label[contains(text(), 'Email')]/following-sibling::input") #Поле ввода для email
    PASSWORD_INPUT = (By.XPATH, "//label[contains(text(), 'Пароль')]/following-sibling::input") #Поле ввода для пароля
    REGISTER_BUTTON = (By.XPATH, "//button[contains(text(), 'Зарегистрироваться')]") #Кнопка отправки формы регистрации
    ERROR_MESSAGE = (By.XPATH, "//p[contains(@class, 'input__error')]") #Сообщение об ошибке при невалидных данных

class MainPageLocators:
    """Локаторы для главной страницы"""
    LOGIN_BUTTON_MAIN = (By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]") #Кнопка "Войти в аккаунт" в шапке главной страницы
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//a[contains(@href, '/account')]") #Кнопка "Личный кабинет" в шапке главной страницы
    CONSTRUCTOR_BUTTON = (By.XPATH, "//a[contains(@href, '/')]//p[contains(text(), 'Конструктор')]") #Кнопка "Конструктор" в шапке главной страницы
    LOGO = (By.XPATH, "//div[contains(@class, 'AppHeader_header__logo')]") #Логотип Stellar Burgers в шапке
    ORDER_BUTTON = (By.XPATH, "//button[contains(text(), 'Оформить заказ')]") #Кнопка "Оформить заказ" на главной странице (появляется после авторизации)

class LoginLocators:
    """Локаторы для тестов входа"""
    # Разные пути к форме входа
    LOGIN_BUTTON_MAIN = (By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]") #Кнопка "Войти в аккаунт" на главной странице
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//a[contains(@href, '/account')]") #Кнопка "Личный кабинет" на главной странице (для неавторизованных пользователей ведет на логин)
    LOGIN_LINK_REGISTER = (By.XPATH, "//a[contains(@href, '/login')]") #Ссылка "Войти" на странице регистрации
    LOGIN_LINK_RECOVERY = (By.XPATH, "//a[contains(@href, '/login')]") #Ссылка "Войти" на странице восстановления пароля
    
    # Форма входа
    LOGIN_TITLE = (By.XPATH, "//h2[contains(text(), 'Вход')]") #Заголовок "Вход" на странице авторизации
    LOGIN_EMAIL_INPUT = (By.XPATH, "//label[contains(text(), 'Email')]/following-sibling::input") #Поле ввода email в форме логина
    LOGIN_PASSWORD_INPUT = (By.XPATH, "//input[@type='password']") #Поле ввода пароля в форме логина
    LOGIN_SUBMIT_BUTTON = (By.XPATH, "//button[contains(text(), 'Войти')]") #Кнопка отправки формы входа

class ForgotPasswordLocators:
    """Локаторы для страницы восстановления пароля"""
    TITLE = (By.XPATH, "//h2[contains(text(), 'Восстановление пароля')]") #Заголовок "Восстановление пароля"
    LOGIN_LINK = (By.XPATH, "//a[contains(@href, '/login')]") #Ссылка "Войти" на странице восстановления пароля

class PersonalAccountLocators:
    """Локаторы для тестов личного кабинета"""
    # Навигация в ЛК
    PERSONAL_ACCOUNT_LINK = (By.XPATH, "//a[contains(@href, '/account')]") #Ссылка "Личный кабинет" в шапке сайта
    
    # Элементы ЛК
    PROFILE_TITLE = (By.XPATH, "//a[text()='Профиль']") #Заголовок "Профиль" в личном кабинете
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(), 'Выход')]") #Кнопка "Выход" в личном кабинете
    ORDER_HISTORY_TAB = (By.XPATH, "//a[contains(text(), 'История заказов')]") #Вкладка "История заказов" в личном кабинете
    PROFILE_NAME_INPUT = (By.XPATH, "//input[@name='name']") #Поле ввода имени в профиле пользователя

class NavigationLocators:
    """Локаторы для навигационных тестов"""
    # Возврат из ЛК
    CONSTRUCTOR_LINK = (By.XPATH, "//a[contains(@href, '/')]//p[contains(text(), 'Конструктор')]") #Кнопка "Конструктор" в шапке для возврата из ЛК на главную
    LOGO = (By.XPATH, "//div[contains(@class, 'AppHeader_header__logo')]") #Логотип для возврата на главную страницу
    
    # Проверки на главной
    ORDER_BUTTON = (By.XPATH, "//button[contains(text(), 'Оформить заказ')]") #Кнопка "Оформить заказ" (индикатор успешной авторизации)

class ConstructorLocators:
    # Секции конструктора
    BUNS_SECTION = (By.XPATH, "//span[contains(text(), 'Булки')]") #Кнопка раздела "Булки"
    SAUCES_SECTION = (By.XPATH, "//span[contains(text(), 'Соусы')]") #Кнопка раздела "Соусы"
    TOPPINGS_SECTION = (By.XPATH, "//span[contains(text(), 'Начинки')]") #Кнопка раздела "Начинки"
    
    # Активные секции
    ACTIVE_SECTION = (By.XPATH, "//div[contains(@class, 'current')]/span") #Любой активный раздел (общий локатор)
    ACTIVE_BUNS = (By.XPATH, "//div[contains(@class, 'current')]//span[text()='Булки']") #Индикатор что активен раздел "Булки"
    ACTIVE_SAUCES = (By.XPATH, "//div[contains(@class, 'current')]//span[text()='Соусы']") #Индикатор что активен раздел "Соусы"
    ACTIVE_TOPPINGS = (By.XPATH, "//div[contains(@class, 'current')]//span[text()='Начинки']") #Индикатор что активен раздел "Начинки"
    
    # Заголовки разделов - заголовки над списками ингредиентов
    BUNS_TITLE = (By.XPATH, "//h2[contains(text(), 'Булки')]") #Заголовок "Булки" над списком булок
    SAUCES_TITLE = (By.XPATH, "//h2[contains(text(), 'Соусы')]") #Заголовок "Соусы" над списком соусов
    TOPPINGS_TITLE = (By.XPATH, "//h2[contains(text(), 'Начинки')]") #Заголовок "Начинки" над списком начинок

class LogoutLocators:
    """Локаторы для тестов выхода"""
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(), 'Выход')]") #Кнопка "Выход" в личном кабинете