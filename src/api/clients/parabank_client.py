import allure
import logging
from requests import Response, Session

log = logging.getLogger(__name__)


class ParaBankApiClient:
    def __init__(self, base_url: str, username: str, password: str) -> None:
        self.session = Session()
        self.session.auth = (username, password)
        self.session.headers.update({"Accept": "application/json"})
        self._base_url = base_url.rstrip("/")

    def _url(self, path: str) -> str:
        return f"{self._base_url}/{path.lstrip('/')}"

    def _get(self, path: str, **kwargs) -> Response:
        response = self.session.get(self._url(path), **kwargs)
        if response.status_code >= 400:
            log.warning("[GET] %s → %s | %s", response.url, response.status_code, response.text[:300])
        return response

    def _post(self, path: str, **kwargs) -> Response:
        response = self.session.post(self._url(path), **kwargs)
        if response.status_code >= 400:
            log.warning("[POST] %s → %s | %s", response.url, response.status_code, response.text[:300])
        return response

    # ── accounts ─────────────────────────────────────────────────────────────

    @allure.step("Get accounts for customer {customer_id}")
    def get_accounts(self, customer_id: int) -> Response:
        return self._get(f"/customers/{customer_id}/accounts")

    @allure.step("Get account {account_id}")
    def get_account(self, account_id: int) -> Response:
        return self._get(f"/accounts/{account_id}")

    @allure.step("Open new account type={account_type} from={from_account_id}")
    def open_account(self, customer_id: int, account_type: int, from_account_id: int) -> Response:
        return self._post(
            "/createAccount",
            params={"customerId": customer_id, "newAccountType": account_type, "fromAccountId": from_account_id},
        )

    # ── transactions ──────────────────────────────────────────────────────────

    @allure.step("Get transactions for account {account_id}")
    def get_transactions(self, account_id: int) -> Response:
        return self._get(f"/accounts/{account_id}/transactions")

    @allure.step("Transfer ${amount} from {from_id} to {to_id}")
    def transfer(self, from_id: int, to_id: int, amount: float) -> Response:
        return self._post(
            "/transfer",
            params={"fromAccountId": from_id, "toAccountId": to_id, "amount": amount},
        )

    # ── customers ─────────────────────────────────────────────────────────────

    @allure.step("Get customer {customer_id}")
    def get_customer(self, customer_id: int) -> Response:
        return self._get(f"/customers/{customer_id}")

    # ── loans ─────────────────────────────────────────────────────────────────

    @allure.step("Request loan amount={amount} downPayment={down_payment}")
    def request_loan(self, customer_id: int, amount: float, down_payment: float, from_account_id: int) -> Response:
        return self._post(
            "/requestLoan",
            params={"customerId": customer_id, "amount": amount, "downPayment": down_payment, "fromAccountId": from_account_id},
        )

    # ── bill pay ──────────────────────────────────────────────────────────────

    @allure.step("Pay bill to '{payee_name}' amount=${amount}")
    def pay_bill(self, account_id: int, amount: float, payee: dict) -> Response:
        return self._post("/billpay", params={"accountId": account_id, "amount": amount}, json=payee)
