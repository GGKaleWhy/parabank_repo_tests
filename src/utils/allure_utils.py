import allure
from selenium.webdriver.remote.webdriver import WebDriver


def attach_screenshot(driver: WebDriver, name: str = "Screenshot") -> None:
    screenshot = driver.get_screenshot_as_png()
    allure.attach(screenshot, name=name, attachment_type=allure.attachment_type.PNG)


def attach_page_source(driver: WebDriver, name: str = "Page Source") -> None:
    allure.attach(
        driver.page_source,
        name=name,
        attachment_type=allure.attachment_type.HTML,
    )


def step(title: str):
    return allure.step(title)
