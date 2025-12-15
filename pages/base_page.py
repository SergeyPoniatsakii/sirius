from selenium.webdriver.support import expected_conditions as EC
import allure
from selenium.webdriver.support.wait import WebDriverWait
from locators.main_page_locators import MainPageLocators

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step('Ожидание загрузки главной страницы')
    def wait_main_page(self):
        WebDriverWait(self.driver, 20).until(EC.visibility_of_element_located(MainPageLocators.main_logo))

    @allure.step('Ввод значения в поле')
    def key_to_input(self, locator, key):
        self.driver.find_element(*locator).send_keys(key)

    @allure.step('Скролл до элемента')
    def scroll_to_element(self, locator):
        element = self.driver.find_element(*locator)
        self.driver.execute_script('arguments[0].scrollIntoView();', element)

    @allure.step('Ожидание загрузки элемента')
    def wait_load_element(self,locator):
        WebDriverWait(self.driver, 20).until(EC.visibility_of_element_located(locator))

    @allure.step('Кликнуть на элемент')
    def click_on_element(self, locator):
        self.driver.find_element(*locator).click()

    @allure.step('Проверить отображение элемента')
    def element_is_displaying(self, locator):
        return self.driver.find_element(*locator).is_displayed()

    @allure.step('Получить текст элемента')
    def get_text_from_element(self, locator):
        return self.driver.find_element(*locator).text

    @allure.step('Проверяет, что элемент кликабелен')
    def is_element_clickable(driver, locator, timeout=10):
        try:
            element = WebDriverWait(driver, timeout).until(
                EC.element_to_be_clickable(locator)
            )
            return True
        except:
            return False
