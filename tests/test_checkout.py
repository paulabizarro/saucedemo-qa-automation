from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage
from data.test_data import TestData


def test_ct03_sort_low_to_high_and_add_to_cart(driver):
    """CT03: Ordenar por menor preço e adicionar 2 itens ao carrinho."""
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.login(TestData.STANDARD_USER, TestData.PASSWORD)
    inventory_page.sort_by_value(TestData.SORT_LOW_TO_HIGH)

    prices = inventory_page.get_all_prices()
    assert prices[0] <= prices[1], f"Ordenação incorreta: {prices}"

    inventory_page.add_first_n_items_to_cart(2)
    assert inventory_page.get_cart_badge_count() == "2"


def test_ct04_complete_checkout_and_validate_totals(driver):
    """CT04: Fluxo E2E de checkout com validação matemática de subtotal + taxa."""
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    checkout_page = CheckoutPage(driver)

    login_page.login(TestData.STANDARD_USER, TestData.PASSWORD)
    inventory_page.add_first_n_items_to_cart(2)
    inventory_page.go_to_cart()

    checkout_page.start_checkout()
    checkout_page.fill_customer_info(
        TestData.FIRST_NAME,
        TestData.LAST_NAME,
        TestData.POSTAL_CODE,
    )

    expected_total = round(checkout_page.get_item_total() + checkout_page.get_tax(), 2)
    actual_total = round(checkout_page.get_total(), 2)
    assert actual_total == expected_total, (
        f"Total divergente: esperado {expected_total}, obtido {actual_total}"
    )

    checkout_page.finish_order()
    assert checkout_page.get_confirmation_message() == TestData.ORDER_CONFIRMATION_MSG