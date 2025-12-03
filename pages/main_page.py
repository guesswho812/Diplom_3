import allure
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from .base_page import BasePage
from locators import MainPageLocators, OrderPageLocators
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class MainPage(BasePage):
    
    @allure.step("Закрыть модальное окно если оно открыто")
    def close_modal_if_present(self):
        """Закрываем модальное окно если оно открыто"""
        try:
            if self.is_ingredient_modal_visible():
                try:
                    self.close_ingredient_modal()
                except:
                    try:
                        overlay = self.find_element(MainPageLocators.MODAL_OVERLAY, time=2)
                        overlay.click()
                    except:
                        self.send_escape_key()
                
                WebDriverWait(self.driver, 5).until(
                    EC.invisibility_of_element_located(MainPageLocators.INGREDIENT_MODAL)
                )
        except:
            pass
    
    @allure.step("Кликнуть на 'Конструктор'")
    def click_constructor(self):
        if self.get_browser_name() == "firefox":
            element = self.find_element(MainPageLocators.CONSTRUCTOR_BUTTON)
            self.execute_script("arguments[0].click();", element)
        else:
            self.click_element(MainPageLocators.CONSTRUCTOR_BUTTON)
    
    @allure.step("Кликнуть на 'Лента заказов'")
    def click_order_feed(self):
        if self.get_browser_name() == "firefox":
            element = self.find_element(MainPageLocators.ORDER_FEED_BUTTON)
            self.execute_script("arguments[0].click();", element)
        else:
            self.click_element(MainPageLocators.ORDER_FEED_BUTTON)
    
    @allure.step("Кликнуть на ингредиент")
    def click_ingredient(self):
        if self.get_browser_name() == "firefox":
            element = self.find_element(MainPageLocators.INGREDIENT)
            self.execute_script("arguments[0].click();", element)
        else:
            self.click_element(MainPageLocators.INGREDIENT)
    
    @allure.step("Проверить видимость модального окна ингредиента")
    def is_ingredient_modal_visible(self):
        try:
            return self.find_element(MainPageLocators.INGREDIENT_MODAL, time=5).is_displayed()
        except TimeoutException:
            return False
    
    @allure.step("Закрыть модальное окно ингредиента")
    def close_ingredient_modal(self):
        self.click_element(MainPageLocators.MODAL_CLOSE_BUTTON)
    
    @allure.step("Проверить, что модальное окно закрыто")
    def is_ingredient_modal_closed(self):
        try:
            WebDriverWait(self.driver, 3).until(
                EC.invisibility_of_element_located(MainPageLocators.INGREDIENT_MODAL)
            )
            return True
        except TimeoutException:
            return False
    
    @allure.step("Получить значение счетчика ингредиента")
    def get_ingredient_counter_value(self):
        try:
            counter = self.find_element(MainPageLocators.INGREDIENT_COUNTER, time=2)
            return int(counter.text)
        except:
            return 0
    
    @allure.step("Перетащить ингредиент в конструктор")
    def drag_ingredient_to_constructor(self):
        ingredient = self.find_element(MainPageLocators.INGREDIENT)
        constructor = self.find_element(MainPageLocators.CONSTRUCTOR_DROP_AREA)
        action = ActionChains(self.driver)
        action.click_and_hold(ingredient).move_to_element(constructor).release().perform()
    
    @allure.step("Нажать кнопку 'Оформить заказ'")
    def click_make_order_button(self):
        self.click_element(OrderPageLocators.ORDER_BUTTON)
    
    @allure.step("Проверить успешное оформление заказа")
    def is_order_successful(self):
        try:
            return self.find_element(OrderPageLocators.ORDER_SUCCESS_MODAL, time=10).is_displayed()
        except:
            return False
    
    @allure.step("Получить номер заказа")
    def get_order_number(self):
        try:
            element = self.find_element(OrderPageLocators.ORDER_SUCCESS_MODAL, time=5)
            return element.text
        except:
            return None
    
    @allure.step("Закрыть модальное окно заказа")
    def close_order_modal(self):
        self.click_element(OrderPageLocators.ORDER_MODAL_CLOSE)
    
    @allure.step("Добавить булку в конструктор")
    def add_bun_to_constructor(self):
        """Добавляет булку (обязательный ингредиент для заказа)"""
        
        bun_locator = (By.XPATH, "//a[@href='/ingredient/61c0c5a71d1f82001bdaaa6d']")
        constructor = self.find_element(MainPageLocators.CONSTRUCTOR_DROP_AREA)
        
        try:
            bun = self.find_element(bun_locator, time=5)
            action = ActionChains(self.driver)
            action.drag_and_drop(bun, constructor).perform()
            return True
        except:
            allure.attach("Не удалось добавить булку", name="add_bun_error", 
                         attachment_type=allure.attachment_type.TEXT)
            return False
    
    @allure.step("Добавить соус в конструктор")
    def add_sauce_to_constructor(self):
        """Добавляет соус"""
        sauce_locator = (By.XPATH, "//a[@href='/ingredient/61c0c5a71d1f82001bdaaa72']")
        constructor = self.find_element(MainPageLocators.CONSTRUCTOR_DROP_AREA)
        
        try:
            sauce = self.find_element(sauce_locator, time=5)
            action = ActionChains(self.driver)
            action.drag_and_drop(sauce, constructor).perform()
            return True
        except:
            return False
    
    @allure.step("Создать полный заказ (булка + соус)")
    def create_full_order(self):
        """Создает заказ с двумя ингредиентами"""
        
        self.close_modal_if_present()
        
        
        self.add_bun_to_constructor()
        self.add_sauce_to_constructor()
        
        
        self.click_make_order_button()
        
        
        if self.is_order_successful():
            order_number = self.get_order_number()
            self.close_order_modal()
            return order_number
        return None
    
    @allure.step("Перейти на страницу регистрации")
    def go_to_register_page(self):
        """Переход на страницу регистрации через личный кабинет"""
        self.click_element(MainPageLocators.PERSONAL_ACCOUNT_BUTTON)
        
        register_link = (By.XPATH, "//a[text()='Зарегистрироваться']")
        self.click_element(register_link)