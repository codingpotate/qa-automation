import pytest
from src.pages.login_page import LoginPage
from src.pages.inventory_page import InventoryPage

@pytest.mark.smoke
@pytest.mark.ui
def test_successful_login(driver, base_url):
    login = LoginPage(driver).open(base_url)
    login.login("standard_user", "secret_sauce")
    inventory = InventoryPage(driver)
    assert inventory.is_loaded(), "Inventory page should be visible after login"

@pytest.mark.ui
def test_login_negative_locked_out_user(driver, base_url):
    login = LoginPage(driver).open(base_url)
    login.login("locked_out_user", "secret_sauce")
    assert "Sorry, this user has been locked out" in login.error_message()
