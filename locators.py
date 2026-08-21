from selenium.webdriver.common.by import By


class MainPageLocators:
    """Локаторы главной страницы."""

    main_form = (
        By.TAG_NAME,
        'main'
    )  # Основная область главной страницы
    logo_btn = (
        By.CSS_SELECTOR,
        "header a[href='/']"
    )  # Логотип Stellar Burgers
    personal_account_btn = (
        By.XPATH,
        "//p[normalize-space()='Личный Кабинет']"
    )  # Кнопка «Личный кабинет»
    login_account_btn = (
        By.XPATH,
        "//button[normalize-space()='Войти в аккаунт']"
    )  # Кнопка «Войти в аккаунт»
    constructor_btn = (
        By.XPATH,
        "//p[normalize-space()='Конструктор']"
    )  # Кнопка «Конструктор»
    order_feed_btn = (
        By.XPATH,
        "//p[normalize-space()='Лента Заказов']"
    )  # Кнопка «Лента заказов»
    bun_btn = (
        By.XPATH,
        "//span[normalize-space()='Булки']/parent::*"
    )  # Вкладка «Булки»
    sauces_btn = (
        By.XPATH,
        "//span[normalize-space()='Соусы']/parent::*"
    )  # Вкладка «Соусы»
    toppings_btn = (
        By.XPATH,
        "//span[normalize-space()='Начинки']/parent::*"
    )  # Вкладка «Начинки»
    place_order_button = (
        By.XPATH,
        "//button[normalize-space()='Оформить заказ']"
    )  # Кнопка оформления заказа после входа
    bun = (
        By.XPATH,
        "//h2[normalize-space()='Булки']"
    )  # Заголовок раздела «Булки»
    sauces = (
        By.XPATH,
        "//h2[normalize-space()='Соусы']"
    )  # Заголовок раздела «Соусы»
    topping = (
        By.XPATH,
        "//h2[normalize-space()='Начинки']"
    )  # Заголовок раздела «Начинки»


class AuthPageLocators:
    """Локаторы формы авторизации."""

    email_input = (
        By.XPATH,
        "//label[normalize-space()='Email']/following-sibling::input"
    )  # Поле Email
    password_input = (
        By.XPATH,
        "//label[normalize-space()='Пароль']/following-sibling::input"
    )  # Поле «Пароль»
    login_account_btn = (
        By.XPATH,
        "//button[normalize-space()='Войти']"
    )  # Кнопка «Войти»
    registration_btn = (
        By.XPATH,
        "//a[normalize-space()='Зарегистрироваться']"
    )  # Ссылка «Зарегистрироваться»
    recover_btn = (
        By.XPATH,
        "//a[normalize-space()='Восстановить пароль']"
    )  # Ссылка «Восстановить пароль»


class RegistrationPageLocators:
    """Локаторы формы регистрации."""

    name_input = (
        By.XPATH,
        "//label[normalize-space()='Имя']/following-sibling::input"
    )  # Поле «Имя»
    email_input = (
        By.XPATH,
        "//label[normalize-space()='Email']/following-sibling::input"
    )  # Поле Email
    password_input = (
        By.XPATH,
        "//label[normalize-space()='Пароль']/following-sibling::input"
    )  # Поле «Пароль»
    registration_btn = (
        By.XPATH,
        "//button[normalize-space()='Зарегистрироваться']"
    )  # Кнопка «Зарегистрироваться»
    login_account_btn = (
        By.XPATH,
        "//a[normalize-space()='Войти']"
    )  # Ссылка «Войти»
    error_message_incorrect_password = (
        By.XPATH,
        "//*[normalize-space()='Некорректный пароль']"
    )  # Ошибка для пароля короче шести символов


class RecoverPageLocators:
    """Локаторы формы восстановления пароля."""

    login_account_btn = (
        By.XPATH,
        "//a[normalize-space()='Войти']"
    )  # Ссылка «Войти»


class PersonalAreaLocators:
    """Локаторы личного кабинета."""

    profile_btn = (
        By.XPATH,
        "//a[normalize-space()='Профиль']"
    )  # Ссылка «Профиль»
    exit_btn = (
        By.XPATH,
        "//button[normalize-space()='Выход' or normalize-space()='Выйти']"
    )  # Кнопка выхода
    constructor_btn = (
        MainPageLocators.constructor_btn
    )  # Кнопка «Конструктор»
    logo_btn = MainPageLocators.logo_btn  # Логотип Stellar Burgers
