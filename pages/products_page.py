import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.cart_page import CartPage
from selenium.webdriver.support import expected_conditions as EC


class ProductsPage(BasePage):

    TITLE = (By.XPATH, "//span[contains(@class, 'title') and contains(text(), 'Products')]")
    ADD_ITEM = (By.CLASS_NAME, "btn_primary")
    REMOVE_ITEM = (By.CLASS_NAME, "btn_secondary")
    CART_BUTTON = (By.CLASS_NAME, "shopping_cart_link")

    @allure.step("Открытие страницы каталога")
    def open(self):
        self.driver.get(self.BASE_URL + "inventory.html")
        return self

    @allure.step("Проверка отображения страницы каталога")
    def verify_page_opened(self):
        self.is_loaded(self.TITLE)
        return self

    @allure.step("Добавление товара в корзину по индексу {index}")
    def add_item_to_cart(self, index):
        self.get_items()[index].click()
        return self

    @allure.step("Удаление товара из корзины по индексу {index}")
    def remove_item_from_cart(self, index):
        self.get_remove_buttons()[index].click()
        return self

    @allure.step("Проверка количества отображаемых кнопок Remove: {expected_count}")
    def verify_remove_buttons_displayed(self, expected_count):
        remove_buttons = self.get_remove_buttons()
        actual_count = len(remove_buttons)
        assert actual_count == expected_count, (f"Ожидалось кнопок Remove: {expected_count}, "f"фактически: {actual_count}")
        return self

    @allure.step("Нажатие на кнопку корзины")
    def click_cart_button(self):
        self.click(self.CART_BUTTON)
        return CartPage(self.driver)

    @allure.step("Проверка отображения иконки корзины")
    def verify_cart_icon_displayed(self):
        self.is_loaded(self.CART_BUTTON)
        return self

    # Вспомогательные методы
    def get_items(self):
        return self.driver.find_elements(*self.ADD_ITEM)

    def get_remove_buttons(self):
        return self.driver.find_elements(*self.REMOVE_ITEM)
