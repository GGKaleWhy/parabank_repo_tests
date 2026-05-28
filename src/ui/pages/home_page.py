import allure
from selenium.webdriver.common.by import By

from src.ui.base_page import BasePage


class HomePage(BasePage):
    # locators
    _WELCOME_MSG = (By.XPATH, "//p[contains(@class,'smallText') and contains(text(),'Welcome')]")
    _ACCOUNT_OVERVIEW_LINK = (By.LINK_TEXT, "Accounts Overview")
    _LOGOUT_LINK = (By.LINK_TEXT, "Log Out")
    _OPEN_ACCOUNT_LINK = (By.LINK_TEXT, "Open New Account")
    _TRANSFER_FUNDS_LINK = (By.LINK_TEXT, "Transfer Funds")
    _BILL_PAY_LINK = (By.LINK_TEXT, "Bill Pay")
    _FIND_TRANSACTIONS_LINK = (By.LINK_TEXT, "Find Transactions")
    _UPDATE_INFO_LINK = (By.LINK_TEXT, "Update Contact Info")
    _REQUEST_LOAN_LINK = (By.LINK_TEXT, "Request Loan")

    @property
    def welcome_message(self) -> str:
        return self.get_text(self._WELCOME_MSG)

    @property
    def is_logged_in(self) -> bool:
        return self.is_visible(self._LOGOUT_LINK)

    @allure.step("Logout")
    def logout(self) -> None:
        self.click(self._LOGOUT_LINK)

    @allure.step("Go to Accounts Overview")
    def go_to_accounts_overview(self) -> None:
        self.click(self._ACCOUNT_OVERVIEW_LINK)

    @allure.step("Go to Transfer Funds")
    def go_to_transfer_funds(self) -> None:
        self.click(self._TRANSFER_FUNDS_LINK)
