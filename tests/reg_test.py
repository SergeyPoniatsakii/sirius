import allure
from pages.main_page import MainPage
from data import reg_data
from datetime import datetime
import pytest

class TestOlympReg():

    @allure.title("Позитивный тест: Открылась страница подтверждения отправки письма при заполнении всех обязательных "
                  "полей по клику на Перейти к тестированию")
    @allure.description("Позитивный E2E-тест успешной регистрации")
    def test_confirmation_page_opened(self, driver):
        main_page = MainPage(driver)
        main_page.perform_registration(reg_data.test_data_set)
        sent = main_page.email_was_sent()
        assert sent, f"Страница подтверждения отправки письма не открылась"

    @allure.title("Позитивный тест: Открылась страница подтверждения отправки письма"
                  "на странице подтверждения регистрации отображается введенный email")
    @allure.description("Проверка, что на странице подтверждения регистрации корректно отображается email, "
                        "указанный при заполнении формы")
    def test_displayed_email_correct(self, driver):
        main_page = MainPage(driver)
        main_page.perform_registration(reg_data.test_data_set)
        exp_email = reg_data.test_data_set["email"]
        fact_email = main_page.email_address_sent()
        assert exp_email in fact_email,(f"На  странице подтверждения отправки письма отображается email "
                                           f"отличный, от введенного при регистрации")

    @allure.title("Негативные проверки валидации полей формы")
    @allure.description("Проверка, что система блокирует отправку формы при невалидных данных")
    @pytest.mark.parametrize("field_name, invalid_value, test_description", [
        ("email", "", "пустое поле Email"),
        ("vosh_login", "vosh-login", "неверный формат ВОШ-логина"),
    ])
    def test_field_validation_errors(self, driver, field_name, invalid_value, test_description):
        """Параметризованный тест валидации полей формы"""
        main_page = MainPage(driver)
        test_data = reg_data.test_data_set.copy()
        test_data[field_name] = invalid_value
        main_page.participant_data_input(test_data)
        main_page.ext_olymp_sw_on()
        main_page.correct_data_check_click()
        main_page.agreement_check_click()
        main_page.rules_check_click()
        is_clickable = main_page.go_to_testing_clickable()
        assert not is_clickable, f"Кнопка активна при {test_description}"

    @allure.title("Негативный тест: проверка защиты от дублирования уникальных полей")
    @allure.description("""
    Проверка, что система блокирует регистрацию при использовании уже занятых уникальных данных.
    Тестируются два сценария:
    1. Дублирование email
    2. Дублирование ВОШ-логина
    """)
    @pytest.mark.parametrize("field_to_duplicate, test_description", [
        ("email", "Дублирование email"),
        ("vosh_login", "Дублирование ВОШ-логина"),
    ])
    def test_duplicate_unique_fields_error(self, driver, pre_registered_user, field_to_duplicate, test_description):
        """Параметризованный тест проверки дублирования уникальных полей"""
        main_page = MainPage(driver)
        used_email = pre_registered_user
        duplicate_data = reg_data.test_data_set.copy()
        if field_to_duplicate == "email":
            duplicate_data["email"] = used_email
            duplicate_data["vosh_login"] = "v77.999.999"
        elif field_to_duplicate == "vosh_login":
            used_vosh = reg_data.test_data_set["vosh_login"]
            duplicate_data["vosh_login"] = used_vosh
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-3]
            new_email = f"new.user.{timestamp}@gmail.com"
            duplicate_data["email"] = new_email
        main_page.participant_data_input(duplicate_data)
        main_page.ext_olymp_sw_on()
        main_page.correct_data_check_click()
        main_page.agreement_check_click()
        main_page.rules_check_click()
        main_page.go_to_testing_btn_click()
        main_page.wait_subm_page()
        sent = main_page.email_was_sent()
        assert not sent, f"При дублировании {field_to_duplicate} система отправляет письмо"