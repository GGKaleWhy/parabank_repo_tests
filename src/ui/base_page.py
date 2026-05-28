import allure
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from src.utils.allure_utils import attach_screenshot
from src.utils.logger import get_logger

log = get_logger(__name__)

DEFAULT_TIMEOUT = 10


class BasePage:
    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, DEFAULT_TIMEOUT)

    # ── navigation ──────────────────────────────────────────────────────────

    def open(self, url: str) -> None:
        log.info("Opening URL: %s", url)
        self.driver.get(url)

    @property
    def current_url(self) -> str:
        return self.driver.current_url

    @property
    def title(self) -> str:
        return self.driver.title

    # ── element helpers ──────────────────────────────────────────────────────

    def find(self, locator: tuple, timeout: int = DEFAULT_TIMEOUT) -> WebElement:
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator),
            message=f"Element not found: {locator}",
        )

    def find_visible(self, locator: tuple, timeout: int = DEFAULT_TIMEOUT) -> WebElement:
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator),
            message=f"Element not visible: {locator}",
        )

    def find_clickable(self, locator: tuple, timeout: int = DEFAULT_TIMEOUT) -> WebElement:
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator),
            message=f"Element not clickable: {locator}",
        )

    def find_all(self, locator: tuple) -> list[WebElement]:
        return self.driver.find_elements(*locator)

    def is_visible(self, locator: tuple, timeout: int = 3) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    # ── actions ──────────────────────────────────────────────────────────────

    def click(self, locator: tuple) -> None:
        log.debug("Clicking: %s", locator)
        self.find_clickable(locator).click()

    def type_text(self, locator: tuple, text: str, clear: bool = True) -> None:
        log.debug("Typing '%s' into %s", text, locator)
        element = self.find_visible(locator)
        if clear:
            element.clear()
        element.send_keys(text)

    def get_text(self, locator: tuple) -> str:
        return self.find_visible(locator).text.strip()

    def wait_for_url_contains(self, fragment: str, timeout: int = DEFAULT_TIMEOUT) -> None:
        WebDriverWait(self.driver, timeout).until(
            EC.url_contains(fragment),
            message=f"URL did not contain '{fragment}' within {timeout}s",
        )

    # ── screenshots ──────────────────────────────────────────────────────────

    def take_screenshot(self, name: str = "screenshot") -> None:
        attach_screenshot(self.driver, name)

    # ── js helpers ───────────────────────────────────────────────────────────

    def scroll_to(self, element: WebElement) -> None:
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    def js_click(self, locator: tuple) -> None:
        el = self.find(locator)
        self.driver.execute_script("arguments[0].click();", el)
