from selenium.webdriver.common.by import By

class MainPageLocators:
    # Лого фонда
    main_logo = (By.XPATH, "//div[@class='login_page__gerb']")

    # Поле Фамилия
    last_name_field = (By.XPATH, "//div[contains(@class, 'test-locator-sf-lastName')]//input")

    # Поле Имя
    first_name_field = (By.XPATH, "//div[contains(@class, 'test-locator-sf-firstName')]//input")

    # Поле Отчество
    patronymic_field = (By.XPATH, "//div[contains(@class, 'test-locator-sf-patronymic')]//input")

    # Поле Дата рождения
    birth_date_field = (By.XPATH, "//div[contains(@class, 'test-locator-sf-birth-date')]//input")

    # Поле Электронная почта
    email_field = (By.XPATH, "//div[contains(@class, 'test-locator-sf-email')]//input")

    # Поле ВОШ-логин
    vosh_login_field = (By.XPATH, "//div[contains(@class, 'test-locator-sf-vosh-login-optional')]//input")

    # Поле Телефон
    phone_field = (By.XPATH, "//div[contains(@class, 'test-locator-sf-phone')]//input")

    # Поле СНИЛС
    snils_field = (By.XPATH, "//div[contains(@class, 'test-locator-sf-snils-opt')]//input")

    # Поле Профессия
    profession_field = (By.XPATH, "//div[contains(@class, 'test-locator-sf-profession')]//input")

    # Поле Страна
    school_country_field = (By.XPATH, "//div[contains(@class, 'test-locator-sf-school-country')]//select")

    # Поле Город
    school_city_field = (By.XPATH, "//div[contains(@class, 'test-locator-sf-school-city')]//input")

    # Поле Название организации
    school_organization_field = (By.XPATH, "//div[contains(@class, 'test-locator-sf-school-organization')]//input")

    # Поле Школа
    school_school_field = (By.XPATH, "//div[contains(@class, 'test-locator-sf-school-school')]//input")

    # Поле Класс
    school_grade_field = (By.XPATH, "//div[contains(@class, 'test-locator-sf-school-grade')]//input")

    # Радиобаттон Основная олимпиада
    main_olymp_sw = (By.XPATH, "//div[contains(@class, 'test-locator-sf-switch')]//span[text()='Основная олимпиада']")

    # Радиобаттон Дополнительная олимпиада
    ext_olymp_sw = (By.XPATH, "//div[contains(@class, 'test-locator-sf-switch')]//span[text()='Дополнительная олимпиада']")

    # Чекбокс Я подтверждаю правильность указанных данных
    correct_data_check = (By.XPATH, "//div[contains(@class, 'test-locator-sf-confirmation-of-veracity')]//input")

    # Чекбокс Даю согласие на обработку персональных данных
    agreement_check = (By.XPATH, "//div[contains(@class, 'test-locator-sf-users-agreement-and-personal-data')]//input")

    # Чекбокс Я прочитал правила проведения
    rules_check = (By.XPATH, "//div[contains(@class, 'test-locator-sf-familiarized-with-the-rules')]//input")

    # Кнопка Перейти к тестированию
    go_to_testing_btn = (By.XPATH, "//button[.//span[text()='Перейти к тестированию']]")




