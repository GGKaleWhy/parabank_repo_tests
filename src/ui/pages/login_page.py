import allure
from selenium.webdriver.common.by import By

from config.settings import config
from src.ui.base_page import BasePage


class LoginPage(BasePage):
    _URL = f"{config['base_url']}/index.htm"

    # locators
    _USERNAME = (By.NAME, "username")
    _PASSWORD = (By.NAME, "password")
    _LOGIN_BTN = (By.XPATH, "//input[@value='Log In']")
    _ERROR_MSG = (By.CLASS_NAME, "error")
    _CUSTOMER_LOGIN_PANEL = (By.XPATH, "//h2[text()='Customer Login']")

    @allure.step("Open Login page")
    def open(self, url: str | None = None) -> "LoginPage":
        super().open(url or self._URL)
        return self

    @allure.step("Login with username='{username}'")
    def login(self, username: str, password: str) -> None:
        self.type_text(self._USERNAME, username)
        self.type_text(self._PASSWORD, password)
        self.click(self._LOGIN_BTN)

    @property
    def error_message(self) -> str:
        if self.is_visible(self._ERROR_MSG, timeout=3):
            return self.get_text(self._ERROR_MSG)
        return ""

    @property
    def is_login_form_visible(self) -> bool:
        return self.is_visible(self._CUSTOMER_LOGIN_PANEL)
