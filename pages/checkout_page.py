from selenium.webdriver.common.by import By

from conftest import browser
from models.users import CheckOutInfo
from pages.base_page import BasePage


class CheckOutPage(BasePage):

    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    ZIP_CODE = (By.ID, "zip-code")

    def fill_form(self, checkout_info: CheckOutInfo):
        self.input(self.FIRST_NAME, checkout_info.first_name)
        self.input(self.LAST_NAME, checkout_info.last_name)
        self.input(self.ZIP_CODE, checkout_info.zip_code)

