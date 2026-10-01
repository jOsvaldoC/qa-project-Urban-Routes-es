# pages.py

from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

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

    def wait_for_driver_assignment(self):
        locator = (By.XPATH, "//div[contains(@class, 'order-header-title') and contains(., 'min')]")
        WebDriverWait(self.driver, 60).until(
            EC.visibility_of_element_located(locator)
        )
        return self.driver.find_element(*locator).text