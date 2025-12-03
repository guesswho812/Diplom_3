import allure
from selenium.webdriver.common.by import By
from .base_page import BasePage
from locators import MainPageLocators, OrderPageLocators
from selenium.webdriver import ActionChains


class OrderPage(BasePage):
    
    @allure.step("Добавить ингредиент в конструктор")
    def add_ingredient_to_constructor(self):
        ingredient = self.find_element(MainPageLocators.INGREDIENT)
        constructor = self.find_element(MainPageLocators.CONSTRUCTOR_DROP_AREA)
        action = ActionChains(self.driver)
        action.drag_and_drop(ingredient, constructor).perform()
    
    @allure.step("Нажать кнопку 'Оформить заказ'")
    def click_order_button(self):
        self.click_element(OrderPageLocators.ORDER_BUTTON)
    
    @allure.step("Проверить, что заказ оформлен")
    def is_order_created(self):
        try:
            return self.find_element(OrderPageLocators.ORDER_SUCCESS_MODAL, time=10).is_displayed()
        except:
            return False
    
    @allure.step("Получить номер созданного заказа")
    def get_order_number(self):
        try:
            element = self.find_element(OrderPageLocators.ORDER_SUCCESS_MODAL, time=5)
            return element.text
        except:
            return None
    
    @allure.step("Закрыть модальное окно заказа")
    def close_order_modal(self):
        self.click_element(OrderPageLocators.ORDER_MODAL_CLOSE)