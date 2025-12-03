import pytest
import allure
from pages.main_page import MainPage
from pages.feed_page import FeedPage


class TestFeedPage:
    
    @allure.title("Переход по клику на раздел 'Лента заказов'")
    def test_click_order_feed_from_main_page(self, driver):
        """Атомарный тест: проверка перехода в ленту заказов"""
        main_page = MainPage(driver)
        
        with allure.step("Открываем главную страницу"):
            main_page.go_to_site()
        
        with allure.step("Кликаем на раздел 'Лента заказов'"):
            main_page.click_order_feed()
        
        with allure.step("Проверяем переход на страницу ленты заказов"):
            current_url = main_page.get_current_url()
            assert "feed" in current_url, f"Ожидалось 'feed' в URL, получили: {current_url}"
    
    @allure.title("Проверка счетчика 'Выполнено за всё время'")
    def test_total_orders_counter_displayed(self, driver):
        """Атомарный тест: проверка только одного счетчика"""
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)
        
        with allure.step("Открываем главную страницу"):
            main_page.go_to_site()
        
        with allure.step("Переходим в ленту заказов"):
            main_page.click_order_feed()
        
        with allure.step("Проверяем счетчик 'Выполнено за всё время'"):
            total_orders = feed_page.get_total_orders_count()
            assert isinstance(total_orders, int), f"Счетчик должен быть числом, получили: {type(total_orders)}"
            assert total_orders >= 0, f"Счетчик не может быть отрицательным: {total_orders}"
    
    @allure.title("Проверка счетчика 'Выполнено за сегодня'")
    def test_today_orders_counter_displayed(self, driver):
        """Атомарный тест: проверка только одного счетчика"""
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)
        
        with allure.step("Открываем главную страницу"):
            main_page.go_to_site()
        
        with allure.step("Переходим в ленту заказов"):
            main_page.click_order_feed()
        
        with allure.step("Проверяем счетчик 'Выполнено за сегодня'"):
            today_orders = feed_page.get_today_orders_count()
            assert isinstance(today_orders, int), f"Счетчик должен быть числом, получили: {type(today_orders)}"
            assert today_orders >= 0, f"Счетчик не может быть отрицательным: {today_orders}"
    
    @allure.title("Проверка наличия секции 'В работе'")
    def test_orders_in_progress_section(self, driver):
        """Атомарный тест: проверка секции 'В работе'"""
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)
        
        with allure.step("Открываем главную страницу"):
            main_page.go_to_site()
        
        with allure.step("Переходим в ленту заказов"):
            main_page.click_order_feed()
        
        with allure.step("Проверяем наличие секции 'В работе'"):
            orders_in_progress_count = feed_page.get_orders_in_progress_count()
            
            assert isinstance(orders_in_progress_count, int), f"Количество должно быть числом, получили: {type(orders_in_progress_count)}"
            assert orders_in_progress_count >= 0, f"Количество не может быть отрицательным: {orders_in_progress_count}"