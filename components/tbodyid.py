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




    # def get_input_count(self):
    #     return InputCount(self.page, self.wrapper)
    #
    # def fill_input_count_by_title(self, count):
    #     self.get_input_count().wrapper.fill(count)
    #
    # def get_button_buy(self):
    #     return AllButton(self.page, self.wrapper)
    #
    # def click_button_buy(self):
    #     self.get_button_buy().wrapper.click()
