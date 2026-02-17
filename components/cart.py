from components.base_component import BaseComponent
from controls.button_control import ButtonControl
from controls.input_control import InputControl


class Cart(BaseComponent):
    '''
         карточка продукта
    '''
    def __init__(self, page):
        super().__init__(page, page.locator(".row"))

    def get_cart(self):
        return ButtonControl(self.page, self.wrapper.locator('.btn.btn-success'))
    #
    # def get_form_name(self):
    #     return InputControl(self.page, self.wrapper.locator('#name'))

    # def fill_form(self):
    #     self.wrapper.get_form_name().fill('Вася')
    # #     page.locator('#city').fill('Уфа')
    # #     page.locator('#card').fill('1234 5678')
    # def fill_by_title(self, title):
    #     return self.wrapper.fill(title)

    def click_cart(self):
        self.get_cart().click()

    def get_name_product(self):
        return self.get_name_product()

    def get_prise_total(self):
        return ButtonControl(self.page, self.wrapper.locator('#totalp'))


