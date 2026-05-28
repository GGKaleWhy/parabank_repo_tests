import pytest
import allure

from src.ui.pages.login_page import LoginPage
from src.ui.pages.home_page import HomePage


@allure.feature("Authentication")
@allure.story("Login")
@pytest.mark.ui
@pytest.mark.smoke
class TestLogin:

    @allure.title("Successful login with valid credentials")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_valid_credentials(self, login_page: LoginPage, home_page: HomePage):
        login_page.open()
        login_page.login(username="john", password="demo")
        assert home_page.is_logged_in, "User should be logged in after valid credentials"

    @allure.title("Failed login with nonexistent user")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_nonexistent_user(self, login_page: LoginPage, home_page: HomePage):
        # ParaBank demo accepts any password for seeded accounts — use unknown username instead
        login_page.open()
        login_page.login(username="no_such_user_xyz_99999", password="wrongpass")
        assert not home_page.is_logged_in, "Unknown user must NOT be logged in"

    @allure.title("Failed login with empty credentials")
    @allure.severity(allure.severity_level.MINOR)
    def test_login_empty_credentials(self, login_page: LoginPage):
        login_page.open()
        login_page.login(username="", password="")
        assert login_page.is_login_form_visible or login_page.is_visible(login_page._ERROR_MSG)

    @allure.title("Logout after successful login")
    @allure.severity(allure.severity_level.NORMAL)
    def test_logout(self, authenticated_driver):
        home = HomePage(authenticated_driver)
        assert home.is_logged_in, "Should be logged in before logout"
        home.logout()
        login = LoginPage(authenticated_driver)
        assert login.is_login_form_visible, "Login form should appear after logout"
