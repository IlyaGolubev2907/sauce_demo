import allure
from conftest import browser
from models.users import User
from pages.login_page import LoginPage

@allure.feature("Страница корзины")
@allure.story("Действия с товарами")
@allure.title("Добавление товара в корзину")
@allure.description("Добавление товара в корзину, проверка отображения товара")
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
        .click_cart_button()
        .verify_cart_page_opened()
        .verify_cart_not_empty()
        .verify_cart_items_count(1)
    )

@allure.feature("Страница корзины")
@allure.story("Действия с товарами")
@allure.title("Добавление нескольких товаров в корзину")
@allure.description("Добавление товара в корзину, проверка отображения товара, более одного товара")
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
        .add_item_to_cart(1)
        .click_cart_button()
        .verify_cart_page_opened()
        .verify_cart_not_empty()
        .verify_cart_items_count(2)
    )

@allure.feature("Страница корзины")
@allure.story("Действия с товарами")
@allure.title("Удаление товара из корзины")
@allure.description("Удаление товара из корзины, проверка что корзина пустая")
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
        .add_item_to_cart(1)
        .click_cart_button()
        .verify_cart_page_opened()
        .verify_cart_not_empty()
        .verify_cart_items_count(2)
        .remove_item_by_index(0)
        .remove_item_by_index(0)
        .verify_cart_empty()
        .verify_cart_items_count(0)
    )