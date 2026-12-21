from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class InventoryPage(BasePage):
    PAGE_TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    SORT_DROPDOWN = (By.CSS_SELECTOR, "[data-test='product-sort-container']")
    ITEM_PRICES = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    ADD_TO_CART_BUTTONS = (By.CSS_SELECTOR, "button.btn_inventory")
    CART_BADGE = (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")
    CART_LINK = (By.CSS_SELECTOR, "[data-test='shopping-cart-link']")

    def get_title(self):
        return self.get_text(self.PAGE_TITLE)

    def sort_by_value(self, value):
        dropdown = self.find_visible(self.SORT_DROPDOWN)
        Select(dropdown).select_by_value(value)

    def get_all_prices(self):
        elements = self.driver.find_elements(*self.ITEM_PRICES)
        return [float(el.text.replace("$", "").strip()) for el in elements]

    def add_first_n_items_to_cart(self, count=2):
        buttons = self.driver.find_elements(*self.ADD_TO_CART_BUTTONS)
        for btn in buttons[:count]:
            btn.click()

    def get_cart_badge_count(self):
        return self.get_text(self.CART_BADGE)

    def go_to_cart(self):
        self.click(self.CART_LINK)