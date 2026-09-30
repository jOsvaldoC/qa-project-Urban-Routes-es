import data
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support import expected_conditions as EC


# no modificar
def retrieve_phone_code(driver) -> str:
    """Este código devuelve un número de confirmación de teléfono y lo devuelve como un string.
    Utilízalo cuando la aplicación espere el código de confirmación para pasarlo a tus pruebas.
    El código de confirmación del teléfono solo se puede obtener después de haberlo solicitado en la aplicación."""
    import json
    import time
    from selenium.common import WebDriverException

    code = None
    for i in range(10):
        try:
            logs = [log["message"] for log in driver.get_log('performance') if log.get("message")
                    and 'api/v1/number?number' in log.get("message")]
            for log in reversed(logs):
                message_data = json.loads(log)["message"]
                body = driver.execute_cdp_cmd('Network.getResponseBody',
                                              {'requestId': message_data["params"]["requestId"]})
                code = ''.join([x for x in body['body'] if x.isdigit()])
        except WebDriverException:
            time.sleep(1)
            continue

        if not code:
            raise Exception("No se encontró el código de confirmación del teléfono.\n"
                            "Utiliza 'retrieve_phone_code' solo después de haber solicitado el código en tu aplicación.")
        return code


class UrbanRoutesPage:
    """Localizadores"""
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')
    ask_for_taxi_button = (By.XPATH, "//button[contains(text(), 'Pedir un taxi')]")

    """Tarifa Comfort"""
    comfort_tariff = (By.XPATH, "//div[contains(text(), 'Comfort')]")

    """Teléfono"""
    phone_field_button = (By.CLASS_NAME, 'np-text')
    phone_input_field = (By.ID, 'phone')
    phone_next_button = (By.XPATH, "//button[contains(text(), 'Siguiente')]")
    sms_code_field = (By.ID, 'code')
    sms_confirm_button = (By.XPATH, "//button[contains(text(), 'Confirmar')]")
    phone_displayed_value = (By.CLASS_NAME, 'np-text')

    """Método de pago"""
    payment_method_button = (By.CLASS_NAME, 'pp-text')
    add_card_button = (By.XPATH, "//div[contains(text(), 'Agregar tarjeta')]")
    card_number_field = (By.ID, 'number')
    card_code_field = (By.XPATH, "//div[@class='card-code-input']//input[@id='code']")
    link_card_button = (By.XPATH, "//button[contains(text(), 'Agregar')]")
    close_payment_modal_button = (By.CSS_SELECTOR, ".payment-picker .close-button")
    selected_payment_method = (By.CLASS_NAME, 'pp-value-text')

    """Extras"""
    message_for_driver_field = (By.ID, 'comment')
    blanket_and_tissues_checkbox = (By.XPATH,
                                    "//div[contains(text(), 'Manta y pañuelos')]/following-sibling::div//span[@class='slider round']")
    blanket_and_tissues_input = (By.XPATH, "//div[contains(text(),'Manta y pañuelos')]/following-sibling::div//input")
    ice_cream_plus_button = (By.XPATH,
                             "//div[contains(text(), 'Helado')]/following-sibling::div//div[@class='counter-plus']")
    ice_cream_counter = (By.XPATH,
                         "//div[contains(text(), 'Helado')]/following-sibling::div//div[@class='counter-value']")

    """Solicitar y esperar taxi"""
    book_taxi_button = (By.CLASS_NAME, 'smart-button-secondary')
    driver_info_modal = (By.CSS_SELECTOR, '.order-header-title')

    def __init__(self, driver):
        self.driver = driver

    """Métodos de interacción"""

    def set_from(self, from_address):
        self.driver.find_element(*self.from_field).send_keys(from_address)

    def set_to(self, to_address):
        self.driver.find_element(*self.to_field).send_keys(to_address)

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property('value')

    def set_route(self, from_address, to_address):
        self.set_from(from_address)
        self.set_to(to_address)

    def click_ask_for_taxi(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.ask_for_taxi_button)
        ).click()

    def select_comfort_tariff(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.comfort_tariff)
        ).click()

    def get_comfort_tariff_class(self):
        comfort_element = self.driver.find_element(*self.comfort_tariff)
        return comfort_element.find_element(By.XPATH, "..").get_attribute("class")

    def click_phone_field(self):
        self.driver.find_element(*self.phone_field_button).click()

    def set_phone_number(self, phone_number):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(self.phone_input_field)
        ).send_keys(phone_number)

    def click_next_phone(self):
        self.driver.find_element(*self.phone_next_button).click()

    def set_sms_code(self, code):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(self.sms_code_field)
        ).send_keys(code)

    def click_confirm_phone(self):
        self.driver.find_element(*self.sms_confirm_button).click()

    def get_displayed_phone_number(self):
        return self.driver.find_element(*self.phone_displayed_value).text

    def click_payment_method(self):
        self.driver.find_element(*self.payment_method_button).click()

    def click_add_card(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.add_card_button)
        ).click()

    def set_card_number(self, card_number):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(self.card_number_field)
        ).send_keys(card_number)

    def set_card_code(self, card_code):
        cvv_input = self.driver.find_element(*self.card_code_field)
        cvv_input.send_keys(card_code)
        cvv_input.send_keys(Keys.TAB)

    def click_link_card(self):
        self.driver.find_element(*self.link_card_button).click()

    def click_close_payment_modal(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.close_payment_modal_button)
        ).click()

    def get_selected_payment_method(self):
        return self.driver.find_element(*self.selected_payment_method).text

    def set_message_for_driver(self, message):
        self.driver.find_element(*self.message_for_driver_field).send_keys(message)

    def get_message_for_driver(self):
        return self.driver.find_element(*self.message_for_driver_field).get_property('value')

    def click_blanket_and_tissues(self):
        self.driver.find_element(*self.blanket_and_tissues_checkbox).click()

    def is_blanket_and_tissues_selected(self):
        checkbox_input = self.driver.find_element(*self.blanket_and_tissues_input)
        return checkbox_input.is_selected()

    def add_ice_creams(self, count):
        for _ in range(count):
            self.driver.find_element(*self.ice_cream_plus_button).click()

    def get_ice_cream_count(self):
        return self.driver.find_element(*self.ice_cream_counter).text

    def click_book_taxi(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.book_taxi_button)
        ).click()
        self.driver.find_element(*self.book_taxi_button).click()

    def wait_for_driver_assignment(self):
        locator = (By.XPATH, "//div[contains(@class, 'order-header-title') and contains(., 'min')]")
        WebDriverWait(self.driver, 60).until(
            EC.visibility_of_element_located(locator)
        )
        return self.driver.find_element(*locator).text


class TestUrbanRoutes:
    driver = None

    @classmethod
    def setup_class(cls):
        options = Options()
        options.set_capability("goog:loggingPrefs", {'performance': 'ALL'})
        cls.driver = webdriver.Chrome(options=options)
        cls.driver.maximize_window()
        cls.driver.implicitly_wait(10)

    def setup_method(self):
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

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()