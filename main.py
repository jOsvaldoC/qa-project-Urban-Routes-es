# main.py

import data
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

# Importamos las clases y funciones de nuestros nuevos archivos
from pages import UrbanRoutesPage
from helpers import retrieve_phone_code


class TestUrbanRoutes:
    driver = None

    def setup_method(self):
        options = Options()
        options.set_capability("goog:loggingPrefs", {'performance': 'ALL'})
        self.driver = webdriver.Chrome(options=options)
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)

        self.driver.get(data.urban_routes_url)
        self.routes_page = UrbanRoutesPage(self.driver)
        self.routes_page.set_route(data.address_from, data.address_to)

    def test_set_route(self):
        assert self.routes_page.get_from() == data.address_from
        assert self.routes_page.get_to() == data.address_to

    def test_select_comfort_tariff(self):
        self.routes_page.click_ask_for_taxi()
        self.routes_page.select_comfort_tariff()
        assert "active" in self.routes_page.get_comfort_tariff_class()

    def test_fill_phone_number(self):
        self.routes_page.click_ask_for_taxi()
        self.routes_page.click_phone_field()
        self.routes_page.set_phone_number(data.phone_number)
        self.routes_page.click_next_phone()

        sms_code = retrieve_phone_code(self.driver)
        self.routes_page.set_sms_code(sms_code)
        self.routes_page.click_confirm_phone()

        assert data.phone_number in self.routes_page.get_displayed_phone_number()

    def test_add_credit_card(self):
        self.routes_page.click_ask_for_taxi()
        self.routes_page.click_payment_method()
        self.routes_page.click_add_card()
        self.routes_page.set_card_number(data.card_number)
        self.routes_page.set_card_code(data.card_code)
        self.routes_page.click_link_card()
        self.routes_page.click_close_payment_modal()

        assert self.routes_page.get_selected_payment_method() == "Tarjeta"

    def test_write_message_for_driver(self):
        self.routes_page.click_ask_for_taxi()
        self.routes_page.set_message_for_driver(data.message_for_driver)
        assert self.routes_page.get_message_for_driver() == data.message_for_driver

    def test_order_blanket_and_tissues(self):
        self.routes_page.click_ask_for_taxi()
        self.routes_page.select_comfort_tariff()
        self.routes_page.click_blanket_and_tissues()
        assert self.routes_page.is_blanket_and_tissues_selected()

    def test_order_2_ice_creams(self):
        self.routes_page.click_ask_for_taxi()
        self.routes_page.select_comfort_tariff()
        self.routes_page.add_ice_creams(2)
        assert self.routes_page.get_ice_cream_count() == '2'

    def test_book_taxi_and_wait_for_driver(self):
        self.routes_page.click_ask_for_taxi()

        self.routes_page.click_phone_field()
        self.routes_page.set_phone_number(data.phone_number)
        self.routes_page.click_next_phone()
        sms_code = retrieve_phone_code(self.driver)
        self.routes_page.set_sms_code(sms_code)
        self.routes_page.click_confirm_phone()

        self.routes_page.click_payment_method()
        self.routes_page.click_add_card()
        self.routes_page.set_card_number(data.card_number)
        self.routes_page.set_card_code(data.card_code)
        self.routes_page.click_link_card()
        self.routes_page.click_close_payment_modal()

        self.routes_page.click_book_taxi()

        driver_status_text = self.routes_page.wait_for_driver_assignment()
        assert "min" in driver_status_text

    def teardown_method(self):
        self.driver.quit()