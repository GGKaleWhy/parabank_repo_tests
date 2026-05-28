import pytest
import allure

from config.settings import config
from src.ui.pages.login_page import LoginPage
from src.ui.pages.home_page import HomePage


@pytest.fixture(scope="function")
def login_page(driver) -> LoginPage:
    return LoginPage(driver)


@pytest.fixture(scope="function")
def home_page(driver) -> HomePage:
    return HomePage(driver)


@pytest.fixture(scope="function")
def authenticated_driver(driver):
    """Provides a driver with an active session (pre-logged-in)."""
    page = LoginPage(driver)
    page.open()
    page.login(username="john", password="demo")
    yield driver
