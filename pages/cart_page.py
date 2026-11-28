import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CartPage(BasePage):
    CART_TITLE = (By.XPATH, "//span[@class='title' and text()='Your Cart']")
    REMOVE_BUTTON = (By.CLASS_NAME, "cart_button")
    CART_ITEM = (By.CLASS_NAME, "cart_item")

    @allure.step("Проверка открытия страницы корзины")
    def verify_cart_page_opened(self):
        assert self.driver.find_element(*self.CART_TITLE).is_displayed(), "Страница корзины не открыта"
        return self

    @allure.step("Проверка, что корзина не пустая")
    def verify_cart_not_empty(self):
        items = self.driver.find_elements(*self.CART_ITEM)
        assert items, "Корзина пустая, но не должна быть"
        return self

    @allure.step("Проверка, что корзина пустая")
    def verify_cart_empty(self):
        items = self.driver.find_elements(*self.CART_ITEM)
        assert not items, "Корзина не пустая, но должна быть"
        return self

    @allure.step("Удаление товара из корзины по индексу {index}")
    def remove_item_by_index(self, index):
        remove_buttons = self.driver.find_elements(*self.REMOVE_BUTTON)
        remove_buttons[index].click()
        return self

    @allure.step("Проверка количества товаров в корзине: {expected_count}")
    def verify_cart_items_count(self, expected_count):
        items = self.driver.find_elements(*self.CART_ITEM)
        actual_count = len(items)
        assert actual_count == expected_count, (f"Ожидалось товаров в корзине: {expected_count}, "f"фактически: {actual_count}")
        return self
