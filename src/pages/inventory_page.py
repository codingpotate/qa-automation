from __future__ import annotations
from selenium.webdriver.common.by import By
from .base_page import BasePage

class InventoryPage(BasePage):
    TITLE = (By.CSS_SELECTOR, "span.title")
    ADD_TO_CART_BUTTONS = (By.CSS_SELECTOR, "button.btn_inventory")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")
    SORT_SELECT = (By.CSS_SELECTOR, "select.product_sort_container")

    def is_loaded(self) -> bool:
        return self.is_visible(self.TITLE)

    def add_first_n_items(self, n: int = 1):
        buttons = self.driver.find_elements(*self.ADD_TO_CART_BUTTONS)
        for b in buttons[:n]:
            b.click()

    def cart_count(self) -> int:
        badges = self.driver.find_elements(*self.CART_BADGE)
        if not badges:
            return 0
        return int(badges[0].text)

    def select_sort(self, value: str):
        from selenium.webdriver.support.ui import Select
        Select(self.driver.find_element(*self.SORT_SELECT)).select_by_value(value)
