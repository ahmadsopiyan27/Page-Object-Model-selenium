from locaters.inventory import InventoryLocators
from pages.base_page import BasePage

class InventoryPage(BasePage):
    def check_title(self):
        return self.text(InventoryLocators.TITLE)
