from selenium.webdriver.common.by import By


class InventoryLocators:
    INVENTORY_CONTAINER = (By.ID, "inventory_container")
    INVENTORY_ITEM = (By.CLASS_NAME, "inventory_item")
    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICE = (By.CLASS_NAME, "inventory_item_price")

    # Menu + Logout
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    MENU_CONTAINER = (By.CLASS_NAME, "bm-menu-wrap")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")
