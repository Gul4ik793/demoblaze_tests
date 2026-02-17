from playwright.sync_api import Page

from components.tbodyid_product import TbodyidProduct
from pages.base_page import BasePage



class ProductPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page, 'https://www.demoblaze.com/prod.html?idp_=11')

    def get_tbodyid(self):
        return TbodyidProduct(self.page)



    #
    # def get_product_by_title(self, name_product):
    #     return CardProduct(self.page, name_product)
    #
    # def click_button_buy(self, name_product):
    #     product = self.get_product_by_title(name_product)
    #     product.click_button_buy()
