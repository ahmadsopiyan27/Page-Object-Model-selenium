import pytest
from config import config
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

@pytest.mark.positive
def test_valid_user_can_log_in(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.input_username(config.username)
    login_page.input_password(config.password)
    login_page.click_login_button()

    assert inventory_page.check_title() == "Swag Labs"
