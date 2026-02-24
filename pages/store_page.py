from playwright.sync_api import Page

from pages.base_page import BasePage
from components.narvbarx_component import Narvbarx
from components.categories_component import Categories
from components.pagination_component import Pagination
from components.tbodyid_component import Tbodyid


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