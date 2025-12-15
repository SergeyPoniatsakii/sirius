import allure
from locators.main_page_locators import MainPageLocators
from locators.subm_page_locators import SubPageLocators
from pages.base_page import BasePage

class MainPage(BasePage):

    @allure.step('Заполнить форму регистрации')
    def participant_data_input(self, participant):
        self.wait_main_page()
        self.key_to_input(MainPageLocators.last_name_field, participant["last_name"])
        self.key_to_input(MainPageLocators.first_name_field, participant["first_name"])
        self.key_to_input(MainPageLocators.patronymic_field, participant["patronymic"])
        self.key_to_input(MainPageLocators.birth_date_field, participant["birth_date"])
        self.key_to_input(MainPageLocators.email_field, participant["email"])
        self.key_to_input(MainPageLocators.vosh_login_field, participant["vosh_login"])
        self.key_to_input(MainPageLocators.phone_field, participant["phone"])
        self.key_to_input(MainPageLocators.snils_field, participant["snils"])
        self.scroll_to_element(MainPageLocators.profession_field)
        self.key_to_input(MainPageLocators.profession_field, participant["profession"])
        self.scroll_to_element(MainPageLocators.school_country_field)
        self.key_to_input(MainPageLocators.school_country_field, participant["school_country"])
        self.scroll_to_element(MainPageLocators.school_city_field)
        self.key_to_input(MainPageLocators.school_city_field, participant["school_city"])
        self.scroll_to_element(MainPageLocators.school_organization_field)
        self.key_to_input(MainPageLocators.school_organization_field, participant["school_organization"])
        self.scroll_to_element(MainPageLocators.school_school_field)
        self.key_to_input(MainPageLocators.school_school_field, participant["school_school"])
        self.scroll_to_element(MainPageLocators.school_grade_field)
        self.key_to_input(MainPageLocators.school_grade_field, participant["school_grade"])

    @allure.step('Выбрать Основная олимпиада')
    def main_olymp_sw_on(self):
        self.scroll_to_element(MainPageLocators.main_olymp_sw)
        self.click_on_element(MainPageLocators.main_olymp_sw)

    @allure.step('Выбрать Дополнительная олимпиада')
    def ext_olymp_sw_on(self):
        self.scroll_to_element(MainPageLocators.ext_olymp_sw)
        self.click_on_element(MainPageLocators.ext_olymp_sw)

    @allure.step('Отметить чекбокс Я подтверждаю правильность указанных данных')
    def correct_data_check_click(self):
        self.scroll_to_element(MainPageLocators.correct_data_check)
        self.click_on_element(MainPageLocators.correct_data_check)

    @allure.step('Отметить чекбокс Даю согласие на обработку персональных данных')
    def agreement_check_click(self):
        self.scroll_to_element(MainPageLocators.agreement_check)
        self.click_on_element(MainPageLocators.agreement_check)

    @allure.step('Отметить чекбокс Я прочитал правила проведения')
    def rules_check_click(self):
        self.scroll_to_element(MainPageLocators.rules_check)
        self.click_on_element(MainPageLocators.rules_check)

    @allure.step('Кликнуть кнопку Перейти к тестированию')
    def go_to_testing_btn_click(self):
        self.scroll_to_element(MainPageLocators.go_to_testing_btn)
        self.click_on_element(MainPageLocators.go_to_testing_btn)

    @allure.step('Ожидание загрузки страницы подтверждения')
    def wait_subm_page(self):
        self.wait_load_element(SubPageLocators.subm_logo)

    @allure.step('Выполняет стандартную последовательность регистрации')
    def perform_registration(main_page, test_data):
        main_page.participant_data_input(test_data)
        main_page.main_olymp_sw_on()
        main_page.correct_data_check_click()
        main_page.agreement_check_click()
        main_page.rules_check_click()
        main_page.go_to_testing_btn_click()
        main_page.wait_subm_page()

    @allure.step('Найти сообщение об отправке письма')
    def email_was_sent(self):
        return self.element_is_displaying(SubPageLocators.letter_sent)

    @allure.step('Найти email получателя')
    def email_address_sent(self):
        return self.get_text_from_element(SubPageLocators.letter_sent)

    @allure.step('Проверка кликабельности кнопки Перейти к тестированию')
    def go_to_testing_clickable(self):
        self.scroll_to_element(MainPageLocators.go_to_testing_btn)
        return self.is_element_clickable(MainPageLocators.go_to_testing_btn)

    @allure.step('Кликнуть кнопку Назад')
    def go_back_btn_click(self):
        self.scroll_to_element(SubPageLocators.go_back_btn)
        self.click_on_element(SubPageLocators.go_back_btn)
