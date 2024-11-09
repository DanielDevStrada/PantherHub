import time

from playwright.sync_api import Page


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def navigate(self, url: str):
        self.page.goto(url)

    def get_title(self) -> str:
        return self.page.title()

    def is_element_visible(self, locator: str) -> bool:
        return self.page.is_visible(locator)

    def click(self, locator: str):
        self.page.click(locator)

    def fill_input(self, locator: str, text: str):
        self.page.fill(locator, text)

    def wait_for_element(self, locator: str, timeout: int = 5000):
        self.page.wait_for_selector(locator, timeout=timeout)

    def wait(self, seconds: int = 5):
        time.sleep(seconds)
