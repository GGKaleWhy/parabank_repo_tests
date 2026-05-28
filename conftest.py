import pytest
import allure

from config.settings import config
from src.utils.driver_factory import create_driver
from src.utils.allure_utils import attach_screenshot, attach_page_source
from src.api.clients.parabank_client import ParaBankApiClient

# ── default test credentials ──────────────────────────────────────────────────
DEFAULT_USER = "john"
DEFAULT_PASS = "demo"


# ── WebDriver fixture ─────────────────────────────────────────────────────────
@pytest.fixture(scope="function")
def driver():
    drv = create_driver()
    yield drv
    drv.quit()


@pytest.fixture(scope="function", autouse=False)
def driver_with_screenshot(driver, request):
    """Like `driver`, but automatically captures screenshot on failure."""
    yield driver
    if request.node.rep_call.failed if hasattr(request.node, "rep_call") else False:
        attach_screenshot(driver, "Failure Screenshot")
        attach_page_source(driver, "Failure Page Source")


# ── hook: attach screenshot on UI test failure ────────────────────────────────
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)

    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("driver")
        if driver:
            try:
                attach_screenshot(driver, "Failure Screenshot")
                attach_page_source(driver, "Failure Page Source")
            except Exception:
                pass


# ── API client fixture ────────────────────────────────────────────────────────
@pytest.fixture(scope="session")
def api_client() -> ParaBankApiClient:
    return ParaBankApiClient(
        base_url=config["api_base_url"],
        username=DEFAULT_USER,
        password=DEFAULT_PASS,
    )


@pytest.fixture(scope="session")
def base_url() -> str:
    return config["base_url"]
