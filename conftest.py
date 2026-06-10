import json
import pytest
from selenium import webdriver
import os




def load_config():

    with open("config/config.json") as file:
        return json.load(file)


@pytest.fixture(scope="session")
def config():

    return load_config()


@pytest.fixture(scope="function")
def driver(config):

    browser = config["browser"]

    if browser.lower() == "chrome":
        driver = webdriver.Chrome()

    elif browser.lower() == "firefox":
        driver = webdriver.Firefox()

    elif browser.lower() == "edge":
        driver = webdriver.Edge()

    else:
        raise Exception(
            f"Unsupported browser: {browser}"
        )

    driver.maximize_window()

    driver.implicitly_wait(
        config["implicit_wait"]
    )

    yield driver

    driver.quit()


@pytest.hookimpl(hookwrapper=True)

def pytest_runtest_makereport(item,call):

    outcome = yield

    report = outcome.get_result()

    if report.when == "call" and report.failed:

        driver = item.funcargs.get("driver")

        if driver:
            os.makedirs(
                "screenshots",
                exist_ok=True
            )
            driver.save_screenshot(
                f"screenshots/{item.name}.png"
            )