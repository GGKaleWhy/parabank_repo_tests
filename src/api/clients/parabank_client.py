import allure
from requests import Response

from src.api.base_client import BaseApiClient


class ParaBankApiClient(BaseApiClient):
    """
    Wraps the ParaBank REST API (services/bank/...).
    Docs: https://parabank.parasoft.com/parabank/services/bank
    """

    def __init__(self, base_url: str, username: str, password: str) -> None:
        super().__init__(base_url, auth=(username, password))

    # ── accounts ─────────────────────────────────────────────────────────────

    @allure.step("Get accounts for customer {customer_id}")
    def get_accounts(self, customer_id: int) -> Response:
        return self.get(f"/customers/{customer_id}/accounts")

    @allure.step("Get account {account_id}")
    def get_account(self, account_id: int) -> Response:
        return self.get(f"/accounts/{account_id}")

    @allure.step("Open new account type={account_type} from={from_account_id}")
    def open_account(self, customer_id: int, account_type: int, from_account_id: int) -> Response:
        return self.post(
            "/createAccount",
            params={
                "customerId": customer_id,
                "newAccountType": account_type,
                "fromAccountId": from_account_id,
            },
        )

    # ── transactions ──────────────────────────────────────────────────────────

    @allure.step("Get transactions for account {account_id}")
    def get_transactions(self, account_id: int) -> Response:
        return self.get(f"/accounts/{account_id}/transactions")

    @allure.step("Transfer ${amount} from {from_id} to {to_id}")
    def transfer(self, from_id: int, to_id: int, amount: float) -> Response:
        return self.post(
            "/transfer",
            params={"fromAccountId": from_id, "toAccountId": to_id, "amount": amount},
        )

    # ── customers ─────────────────────────────────────────────────────────────

    @allure.step("Get customer {customer_id}")
    def get_customer(self, customer_id: int) -> Response:
        return self.get(f"/customers/{customer_id}")

    # ── loans ─────────────────────────────────────────────────────────────────

    @allure.step("Request loan amount={amount} downPayment={down_payment}")
    def request_loan(
        self, customer_id: int, amount: float, down_payment: float, from_account_id: int
    ) -> Response:
        return self.post(
            "/requestLoan",
            params={
                "customerId": customer_id,
                "amount": amount,
                "downPayment": down_payment,
                "fromAccountId": from_account_id,
            },
        )

    # ── bill pay ──────────────────────────────────────────────────────────────

    @allure.step("Pay bill to '{payee_name}' amount=${amount}")
    def pay_bill(self, account_id: int, amount: float, payee: dict) -> Response:
        return self.post(
            "/billpay",
            params={"accountId": account_id, "amount": amount},
            json=payee,
        )
