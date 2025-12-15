import pytest
from selenium import webdriver
from data.urls import Urls
from pages.main_page import MainPage
from data import reg_data

@pytest.fixture()
def driver():
    driver = webdriver.Firefox()
    driver.maximize_window()
    driver.get(Urls.main_page_url)
    yield driver
    driver.quit()

@pytest.fixture
def pre_registered_user(driver):
    main_page = MainPage(driver)
    test_data = reg_data.test_data_set.copy()
    email = test_data["email"]
    main_page.participant_data_input(test_data)
    main_page.main_olymp_sw_on()
    main_page.correct_data_check_click()
    main_page.agreement_check_click()
    main_page.rules_check_click()
    main_page.go_to_testing_btn_click()
    main_page.wait_subm_page()
    main_page.go_back_btn_click()
    driver.refresh()
    main_page.wait_main_page()
    return email