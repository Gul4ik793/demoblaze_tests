from playwright.sync_api import Page, Locator
from components.base_component import BaseComponent
from controls.button_control import ButtonControl


class Categories(BaseComponent):
    '''
         каталог Categories
    '''
    def __init__(self, page: Page):
        super().__init__(page, page.locator(".col-lg-3"))

    def get_categories(self):
        return ButtonControl(self.page, self.wrapper.locator('#itemc'))

    def click_by_text(self, text):
        self.wrapper.get_by_text(text).click()