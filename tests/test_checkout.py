import pytest
from config import config
from pages.cart_page import CartPage
from pages.login_page import LoginPage

@pytest.mark.positive
def test_checkout_flow(driver):
    login = LoginPage(driver)
    cart = CartPage(driver)

    login.input_username(config.username)
    login.input_password(config.password)
    login.click_login_button()

    cart.add_item_to_cart1()
    cart.add_item_to_cart2()
    cart.add_item_to_cart3()
    cart.go_to_cart()
    cart.click_checkout()
    cart.fill_checkout_form("Ahmad", "Sofiyan", "12345")
    cart.finish_order()

    assert cart.get_order_status() == "Thank you for your order!"
