import os

import pytest
from selenium import webdriver


@pytest.fixture
def browser():
    options = webdriver.ChromeOptions()
    options.set_capability("selenoid:options", {"enableVNC": True})

    driver = webdriver.Remote(
        command_executor=os.environ["SELENOID_URL"],
        options=options,
    )

    try:
        yield driver
    finally:
        driver.quit()