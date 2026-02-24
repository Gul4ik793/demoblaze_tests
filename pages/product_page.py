from playwright.sync_api import Page

from components.tbodyid_product_component import TbodyidProduct
from pages.base_page import BasePage


class ProductPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page, 'https://www.demoblaze.com/prod.html?idp_=11')

    def get_tbodyid(self):
        return TbodyidProduct(self.page)