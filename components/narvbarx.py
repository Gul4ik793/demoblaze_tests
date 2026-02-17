from playwright.sync_api import Page, Locator
from controls.button_control import ButtonControl
from components.base_component import BaseComponent


class Narvbarx(BaseComponent):
    '''
         каталог menu
    '''
    def __init__(self, page: Page):
        super().__init__(page, page.locator("#navbarExample"))

    def get_nava(self):
        return ButtonControl(self.page, self.wrapper.locator('#nava'))

    def click_by_text(self, text):
        self.wrapper.get_by_text(text).click()



    # def get_nemu(self, title: str,) -> Locator:
    #     return self.page.locator(f"//a[normalize-space(.) = '{title}']")

    # def click_name_menu(self, title: str):
    #     self.get_nemu_link(title).click()