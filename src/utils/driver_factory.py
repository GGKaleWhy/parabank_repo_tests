import logging
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.remote.webdriver import WebDriver

from config.settings import config

log = logging.getLogger(__name__)


def create_driver() -> WebDriver:
    headless = config.get("headless", False)
    use_selenoid = config.get("selenoid", False)

    opts = Options()
    if headless:
        opts.add_argument("--headless=new")
        opts.add_argument("--window-size=1920,1080")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    opts.add_argument("--disable-gpu")

    if use_selenoid:
        opts.set_capability("browserName", "chrome")
        opts.set_capability("browserVersion", config.get("browser_version", "128.0"))
        opts.set_capability("selenoid:options", {
            "enableVNC": config.get("selenoid_vnc", True),
            "enableVideo": config.get("selenoid_video", False),
        })
        driver = webdriver.Remote(
            command_executor=config.get("selenoid_url", "http://localhost:4444/wd/hub"),
            options=opts,
        )
    else:
        driver = webdriver.Chrome(options=opts)

    driver.set_page_load_timeout(config.get("page_load_timeout", 30))
    if not headless:
        driver.maximize_window()

    log.info("Driver created: headless=%s selenoid=%s", headless, use_selenoid)
    return driver
