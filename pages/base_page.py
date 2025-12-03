import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.keys import Keys
from urls import BASE_URL


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.base_url = BASE_URL

    @allure.step("Открыть сайт")
    def go_to_site(self):
        return self.driver.get(self.base_url)

    @allure.step("Найти элемент {locator}")
    def find_element(self, locator, time=10):
        return WebDriverWait(self.driver, time).until(
            EC.presence_of_element_located(locator),
            message=f"Can't find element by locator {locator}"
        )

    @allure.step("Найти элементы {locator}")
    def find_elements(self, locator, time=10):
        return WebDriverWait(self.driver, time).until(
            EC.presence_of_all_elements_located(locator),
            message=f"Can't find elements by locator {locator}"
        )

    @allure.step("Кликнуть на элемент {locator}")
    def click_element(self, locator):
        element = self.find_element(locator)
        try:
            element.click()
        except:
            WebDriverWait(self.driver, 5).until(
                EC.element_to_be_clickable(locator)
            ).click()

    @allure.step("Дождаться URL {expected_url}")
    def wait_for_url(self, expected_url, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            EC.url_to_be(expected_url),
            message=f"Expected URL '{expected_url}' did not appear"
        )
    
    @allure.step("Отправить клавишу ESC")
    def send_escape_key(self):
        from selenium.webdriver.common.action_chains import ActionChains
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
    
    @allure.step("Выполнить JavaScript: {script}")
    def execute_script(self, script, *args):
        return self.driver.execute_script(script, *args)

    @allure.step("Получить имя браузера")
    def get_browser_name(self):
        return self.driver.name

    @allure.step("Получить текущий URL")
    def get_current_url(self):
        return self.driver.current_url