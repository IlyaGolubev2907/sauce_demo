import allure

from models.users import User
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from conftest import browser


@allure.feature("Страница товаров")
@allure.story("Действия с товарами")
@allure.title("Нажатие Add to cart, добавление в корзину")
@allure.description("Проверка добавления товара в корзину")
@allure.severity(allure.severity_level.CRITICAL)
def test_add_item_to_cart(browser):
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
        .add_item_to_cart(0)
        .verify_remove_buttons_displayed(1)
    )


@allure.feature("Страница товаров")
@allure.story("Действия с товарами")
@allure.title("Удаление товара из корзины")
@allure.description("Проверка удаление товара, можно нажать кнопку Remove")
@allure.severity(allure.severity_level.CRITICAL)
def test_remove_item_from_cart(browser):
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
        .add_item_to_cart(0)
        .verify_remove_buttons_displayed(1)
        .remove_item_from_cart(0)
        .verify_remove_buttons_displayed(0)
    )

@allure.feature("Страница товаров")
@allure.story("Действия с товарами")
@allure.title("Добавление нескольких товаров в корзину")
@allure.description("Добавление более одного товара в корзину")
@allure.severity(allure.severity_level.CRITICAL)
def test_add_multiple_items(browser):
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
        .add_item_to_cart(0)
        .add_item_to_cart(2)
        .verify_remove_buttons_displayed(2)
    )
