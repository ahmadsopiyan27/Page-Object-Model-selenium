from locaters.cart import CartLocators
from pages.base_page import BasePage

class CartPage(BasePage):
    def add_item_to_cart1(self):
        self.click(CartLocators.BACKPACK)

    def add_item_to_cart2(self):
        self.click(CartLocators.BIKE_LIGHT)

    def add_item_to_cart3(self):
        self.click(CartLocators.TSHIRT)

    def go_to_cart(self):
        self.click(CartLocators.CART_ICON)

    def click_checkout(self):
        self.click(CartLocators.CHECKOUT_BUTTON)

    def fill_checkout_form(self, first, last, postal):
        self.type(CartLocators.FIRST_NAME_INPUT, first)
        self.type(CartLocators.LAST_NAME_INPUT, last)
        self.type(CartLocators.POSTAL_CODE_INPUT, postal)
        self.click(CartLocators.CONTINUE_BUTTON)

    def finish_order(self):
        self.click(CartLocators.FINISH_BUTTON)

    def get_order_status(self):
        return self.text(CartLocators.ORDER_STATUS)
