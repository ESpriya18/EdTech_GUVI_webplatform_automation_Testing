from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ProfilePage(BasePage):

    PROFILE_ICON = (
        By.XPATH,
        "//img[@alt='Profile']"
    )

    SIGN_OUT_BUTTON = (
        By.XPATH,
        "//p[normalize-space()='Sign Out']"
    )

    def logout(self):
        self.click(self.PROFILE_ICON)
        self.click(self.SIGN_OUT_BUTTON)