import allure
from .base_page import BasePage
from locators import RegisterPageLocators


class RegisterPage(BasePage):
    
    @allure.step("Ввести имя: {name}")
    def enter_name(self, name):
        name_input = self.find_element(RegisterPageLocators.NAME_INPUT)
        name_input.clear()
        name_input.send_keys(name)
    
    @allure.step("Ввести email: {email}")
    def enter_email(self, email):
        email_input = self.find_element(RegisterPageLocators.EMAIL_INPUT)
        email_input.clear()
        email_input.send_keys(email)
    
    @allure.step("Ввести пароль: {password}")
    def enter_password(self, password):
        password_input = self.find_element(RegisterPageLocators.PASSWORD_INPUT)
        password_input.clear()
        password_input.send_keys(password)
    
    @allure.step("Нажать кнопку 'Зарегистрироваться'")
    def click_register_button(self):
        self.click_element(RegisterPageLocators.REGISTER_BUTTON)
    
    @allure.step("Зарегистрироваться с именем: {name}, email: {email}, паролем: {password}")
    def register(self, name, email, password):
        self.enter_name(name)
        self.enter_email(email)
        self.enter_password(password)
        self.click_register_button()
    
    @allure.step("Получить текст ошибки")
    def get_error_message(self):
        try:
            return self.find_element(RegisterPageLocators.ERROR_MESSAGE, time=5).text
        except:
            return None
    
    @allure.step("Нажать 'Войти'")
    def click_login_link(self):
        self.click_element(RegisterPageLocators.LOGIN_LINK)