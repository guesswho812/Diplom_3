import pytest
import allure
from pages.main_page import MainPage


class TestMainPage:
    
    @allure.title("Переход по клику на Конструктор")
    def test_click_constructor(self, driver):
        page = MainPage(driver)
        
        with allure.step("Открываем главную страницу"):
            page.go_to_site()
        
        with allure.step("Кликаем на кнопку Конструктор"):
            page.click_constructor()
        
        with allure.step("Проверяем что остались на главной странице"):
            current_url = page.get_current_url()
            assert "stellarburgers" in current_url
    
    @allure.title("Переход по клику на Ленту заказов")  
    def test_click_order_feed(self, driver):
        page = MainPage(driver)
        
        with allure.step("Открываем главную страницу"):
            page.go_to_site()
        
        with allure.step("Кликаем на кнопку Лента заказов"):
            page.click_order_feed()
        
        with allure.step("Проверяем переход на страницу ленты заказов"):
            current_url = page.get_current_url()
            assert "feed" in current_url
    
    @allure.title("Открытие модального окна ингредиента")
    def test_ingredient_modal_opens(self, driver):
        page = MainPage(driver)
        
        with allure.step("Открываем главную страницу"):
            page.go_to_site()
        
        with allure.step("Кликаем на ингредиент"):
            page.click_ingredient()
        
        with allure.step("Проверяем что модальное окно открылось"):
            assert page.is_ingredient_modal_visible()
    
    @allure.title("Закрытие модального окна ингредиента")
    def test_ingredient_modal_closes(self, driver):
        page = MainPage(driver)
        
        with allure.step("Открываем главную страницу"):
            page.go_to_site()
        
        with allure.step("Открываем модальное окно"):
            page.click_ingredient()
            assert page.is_ingredient_modal_visible()
        
        with allure.step("Закрываем модальное окно"):
            page.close_ingredient_modal()
        
        with allure.step("Проверяем что модальное окно закрылось"):
            assert page.is_ingredient_modal_closed()
    
    @allure.title("Увеличение счетчика ингредиента")
    def test_ingredient_counter_increases(self, driver):
        page = MainPage(driver)
        
        with allure.step("Открываем главную страницу"):
            page.go_to_site()
        
        with allure.step("Получаем начальное значение счетчика"):
            initial_count = page.get_ingredient_counter_value()
        
        with allure.step("Добавляем ингредиент в конструктор"):
            page.drag_ingredient_to_constructor()
        
        with allure.step("Получаем новое значение счетчика"):
            new_count = page.get_ingredient_counter_value()
        
        with allure.step("Проверяем что счетчик увеличился"):
            assert new_count > initial_count, f"Счетчик не увеличился: было {initial_count}, стало {new_count}"