import pytest
import time

from pages.home_page import HomePage
from pages.login_page import LoginPage
from utilities.csv_reader import CSVReader


login_data = CSVReader.get_data(
    "testdata/login_data.csv"
)


@pytest.mark.parametrize(
    "data",
    login_data
)
def test_login(driver, data):

    home = HomePage(driver)

    login = LoginPage(driver)

    home.open_home_page()

    home.click_login()

    time.sleep(5)

    login.login(
        data["email"],
        data["password"]
    )
    time.sleep(10)

    print("Current URL:", driver.current_url)
    print("Page Title:", driver.title)

    driver.save_screenshot(
        "screenshots/after_login_result.png"
    )

    if data["result"] == "success":

        pytest.xfail(
            "Public GUVI login protected by reCAPTCHA"
        )

    else:

        print(
            "Error Message:",
            login.get_error_message()
        )

        assert (
                login.get_error_message()
                ==
                "Incorrect Email or Password"
        )

        assert (
                login.get_error_message()
                ==
                "Incorrect Email or Password"
        )