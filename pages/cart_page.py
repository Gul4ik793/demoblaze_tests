from playwright.sync_api import Page

from components.cart import Cart
from components.form_price import FormPrice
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
