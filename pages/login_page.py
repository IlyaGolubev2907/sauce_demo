import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.products_page import ProductsPage

from selenium.webdriver.support import expected_conditions as EC


class LoginPage(BasePage):

    LOGIN_FIELD = (By.ID, "user-name")
    PASSWORD_FIELD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    @allure.step("Открытие страницы логина")
    def open(self):
        self.driver.get(self.BASE_URL)
        return self

    @allure.step("Авторизация пользователя")
    def auth(self, user):
        self.input(self.LOGIN_FIELD, user.username)
        self.input(self.PASSWORD_FIELD, user.password)
        self.click(self.LOGIN_BUTTON)
        return self

    @allure.step("Проверка ошибки авторизации")
    def verify_auth_error(self, expected_error):
        actual_error = self.get_text(self.ERROR_MESSAGE)

        assert actual_error == expected_error, "Текст ошибки не совпадает"

        return self

    @allure.step("Проверка успешного входа")
    def verify_successful_login(self):
        return ProductsPage(self.driver)