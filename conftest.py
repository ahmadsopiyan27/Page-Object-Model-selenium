from pathlib import Path

import pytest
from selenium import webdriver

from config import config

@pytest.fixture
def driver():
    if config.browser != "chrome":
        raise ValueError(f"Unsupported browser: {config.browser}")

    options = webdriver.ChromeOptions()
    if config.headless:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,900")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    browser = webdriver.Chrome(options=options)
    browser.get(config.base_url)
    yield browser
    browser.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or not report.failed:
        return

    browser = item.funcargs.get("driver")
    if browser:
        output = Path("screenshots")
        output.mkdir(exist_ok=True)
        browser.save_screenshot(str(output / f"{item.name}.png"))
