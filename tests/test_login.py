from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from data.test_data import TestData


def test_ct01_login_standard_user(driver):
    """CT01: Login válido com usuário padrão."""
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.login(TestData.STANDARD_USER, TestData.PASSWORD)

    assert TestData.INVENTORY_URL_PART in inventory_page.get_current_url()
    assert inventory_page.get_title() == TestData.INVENTORY_TITLE


def test_ct02_login_locked_user(driver):
    """CT02: Tentativa de login com usuário bloqueado."""
    login_page = LoginPage(driver)

    login_page.login(TestData.LOCKED_USER, TestData.PASSWORD)

    assert TestData.INVENTORY_URL_PART not in login_page.get_current_url()
    assert login_page.get_error_message() == TestData.LOCKED_USER_ERROR