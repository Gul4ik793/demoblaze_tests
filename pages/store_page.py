from playwright.sync_api import Page

from pages.base_page import BasePage
from components.narvbarx import Narvbarx
from components.categories import Categories
from components.pagination import Pagination
from components.tbodyid import Tbodyid


class StorePage(BasePage):
    '''
    Главная страница
    '''
    def __init__(self, page: Page):
        super().__init__(page,'https://www.demoblaze.com/')
        # self.page_title = page.locator("#tbodyid")
    #
    # def open_site(self):
    #     self.page.goto(self.url)

    def get_narvbarx(self):
        return Narvbarx(self.page)

    def get_categopies(self):
        return Categories(self.page)

    def get_pagination(self):
        return Pagination(self.page)

    def get_tbodyid(self):
        return Tbodyid(self.page)



        # def get_current_url(self):
        # # получить_ текущий url
        # return self.page.to_have_url()

    # def get_count_of_products(self):
    # получить_счет_из_продуктов()






    # def get_product_price(self, name_product):
    #     return CardProduct(self.page).get_cardproduct_link(name_product)
    #
    # def click_button_buy(self, name_product):
    #     product = self.get_product_by_title(name_product)
    #     product.click_button_buy()
    #
    # def get_catalog_menu(self):
    #     return Categories(self.page)
    #
    # def click_button_cart(self):
    #     self.get_header().get_button_cart().click()
    #
    # def get_coun_in_cart(self):
    #     return self.get_header().get_cart()
    #
    # def get_title_text(self):
    #     return self.page_title.text_content()
    #




# 2. get_current_url()

# 4. get_catalog_menu()
# 4. get_catalogs_point()
# 5. get_catalog()
# 5. get_count_of_products()
# 6. get_paginator_button(name)
# 7. get_product_name(name)

# 9. get_add_cart_button()

