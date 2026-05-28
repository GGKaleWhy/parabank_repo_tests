import pytest
import allure

from config.settings import config
from src.api.clients.parabank_client import ParaBankApiClient
from src.ui.pages.home_page import HomePage
from src.ui.pages.login_page import LoginPage
from src.utils.driver_factory import create_driver

_API_USER = "john"
_API_PASS = "demo"
_CUSTOMER_ID = 12212


# ── UI fixtures ───────────────────────────────────────────────────────────────

@pytest.fixture
def driver():
    drv = create_driver()
    yield drv
    drv.quit()


@pytest.fixture
def login_page(driver) -> LoginPage:
    return LoginPage(driver)


@pytest.fixture
def home_page(driver) -> HomePage:
    return HomePage(driver)


@pytest.fixture
def authenticated_driver(driver):
    page = LoginPage(driver)
    page.open()
    page.login(username=_API_USER, password=_API_PASS)
    yield driver


# ── API fixtures ──────────────────────────────────────────────────────────────

@pytest.fixture(scope="module")
def client() -> ParaBankApiClient:
    return ParaBankApiClient(
        base_url=config["api_base_url"],
        username=_API_USER,
        password=_API_PASS,
    )


@pytest.fixture(scope="module")
def customer_id() -> int:
    return _CUSTOMER_ID


@pytest.fixture(scope="module")
def accounts(client: ParaBankApiClient, customer_id: int) -> list:
    return client.get_accounts(customer_id).json()


# ── screenshot on failure ─────────────────────────────────────────────────────

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)

    if rep.when == "call" and rep.failed:
        drv = item.funcargs.get("driver")
        if drv:
            try:
                screenshot = drv.get_screenshot_as_png()
                allure.attach(screenshot, name="Failure Screenshot", attachment_type=allure.attachment_type.PNG)
                allure.attach(drv.page_source, name="Failure Page Source", attachment_type=allure.attachment_type.HTML)
            except Exception:
                pass
