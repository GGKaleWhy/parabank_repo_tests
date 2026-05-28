import pytest
import allure

from src.api.clients.parabank_client import ParaBankApiClient


@allure.feature("Customers")
@pytest.mark.api
@pytest.mark.smoke
class TestCustomers:

    @allure.title("Get customer returns 200")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_customer_returns_200(self, client: ParaBankApiClient, customer_id: int):
        response = client.get_customer(customer_id)
        assert response.status_code == 200

    @allure.title("Customer response contains expected fields")
    def test_customer_has_required_fields(self, client: ParaBankApiClient, customer_id: int):
        customer = client.get_customer(customer_id).json()
        for field in ("id", "firstName", "lastName", "address"):
            assert field in customer, f"Missing field: {field}"

    @allure.title("Get customer with invalid ID returns 4xx error")
    @allure.severity(allure.severity_level.MINOR)
    def test_get_nonexistent_customer(self, client: ParaBankApiClient):
        response = client.get_customer(999999999)
        # ParaBank returns 400 for unknown customer IDs
        assert 400 <= response.status_code < 500
