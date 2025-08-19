import pytest
from src.pages.login_page import LoginPage
from src.pages.inventory_page import InventoryPage

@pytest.mark.ui
def test_add_to_cart_increases_badge(driver, base_url, request):
    LoginPage(driver).open(base_url).login("standard_user", "secret_sauce")
    inventory = InventoryPage(driver)
    assert inventory.is_loaded()
    inventory.add_first_n_items(2)
    assert inventory.cart_count() == 2

@pytest.mark.ui
def test_sorting_by_price_high_to_low(driver, base_url):
    LoginPage(driver).open(base_url).login("standard_user", "secret_sauce")
    inventory = InventoryPage(driver)
    assert inventory.is_loaded()
    inventory.select_sort("hilo")
    # Assert the first item price is >= last item price
    prices = [float(p.text.replace("$","")) for p in driver.find_elements("css selector", ".inventory_item_price")]
    assert prices == sorted(prices, reverse=True)
