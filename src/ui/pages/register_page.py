import allure
from selenium.webdriver.common.by import By

from config.settings import config
from src.ui.base_page import BasePage


class RegisterPage(BasePage):
    _URL = f"{config['base_url']}/register.htm"

    # locators
    _FIRST_NAME = (By.ID, "customer.firstName")
    _LAST_NAME = (By.ID, "customer.lastName")
    _ADDRESS = (By.ID, "customer.address.street")
    _CITY = (By.ID, "customer.address.city")
    _STATE = (By.ID, "customer.address.state")
    _ZIP_CODE = (By.ID, "customer.address.zipCode")
    _PHONE = (By.ID, "customer.phoneNumber")
    _SSN = (By.ID, "customer.ssn")
    _USERNAME = (By.ID, "customer.username")
    _PASSWORD = (By.ID, "customer.password")
    _CONFIRM_PASSWORD = (By.ID, "repeatedPassword")
    _REGISTER_BTN = (By.XPATH, "//input[@value='Register']")
    _SUCCESS_MSG = (By.XPATH, "//h1[contains(text(),'Welcome')]")
    _ERROR_MSG = (By.CLASS_NAME, "error")

    @allure.step("Open Register page")
    def open(self, url: str | None = None) -> "RegisterPage":
        super().open(url or self._URL)
        return self

    @allure.step("Register new user")
    def register(
        self,
        first_name: str,
        last_name: str,
        address: str,
        city: str,
        state: str,
        zip_code: str,
        phone: str,
        ssn: str,
        username: str,
        password: str,
    ) -> None:
        self.type_text(self._FIRST_NAME, first_name)
        self.type_text(self._LAST_NAME, last_name)
        self.type_text(self._ADDRESS, address)
        self.type_text(self._CITY, city)
        self.type_text(self._STATE, state)
        self.type_text(self._ZIP_CODE, zip_code)
        self.type_text(self._PHONE, phone)
        self.type_text(self._SSN, ssn)
        self.type_text(self._USERNAME, username)
        self.type_text(self._PASSWORD, password)
        self.type_text(self._CONFIRM_PASSWORD, password)
        self.click(self._REGISTER_BTN)

    @property
    def is_registered(self) -> bool:
        return self.is_visible(self._SUCCESS_MSG)

    @property
    def error_message(self) -> str:
        if self.is_visible(self._ERROR_MSG, timeout=3):
            return self.get_text(self._ERROR_MSG)
        return ""
