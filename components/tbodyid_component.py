from components.base_component import BaseComponent
from controls.button_control import ButtonControl


class Tbodyid(BaseComponent):
    '''
         карточка продукта
    '''
    def __init__(self, page):
        super().__init__(page, page.locator(".card.h-100"))

    def get_tbodyid(self):
        return ButtonControl(self.page, self.wrapper.locator('.card-title'))

    def get_by_text_tbodyid(self, text: str):
        return self.wrapper.get_by_text(text)

    def click_by_text(self, text):
        self.wrapper.get_by_text(text).click()