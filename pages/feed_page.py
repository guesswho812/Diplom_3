from .base_page import BasePage
from locators import FeedPageLocators


class FeedPage(BasePage):
    def get_total_orders_count(self):
        return int(self.find_element(FeedPageLocators.TOTAL_ORDERS_COUNT).text)
    
    def get_today_orders_count(self):
        return int(self.find_element(FeedPageLocators.TODAY_ORDERS_COUNT).text)
    
    def get_orders_in_progress_count(self):
        return len(self.find_elements(FeedPageLocators.ORDERS_IN_PROGRESS))