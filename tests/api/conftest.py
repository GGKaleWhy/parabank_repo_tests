import pytest

from config.settings import config
from src.api.clients.parabank_client import ParaBankApiClient

# john/demo is a pre-seeded account in ParaBank demo
_USERNAME = "john"
_PASSWORD = "demo"
_CUSTOMER_ID = 12212


@pytest.fixture(scope="module")
def client() -> ParaBankApiClient:
    return ParaBankApiClient(
        base_url=config["api_base_url"],
        username=_USERNAME,
        password=_PASSWORD,
    )


@pytest.fixture(scope="module")
def customer_id() -> int:
    return _CUSTOMER_ID
