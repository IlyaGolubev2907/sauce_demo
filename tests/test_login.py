import allure
import pytest

from conftest import browser
from models.users import User
from pages import login_page

from pages.login_page import LoginPage


@allure.feature("Авторизация")
@allure.story("Успешная авторизация")
@allure.title("Успешный вход с валидными учетными данными")
@allure.description(
    "Проверяем, что пользователь может авторизоваться "
    "с корректным логином и паролем и попасть в каталог товаров."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_login_positive(browser):
    user = User(
        username="standard_user",
        password="secret_sauce"
    )
    (
        LoginPage(browser)
        .open()
        .is_loaded(LoginPage.LOGIN_BUTTON)
        .auth(user)
        .verify_successful_login()
        .verify_page_opened()
    )


@allure.feature("Авторизация")
@allure.story("Негативная авторизация")
@allure.title("Ошибка при вводе неверных учетных данных")
@allure.severity(allure.severity_level.NORMAL)
def test_invalid_credentials(browser):
    user = User(
        username="standarssd_user",
        password="secresst_sauce"
    )
    (
        LoginPage(browser)
        .open()
        .is_loaded(LoginPage.LOGIN_BUTTON)
        .auth(user)
        .verify_auth_error(
            "Epic sadface: Username and password do not match any user in this service"
        )
    )



@allure.feature("Авторизация")
@allure.story("Негативная авторизация")
@allure.title("Ошибка при отсутствии пароля")
@allure.severity(allure.severity_level.NORMAL)
def test_login_without_password(browser):
    user = User(
        username="standard_user",
        password=""
    )
    (
        LoginPage(browser)
        .open()
        .is_loaded(LoginPage.LOGIN_BUTTON)
        .auth(user)
        .verify_auth_error(
            "Epic sadface: Password is required"
        )
    )


@allure.feature("Авторизация")
@allure.story("Негативная авторизация")
@allure.title("Ошибка при отсутствии логина")
@allure.severity(allure.severity_level.NORMAL)
def test_login_without_username(browser):
    user = User(
        username="",
        password="secret_sauce"
    )
    (
        LoginPage(browser)
        .open()
        .is_loaded(LoginPage.LOGIN_BUTTON)
        .auth(user)
        .verify_auth_error(
            "Epic sadface: Username is required"
        )
    )


@allure.feature("Авторизация")
@allure.story("Негативная авторизация")
@allure.title("Проверка ошибок авторизации с разными данными")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize(
    "user, expected_error",
    [
        (
            User(
                username="standard_user",
                password=""
            ),
            "Epic sadface: Password is required"
        ),
        (
            User(
                username="",
                password="secret_sauce"
            ),
            "Epic sadface: Username is required"
        ),
        (
            User(
                username="standart_user",
                password="secret_saucess"
            ),
            "Epic sadface: Username and password do not match any user in this service"
        ),
    ],
    ids=[
        "empty_password",
        "empty_username",
        "invalid_credentials"
    ],
)
def test_login_error_parametrized(
    browser,
    user,
    expected_error
):
    (
        LoginPage(browser)
        .open()
        .is_loaded(LoginPage.LOGIN_BUTTON)
        .auth(user)
        .verify_auth_error(expected_error)
    )