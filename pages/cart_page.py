from playwright.sync_api import Page

from components.cart_component import Cart
from components.confirm_component import Confirm
from components.form_price_component import FormPrice
from pages.base_page import BasePage


class CartPage(BasePage):
    '''
    Главная страница
    '''
    def __init__(self, page: Page):
        super().__init__(page,'https://www.demoblaze.com/cart.html')

    def get_cart(self):
        return Cart(self.page)

    def get_formprice(self):
        return FormPrice(self.page)

    def get_confirm(self):
        return Confirm(self.page)