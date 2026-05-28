import pytest
import allure

from src.api.clients.parabank_client import ParaBankApiClient


@allure.feature("Accounts")
@pytest.mark.api
@pytest.mark.smoke
class TestAccounts:

    @allure.title("Get customer accounts returns 200")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_accounts_returns_200(self, client: ParaBankApiClient, customer_id: int):
        response = client.get_accounts(customer_id)
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"

    @allure.title("Customer accounts response is a non-empty list")
    def test_get_accounts_non_empty(self, client: ParaBankApiClient, customer_id: int):
        response = client.get_accounts(customer_id)
        accounts = response.json()
        assert isinstance(accounts, list) and len(accounts) > 0

    @allure.title("Each account has required fields")
    def test_accounts_have_required_fields(self, client: ParaBankApiClient, customer_id: int):
        accounts = client.get_accounts(customer_id).json()
        for account in accounts:
            assert "id" in account
            assert "balance" in account
            assert "type" in account

    @allure.title("Get single account by ID")
    def test_get_single_account(self, client: ParaBankApiClient, customer_id: int):
        accounts = client.get_accounts(customer_id).json()
        account_id = accounts[0]["id"]
        response = client.get_account(account_id)
        assert response.status_code == 200
        assert response.json()["id"] == account_id


@allure.feature("Accounts")
@allure.story("Transactions")
@pytest.mark.api
@pytest.mark.regression
class TestTransactions:

    @allure.title("Get transactions for account")
    def test_get_transactions(self, client: ParaBankApiClient, customer_id: int):
        accounts = client.get_accounts(customer_id).json()
        account_id = accounts[0]["id"]
        response = client.get_transactions(account_id)
        assert response.status_code == 200
        assert isinstance(response.json(), list)

    @allure.title("Transfer funds between accounts")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_transfer_funds(self, client: ParaBankApiClient, customer_id: int):
        accounts = client.get_accounts(customer_id).json()
        if len(accounts) < 2:
            pytest.skip("Customer has only 1 account — need 2 to transfer")
        from_id = accounts[0]["id"]
        to_id = accounts[1]["id"]
        response = client.transfer(from_id=from_id, to_id=to_id, amount=10.00)
        assert response.status_code == 200
