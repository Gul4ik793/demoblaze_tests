from playwright.sync_api import Locator
from components.base_component import BaseComponent
from controls.button_control import ButtonControl


class Pagination(BaseComponent):
    '''
             кнопка пагинатора
    '''
    def __init__(self, page):
        super().__init__(page, page.locator(".pagination"))

    def get_pagination(self):
        return ButtonControl(self.page, self.wrapper.locator('.page-link'))

    def click_by_text(self, text):
        self.wrapper.get_by_text(text).click()

