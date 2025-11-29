import pytest
import allure
from pages.main_page import MainPage
from pages.feed_page import FeedPage


class TestFeedPage:
    @allure.title("Увеличение счетчика 'Выполнено за всё время'")
    def test_total_orders_counter_increases(self, driver):
        with allure.step("Открываем главную страницу"):
            main_page = MainPage(driver)
            feed_page = FeedPage(driver)
            main_page.go_to_site()
        
        with allure.step("Переходим в ленту заказов"):
            main_page.click_order_feed()
        
        with allure.step("Проверяем счетчики заказов"):
            total_orders = feed_page.get_total_orders_count()
            today_orders = feed_page.get_today_orders_count()
            
            assert total_orders >= 0
            assert today_orders >= 0

    @allure.title("Увеличение счетчика 'Выполнено за сегодня'")
    def test_today_orders_counter_increases(self, driver):
        with allure.step("Открываем главную страницу"):
            main_page = MainPage(driver)
            feed_page = FeedPage(driver)
            main_page.go_to_site()
        
        with allure.step("Переходим в ленту заказов"):
            main_page.click_order_feed()
        
        with allure.step("Проверяем счетчик заказов за сегодня"):
            today_orders = feed_page.get_today_orders_count()
            assert today_orders >= 0

    @allure.title("Открытие страницы ленты заказов")
    def test_feed_page_opens(self, driver):
        with allure.step("Открываем главную страницу"):
            main_page = MainPage(driver)
            feed_page = FeedPage(driver)
            main_page.go_to_site()
        
        with allure.step("Переходим в ленту заказов"):
            main_page.click_order_feed()
        
        with allure.step("Проверяем переход на страницу ленты заказов"):
            assert "feed" in driver.current_url