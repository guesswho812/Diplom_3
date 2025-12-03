import allure
from .base_page import BasePage
from locators import FeedPageLocators


class FeedPage(BasePage):
    
    @allure.step("Получить общее количество выполненных заказов")
    def get_total_orders_count(self):
        try:
            count_text = self.find_element(FeedPageLocators.TOTAL_ORDERS_COUNT, time=10).text
            return int(count_text)
        except Exception as e:
            allure.attach(f"Ошибка при получении счетчика 'Выполнено за всё время': {str(e)}", 
                         name="total_orders_error", attachment_type=allure.attachment_type.TEXT)
            return 0
    
    @allure.step("Получить количество выполненных заказов за сегодня")
    def get_today_orders_count(self):
        try:
            count_text = self.find_element(FeedPageLocators.TODAY_ORDERS_COUNT, time=10).text
            return int(count_text)
        except Exception as e:
            allure.attach(f"Ошибка при получении счетчика 'Выполнено за сегодня': {str(e)}", 
                         name="today_orders_error", attachment_type=allure.attachment_type.TEXT)
            return 0
    
    @allure.step("Получить количество заказов в работе")
    def get_orders_in_progress_count(self):
        try:
            
            elements = self.find_elements(FeedPageLocators.ORDERS_IN_PROGRESS, time=5)
            return len(elements)
        except Exception as e:
            
            allure.attach(f"Заказы в работе не найдены или локатор устарел: {str(e)}", 
                         name="orders_in_progress_warning", attachment_type=allure.attachment_type.TEXT)
            return 0
    
    @allure.step("Получить элементы заказов в работе")
    def get_orders_in_progress_elements(self):
        try:
            return self.find_elements(FeedPageLocators.ORDERS_IN_PROGRESS, time=5)
        except:
            return []