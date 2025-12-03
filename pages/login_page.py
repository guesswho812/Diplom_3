import allure
from .base_page import BasePage
from locators import LoginPageLocators


class LoginPage(BasePage):
    
    @allure.step("Ввести email: {email}")
    def enter_email(self, email):
        email_input = self.find_element(LoginPageLocators.EMAIL_INPUT)
        email_input.clear()
        email_input.send_keys(email)
    
    @allure.step("Ввести пароль: {password}")
    def enter_password(self, password):
        password_input = self.find_element(LoginPageLocators.PASSWORD_INPUT)
        password_input.clear()
        password_input.send_keys(password)
    
    @allure.step("Нажать кнопку 'Войти'")
    def click_login_button(self):
        self.click_element(LoginPageLocators.LOGIN_BUTTON)
    
    @allure.step("Авторизоваться с email: {email} и паролем: {password}")
    def login(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.click_login_button()  