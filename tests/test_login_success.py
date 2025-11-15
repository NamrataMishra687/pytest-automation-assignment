import pytest
from Pages.login_page import LoginPage
from Pages.inventory_page import InventoryPage

@pytest.mark.smoke
def test_successful_login(driver):
    login = LoginPage(driver)
    login.open_login_page()
    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    assert inventory.is_inventory_page_loaded(), "Inventory page is not loaded"
