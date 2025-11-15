import os
import pytest
from Pages.login_page import LoginPage
from Pages.inventory_page import InventoryPage
from Utilities.file_writer import save_to_json


@pytest.mark.extract
def test_extract_products(driver):
    """
    Scenario: Extract product data from SauceDemo inventory page
    """

    # ---- Login Page (POM) ----
    login = LoginPage(driver)
    login.open_login_page()
    login.login("standard_user", "secret_sauce")

    # ---- Inventory Page (POM) ----
    inventory = InventoryPage(driver)

    # Validate inventory page
    assert inventory.is_inventory_page_loaded(), "Inventory page did not load"

    # Extract products (handled inside POM)
    products = inventory.get_all_products()
    assert products, "No products extracted from inventory page"

    # Save to JSON file
    os.makedirs("results", exist_ok=True)
    save_to_json(products, "results/products.json")

    # Logout via POM
    inventory.logout()

    # Verify returned to login page
    assert login.is_logo_present(), "Logout failed — not on login page"
