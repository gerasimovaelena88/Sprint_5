test_registration - тесты на регистрацию
    test_successful_registration - проверка успешной регистрации нового пользователя
    test_existing_email_registration - проверка регистрации с уже существующим email
    test_registration_without_name - проверка регистрации без указания имени
    test_registration_with_bad_password - проверка регистрации с некорректным паролем
    test_registration_without_password - проверка регистрации без пароля

test_entrance - тесты на вход
    test_login_from_main_button - проверка входа через кнопку «Войти в аккаунт» на главной странице
    test_login_from_personal_account_button - проверка входа через кнопку «Личный кабинет» в хедере (для неавторизованных)
    test_login_from_registration_form - проверка входа через кнопку на странице формы регистрации
    test_login_from_password_recovery_form - проверка входа через кнопку в форме восстановления пароля

test_transition_to_personal_account - тесты на переход в личный кабинет
    test_navigate_to_personal_account_after_login - проверка навигации в личный кабинет после успешной авторизации
    test_personal_account_navigation_from_different_pages - проверка навигации в личный кабинет с разных страниц сайта

test_crossing_to_constructor - тесты на переходи из личного кабинета в конструктор
    test_navigate_to_constructor_from_personal_account - проверка возврата из личного кабинета через кнопку «Конструктор»
    test_navigate_to_constructor_via_logo_from_personal_account - проверка возврата из личного кабинета в конструктор через клик по логотипу

test_logout - тест на выход из аккаунта
    test_logout_from_personal_account - проверка выхода по кнопке «Выйти» в личном кабинете

test_between_sections - тесты на раздел "Конструктор"
    test_all_sections_present - проверка наличия и доступности всех разделов конструктора
    test_navigation_to_sauces_section - проверка перехода в раздел «Соусы»
    test_navigation_to_toppings_section - проверка перехода в раздел «Начинки»
    test_navigation_back_to_buns_section - проверка перехода в раздел «Булки» после ухода в другой раздел
    test_sequential_navigation_between_all_sections - проверка последовательной навигации по всем разделам
    