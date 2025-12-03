from selenium.webdriver.common.by import By


class MainPageLocators:
    # Верхнее меню
    CONSTRUCTOR_BUTTON = (By.XPATH, "//a[contains(@class, 'AppHeader_header__link') and .//p[text()='Конструктор']]")
    ORDER_FEED_BUTTON = (By.XPATH, "//a[contains(@class, 'AppHeader_header__link') and .//p[text()='Лента Заказов']]")
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")
    
    # Ингредиенты (универсальные локаторы)
    INGREDIENT = (By.XPATH, "(//a[contains(@href, '/ingredient/')])[1]")
    INGREDIENT_COUNTER = (By.XPATH, "(//a[contains(@href, '/ingredient/')]//p[contains(@class, 'counter')])[1]")
    CONSTRUCTOR_DROP_AREA = (By.XPATH, "//section[contains(@class, 'BurgerConstructor')]")
    
    # Модальное окно
    INGREDIENT_MODAL = (By.XPATH, "//section[contains(@class, 'Modal_modal')]")
    MODAL_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')]")
    MODAL_OVERLAY = (By.XPATH, "//div[contains(@class, 'Modal_modal_overlay')]")


class FeedPageLocators:
    TOTAL_ORDERS_COUNT = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")
    TODAY_ORDERS_COUNT = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")
    ORDERS_IN_PROGRESS = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderList') or contains(@class, 'orderList')]//li[contains(@class, 'OrderFeed_inProgress') or contains(@class, 'inProgress')]")


class LoginPageLocators:
    EMAIL_INPUT = (By.XPATH, "//input[@name='name']")
    PASSWORD_INPUT = (By.XPATH, "//input[@name='Пароль']")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")


class OrderPageLocators:
    ORDER_BUTTON = (By.XPATH, "//button[contains(text(), 'Оформить заказ')]")
    ORDER_SUCCESS_MODAL = (By.XPATH, "//div[contains(@class, 'Modal_modal')]//p[contains(@class, 'digits-large')]")
    ORDER_MODAL_CLOSE = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')]")


class RegisterPageLocators:
    NAME_INPUT = (By.XPATH, "//fieldset[1]//input[@type='text']")
    EMAIL_INPUT = (By.XPATH, "//fieldset[2]//input[@type='text']")
    PASSWORD_INPUT = (By.XPATH, "//input[@type='password']")
    REGISTER_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")
    ERROR_MESSAGE = (By.XPATH, "//p[contains(@class, 'input__error')]")
    LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")
    REGISTER_LINK = (By.XPATH, "//a[text()='Зарегистрироваться']")