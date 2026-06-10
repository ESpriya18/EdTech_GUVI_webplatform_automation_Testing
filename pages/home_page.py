from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import time


class HomePage(BasePage):

    URL = "https://www.guvi.in"

    HOME_LOGIN_BUTTON = (
        By.ID,
        "login-btn"
    )

    SIGNUP_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Sign up']"
    )

    COURSES_MENU = (
        By.XPATH,
        "//p[normalize-space()='Courses']"
    )

    LIVE_CLASSES_MENU = (
        By.XPATH,
        "//div[@id='solutions']//p[text()='LIVE Classes']"
    )

    PRACTICE_MENU = (
        By.XPATH,
        "//p[normalize-space()='Practice']"
    )
    DOBBY_WIDGET = (
        By.ID,
        "zs_fl_chat"
    )

    def open_home_page(self):
        print("Opening URL:", self.URL)
        self.driver.get(self.URL)
        time.sleep(5)



    def click_login(self):
        buttons = self.driver.find_elements(
            By.ID,
            "login-btn"
        )

        print(f"Found {len(buttons)} homepage login buttons")

        if len(buttons) > 0:
            print("Button text:", buttons[0].text)

            self.driver.execute_script(
                "arguments[0].click();",
                buttons[0]
            )

            print("Homepage login clicked")

    def click_signup(self):
        self.click(self.SIGNUP_BUTTON)

    def is_login_button_visible(self):
        return self.is_element_visible(
            self.HOME_LOGIN_BUTTON
        )

    def is_signup_button_visible(self):
        return self.is_element_visible(
            self.SIGNUP_BUTTON
        )

    def is_courses_visible(self):
        return self.is_element_visible(
            self.COURSES_MENU
        )

    def is_live_classes_visible(self):
        return self.is_element_visible(
            self.LIVE_CLASSES_MENU
        )

    def is_practice_visible(self):
        return self.is_element_visible(
            self.PRACTICE_MENU
        )

    def is_dobby_visible(self):
        return self.is_element_visible(
            self.DOBBY_WIDGET
        )