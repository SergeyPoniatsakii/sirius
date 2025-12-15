from selenium.webdriver.common.by import By

class SubPageLocators:

    # Лого страницы подтверждения
    subm_logo = (By.XPATH, "//img[@src='/v251204.0/assets/img/prof-registration.png']")

    # Мы отправили письмо
    letter_sent = (By.XPATH, "//div[contains(text(), 'Мы отправили письмо')]")

    # Кнопка Назад
    go_back_btn = (By.XPATH, "//button[.//span[text()='Назад']]")
