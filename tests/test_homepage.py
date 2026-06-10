import pytest
from pages.home_page import HomePage
from utilities.logger import get_logger


logger = get_logger()

@pytest.mark.smoke
def test_verify_url(driver):

    logger.info("Starting URL validation test")

    home = HomePage(driver)

    home.open_home_page()

    assert "guvi.in" in driver.current_url

    logger.info("URL validation passed")

@pytest.mark.smoke
def test_verify_title(driver):

    home = HomePage(driver)

    home.open_home_page()

    expected_title = (
        "HCL GUVI | Learn to code in your native language"
    )

    assert home.get_page_title() == expected_title


@pytest.mark.regression
def test_login_button_visible(driver):

    home = HomePage(driver)

    home.open_home_page()

    assert home.is_login_button_visible()


@pytest.mark.regression
def test_signup_button_visible(driver):

    home = HomePage(driver)

    home.open_home_page()

    assert home.is_signup_button_visible()


@pytest.mark.regression
def test_signup_navigation(driver):

    home = HomePage(driver)

    home.open_home_page()

    home.click_signup()

    assert "register" in home.get_current_url()


@pytest.mark.regression
def test_menu_items_visible(driver):

    home = HomePage(driver)

    home.open_home_page()

    assert home.is_courses_visible()

    assert home.is_live_classes_visible()

    assert home.is_practice_visible()

@pytest.mark.regression
def test_dobby_assistant_present(driver):
    home = HomePage(driver)

    home.open_home_page()

    assert home.is_dobby_visible()