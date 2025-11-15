import time
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from locators.inventory_locators import InventoryLocators


class InventoryPage:

    def __init__(self, driver):
        self.driver = driver

    # ---------------------------------------------------
    # HANDLE CHANGE PASSWORD POPUP
    # ---------------------------------------------------
    def handle_password_popup(self):
        """Closes Google Password Manager popup if present."""
        try:
            popup_ok = WebDriverWait(self.driver, 2).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, ".error-button"))
            )
            popup_ok.click()
            time.sleep(0.5)
            return True
        except:
            return False

    # ---------------------------------------------------
    # VERIFY INVENTORY PAGE LOADED
    # ---------------------------------------------------
    def is_inventory_page_loaded(self):
        self.handle_password_popup()
        return WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(InventoryLocators.INVENTORY_CONTAINER)
        )

    # ---------------------------------------------------
    # GET ALL PRODUCTS
    # ---------------------------------------------------
    def get_all_products(self):
        self.handle_password_popup()

        items = self.driver.find_elements(*InventoryLocators.INVENTORY_ITEM)
        products = []

        for item in items:
            name = item.find_element(*InventoryLocators.ITEM_NAME).text
            price = item.find_element(*InventoryLocators.ITEM_PRICE).text
            products.append({"name": name, "price": price})

        return products

    # ---------------------------------------------------
    # CLICK MENU BUTTON (FULLY FIXED)
    # ---------------------------------------------------
    def click_menu(self):
        self.handle_password_popup()

        # Scroll to top (Linux/headless FIX)
        self.driver.execute_script("window.scrollTo(0,0);")
        time.sleep(0.3)

        # Wait for menu button to be clickable
        menu_btn = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(InventoryLocators.MENU_BUTTON)
        )

        # Perform click safely
        try:
            menu_btn.click()
        except:
            # JS click fallback
            self.driver.execute_script("arguments[0].click();", menu_btn)

        # Wait until the sidebar menu is visible
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(InventoryLocators.MENU_CONTAINER)
        )

    # ---------------------------------------------------
    # CLICK LOGOUT LINK (STABLE)
    # ---------------------------------------------------
    def click_logout(self):
        self.handle_password_popup()

        try:
            logout_btn = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable(InventoryLocators.LOGOUT_LINK)
            )
            logout_btn.click()

        except:
            # JS click fallback
            logout_btn = self.driver.find_element(*InventoryLocators.LOGOUT_LINK)
            self.driver.execute_script("arguments[0].click();", logout_btn)

    # ---------------------------------------------------
    # COMPLETE LOGOUT FLOW
    # ---------------------------------------------------
    def logout(self):
        self.handle_password_popup()
        self.click_menu()
        self.click_logout()
        time.sleep(1)  # small wait to allow login page load
