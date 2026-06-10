
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utilities.logger import get_logger
import time

logger = get_logger()

class LoginPage(BasePage):

    EMAIL_INPUT = (
        By.ID,
        "email"
    )

    PASSWORD_INPUT = (
        By.ID,
        "password"
    )

    LOGIN_BUTTON = (
        By.ID,
        "mobile-login"
    )

    ERROR_MESSAGE = (
        By.CLASS_NAME,
        "invalid-feedback"
    )

    def enter_email(self, email):
        logger.info(f"Entering email: {email}")
        self.enter_text(
            self.EMAIL_INPUT,
            email
        )

    def enter_password(self, password):
        logger.info("Entering password")
        self.enter_text(
            self.PASSWORD_INPUT,
            password
        )

    from selenium.webdriver.common.by import By

    def click_login(self):
        buttons = self.driver.find_elements(
            By.ID,
            "mobile-login"
        )

        logger.info(
            f"Found {len(buttons)} submit buttons"
        )

        print(f"Found {len(buttons)} submit buttons")

        if buttons:
            logger.info(
                f"Submit button text = {buttons[0].text}"
            )

            self.driver.execute_script(
                "arguments[0].click();",
                buttons[0]
            )

            logger.info("Submit button clicked")

            

    def login(self, email, password):
        logger.info("Starting login process")

        self.enter_email(email)

        self.enter_password(password)

        self.click_login()

        logger.info("Login process completed")

    def get_error_message(self):
        return self.get_text(
            self.ERROR_MESSAGE
        )