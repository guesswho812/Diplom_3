from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from .base_page import BasePage
from locators import MainPageLocators
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class MainPage(BasePage):
    def close_modal_if_present(self):
        """Закрываем модальное окно если оно открыто"""
        try:
            if self.is_ingredient_modal_visible():
                try:
                    self.close_ingredient_modal()
                except:
                    try:
                        overlay = self.find_element((By.XPATH, "//div[contains(@class, 'Modal_modal_overlay')]"), time=2)
                        overlay.click()
                    except:
                        self.driver.find_element(By.TAG_NAME, 'body').send_keys(Keys.ESCAPE)
                
                
                WebDriverWait(self.driver, 5).until(
                    EC.invisibility_of_element_located(MainPageLocators.INGREDIENT_MODAL)
                )
        except:
            pass
    
    def click_constructor(self):
        if self.driver.name == "firefox":
            element = self.find_element(MainPageLocators.CONSTRUCTOR_BUTTON)
            self.driver.execute_script("arguments[0].click();", element)
        else:
            self.click_element(MainPageLocators.CONSTRUCTOR_BUTTON)
    
    def click_order_feed(self):
        if self.driver.name == "firefox":
            element = self.find_element(MainPageLocators.ORDER_FEED_BUTTON)
            self.driver.execute_script("arguments[0].click();", element)
        else:
            self.click_element(MainPageLocators.ORDER_FEED_BUTTON)
    
    def click_ingredient(self):
        if self.driver.name == "firefox":
            element = self.find_element(MainPageLocators.INGREDIENT)
            self.driver.execute_script("arguments[0].click();", element)
        else:
            self.click_element(MainPageLocators.INGREDIENT)
    
    def is_ingredient_modal_visible(self):
        try:
            return self.find_element(MainPageLocators.INGREDIENT_MODAL, time=5).is_displayed()
        except TimeoutException:
            return False
    
    def close_ingredient_modal(self):
        self.click_element(MainPageLocators.MODAL_CLOSE_BUTTON)
    
    def is_ingredient_modal_closed(self):
        try:
            WebDriverWait(self.driver, 3).until(
                EC.invisibility_of_element_located(MainPageLocators.INGREDIENT_MODAL)
            )
            return True
        except TimeoutException:
            return False
    
    def get_ingredient_counter_value(self):
        try:
            counter = self.find_element(MainPageLocators.INGREDIENT_COUNTER, time=2)
            return int(counter.text)
        except:
            return 0
    
    def drag_ingredient_to_constructor(self):
        ingredient = self.find_element(MainPageLocators.INGREDIENT)
        constructor = self.find_element(MainPageLocators.CONSTRUCTOR_DROP_AREA)
        action = ActionChains(self.driver)
        action.click_and_hold(ingredient).move_to_element(constructor).release().perform()