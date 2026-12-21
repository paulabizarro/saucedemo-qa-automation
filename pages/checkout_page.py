from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    CHECKOUT_BUTTON = (By.ID, "checkout")
    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")

    ITEM_TOTAL_LABEL = (By.CSS_SELECTOR, "[data-test='subtotal-label']")
    TAX_LABEL = (By.CSS_SELECTOR, "[data-test='tax-label']")
    TOTAL_LABEL = (By.CSS_SELECTOR, "[data-test='total-label']")
    CONFIRMATION_HEADER = (By.CSS_SELECTOR, "[data-test='complete-header']")

    def start_checkout(self):
        self.click(self.CHECKOUT_BUTTON)

    def fill_customer_info(self, first_name, last_name, postal_code):
        self.type_text(self.FIRST_NAME_INPUT, first_name)
        self.type_text(self.LAST_NAME_INPUT, last_name)
        self.type_text(self.POSTAL_CODE_INPUT, postal_code)
        self.click(self.CONTINUE_BUTTON)

    @staticmethod
    def _parse_currency(text):
        return float(text.split("$")[-1].strip())

    def get_item_total(self):
        return self._parse_currency(self.get_text(self.ITEM_TOTAL_LABEL))

    def get_tax(self):
        return self._parse_currency(self.get_text(self.TAX_LABEL))

    def get_total(self):
        return self._parse_currency(self.get_text(self.TOTAL_LABEL))

    def finish_order(self):
        self.click(self.FINISH_BUTTON)

    def get_confirmation_message(self):
        return self.get_text(self.CONFIRMATION_HEADER)