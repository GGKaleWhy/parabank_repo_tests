from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.remote.webdriver import WebDriver

from config.settings import config
from src.utils.logger import get_logger

log = get_logger(__name__)


def _chrome_options(headless: bool, selenoid: bool) -> ChromeOptions:
    opts = ChromeOptions()
    if headless:
        opts.add_argument("--headless=new")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    opts.add_argument("--window-size=1920,1080")
    opts.add_argument("--disable-gpu")
    if selenoid:
        opts.set_capability("browserName", "chrome")
        opts.set_capability("browserVersion", config.get("browser_version", "128.0"))
        opts.set_capability(
            "selenoid:options",
            {
                "enableVNC": config.get("selenoid_vnc", True),
                "enableVideo": config.get("selenoid_video", False),
            },
        )
    return opts


def _firefox_options(headless: bool) -> FirefoxOptions:
    opts = FirefoxOptions()
    if headless:
        opts.add_argument("--headless")
    return opts


def create_driver() -> WebDriver:
    browser = config.get("browser", "chrome").lower()
    headless = config.get("headless", False)
    use_selenoid = config.get("selenoid", False)
    selenoid_url = config.get("selenoid_url", "http://localhost:4444/wd/hub")

    log.info("Creating driver: browser=%s headless=%s selenoid=%s", browser, headless, use_selenoid)

    if use_selenoid:
        if browser == "chrome":
            opts = _chrome_options(headless, selenoid=True)
        elif browser == "firefox":
            opts = _firefox_options(headless)
            opts.set_capability("browserName", "firefox")
        else:
            raise ValueError(f"Unsupported browser for Selenoid: {browser}")
        driver = webdriver.Remote(command_executor=selenoid_url, options=opts)
    else:
        if browser == "chrome":
            driver = webdriver.Chrome(options=_chrome_options(headless, selenoid=False))
        elif browser == "firefox":
            driver = webdriver.Firefox(options=_firefox_options(headless))
        else:
            raise ValueError(f"Unsupported browser: {browser}")

    driver.implicitly_wait(config.get("implicit_wait", 10))
    driver.set_page_load_timeout(config.get("page_load_timeout", 30))
    driver.maximize_window()
    return driver
