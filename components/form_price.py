from components.base_component import BaseComponent
from controls.button_control import ButtonControl
from controls.input_control import InputControl


class FormPrice(BaseComponent):
    '''
         карточка продукта
    '''
    def __init__(self, page):
        super().__init__(page, page.locator(".modal-content"))

    def get_form_name(self):
        return InputControl(self.page, self.wrapper.locator('#name'))

    def get_form_city(self):
        return InputControl(self.page, self.wrapper.locator('#city'))

    def get_form_card(self):
        return InputControl(self.page, self.wrapper.locator('#card'))

    def click_by_text(self, text):
        self.wrapper.get_by_text(text).click()